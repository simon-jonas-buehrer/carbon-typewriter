"""Offline JS smoke test. Run with uv run --with quickjs python test_page.py."""
from pathlib import Path
import quickjs
page=Path('Preview.html').read_text()
context=quickjs.Context()
context.eval("""
const location={protocol:'file:'},store={};
const el=()=>({value:'',style:{},append(){},classList:{add(){},remove(){},toggle(){}}});
function clearTimeout(){};const document={querySelectorAll(){return []},addEventListener(){},getElementById(id){return store[id]??=el()},createElement:el};
function setTimeout(){}
""".replace("return store[id]??=el()", "return store[id]||(store[id]=el())"))
context.eval(page.split('<script>')[1].split('</script>')[0])
assert context.eval("caps.length===61 && keys[59]==='Space' && rows[1].slice(2,8).join('')==='qwertz'")
context.eval("""
s.cells=keys.map((_,i)=>i);
function check(ok,n){if(!ok)throw Error(n)}
for(const key of keys)check(stroke(key).k===keys.indexOf(key),'key');
check(glyph('A').mod===1 && glyph('A').k===keys.indexOf('a'),'Shift');
check(glyph('[').mod===2 && glyph('[').k===keys.indexOf('w'),'Code');
check(glyph('ü').mod===0 && glyph('ä').mod===0,'Swiss');
check(!canRun(),'offline');
check(!!blocked(glyph('A'),s),'no shift branch');
check(!blocked(glyph('A'),{...s,shiftBranch:true}),'verified shift');
""")
print("Key mapping and branch checks passed")
context.eval("""
Object.assign(s,{enabled:1,armed:1,safe:0,positive:0,ready:1,rev:5});
online=true;seq=1;
const confirm=()=>true;
class URLSearchParams{constructor(o){Object.assign(this,o)}}
setTimeout=fn=>fn();
let calls=0,mode;
async function fetch(url,{body}){
 calls++;
 if(mode==='typing')seq++;
 if(mode==='offline')throw Error('offline');
 return {ok:true,text:async()=>String(body.rev+1)};
}
""")
for mode,expected in [('normal',3),('typing',1),('offline',1)]:
    context.eval(f"calls=0;mode='{mode}';runActions(['a','b','c'].map(glyph),{{hold:85,gap:320}})")
    while context.execute_pending_job():
        pass
    assert context.eval('calls')==expected and context.eval('!busy'),mode
    assert context.eval("$('sent').textContent.startsWith('Finished')")==(mode=='normal')
print('Normal stream, human activity and network interruption passed')
context.eval("""
s.shiftBranch=1;
proof=()=>el();const limited=compileMarks([{x:0,y:0,c:'A'},{x:4,y:0,c:'b'}],3,1);
showPlan(limited,{keylimit:3,page:1,hold:85,gap:320});
check(!canPrint() && plan.missing[0].includes('Over key limit by 1'),'total cap');
showPlan(limited,{keylimit:4,page:1,hold:85,gap:320});
check(canPrint(),'exact cap');
""")
print('Total key budget includes movement and Shift')
context.eval("""
const p=compileMarks([{x:1,y:1,c:'a'},{x:0,y:0,c:'b',lift:true},{x:1,y:1,c:'c'},{x:0,y:2,c:'d'}],2,2);
check(p.half===1&&p.lower===2&&p.overprints===1&&p.lifts===1,'counts');
check(p.actions.map(a=>a.mod+keys[a.k]).join(',')===
'0b,0Backspace,2Correction,0b,0Space,2Backspace,29,0a,0Backspace,29,0c,0Return,0d','movement');
for(const k of ['Correction','Backspace','9'])check(blocked(stroke(k,2),{...s,codeBranch:true}),'gate');
check(!compileMarks([],2,2).actions.length,'blank');
""")
print('Half steps, subscript, overstrike, manual correction and return passed')
context.eval("""
const fake={save(){},restore(){},translate(){},scale(){},measureText(){return {width:30}},
 fillText(c){this.c=c},clearRect(){},drawImage(){},fillRect(){},
 getImageData(x,y,w,h){return {data:new Uint8Array(w*h*4).fill(w===48?(this.c==="."?48:255):0)}}};
makeCanvas=()=>({getContext(){return fake}});
const eco={cols:10,height:5,pitch:12,gain:1,contrast:1,detail:0,budget:17};
check(wheel(eco).every(g=>!g.mod),'plain wheel');
const sample=imagePlan({width:1,height:1},eco);
check(sample.ink===17&&sample.actions.every(a=>!a.mod),'ink cap');
""")
print('Synthetic image, plain wheel and ink budget passed')
context.eval("""
const rich={...eco,stack:true,vertical:true,horizontal:true,shift:true,budget:0};
const dark=()=>imagePlan({width:1,height:1},rich).marks;
const layers=dark(),sites=new Map();
check(JSON.stringify(layers)===JSON.stringify(dark()),'stable redraw');
for(const {x,y,c} of layers){
 const pos=x+','+y,slot=sites.get(pos)||[];
 check(slot.length<2&&!slot.includes(c),'distinct complementary layers');
 slot.push(c);sites.set(pos,slot)
}
check(layers.length>sites.size && new Set(layers.map(m=>m.c)).size>5,'shadow texture');
""")
print('Repeatable texture and complementary overstrikes passed')
context.eval("""
const symbols=wheel({...rich,symbols:true}).map(g=>g.c);
for(const c of '[]§°')check(symbols.includes(c)&&glyph(c).mod===2,'Code symbol');
check(!symbols.includes('^')&&!symbols.includes('¨'),'dead accents');
const layered=compileMarks([{x:0,y:0,c:'/'},{x:0,y:0,c:'.',lift:true}],2,2);
check(layered.actions.map(a=>a.mod+keys[a.k]).join(',')===
'0.,0Backspace,2Correction,0.,0Space,0Backspace,17','lift before fresh slash');
""")
print('Code symbols, dead accent exclusion and lift-before-overstrike passed')
