"""Offline JS smoke test. Run with uv run --with quickjs python test_page.py."""
from pathlib import Path
import quickjs
page=Path('Preview.html').read_text()
context=quickjs.Context()
context.eval("""
const location={protocol:'file:'},store={};
const el=()=>({value:'',style:{},append(){},classList:{add(){},remove(){},toggle(){}}});
const document={addEventListener(){},getElementById(id){return store[id]??=el()},createElement:el};
function setTimeout(){}
""".replace("return store[id]??=el()", "return store[id]||(store[id]=el())"))
context.eval(page.split('<script>')[1].split('</script>')[0])
assert context.eval("caps.length===61 && keys[59]==='Space' && rows[1].slice(2,8).join('')==='qwertz'")
context.eval("""
s.cells=keys.map((_,i)=>i);
for (const k of ['a','x','Space','ü','Return','z','Correction']) eventKey([keys.indexOf(k),k==='a',0]);
""")
assert context.eval("$('paper').value")=='Ax ü\n'
context.eval("eventKey([keys.indexOf('x'),0,1]);eventKey([71,0,0])")
assert context.eval("$('paper').value.endsWith('[Code §][P8.8 × P9.9]')")
print("61 physical keys, QWERTZ, Shift, umlaut, Return, correction, Code and unknown contact passed")
context.eval("""
function check(ok,n){if(!ok)throw Error(n)}
for(const key of keys)check(stroke(key).k===keys.indexOf(key),'key');
check(glyph('A').mod===1 && glyph('A').k===keys.indexOf('a'),'Shift');
check(glyph('[').mod===2 && glyph('[').k===keys.indexOf('w'),'Code');
check(glyph('ü').mod===0 && glyph('ä').mod===0,'Swiss');
check(planText('abcde\\r\\nf',3,2,2).body==='f','page');
let rejects=false;try{glyph('☀')}catch(e){rejects=true}check(rejects,'unsupported');
let pixels=Array(100).fill([0,0,0,255]).flat();
const opts={gain:1,budget:17,lift:false,shade:.15,dither:true};
let eco=planImage(pixels,10,10,opts);check(eco.ink===17,'cap');
let faint=planImage([241,241,241,255],1,1,{...opts,lift:true});
check(faint.lifts===1&&faint.actions.length===5&&faint.actions[2].mod===2,'lift');
check(planImage([255,255,255,255],1,1,opts).actions.length===0,'paper');
check(!canRun(),'offline');
check(!!blocked(glyph('A'),s),'no shift branch');
check(!blocked(glyph('A'),{...s,shiftBranch:true}),'verified shift');
""")
print("Text pages, all keys, Shift, Code, ribbon budget, tape sequence and blank paper passed")
context.eval("""
check($('events').value.includes('P8.8 × P9.9'),'key log');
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
    context.eval(f"calls=0;mode='{mode}';runActions(planText('abc',10,1,1).actions,{{hold:85,gap:320}})")
    while context.execute_pending_job():
        pass
    assert context.eval('calls')==expected and context.eval('!busy'),mode
    assert context.eval("$('sent').textContent.startsWith('Finished')")==(mode=='normal')
print('Key log, normal stream, human activity and network interruption passed')
context.eval("""
s.shiftBranch=1;
const limited=planText('A b',10,1,1);
showPlan(limited,{keylimit:3,page:1,hold:85,gap:320});
check(!canPrint() && plan.missing[0].includes('Over key limit by 1'),'total cap');
showPlan(limited,{keylimit:4,page:1,hold:85,gap:320});
check(canPrint(),'exact cap');
""")
print('Total key budget includes movement and Shift')
