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
