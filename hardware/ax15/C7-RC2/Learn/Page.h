static const char page[] PROGMEM=R"AXHTML(<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Carbon · AX-15</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f2efe6;color:#202f2f;font:15px system-ui}main{max-width:1060px;margin:auto;padding:4vw 3vw}
header,section,.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
header{border-top:6px solid #173f40;padding:20px 0}h1,h2,p{margin:0}h1{font:700 clamp(30px,5vw,52px) Georgia;letter-spacing:-2px}h2{font:600 19px Georgia}
small,output{font:12px monospace;color:#186557}section{padding:18px 0}#case{background:#183736;border-radius:13px;overflow:auto;padding:18px}
#keyboard{min-width:805px} .row{display:flex;gap:5px;margin-bottom:7px;justify-content:center}
button{font:600 13px system-ui;background:#11695e;color:white;border:0;border-radius:5px;padding:10px 14px;cursor:pointer}
button:disabled{opacity:.45;cursor:default}.row button{padding:4px 2px;background:#f7efd9;color:#213633;box-shadow:0 3px #ab9d7a;flex:1;min-height:55px;display:grid;place-items:center}
.row button.saved{background:#b7e3cd;box-shadow:0 3px #659c89}.row button.current{background:#ffc37c;box-shadow:0 3px #ca6a38}
.row button.flash{background:white;outline:3px solid #ff8d53}.row span{font:10px monospace;color:#156556}.row b{font:600 15px monospace}
.row:last-child{width:65%;margin:auto}#note{padding:15px 0;min-height:55px}
textarea{width:100%;border:1px solid #aebbb3;border-radius:6px;background:#fffdf5;padding:16px;font:17px/1.6 monospace;resize:vertical;color:#142e2b}
article{padding:16px 0;border-top:1px solid #c6c9bc}.bar{justify-content:flex-start;margin:12px 0}p{line-height:1.5}button.alt{color:#14473f;background:#dce4da}

nav{display:flex;flex-wrap:wrap;gap:16px;padding:14px 0}nav a{color:#16675c;text-decoration:none;font-weight:650}
.workspace{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:24px}
.sheet{padding:16px;background:#dce1d8;border-radius:8px;overflow:auto;min-height:230px}
pre{font:12px/1.7 monospace;background:#fffefa;min-height:310px;min-width:100%;width:max-content;box-sizing:border-box;padding:18px;margin:0}
.options{display:grid;grid-template-columns:repeat(auto-fit,minmax(92px,1fr));align-items:end;gap:9px}
input:not([type=checkbox]),select{font:inherit;display:block;border:1px solid #aebbb3;border-radius:5px;padding:8px;background:#fffefa;max-width:100%;margin:6px 0;color:#173f40}
input:not([type=checkbox]){width:100%;box-sizing:border-box}
label,details p,#stats{font-size:13px}details{padding:12px 0}summary{cursor:pointer;font-weight:650;margin-bottom:10px}
#stop{background:#992e21}#stats{margin:10px 0}#sent{overflow-wrap:anywhere}
@media(max-width:750px){.workspace{grid-template-columns:minmax(0,1fr)}input:not([type=checkbox]),select{font-size:16px}}
</style><main>
<header><div><small>AX-15　 /　 C7　 /　 CH</small><h1>Carbon<span style="color:#c85929">.</span></h1></div><output id=status>Connecting…</output></header>
<nav><a href="#studio">Print studio</a><a href="#live">Live transcript</a><a href="#learn">Map keys</a><a href="#network">Wi-Fi</a></nav>
<article id=studio>
<section><h2>Print studio</h2><small id=mode>Read only</small></section>
<div class=workspace>
<div>
<label>Open a photo, PDF or text file<input id=file type=file accept="image/*,.pdf,.txt,application/pdf,text/plain"></label>
<textarea id=draft rows=5 placeholder="Type here, or select a file above. Editing replaces the file."></textarea>
<div class=bar><button class=alt id=frompaper>Use transcript</button><button id=preview>Preview page</button></div>
<div class=options>
<label>Columns<input type=number id=columns min=8 max=120 value=91></label>
<label>Lines<input type=number id=lines min=1 max=90 value=65></label>
<label>Page<input type=number id=sheet min=1 max=9999 value=1></label>
<label>Key limit per page (0 = off)<input type=number id=keylimit min=0 max=50000 value=0></label>
<label>Pitch<select id=pitch><option>12</option><option>10</option></select></label>
</div>
<details open><summary>Picture &amp; PDF · ribbon use</summary>
<div class=options>
<label>Ink limit (0 = off)<input type=number min=0 max=10800 id=budget value=1200></label>
<label>Darkness %<input type=number id=darkness min=20 max=200 value=100></label>
<label><input id=dither type=checkbox checked> Dither</label>
<label><input id=lift type=checkbox> Lift highlights</label>
<label>Residual ink %<input type=number id=residue min=5 max=80 value=15></label>
</div>
<p>Lift uses correction tape and extra key presses. The preview estimates the remaining mark. Test on scrap before enabling it.</p></details>
<details><summary>Machine timing &amp; single keys</summary>
<div class=options><label>Hold ms<input type=number id=hold value=85></label><label>Rest ms<input type=number id=gap value=320></label><label>Return ms<input type=number id=carriage value=1100></label></div>
<div class=bar><select id=modifier aria-label="Modifier"><option value=0>Plain</option><option value=1>Shift</option><option value=2>Code</option></select><select id=single aria-label="Physical key"></select><button id=tap disabled>Tap once</button></div>
<p>Special keys can change margins, erase existing marks or move paper.</p></details>
</div>
<div><div class=sheet><pre id=printview>Preview your page here.</pre></div>
<p id=stats></p><div class=bar><button id=send disabled>Print this page</button><button id=stop>Stop</button><button class=alt id=exportJob>Save plan</button></div>
<output id=sent role=status></output></div>
</div></article>

<section id=learn><h2>Learn the keyboard</h2><small id=progress></small></section>
<p>Set SAFE, insert paper and let the carriage finish moving. Select a key below, then press it once on the AX-15 for about 0.2 seconds and release. Scroll sideways on a phone.</p>
<div class=bar><button id=next>Learn next</button><label><input type=checkbox id=guide> Auto-advance</label><button class=alt id=cancel>Cancel</button><button class=alt id=forget>Forget selected</button><button class=alt id=trace>Raw scan CSV</button><button class=alt id=export>Save map</button><button class=alt id=pol>Active low</button></div>
<div id=case><div id=keyboard></div></div>
<p id=note role=status>Select a key to begin.</p>
<article id=live><section><h2>Live transcript</h2><small id=recent></small></section>
<details><summary>Detected keys</summary><textarea readonly id=events rows=5></textarea><button id=logsave>Save key log</button></details>
<textarea id=paper rows=6 placeholder="Physical keystrokes will appear here."></textarea>
<div class=bar><button id=save>Save text</button><button class=alt id=clear>Clear</button><small id=hint></small></div>
<p>Text follows keys, not paper motion. Brackets mark commands and unknown contacts. Suggestions use words already in this page.</p></article>
<small id=diag></small><article id=network><section><h2>Connect to Wi-Fi</h2><small id=netmode></small></section>
<p>In SAFE on Carbon-AX15, enter your private 2.4 GHz network. Carbon will restart. Join the same network and open <b>http://carbon-ax15.local</b> or its router IP. Sign in as <b>carbon</b> with the device password from USB. Use trusted networks only.</p>
<div class=bar><label>Network name<input id=ssid maxlength=32 autocomplete=off></label><label>Password<input id=pass type=password maxlength=63 autocomplete=new-password></label>
<button id=join disabled>Connect &amp; restart</button><button class=alt id=direct disabled>Forget router</button></div><output id=netmsg></output></article></main>
<script>
const rows=[["Margin release", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "'", "^", "Reloc", "Index"], ["L Mar", "Tab", "q", "w", "e", "r", "t", "z", "u", "i", "o", "p", "ü", "¨", "Backspace"], ["T+", "Lock", "a", "s", "d", "f", "g", "h", "j", "k", "l", "ö", "ä", "$", "Return"], ["Code", "Shift L", "y", "x", "c", "v", "b", "n", "m", ",", ".", "-", "Shift R"], ["Word Out", "Space", "Correction"]],shifted={"1": "+", "2": "\"", "3": "*", "4": "ç", "5": "%", "6": "&", "7": "/", "8": "(", "9": ")", "0": "=", "'": "?", "^": "`", "ü": "è", "¨": "´", "ö": "é", "ä": "à", "$": "£", ",": ";", ".": ":", "-": "_"},codes={"L Mar": "R MAR", "Tab": "L IND", "T+": "T−", "Reloc": "⇤", "Index": "REV", "Backspace": "⇇", "Word Out": "LINE OUT", "w": "[", "u": "]", "x": "§", "v": "°", "1": "CTR", "2": "RMF", "3": "XXX ON", "4": "XXX OFF", "6": "AUTO ON", "7": "AUTO OFF", "8": "↥", "9": "↧"},keys=rows.flat(),$=id=>document.getElementById(id),caps=[];
let s,seq=null,selected=-1,running=false,online=false,locked=false;
const preview=location.protocol==='file:'||location.search==='?preview';
const pair=c=>'P8.'+(1+Math.floor(c/9))+' × P9.'+(1+c%9);
async function post(op,k=-1){
 if(preview)throw Error('Open the board page to connect.');
 const r=await fetch('/action',{method:'POST',headers:{'X-Carbon':'__TOKEN__'},body:new URLSearchParams({op,k})});
 if(!r.ok)throw Error((await r.text())||'Refresh the page');
}
function act(op,k){post(op,k).catch(e=>$('note').textContent=e.message)}
function learn(i){if(i>=0){selected=i;act('learn',i)}}
for(const row of rows){
 let div=document.createElement('div');div.className='row';$('keyboard').append(div);
 for(const key of row){
  let b=document.createElement('button'),i=caps.length;caps.push(b);div.append(b);
  b.style.flexGrow=key==='Space'?6:key.length>1?1.7:1;
  for(const [tag,txt] of [['span',shifted[key]||''],['b',key.length===1?key.toUpperCase():key],['span',codes[key]||'']]){
   let part=document.createElement(tag);part.textContent=txt;b.append(part)
  }
  b.onclick=()=>learn(i)
 }
}
function download(name,text){
 let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),3000)
}
$('next').onclick=()=>learn(s.cells.indexOf(255));$('cancel').onclick=()=>{$('guide').checked=false;act('cancel')};$('pol').onclick=()=>act('polarity');
$('forget').onclick=()=>{if(selected>=0&&confirm('Forget '+keys[selected]+'?'))act('forget',selected)};
$('trace').onclick=async()=>{
 if(preview)return alert('Connect to the board to record a scan.');
 try{
 const r=await fetch('/trace',{method:'POST',headers:{'X-Carbon':'__TOKEN__'}});
 if(!r.ok)throw Error();
 download('AX15-'+Date.now()+'.csv',await r.text());
 }catch(e){alert('Select SAFE, cancel learning and reconnect to the board.');}
};
$('export').onclick=()=>download('AX15-C7-map.json',JSON.stringify(Object.fromEntries(keys.map((k,i)=>[k,s.cells[i]===255?null:pair(s.cells[i])])),null,2));
$('logsave').onclick=()=>download('AX15-events.txt',$('events').value);
$('save').onclick=()=>download('Carbon.txt',$('paper').value);
$('clear').onclick=()=>{$('paper').value='';$('events').value='';$('hint').textContent='';locked=false};
function eventKey([cell,shift,code]){
 let i=s.cells.indexOf(cell),k=keys[i],paper=$('paper');
 $('recent').textContent=pair(cell)+' · '+(k||'unmapped');
 $('events').value+=pair(cell)+'  '+(shift?'Shift + ':'')+(code?'Code + ':'')+(k||'?')+'\n';
 if(i>=0){caps[i].classList.add('flash');setTimeout(()=>caps[i].classList.remove('flash'),220)}
 if(['Shift L','Shift R','Code'].includes(k))return;
 if(k==='Lock'){locked=true;return}
 if(shift)locked=false;
 if(!k)paper.value+='['+pair(cell)+']';
 else if(code)paper.value+='[Code '+(codes[k]||k)+']';
 else if(k==='Backspace'||k==='Correction')paper.value=Array.from(paper.value).slice(0,-1).join('');
 else if(k==='Space')paper.value+=' ';
 else if(k==='Return')paper.value+='\n';
 else if(k==='Tab')paper.value+='\t';
 else if(k.length===1)paper.value+=shift||locked?(shifted[k]||k.toUpperCase()):k;
 else paper.value+='['+k+']';
 paper.scrollTop=paper.scrollHeight;
 let words=paper.value.toLowerCase().match(/[a-zäöü]+/g)||[],p=words.pop()||'';
 let w=p.length>=2&&paper.value.toLowerCase().endsWith(p)&&words.reverse().find(w=>w.startsWith(p)&&w!==p);
 $('hint').textContent=w?'Suggestion · '+w:'';
}
function paint(){
 $('status').textContent=(s.safe?'SAFE':'ARM')+'   /   '+(s.ready?'Scanning':'Waiting for scan');
 $('progress').textContent=s.cells.filter(c=>c<72).length+' / '+keys.length+' mapped';
 $('pol').textContent=s.positive?'Active high':'Active low';
 $('diag').textContent=s.samples+' samples · '+s.faults+' sync faults'+(s.period?' · active lines P8 '+s.p8+' / P9 '+s.p9+' · approx. '+(s.period/1000).toFixed(2)+' ms per sweep':'');
 $('mode').textContent=s.enabled?'Commissioned · ARM required. Physical input can stop a job.':'Capture-only firmware · output disabled';
 $('note').textContent=(s.learn>=0?keys[s.learn]+' — ':'')+s.msg;
 caps.forEach((b,i)=>{b.classList.toggle('current',i===s.learn);b.classList.toggle('saved',s.cells[i]<72);b.title=s.cells[i]<72?pair(s.cells[i]):keys[i]});
 $('next').disabled=!s.safe||!s.ready||!s.cells.includes(255);$('send').disabled=!canPrint()||busy;
 $('tap').disabled=!canRun()||busy;
 $('join').disabled=!!s.router||!s.safe||!online||busy;
 $('direct').disabled=!online||!s.safe||busy;
 $('netmode').textContent=preview?'Preview':s.router?'Router Wi-Fi':'Direct Wi-Fi';
 $('diag').textContent+=' · longest capture gap '+(s.maxGap||0)+' µs';
 if(plan&&plan.lifts&&!s.liftOK)$('mode').textContent='Lift preview only · tape sequence unverified';
}
async function poll(){
 try{
 let old=s?.learn;let res=await fetch('/status?after='+(seq===null?4294967295:seq));s=await res.json();
 if(seq!==null&&(s.seq<seq||s.seq-seq>s.events.length))$('paper').value+='[capture gap]';
 seq=s.seq;online=true;paint();s.events.forEach(eventKey);
 if(old>=0&&s.learn<0&&s.msg.startsWith('Saved ')&&$('guide').checked){
   setTimeout(()=>{if($('guide').checked&&s.learn<0&&online&&s.safe)learn(s.cells.indexOf(255))},450)
 }
 }catch{online=false;running=false;$('status').textContent='Disconnected';$('send').disabled=true}
 setTimeout(poll,160)
}
// Keep physical actions and the ink estimate together. A modifier is a second closure.
function stroke(key,mod=0){
 const k=keys.indexOf(key);
 if(k<0)throw Error('Unknown key '+key);
 return {k,mod}
}
function glyph(c){
 if(c===' ')return stroke('Space');
 if(c==='\n')return stroke('Return');
 if(c==='\t')return stroke('Tab');
 if(keys.includes(c))return stroke(c);
 let k=keys.find(k=>k.length===1&&(shifted[k]||k.toUpperCase())===c);
 if(k)return stroke(k,1);
 k=keys.find(k=>codes[k]===c);
 if(k)return stroke(k,2);
 throw Error('No wheel mapping for '+JSON.stringify(c)+'. Edit the source first.')
}
function planText(value,cols,height,page){
 const text=value.normalize('NFC').replace(/\r\n?/g,'\n').replace(/\t/g,'    ');
 if(!text.length || text.length>100000)throw Error('Enter 1–100,000 characters.');
 const lines=[];
 for(let line of text.split('\n')){
   const chars=Array.from(line);
   for(let start=0;start<chars.length;start+=cols)lines.push(chars.slice(start,start+cols).join(''));
   if(!chars.length)lines.push('');
 }
 const pages=Math.ceil(lines.length/height);
 if(page>pages)throw Error('Choose a page from 1 to '+pages);
 let body=lines.slice((page-1)*height,page*height).join('\n');
 if(/[¨^]/.test(body))throw Error('Dead accents need a calibrated key sequence. Use the single-key control.');
 return {body,pages,actions:Array.from(body,c=>glyph(c)),ink:Array.from(body).filter(c=>c!==' '&&c!=='\n').length,lifts:0,light:[]}
}
function planImage(data,w,h,{gain,budget,lift,shade,dither}){
 const pixels=new Float32Array(w*h),keep=[];
 for(let i=0;i<w*h;i++){
  let j=i*4,y=.2126*data[j]+.7152*data[j+1]+.0722*data[j+2];
  pixels[i]=Math.max(0,Math.min(1,(1-y/255)*gain));
  if(pixels[i]>0)keep.push(i)
 }
 // Reserve the darkest dots first. Stagger ties to avoid clipping a solid area at one edge.
 if(budget&&keep.length>budget){
   keep.sort((i,j)=>pixels[j]-pixels[i]||((i*7919)%997)-((j*7919)%997));
   for(const i of keep.slice(budget))pixels[i]=-1
 }
 let ramp=[' ','.',',','-',':','i','o','a','m','w'],tones=[0,.09,.14,.19,.25,.36,.5,.66,.83,1];
 if(lift){ramp.splice(1,0,'~');tones.splice(1,0,.36*shade)}
 const rows=[],actions=[],light=[];let ink=0,lifts=0;
 function add(i,e){if(i<pixels.length&&pixels[i]>=0)pixels[i]+=e}
 for(let y=0;y<h;y++){
  let row='';
  for(let x=0;x<w;x++){
   let i=x+y*w,v=pixels[i],pick=0;
   if(v>0)for(let k=1;k<tones.length;k++)if(Math.abs(tones[k]-v)<Math.abs(tones[pick]-v))pick=k;
   row+=ramp[pick];
   if(dither&&v>=0){
    let e=(v-tones[pick])/16;
    if(x+1<w){add(i+1,7*e);add(i+w+1,e)}
    if(x)add(i+w-1,3*e);
    add(i+w,5*e)
   }
  }
  rows.push(row.trimEnd())
 }
 while(rows.length&&!rows[rows.length-1])rows.pop();
 let body='';
 rows.forEach((row,i)=>{
  if(i){actions.push(stroke('Return'));body+='\n'}
  for(const c of row){
   if(c!==' ')ink++;
   if(c==='~'){
    light.push(body.length);body+='i';lifts++;
    actions.push(stroke('i'),stroke('Backspace'),stroke('Correction',2),stroke('i'),stroke('Space'))
   }else{body+=c;actions.push(glyph(c))}
  }
 });
 return {actions,body,light,ink,lifts,pages:1}
}
function blocked(action,state){
 const {k,mod}=action;
 if(!(state.cells[k]<72))return 'Unmapped key · '+keys[k];
 if(mod===1&&(!state.shiftBranch||state.cells[keys.indexOf('Shift L')]>=72))return 'Requires verified Shift branch';
 if(mod===2&&(!state.codeBranch||state.cells[keys.indexOf('Code')]>=72))return 'Requires verified Code branch';
 return ''
}
function settings(){
 function number(id,min,max){
   let v=Number($(id).value);
   if(!Number.isInteger(v)||v<min||v>max)throw Error(id+' must be '+min+'–'+max);
   return v
 }
 return {keylimit:number('keylimit',0,50000),cols:number('columns',8,120),height:number('lines',1,90),page:number('sheet',1,9999),
 gain:number('darkness',20,200)/100,budget:number('budget',0,10800),lift:$('lift').checked,shade:number('residue',5,80)/100,
 dither:$('dither').checked,hold:number('hold',45,160),gap:number('gap',200,2500),carriage:number('carriage',500,5000)}
}
let pdfTask=null;
function releasePDF(){
 if(pdfTask)pdfTask.destroy().catch(()=>{});
 pdfTask=null;pdf=null;sourcePages=1;
}
let plan=null,version=0,pdf=null,photo=null,sourcePages=1;
function invalidate(){
 version++;plan=null;$('send').disabled=true;$('printview').textContent='Preview again after changes.';$('stats').textContent=''
}
function showPlan(p,opts){
 let hits=p.actions.reduce((a,v)=>a+1+Number(!!v.mod),0);
 const seconds=p.actions.reduce((a,v)=>a+opts.hold+45+(v.mod?65:0)+(keys[v.k]==='Return'?opts.carriage:opts.gap),0)/1000;
 const missing=[...new Set(p.actions.map(a=>blocked(a,s)).filter(Boolean))];
 if(opts.keylimit&&hits>opts.keylimit)missing.unshift('Over key limit by '+(hits-opts.keylimit)+' · reduce the page or raise the limit');
 const view=$('printview');view.textContent='';
 let prev=0;
 for(const i of p.light){
   view.append(p.body.slice(prev,i));let mark=document.createElement('span');mark.style.opacity=opts.shade;mark.textContent='i';view.append(mark);prev=i+1;
 }
 view.append(p.body.slice(prev));
 $('stats').textContent='Page '+opts.page+' / '+p.pages+'  ·  '+p.ink+' ink strikes  ·  '+p.lifts+' lifts  ·  '+hits+' key closures  ·  ≥ '+Math.ceil(seconds/60)+' min';
 $('sent').textContent=missing.slice(0,4).join(' / ')||(!p.actions.length?'No marks on this page.':'Page ready for review.');
 plan={...p,opts,missing,positions:s.cells.join(',')};paint()
}
async function loadFile(){
 if(running)return;
 invalidate();const id=version;
 let file=$('file').files[0];photo=null;releasePDF();$('sheet').value=1;
 if(!file)return;
 $('sent').textContent='Reading on this device…';
 try{
  if(file.size>30*1024*1024)throw Error('Choose a file under 30 MB.');
  if(/\.txt$/i.test(file.name)||file.type==='text/plain'){
   let value=await file.text();if(id!==version)return;$('draft').value=value;
  }else if(file.type==='application/pdf'||/\.pdf$/i.test(file.name)){
   if(location.protocol==='file:')throw Error('PDF needs the board or the local HTTP preview server.');
   const lib=await import('./vendor/pdf.mjs');
   lib.GlobalWorkerOptions.workerSrc='./vendor/pdf.worker.mjs';
   const data=await file.arrayBuffer();
   if(id!==version)return;
   const task=pdfTask=lib.getDocument({data,isEvalSupported:false,useWasm:false,useSystemFonts:true,stopAtErrors:true});
   const doc=await task.promise;
   if(id!==version){if(pdfTask===task)releasePDF();return}
   pdf=doc;sourcePages=pdf.numPages;
  }else{
   let img=new Image(),url=URL.createObjectURL(file);
   try{img.src=url;await img.decode()}finally{URL.revokeObjectURL(url)}
   if(id!==version)return; photo=img
  }
  await renderPlan()
 }catch(e){if(id===version)$('sent').textContent=e.message||'Unsupported file. Use PNG, JPEG, PDF or UTF-8 text.'}
}
async function renderPlan(){
 if(running)return;
 invalidate();const id=version;
 try{
  let opts=settings(),input=photo;
  if(pdf){
    if(opts.page>sourcePages)throw Error('Choose a PDF page from 1 to '+sourcePages);
    let page=await pdf.getPage(opts.page),base=page.getViewport({scale:1});
    let viewport=page.getViewport({scale:1600/Math.max(base.width,base.height)});
    input=document.createElement('canvas');input.width=Math.ceil(viewport.width);input.height=Math.ceil(viewport.height);
    await page.render({canvasContext:input.getContext('2d'),viewport}).promise;
    if(id!==version)return
  }
  if(!input){showPlan(planText($('draft').value,opts.cols,opts.height,opts.page),opts);return}
  if(!pdf&&opts.page!==1)throw Error('An image has one page.');
  const aspect=input.width/input.height, cpi=Number($('pitch').value);
  let canvas=document.createElement('canvas');
  const w=canvas.width=Math.max(1,Math.min(opts.cols,Math.round(opts.height*aspect*cpi/6)));
  const h=canvas.height=Math.max(1,Math.min(opts.height,Math.round(w/aspect*6/cpi)));
  let ctx=canvas.getContext('2d');ctx.fillStyle='white';ctx.fillRect(0,0,w,h);
  ctx.imageSmoothingQuality='high';ctx.drawImage(input,0,0,w,h);
  let p=planImage(ctx.getImageData(0,0,w,h).data,w,h,opts);p.pages=sourcePages;showPlan(p,opts)
 }catch(e){if(id===version)$('sent').textContent=e.message}
}
function canRun(){
 return !!(s&&online&&!running&&s.enabled&&s.armed&&!s.safe&&s.ready&&!s.positive&&s.learn<0)
}
function canPrint(){
 return !!(canRun()&&plan&&plan.actions.length&&!plan.missing.length&&plan.positions===s.cells.join(',')&&(!plan.lifts||s.liftOK))
}
let busy=false;
async function runActions(actions,opts){
 if(!canRun()||busy)return;
 let issue=actions.map(a=>blocked(a,s)).find(Boolean);
 if(issue){$('sent').textContent=issue;return}
 if(!confirm('At the left margin with paper loaded, Shift Lock and Auto Return off? Send '+actions.length+' actions?'))return;
 busy=running=true;paint();
 const job=Math.random().toString(36).slice(2);
 let rev=s.rev,initial=seq,done=0;
 try{
  for(const action of actions){
   if(!running||!online||initial!==seq||s.safe||!s.armed||document.hidden)throw Error('Interrupted');
   const {k,mod}=action;
   const res=await fetch('/action',{method:'POST',headers:{'X-Carbon':'__TOKEN__'},body:new URLSearchParams({op:'send',job,k,mod,rev,hold:opts.hold})});
   const response=await res.text();
   if(!res.ok||response!==String((rev+1)>>>0))throw Error(res.status===423?'Wait eight seconds between jobs':res.status===409?'Keyboard activity or scan check failed':'Unconfirmed action');
   rev=Number(response);
   $('sent').textContent=++done+' / '+actions.length+' closures verified';
   await new Promise(r=>setTimeout(r,keys[k]==='Return'?opts.carriage:opts.gap))
  }
  $('sent').textContent='Finished · inspect the paper before continuing.'
 }catch(e){$('sent').textContent=e.message+' · stopped after '+done+' confirmed. Check paper. No automatic retry.'}
 finally{busy=running=false;paint()}
}
async function setupWiFi(direct){
 if(preview||!online||!s.safe||busy)return;
 const ssid=$('ssid').value,password=$('pass').value;
 if(!direct&&(!ssid||password.length<8)){ $('netmsg').textContent='Enter network name and password.';return }
 if(!confirm(direct?'Forget the router and restart in direct mode?':'Save this network and restart Carbon?'))return;
 try{
   const res=await fetch('/network',{method:'POST',headers:{'X-Carbon':'__TOKEN__'},body:new URLSearchParams(direct?{direct:1}:{ssid,password})});
   if(!res.ok)throw Error('Check SAFE, credentials and network mode.');
   $('pass').value='';
   $('netmsg').textContent=direct?'Join Carbon-AX15 and open 192.168.4.1':'Join your router and open carbon-ax15.local. If setup fails, rejoin Carbon-AX15.'
 }catch(e){$('netmsg').textContent=e.message}
}
function initStudio(){
 $('join').onclick=()=>setupWiFi(false);$('direct').onclick=()=>setupWiFi(true);
 $('file').onchange=loadFile;
 $('draft').oninput=()=>{photo=null;releasePDF();$('file').value='';invalidate()};
 for(const id of ['keylimit','columns','lines','sheet','pitch','darkness','budget','dither','lift','residue','gap','hold','carriage'])$(id).oninput=invalidate;
 $('preview').onclick=renderPlan;
 $('frompaper').onclick=()=>{$('draft').value=$('paper').value;$('draft').oninput();renderPlan()};
 $('send').onclick=()=>{if(canPrint())runActions(plan.actions,plan.opts)};
 $('stop').onclick=()=>{running=false;if(online)act('cancel')};
 for(let i=0;i<keys.length;i++){
   let opt=document.createElement('option');opt.value=i;opt.textContent=keys[i];$('single').append(opt)
 }
 $('tap').onclick=()=>{
   try{runActions([stroke(keys[+$('single').value],+$('modifier').value)],settings())}
   catch(e){$('sent').textContent=e.message}
 };
 $('exportJob').onclick=()=>{if(plan)download('Carbon-page.json',JSON.stringify({sheet:plan.opts.page,preview:plan.body,actions:plan.actions.map(({k,mod})=>[keys[k],['','Shift','Code'][mod]])},null,2))};
 document.addEventListener('visibilitychange',()=>{if(document.hidden&&running)$('stop').click()})
}

initStudio();
if(!preview)poll();else{s={safe:1,ready:0,enabled:0,learn:-1,samples:0,faults:0,cells:keys.map(()=>255),msg:'Offline layout preview · connect to Carbon-AX15 for learning'};paint();$('status').textContent='Preview'}
</script></html>
)AXHTML";
