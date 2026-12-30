// Positions are integer half-columns and half-lines. A strike advances two units.
function compileMarks(marks,w,h){
 const actions=[],occupied=new Set();
 let row=0,x=0,lifts=0,overprints=0,half=0,lower=0;
 const key=(k,m=0)=>actions.push(stroke(k,m));
 marks.sort((a,b)=>(a.y>>1)-(b.y>>1)||a.x-b.x||a.y-b.y||Number(!!b.lift)-Number(!!a.lift));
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
 // Exclude dead accents and machine commands. Code symbols require a verified wheel.
 const alphabet=new Set(keys.filter(k=>k.length===1&&!['^','¨'].includes(k)));
 if(o.shift)for(const k of [...alphabet])alphabet.add(shifted[k]||k.toUpperCase());
 if(o.symbols)for(const c of '[]§°')alphabet.add(c);
 const stamps=[];
 let darkest=0;
 for(const c of alphabet){
  let k;
  try{k=glyph(c)}catch{continue}
  if((k.mod===2&&!o.symbols)||(k.mod===1&&!o.shift))continue;
  ctx.clearRect(0,0,48,96);stamp(ctx,c,0,0,48,96);
  const rgba=ctx.getImageData(0,0,48,96).data,mask=new Float32Array(area);
  for(let y=0;y<96;y++)for(let x=0;x<48;x++)
   mask[(y/12|0)*SX+(x/12|0)]+=rgba[(y*48+x)*4+3]/(255*144);
  const density=mask.reduce((a,b)=>a+b,0)/area;
  if(!density)continue;
  darkest=Math.max(darkest,density);
  stamps.push({id:stamps.length+1,c,mask,density,mod:k.mod})
 }
 if(!darkest)throw Error('No printable font available');
 for(const g of stamps){
  for(let j=0;j<area;j++)g.mask[j]=(.55*g.density+.45*g.mask[j])/darkest;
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
 // Stable noise breaks ties without making redraws change the print.
 function noise(n){
  n=Math.imul(n^(n>>>16),0x7feb352d);
  n=Math.imul(n^(n>>>15),0x846ca68b);
  return ((n^(n>>>16))>>>0)/4294967296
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
 // Account for repeated shapes within two columns and one line.
 const stride=2*w,neighbors=new Float32Array(stamps.length+1);
 const grid=Array.from({length:stride*2*h},()=>[]);
 function nearby(x,y){
  neighbors.fill(0);
  for(let dy=-2;dy<=2;dy++)for(let dx=-4;dx<=4;dx++){
   if(x+dx<0||x+dx>=stride||y+dy<0||y+dy>=2*h)continue;
   const weight=1/(1+.25*dx*dx+dy*dy);
   for(const g of grid[(y+dy)*stride+x+dx])neighbors[g.id]+=weight
  }
 }
 const passes=o.stack?2:1;
 for(let pass=0;pass<passes;pass++){
  const picks=[];
  for(const site of sites){
   const {x,y,start}=site;
   if(grid[y*stride+x].length>=2)continue;
   let avg=0,edge=0;
   for(let j=0;j<area;j++){
    const v=residual[start+addresses[j]];avg+=v;edge+=v*v
   }
   avg/=area;
   if(avg>.002||edge>.15)picks.push({site,score:avg*(.64+.72*noise(start+pass*width))+.38*Math.sqrt(Math.max(0,edge/area-avg*avg))})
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
   const allowLift=mean<.18&&o.lift&&!overlap&&!(x%2||y%2);
   nearby(x,y);
   let best=null,gain=.06,scale=1;
   for(const g of stamps){
    let dot=0;
    for(let j=0;j<area;j++)dot+=sample[j]*g.mask[j];
    // Include low-frequency tone loss so dark areas get enough ink.
    const cross=dot+area*mean*g.density, norm=g.norm+area*g.density*g.density;
    // Reserve some darkness for complementary shapes at adjacent sites.
    const excess=o.stack?Math.max(0,mean-.84):0;
    const score=2*cross-norm-4*area*excess*g.density-12*neighbors[g.id]*g.density-(g.mod ? .18 : 0)-.95;
    if(score>gain){gain=score;best=g;scale=1}
    if(allowLift&&!g.mod){
     const lifted=o.shade*(2*cross-o.shade*norm)-.006-.28*neighbors[g.id];
     if(lifted>gain){gain=lifted;best=g;scale=o.shade}
    }
   }
   if(!best)continue;
   // In deep shadow, try a complementary overstrike before moving on.
   // Compare the combined footprint with this patch, including both baselines.
   if(o.stack&&!overlap&&mean>1.35&&noise(start+17)<.42){
    let partner=null,benefit=0;
    for(const g of stamps){
     if(g===best)continue;
     let dot=0;
     for(let j=0;j<area;j++)dot+=(sample[j]-best.mask[j])*g.mask[j];
     const value=2*(dot+area*(mean-best.density)*g.density)-g.norm-area*g.density*g.density
       -neighbors[g.id]*8*g.density;
     if(value>benefit){partner=g;benefit=value}
    }
    if(partner){
     grid[y*stride+x].push(partner);
     marks.push({x,y,c:partner.c,lift:false,gain:benefit});
     for(let j=0;j<area;j++){
      const i=start+addresses[j];
      residual[i]-=partner.mask[j];used[i]++
     }
    }
   }
   const lift=scale!==1;
   grid[y*stride+x].push(best);
   marks.push({x,y,c:best.c,lift,gain});
   for(let j=0;j<area;j++){
    const i=start+addresses[j];
    residual[i]-=scale*best.mask[j];used[i]++;
    if(lift)sealed[i]=1
   }
  }
 }
 // Refit each layer against the ink already laid down by every other layer.
 // This lets two different letters share a contour without doubling the same stroke.
 // Prefer a stroke parallel to a visible boundary. Sample the source rather
 // than the residual so earlier glyphs cannot create spurious contours.
 function edgeBonus(start){
  let dx=0,dy=0;
  for(let j=0;j<area;j++){
   const v=tone[start+addresses[j]];
   dx+=v*((j%SX)-1.5);dy+=v*((j>>2)-3.5)/4
  }
  const strength=Math.min(1,Math.hypot(dx,dy)/5);
  const chars=Math.abs(dx)>2*Math.abs(dy)?'il1It()':
   Math.abs(dy)>2*Math.abs(dx)?'-=_':dx*dy>0?'/7Zz':'VvNx';
  return {chars,strength}
 }
 const byChar=new Map(stamps.map(g=>[g.c,g]));
 for(let n=marks.length-1;n>=0;n--){
  const m=marks[n],{x,y}=m;
  if(m.lift)continue;
  const start=y*(SY/2)*width+x*(SX/2),slot=grid[y*stride+x];
  const old=byChar.get(m.c);
  slot.splice(slot.indexOf(old),1);
  nearby(x,y);
  let mean=0;
  for(let j=0;j<area;j++){
   sample[j]=residual[start+addresses[j]]+old.mask[j];
   mean+=sample[j]
  }
  const edge=edgeBonus(start);
  let best=old,high=-Infinity;
  for(const g of stamps){
   if(slot.includes(g))continue;
   let dot=0;
   for(let j=0;j<area;j++)dot+=sample[j]*g.mask[j];
   const fit=2*(dot+mean*g.density)-g.norm-area*g.density*g.density;
   const score=fit+(edge.chars.includes(g.c)?edge.strength*4:0)-(.65+g.density*12)*neighbors[g.id]+noise(start*97+g.id)*1.3;
   if(score>high){high=score;best=g}
  }
  m.c=best.c;slot.push(best);
  for(let j=0;j<area;j++)residual[start+addresses[j]]+=old.mask[j]-best.mask[j]
 }
 // Optimize two strikes together. Cache the overlap term for each relative
 // position so thousands of pairs can share the same sampled typewheel.
 if(o.stack){
  const size=stamps.length+1,cache=new Map(),cells=new Map();
  for(const m of marks){
   const k=m.y*stride+m.x;
   if(!cells.has(k))cells.set(k,[]);
   cells.get(k).push(m)
  }
  function overlap(dx,dy){
   const key=dy*5+dx;
   if(cache.has(key))return cache.get(key);
   const matrix=new Float32Array(size*size),indices=[];
   for(let j=0;j<area;j++){
    const u=j%SX-dx*SX/2,v=(j>>2)-dy*SY/2;
    if(u>=0&&u<SX&&v>=0&&v<SY)indices.push([j,v*SX+u])
   }
   for(const a of stamps)for(const b of stamps){
    let dot=0;
    for(const [i,j] of indices)dot+=a.mask[i]*b.mask[j];
    matrix[a.id*size+b.id]=2*(dot+indices.length*a.density*b.density)
   }
   cache.set(key,matrix);return matrix
  }
  const startOf=m=>m.y*SY/2*width+m.x*SX/2;
  function adjust(m,sign){
   const g=byChar.get(m.c),start=startOf(m);
   for(let j=0;j<area;j++)residual[start+addresses[j]]+=sign*g.mask[j]
  }
  const left=new Float32Array(size),right=new Float32Array(size);
  function scores(m,scale,out){
   const start=startOf(m),edge=edgeBonus(start);
   nearby(m.x,m.y);
   let sum=0;
   for(let j=0;j<area;j++){sample[j]=residual[start+addresses[j]];sum+=sample[j]}
   for(const g of stamps){
    let dot=sum*g.density;
    for(let j=0;j<area;j++)dot+=sample[j]*g.mask[j];
    out[g.id]=scale*(2*dot-scale*(g.norm+area*g.density*g.density)
     + (edge.chars.includes(g.c)?edge.strength*3:0)-(.65+10*g.density)*neighbors[g.id])
   }
  }
  const paired=new Set();
  for(const a of marks){
   if(a.lift||paired.has(a))continue;
   const k=a.y*stride+a.x;
   let b=cells.get(k).find(m=>m!==a),isolated=!b;
   if(!b){
    for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){
     if(!(dx||dy)||a.x+dx<0||a.x+dx>=stride)continue;
     const list=cells.get(k+dy*stride+dx);
     if(!list)continue;
     isolated=false;
     if(list.length===1&&!paired.has(list[0])&&!list[0].lift)b=list[0]
    }
   }
   // Only lift on clean paper. The fresh foreground is typed AFTER correction.
   const wash=!b&&isolated&&o.lift&&!o.budget&&!(a.x%2||a.y%2);
   if(!b&&!wash)continue;
   const remove=m=>{
    const slot=grid[m.y*stride+m.x];
    slot.splice(slot.indexOf(byChar.get(m.c)),1);adjust(m,1)
   };
   remove(a);if(b)remove(b);
   const scale=wash?o.shade:1;
   scores(a,1,left);scores(b||a,scale,right);
   const cross=overlap(b?b.x-a.x:0,b?b.y-a.y:0);
   let best=-Infinity,first,second;
   for(const g of stamps){
    const offset=g.id*size;
    for(const h of stamps){
     if((wash&&h.mod)||g===h)continue;
     const score=left[g.id]+right[h.id]-scale*cross[offset+h.id];
     if(score>best){best=score;first=g;second=h}
    }
   }
   if(wash){
    const solo=Math.max(...left);
    if(best>solo+1){
     marks.push({x:a.x,y:a.y,c:second.c,lift:true,gain:best-solo});
     a.c=first.c
    }
   }else{
    a.c=first.c;b.c=second.c;paired.add(b);
    grid[b.y*stride+b.x].push(second);adjust(b,-1)
   }
   paired.add(a);grid[k].push(byChar.get(a.c));adjust(a,-1)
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
