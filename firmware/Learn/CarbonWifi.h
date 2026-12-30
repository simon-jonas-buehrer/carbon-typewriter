#pragma once
#include <ESPmDNS.h>
bool onRouter=false;
bool authorized(){
  if(!onRouter || http.authenticate("carbon",password.c_str()))return true;
  http.requestAuthentication(DIGEST_AUTH,"Carbon AX15");
  return false;
}
void joinNetwork(){
  WiFi.persistent(false);
  String name=prefs.getString("ssid","");
  if(name.length()){
    WiFi.mode(WIFI_STA);
    WiFi.setHostname("carbon-ax15");
    WiFi.begin(name.c_str(),prefs.getString("wifi","").c_str());
    for(int i=0;i<60 && WiFi.status()!=WL_CONNECTED;i++)delay(250);
    onRouter=WiFi.status()==WL_CONNECTED;
  }
  if(!onRouter){
    WiFi.mode(WIFI_AP);
    WiFi.softAP("Carbon-AX15",password.c_str(),1,false,1);
  }
  if(MDNS.begin("carbon-ax15"))MDNS.addService("http","tcp",80);
}
void configureNetwork(){
  if(!authorized())return;
  if(!safe()||learning>=0||http.header("X-Carbon")!=token){http.send(403);return;}
  String name=http.arg("ssid"),pw=http.arg("password");
  if(http.arg("direct")=="1"){
    prefs.remove("ssid");prefs.remove("wifi");
  }else{
    if(onRouter||name.isEmpty()||name.length()>32||pw.length()<8||pw.length()>63){
      http.send(400,"text/plain","Use setup Wi-Fi and a protected 2.4 GHz network");return;
    }
    prefs.remove("ssid");
    if(!prefs.putString("wifi",pw)||!prefs.putString("ssid",name)){
      http.send(500);return;
    }
  }
  http.send(200,"text/plain","Saved. Restarting.");
  delay(550);ESP.restart();
}
void networkRoutes(){
  http.on("/network",HTTP_POST,configureNetwork);
}
