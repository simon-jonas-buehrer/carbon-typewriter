#include <Arduino.h>
#include <WiFi.h>
#include <WebServer.h>
#include <Preferences.h>
#include "Keys.h"
#include "Matrix.h"
#include "Page.h"
#if !defined(CONFIG_IDF_TARGET_ESP32C3) || !ARDUINO_USB_CDC_ON_BOOT
#error Select ESP32-C3 with native USB CDC enabled
#endif
#include "Stroke.h"
#if __has_include("Local.h")
#include "Local.h"
#endif
#ifndef C7_SHIFT_BRANCH
#define C7_SHIFT_BRANCH 0
#endif
#ifndef C7_CODE_BRANCH
#define C7_CODE_BRANCH 0
#endif
#ifndef C7_LIFT_TESTED
#define C7_LIFT_TESTED 0
#endif
#ifndef C7_SCAN_BANK
#define C7_SCAN_BANK 0
#endif
// Ship capture-only until this individual machine has been commissioned.
#ifndef C7_COMMISSIONED
#define C7_COMMISSIONED 0
#endif
static_assert(!C7_COMMISSIONED || C7_SCAN_BANK==8 || C7_SCAN_BANK==9,"Qualify the scan bank first");
constexpr int gate=3, arm=10, loadPin=0, clk=7, q=1;
constexpr uint8_t none=255;
Preferences prefs;
WebServer http(80);
Matrix mx;
uint8_t cells[NKEYS];
bool positive=false;
String password, token;
bool safe();
uint32_t revision=0, maxGap=0, captureStamp=0;
bool hadSafe=false,armed=false;
struct Event {int cell;bool shift,code;};
Event history[128];
uint32_t sequence=0, samples=0, faults=0, lastPrint=0;
int learning=-1, candidate=-1;
#include "CarbonWifi.h"
uint32_t started=0,lastConflict=0, previous=0, edges[17]={}, cycle[17]={};
String message="Select a key in SAFE";
void pulse(int p){
  digitalWrite(p,HIGH);delayMicroseconds(15);
  digitalWrite(p,LOW);delayMicroseconds(15);
}
void updateOutputs(uint16_t word){
  for(int i=15;i>=0;i--){
    digitalWrite(4,!(word&(1u<<i)));delayMicroseconds(10);pulse(5);
  }
  pulse(6);digitalWrite(4,LOW);
}
void latch(uint16_t word){
  digitalWrite(gate,LOW);updateOutputs(word);
}
uint32_t readChain(){
  digitalWrite(loadPin,LOW);delayMicroseconds(2);digitalWrite(loadPin,HIGH);
  delayMicroseconds(1);
  uint32_t raw=0;
  for(int i=0;i<24;i++){
    raw=(raw<<1)|digitalRead(q);
    digitalWrite(clk,HIGH);delayMicroseconds(1);digitalWrite(clk,LOW);delayMicroseconds(1);
  }
  return raw;
}
bool safe(){return digitalRead(arm)==HIGH;}
bool down(int k){return cells[k]<72 && mx.held[cells[k]];}
void cancel(const String& msg){learning=candidate=-1;message=msg;}
void capture(){
  uint32_t raw=readChain(),now=millis();
  uint32_t tick=micros();
  if(captureStamp && tick-captureStamp>maxGap)maxGap=tick-captureStamp;
  captureStamp=tick;
  if(safe()){hadSafe=true;armed=false;}
  else if(hadSafe){armed=true;hadSafe=false;revision++;}
  samples++;
  int e=mx.sample(raw,now,positive);
  if(!mx.valid){faults++;revision++;armed=false;}
  unsigned active=unpack(raw)^(positive?0:0x1ffff);
  unsigned a=active&255,b=active>>8;
  if(mx.valid && active && !(active&(active-1)) && active!=previous){
    int line=__builtin_ctz(active);
    uint32_t stamp=micros(),gap=stamp-edges[line];
    if(edges[line] && gap>=500 && gap<150000)cycle[line]=gap;
    edges[line]=stamp;
  }
  previous=active;
  if((a&(a-1))||(b&(b-1))||(a&&b)){lastConflict=now;revision++;}
  if(e>=0 && mx.ready(now)){
    history[sequence++%128]={e,down(K_SHIFT_L)||down(K_SHIFT_R),down(K_CODE)};
  }
  if(learning<0)return;
  if(!safe()||!mx.ready(now)||now-started>15000){cancel("Stopped · check scan, SAFE and retry");return;}
  if(now-lastConflict<10||mx.count>1){cancel("Ambiguous chord · retry one key");return;}
  if(e>=0){
    if(candidate>=0 && candidate!=e){cancel("Two different keys · retry");return;}
    candidate=e;
  }
  if(candidate<0||mx.count||now-mx.activity<90)return;
  for(int i=0;i<NKEYS;i++){
    if(i==learning||cells[i]!=candidate)continue;
    if((i==K_SHIFT_L && learning==K_SHIFT_R)||(i==K_SHIFT_R && learning==K_SHIFT_L))continue;
    cancel(String("Already mapped to ")+labels[i]);return;
  }
  uint8_t old=cells[learning];
  cells[learning]=candidate;
  if(prefs.putBytes("keys",cells,sizeof cells)!=sizeof cells){
    cells[learning]=old;cancel("Storage error");return;
  }
  cancel(String("Saved ")+labels[learning]);
}
void status(){
  uint32_t now=millis();
  int na=0,nb=0,n=0;
  uint32_t periods[17]={};
  for(int i=0;i<17;i++)if(mx.seen[i] && now-mx.seen[i]<200){
    (i<8?na:nb)++;
    if(cycle[i])periods[n++]=cycle[i];
  }
  for(int i=1;i<n;i++) for(int j=i;j>0&&periods[j]<periods[j-1];--j){
    uint32_t t=periods[j];periods[j]=periods[j-1];periods[j-1]=t;
  }
  String s=String("{\"router\":")+int(onRouter)+",\"armed\":"+int(armed)+",\"rev\":"+revision+
   ",\"maxGap\":"+maxGap+",\"liftOK\":"+C7_LIFT_TESTED+",\"shiftBranch\":"+C7_SHIFT_BRANCH+",\"codeBranch\":"+C7_CODE_BRANCH+
   ",\"ready\":"+String(mx.ready(now))+",\"safe\":"+String(safe())+
   ",\"enabled\":"+String(C7_COMMISSIONED)+",\"positive\":"+String(positive)+
   ",\"samples\":"+String(samples)+",\"faults\":"+String(faults)+
   ",\"learn\":"+String(learning)+",\"seq\":"+String(sequence)+",\"msg\":\""+message+"\",\"cells\":[";
  for(int i=0;i<NKEYS;i++){if(i)s+=',';s+=String(cells[i]);}
  s+="],\"events\":[";
  uint32_t start=strtoul(http.arg("after").c_str(),nullptr,10);
  if(start>sequence)start=sequence;
  if(sequence-start>128)start=sequence-128;
  for(uint32_t i=start;i<sequence;i++){
    auto e=history[i%128];
    if(i!=start)s+=',';
    s+="["+String(e.cell)+","+String(e.shift)+","+String(e.code)+"]";
  }
  http.sendHeader("Cache-Control","no-store");
  http.send(200,"application/json",s+"],\"p8\":"+String(na)+",\"p9\":"+String(nb)+",\"period\":"+String(n>=4?periods[n/2]:0)+"}");
}
bool sendOne(int k,int mod,uint32_t hold){
#if C7_COMMISSIONED
  if(!armed||safe()||positive||learning>=0||cells[k]>=72||hold<45||hold>160)return false;
  if(mod==2&&k==K_CORRECTION&&!C7_LIFT_TESTED)return false;
  if((mod==1&&!C7_SHIFT_BRANCH)||(mod==2&&!C7_CODE_BRANCH))return false;
  int idx=mod==1?K_SHIFT_L:K_CODE;
  int modifier=mod?cells[idx]:-1;
  if(modifier>=72||modifier==cells[k])return false;
  uint32_t now=millis();
  if(!mx.ready(now)||mx.count||now-mx.activity<180||now-lastPrint<150||now-lastConflict<180)return false;
  // Recheck the complete idle bank after HTTP handling, before enabling any switch.
  unsigned lines=0;
  uint32_t start=micros();
  while(micros()-start<45000){
    uint32_t w=readChain(),m=unpack(w)^0x1ffff;
    if(safe()||(w&0xfe0000)!=0xaa0000||(m&(m-1)))return false;
    lines|=m;
  }
  if(lines!=(C7_SCAN_BANK==9?0x1ff00u:0xffu))return false;
  uint16_t word=closure(cells[k]);
  uint16_t idle=(word&0x77)|0x88;
  uint16_t branch=mod==1?0x200:mod==2?0x400:0;
  Stroke check(cells[k],modifier,C7_SCAN_BANK==9);
  latch(idle);
  if(safe())return false;
  digitalWrite(gate,HIGH);
  bool ok=true;
  if(branch){
    updateOutputs(idle|branch);
    Stroke lead(modifier,-1,C7_SCAN_BANK==9);
    start=millis();
    while(millis()-start<65){
      uint32_t w=readChain();
      if(safe()||(w&0xfe0000)!=0xaa0000||!lead.observe(unpack(w))){ok=false;break;}
    }
    ok=ok&&lead.verified();
  }
  if(ok&&!safe()){
    updateOutputs(word|branch);
    start=millis();
    while(millis()-start<hold){
      uint32_t w=readChain();
      if(safe()||(w&0xfe0000)!=0xaa0000||!check.observe(unpack(w))){ok=false;break;}
    }
    updateOutputs(idle|branch);
  }
  digitalWrite(gate,LOW);latch(0x88);lastPrint=millis();
  return ok && check.verified() && !safe();
#else
  return false;
#endif
}
// Timestamp near the parallel latch. Buffer before HTTP to avoid TCP stalls within the trace.
void traceScan(){
  if(http.header("X-Carbon")!=token){http.send(403);return;}
  if(!safe()||learning>=0){http.send(409);return;}
  digitalWrite(gate,LOW);
  static uint32_t ts[1536],raw[1536];
  uint32_t start=micros();
  for(int i=0;i<1536;i++){
    if(!safe()){http.send(409);return;}
    ts[i]=micros()-start;
    raw[i]=readChain();
  }
  http.setContentLength(CONTENT_LENGTH_UNKNOWN);
  http.send(200,"text/csv","");
  http.sendContent("us,sync_ok,A1,A2,A3,A4,A5,A6,A7,A8,B1,B2,B3,B4,B5,B6,B7,B8,B9\n");
  String block;block.reserve(1900);
  for(int i=0;i<1536;i++){
    block+=String(ts[i]);block+=((raw[i]&0xfe0000)==0xaa0000?",1":",0");
    uint32_t m=unpack(raw[i]);
    for(int j=0;j<17;j++)block+=((m>>j)&1?",1":",0");
    block+='\n';
    if(i%32==31){http.sendContent(block);block="";}
  }
  http.sendContent("");
  mx=Matrix{};memset(edges,0,sizeof edges);memset(cycle,0,sizeof cycle);
}
String owner;
uint32_t lastStroke=0;
void action(){
  if(http.header("X-Carbon")!=token){http.send(403);return;}
  String op=http.arg("op"),value=http.arg("k");
  int k=value.toInt();
  if(op!="send")revision++;
  if(op=="cancel"){cancel("Stopped");}
  else if(op=="polarity"&&safe()){
    positive=!positive;mx=Matrix{};memset(edges,0,sizeof edges);memset(cycle,0,sizeof cycle);cancel("Scan direction unchanged · polarity toggled");
  }else if(k<0||k>=NKEYS||String(k)!=value){http.send(400);return;}
  else if(op=="forget"&&safe()){
    uint8_t old=cells[k];cells[k]=none;
    if(prefs.putBytes("keys",cells,sizeof cells)!=sizeof cells){cells[k]=old;http.send(500);return;}
    cancel("Cleared");
  }
  else if(op=="learn"&&safe()&&mx.ready(millis())&&!mx.count&&millis()-lastConflict>120&&millis()-mx.activity>120){
    learning=k;candidate=-1;started=millis();message="Press and release only this key";
  }else if(op=="send"){
    String mod=http.arg("mod"),hold=http.arg("hold");
    bool valid=mod=="0"||mod=="1"||mod=="2";
    String job=http.arg("job");
    if(!job.length()||job.length()>20||(owner.length()&&owner!=job&&millis()-lastStroke<8000)){
      http.send(423,"text/plain","Wait eight seconds between jobs");return;
    }
    if(!valid||hold!=String(hold.toInt())||http.arg("rev")!=String(revision)||
       !sendOne(k,mod.toInt(),hold.toInt())){
      revision++;armed=false;
      http.send(409,"text/plain","Stopped. Check the last mark and scan. Return to SAFE before rearming.");return;
    }
    owner=job;lastStroke=millis();
    revision++;
    http.send(200,"text/plain",String(revision));return;
  }else{http.send(409);return;}
  http.send(200,"text/plain","OK");
}
String randomHex(){
  char buf[17];snprintf(buf,sizeof buf,"%08lx%08lx",(unsigned long)esp_random(),(unsigned long)esp_random());
  return String(buf);
}
void setup(){
  for(int p:{gate,4,5,6,clk,loadPin}){pinMode(p,OUTPUT);digitalWrite(p,LOW);}
  pinMode(arm,INPUT_PULLUP);pinMode(q,INPUT);latch(0x88);
  Serial.begin(115200);
  prefs.begin("carbon7",false);
  if(prefs.getBytes("keys",cells,sizeof cells)!=sizeof cells) memset(cells,none,sizeof cells);

  password=prefs.getString("pass","");
  if(password.length()!=16){password=randomHex();prefs.putString("pass",password);}
  token=randomHex();
  joinNetwork();
  networkRoutes();
  const char *headers[]={"X-Carbon"};
  http.collectHeaders(headers,1);
  http.on("/",HTTP_GET,[]{
    if(!authorized())return;
    http.sendHeader("X-Frame-Options","DENY");
    String html(page);html.replace("__TOKEN__",token);
    http.sendHeader("Cache-Control","no-store");http.send(200,"text/html; charset=utf-8",html);
  });
  http.on("/status",HTTP_GET,[]{if(authorized())status();});
  http.on("/trace",HTTP_POST,[]{if(authorized())traceScan();});
  http.on("/action",HTTP_POST,[]{if(authorized())action();});
  http.begin();
}
void loop(){
  static uint32_t logTime=0,webTime=0;
  capture();
  uint32_t now=millis();
  if(now-webTime>=3){webTime=now;http.handleClient();delay(1);}
  if(Serial&&now-logTime>=3000){
    logTime=now;
    Serial.printf("Carbon-AX15  %s  http://%s  Samples %lu  sync errors %lu\n",password.c_str(),(onRouter?WiFi.localIP():WiFi.softAPIP()).toString().c_str(),(unsigned long)samples,(unsigned long)faults);
  }
}
