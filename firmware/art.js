// Positions are integer half-columns and half-lines. A strike advances two units.
function compileMarks(marks,w,h){
 const actions=[],occupied=new Set();
 let row=0,x=0,lifts=0,overprints=0,half=0,lower=0;
 const key=(k,m=0)=>actions.push(stroke(k,m));
 marks.sort((a,b)=>(a.y>>1)-(b.y>>1)||a.x-b.x||a.y-b.y);
 for(const mark of marks){
  const {x:to,y,c,lift}=mark;
  if(!Number.isInteger(to)||!Number.isInteger(y)||to<0||to>2*w-2||y<0||y>2*h-2)
   throw Error('Mark outside the printable grid');
  while(row<(y>>1)){key('Return');row++;x=0}
  while(x<to){key('Space');x+=2}
  while(x-to>=2){key('Backspace');x-=2}
  if(x>to){key('Backspace',2);x--;half++}
  const pos=y*2*w+to;
  if(occupied.has(pos))overprints++;
  occupied.add(pos);
  const action=glyph(c);
  if(y%2){key('9',2);lower++}
  actions.push(action);
  if(lift){
   if(y%2||to%2||action.mod)throw Error('Lift requires an unshifted base position');
   key('Backspace');key('Correction',2);actions.push(action);key('Space');lifts++
  }
  x+=2
 }
 return {marks,w,h,actions,lifts,overprints,half,lower,ink:marks.length}
}

