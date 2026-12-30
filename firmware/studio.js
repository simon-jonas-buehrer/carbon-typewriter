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
function blocked(action,state){
 const {k,mod}=action;
 if(!(state.cells[k]<72))return 'Unmapped key · '+keys[k];
 if(mod===1&&(!state.shiftBranch||state.cells[keys.indexOf('Shift L')]>=72))return 'Requires verified Shift branch';
 if(mod===2&&(!state.codeBranch||state.cells[keys.indexOf('Code')]>=72))return 'Requires verified Code branch';
 if(mod===2&&keys[k]==='Backspace'&&!state.halfOK)return 'Verify half backspace first';
 if(mod===2&&keys[k]==='9'&&!state.subOK)return 'Verify subscript first';
 if(mod===2&&keys[k]==='Correction'&&!state.liftOK)return 'Verify tape lift first';
 return ''
}
function settings(){
 function number(id,min,max){
   let v=Number($(id).value);
   if(!Number.isInteger(v)||v<min||v>max)throw Error(id+' must be '+min+'–'+max);
   return v
 }
 return {keylimit:number('keylimit',0,500000),cols:number('columns',8,120),height:number('lines',1,90),
 pitch:number('pitch',10,12),contrast:number('contrast',30,240)/100,detail:number('detail',0,300)/100,
 gain:number('darkness',20,240)/100,budget:number('budget',0,86400),lift:$('lift').checked,shade:number('residue',5,80)/100,
 symbols:$('symbols').checked,shift:$('shift').checked,stack:$('stack').checked,horizontal:$('horizontal').checked,vertical:$('vertical').checked,
 hold:number('hold',45,160),gap:number('gap',200,2500),carriage:number('carriage',500,5000)}
}
let plan=null,photo=null,version=0,timer=null;
function invalidate(){
 version++;plan=null;clearTimeout(timer);
 $('a4').disabled=$('saveProof').disabled=$('exportJob').disabled=$('send').disabled=true;
 $('stats').textContent='';$('sent').textContent='';$('printview').textContent='Choose an image to see the typewriter proof.'
}
function showPlan(p,opts){
 const hits=p.actions.reduce((a,v)=>a+1+Number(!!v.mod),0);
 const seconds=p.actions.reduce((a,v)=>a+opts.hold+45+(v.mod?65:0)+(keys[v.k]==='Return'?opts.carriage:opts.gap),0)/1000;
 const missing=[...new Set(p.actions.map(a=>blocked(a,s)).filter(Boolean))];
 if(opts.keylimit&&hits>opts.keylimit)missing.unshift('Over key limit by '+(hits-opts.keylimit)+' · reduce ink or size');
 const canvas=proof(p,opts),view=$('printview');
 view.textContent='';view.append(canvas);
 canvas.onclick=()=>view.classList.toggle('full');
 $('stats').textContent=[p.w+' × '+p.h+' cells',p.ink+' ink strikes',p.overprints+' overstrikes',p.half+' half steps',p.lower+' subscripts',p.lifts+' lifts',hits+' key closures','≥ '+Math.ceil(seconds/60)+' min'].join('  ·  ');
 $('sent').textContent=missing.slice(0,4).join(' / ')||(!p.actions.length?'No marks on this page.':'Proof ready · inspect before printing.');
 plan={...p,canvas,opts,missing,positions:s.cells.join(',')};
 $('a4').disabled=$('saveProof').disabled=$('exportJob').disabled=false;
 paint()
}
async function loadFile(){
 if(busy)return;
 invalidate();const id=version;
 const file=$('file').files[0];photo=null;
 if(!file)return;
 $('sent').textContent='Reading on this device…';
 try{
  if(file.size>30*1024*1024)throw Error('Choose an image under 30 MiB.');
  if(!/^image\/(jpeg|png|webp|avif|gif|bmp)$/i.test(file.type))throw Error('Choose a raster image such as PNG or JPEG.');
  const img=new Image(),url=URL.createObjectURL(file);
  try{img.src=url;await img.decode()}finally{URL.revokeObjectURL(url)}
  if(id!==version)return;
  photo=img;renderPlan()
 }catch(e){if(id===version)$('sent').textContent=e.message||'Cannot decode image.'}
}
function renderPlan(){
 if(busy)return;
 invalidate();
 if(!photo)return;
 $('printview').textContent='Matching typewheel shapes…';
 timer=setTimeout(()=>{
  try{const opts=settings();showPlan(imagePlan(photo,opts),opts)}
  catch(e){$('printview').textContent='';$('sent').textContent=e.message}
 },40)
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
 busy=running=true;
 const controls=document.querySelectorAll('#studio input,#studio select,#preview,#eco,#fine');
 controls.forEach(el=>el.disabled=true);paint();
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
   $('sent').textContent=++done+' / '+actions.length+' actions verified';
   await new Promise(r=>setTimeout(r,keys[k]==='Return'?opts.carriage:opts.gap))
  }
  $('sent').textContent='Finished · inspect the paper before continuing.'
 }catch(e){$('sent').textContent=e.message+' · stopped after '+done+' confirmed. Check paper. No automatic retry.'}
 finally{busy=running=false;controls.forEach(el=>el.disabled=false);paint()}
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
 for(const id of ['keylimit','columns','lines','pitch','darkness','budget','contrast','detail','lift','residue','gap','hold','carriage','horizontal','vertical','stack','shift','symbols'])
  $(id).oninput=()=>{if(!busy&&photo){invalidate();timer=setTimeout(renderPlan,230)}};
 $('preview').onclick=renderPlan;
 function preset(fine){
  if(busy)return;
  for(const id of ['horizontal','vertical','stack','shift'])$(id).checked=fine;
  $('symbols').checked=false;$('lift').checked=false;$('budget').value=fine?0:1200;
  $('contrast').value=115;$('darkness').value=fine?115:100;$('detail').value=fine?95:65;
  renderPlan()
 }
 $('eco').onclick=()=>preset(false);$('fine').onclick=()=>preset(true);
 $('a4').onclick=()=>{
  if(!plan||busy)return;
  const width=plan.w*25.4/plan.opts.pitch,height=plan.h*25.4/6;
  if(width>210||height>297){$('sent').textContent='Too large for A4 at this pitch. Reduce columns or lines.';return}
  const sheet=proof(plan,plan.opts,36,0);
  sheet.id='a4sheet';sheet.style.width=width+'mm';sheet.style.height=height+'mm';
  document.body.append(sheet);
  try{window.print()}finally{sheet.remove()}
 };
 $('saveProof').onclick=()=>{if(plan){const a=document.createElement('a');a.download='Carbon-proof.png';a.href=plan.canvas.toDataURL();a.click()}};
 $('send').onclick=()=>{if(canPrint())runActions(plan.actions,plan.opts)};
 $('stop').onclick=()=>{running=false;if(online)act('cancel')};
 for(let i=0;i<keys.length;i++){
   let opt=document.createElement('option');opt.value=i;opt.textContent=keys[i];$('single').append(opt)
 }
 $('tap').onclick=()=>{
   try{runActions([stroke(keys[+$('single').value],+$('modifier').value)],settings())}
   catch(e){$('sent').textContent=e.message}
 };
 $('exportJob').onclick=()=>{if(plan)download('Carbon-page.json',JSON.stringify({settings:plan.opts,marks:plan.marks.map(({x,y,c,lift})=>({x,y,c,lift})),actions:plan.actions.map(({k,mod})=>[keys[k],['','Shift','Code'][mod]])},null,2))};
 document.addEventListener('visibilitychange',()=>{if(document.hidden&&running)$('stop').click()})
}