const SX=4,SY=8,area=SX*SY;
function stamp(ctx,c,x,y,width,height){
 ctx.save();ctx.translate(x+width/2,y+height*.72);
 ctx.font='bold 48px "Courier New", Courier, monospace';
 ctx.textAlign='center';ctx.textBaseline='alphabetic';
 ctx.scale(.96*width/ctx.measureText('M').width,height/56);
 ctx.fillText(c,0,0);ctx.restore()
}
function makeCanvas(w,h){
 const canvas=document.createElement('canvas');canvas.width=w;canvas.height=h;return canvas
}
// Sample the same font as the proof. Cell-average density and local shape both matter.
function wheel(o){
 const tile=makeCanvas(48,96),ctx=tile.getContext('2d',{willReadFrequently:true});
 const alphabet=".,-':;0123456789abcdefghijklmnopqrstuvwxyzäöü$"+
  (o.shift?'ABCDEFGHIJKLMNOPQRSTUVWXYZ+"*%&/()=?_!':'');
 const stamps=[];
 let darkest=0;
 for(const c of alphabet){
  let k;
  try{k=glyph(c)}catch{continue}
  if(k.mod===2||(!o.shift&&k.mod))continue;
  ctx.clearRect(0,0,48,96);stamp(ctx,c,0,0,48,96);
  const rgba=ctx.getImageData(0,0,48,96).data,mask=new Float32Array(area);
  for(let y=0;y<96;y++)for(let x=0;x<48;x++)
   mask[(y/12|0)*SX+(x/12|0)]+=rgba[(y*48+x)*4+3]/(255*144);
  const density=mask.reduce((a,b)=>a+b,0)/area;
  if(!density)continue;
  darkest=Math.max(darkest,density);
  stamps.push({c,mask,density,mod:k.mod})
 }
 if(!darkest)throw Error('No printable font available');
 for(const g of stamps){
  for(let j=0;j<area;j++)g.mask[j]=(.78*g.density+.22*g.mask[j])/darkest;
  g.density/=darkest;
  g.norm=g.mask.reduce((s,v)=>s+v*v,0);
 }
 return stamps
}
function imagePlan(input,o){
 const aspect=input.width/input.height;
 const w=Math.max(1,Math.min(o.cols,Math.round(o.height*aspect*o.pitch/6)));
 const h=Math.max(1,Math.min(o.height,Math.round(w/aspect*6/o.pitch)));
 const width=w*SX,height=h*SY;
 const canvas=makeCanvas(width,height),ctx=canvas.getContext('2d');
 ctx.fillStyle='white';ctx.fillRect(0,0,width,height);
 ctx.imageSmoothingQuality='high';ctx.drawImage(input,0,0,width,height);
 const data=ctx.getImageData(0,0,width,height).data;
 const tone=new Float32Array(width*height),residual=new Float32Array(tone.length);
 const clamp=v=>Math.max(0,Math.min(1,v));
 for(let i=0;i<tone.length;i++){
  const j=i*4;
  tone[i]=1-(.2126*data[j]+.7152*data[j+1]+.0722*data[j+2])/255
 }
 let demand=0;
 for(let y=0;y<height;y++)for(let x=0;x<width;x++){
  const i=y*width+x;
  let surrounding=0;
  for(const dy of [-9,-4,0,4,9])for(const dx of [-6,-3,0,3,6])
   surrounding+=tone[Math.min(height-1,Math.max(0,y+dy))*width+Math.min(width-1,Math.max(0,x+dx))];
  const v=clamp((tone[i]-.5)*o.contrast+.5+o.detail*(tone[i]-surrounding/25));
  residual[i]=Math.pow(v,1.85)*o.gain*(o.stack?2.65:1);
  demand+=residual[i]/area
 }
 // Scale the whole subject before allocating ribbon. Never cut off the last rows.
 if(o.budget&&demand>o.budget*.62){
  let ratio=o.budget*.62/demand;
  for(let i=0;i<residual.length;i++)residual[i]*=ratio
 }
 const stamps=wheel(o),marks=[],sample=new Float32Array(area);
 const addresses=Array.from({length:area},(_,i)=>(i>>2)*width+(i%SX));
 const used=new Uint8Array(tone.length),sealed=new Uint8Array(tone.length);
 const sites=[];
 for(let y=0;y<=2*h-2;y+=o.vertical?1:2)
  for(let x=0;x<=2*w-2;x+=o.horizontal?1:2)
   sites.push({x,y,start:y*(SY/2)*width+x*(SX/2)});
 // Revisit the residual after each pass. Adjacent half-steps compete for the same ink.
 const passes=o.stack?2:1;
 for(let pass=0;pass<passes;pass++){
  const picks=[];
  for(const site of sites){
   const {x,y,start}=site;
   let avg=0,edge=0;
   for(let j=0;j<area;j++){
    const v=residual[start+addresses[j]];avg+=v;edge+=v*v
   }
   avg/=area;
   if(avg>.002||edge>.15)picks.push({site,score:avg*(.80+.4*((start*7919)%991)/991)+.38*Math.sqrt(Math.max(0,edge/area-avg*avg))})
  }
  picks.sort((a,b)=>b.score-a.score||((a.site.start*7919)%997)-((b.site.start*7919)%997));
  for(const {site} of picks){
   const {x,y,start}=site;
   let invalid=false,overlap=false,mean=0;
   for(let j=0;j<area;j++){
    const i=start+addresses[j];
    if(sealed[i]||used[i]>=(o.stack?4:2)){invalid=true;break}
    if(used[i])overlap=true;
    sample[j]=residual[i];mean+=sample[j]
   }
   if(invalid)continue;
   mean/=area;
   const allowLift=o.lift&&!overlap&&!(x%2||y%2);
   let best=null,gain=.06,scale=1;
   for(const g of stamps){
    let dot=0;
    for(let j=0;j<area;j++)dot+=sample[j]*g.mask[j];
    // Include low-frequency tone loss so dark areas get enough ink.
    const cross=dot+area*mean*g.density, norm=g.norm+area*g.density*g.density;
    const score=2*cross-norm-(g.mod ? .18 : 0)-.95;
    if(score>gain){gain=score;best=g;scale=1}
    if(allowLift&&!g.mod){
     const lifted=o.shade*(2*cross-o.shade*norm)-.006;
     if(lifted>gain){gain=lifted;best=g;scale=o.shade}
    }
   }
   if(!best)continue;
   const lift=scale!==1;
   marks.push({x,y,c:best.c,lift,gain});
   for(let j=0;j<area;j++){
    const i=start+addresses[j];
    residual[i]-=scale*best.mask[j];used[i]++;
    if(lift)sealed[i]=1
   }
  }
 }
 if(o.budget&&marks.length>o.budget){
  // Distribute the remaining budget spatially with a deterministic weighted screen.
  for(const m of marks){
   let hash=Math.imul(m.y*2*w+m.x+1,0x9e3779b1)>>>0;
   hash=Math.imul(hash^(hash>>>16),0x45d9f3b)>>>0;
   m.rank=Math.sqrt(m.gain)*(.15+hash/4294967296)
  }
  marks.sort((a,b)=>b.rank-a.rank);marks.length=o.budget
 }
 return compileMarks(marks,w,h)
}
function proof(p,o,cw=18,pad=24){
 const ch=cw*o.pitch/6;
 const canvas=makeCanvas(p.w*cw+2*pad,p.h*ch+2*pad),ctx=canvas.getContext('2d');
 ctx.fillStyle='#fffdf7';ctx.fillRect(0,0,canvas.width,canvas.height);
 ctx.fillStyle='#1d2021';
 for(const m of p.marks){
  ctx.globalAlpha=m.lift?o.shade:.91;
  stamp(ctx,m.c,pad+cw*m.x/2,pad+ch*m.y/2,cw,ch)
 }
 return canvas
}
