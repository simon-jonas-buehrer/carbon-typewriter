"""Carbon AX-15 C7 prototype. All dimensions in mm, top view, positive Y down."""
import subprocess,math,csv,sys,json
from collections import defaultdict
from pathlib import Path
ax15=c2=c3=True
from plugs import layout
items=[];parts=[];boxes=[];pads=defaultdict(list);links=[]
def net(name):
    pads[name]
    return list(pads).index(name)+1
def label(x,y,s,size=.85,rot=0,back=False):
    if (x>=37 and not back and y!=66) or (x==62 and y==56):x-=5
    if s=='RESET':x-=5
    if s=='SAFE':x=33.5;y=26.5
    size=max(size,1 if y!=66 else .85)
    side='B' if back else 'F'
    items.append(f'(gr_text "{s}" (at {x} {y} {rot})(layer "{side}.SilkS")(effects(font(size {size} {size})(thickness {max(.14,size*.17)}))'+('(justify mirror)' if back else '')+'))')
def line(x,y,a,b,t=.16):
    if x>40 or x==27.25:x-=5;a-=5
    items.append(f'(gr_line(start {x} {y})(end {a} {b})(layer "F.SilkS")(width {t}))')
def part(ref,mpn,lcsc,pkg,x,y,rot,lands,body,offset=(0,0)):
    if ref in ['J7','U3','U4','U5','U6','SW1','SW2','SW3','J3','D1','L1'] or (ref[0]=='R' and 25<=int(ref[1:])<=34) or (ref[0]=='C' and int(ref[1:]) in [*range(4,19),22]):x=round(x-5,4)
    parts.append((ref,mpn,'C'+str(lcsc),pkg,x+offset[0],70-y-offset[1],rot%360))
    # Pads are transformed into board coordinates before writing.
    items.append(f'''(footprint "{pkg}" (layer "F.Cu")(at {x} {y})(attr smd)
(fp_text reference "{ref}" (at 0 0)(layer "F.Fab")(effects(font(size .7 .7)(thickness .1))))
(fp_text value "{mpn}" (at 0 0)(layer "F.Fab") hide (effects(font(size .6 .6)(thickness .1))))''')
    w,h=body
    if rot%180:w,h=h,w
    for layer,m in [('F.CrtYd',.22),('F.Fab',0)]:
        items.append(f'(fp_rect(start {-w/2-m+offset[0]} {-h/2-m+offset[1]})(end {w/2+m+offset[0]} {h/2+m+offset[1]})(layer "{layer}")(width .05)(fill none))')
    for i,(n,u,v,w,h,*rest) in enumerate(lands,1):
        num=rest[0] if rest else i
        for _ in range(rot%360//90):u,v,w,h=v,-u,h,w
        a,b=round(x+u,4),round(y+v,4)
        through=len(rest)>1
        if through:
            dr=rest[1]
            typ='thru_hole oval' if n else 'np_thru_hole circle'
            layers='(drill '+dr+')(layers "*.Cu" "*.Mask")'
        else:typ='smd rect';layers='(layers "F.Cu" "F.Mask" "F.Paste")'
        nn=f'(net {net(n)} "{n}")' if n else ''
        items.append(f'(pad "{num}" {typ}(at {u} {v})(size {w} {h}){layers}{nn})')
        boxes.append((net(n) if n else 0,2 if through else 0,a*10,b*10,w*5+(.6 if through and not n else 0),h*5+(.6 if through and not n else 0),1))
        if n:pads[n].append((round(a*10),round(b*10)))
        links.append((ref,num,n,a,b))
    items.append(')')
def two(ref,code,x,y,a,b,rot=0):
    mpn={23178:"0603WAF4703T5E",21190:"0603WAF1001T5E",22966:'0603WAF2700T5E',25804:'0603WAF1002T5E',23186:'0603WAF5101T5E',23345:'0603WAF220JT5E',14663:'CC0603KRX7R9BB104',19702:'CL10A106KP8NNNC',15849:'CL10A105KB8NNNC'}[code]
    part(ref,mpn,code,'0603',x,y,rot,[(a,-.75,0,.85,.95),(b,.75,0,.85,.95)],(2.4,1))
g='GND';v='3V3';p='VBUS';k='DRIVE'
for i,(x,y) in enumerate([(-8,2.9),(61,3.4),(17,65),(46,65)]):
    items.append(f'(footprint "Mount" (layer "F.Cu")(at {x} {y})(attr exclude_from_pos_files exclude_from_bom)(fp_text reference "H{i+1}" (at 0 0)(layer "F.Fab") hide (effects(font(size 1 1)(thickness .15))))(pad "" np_thru_hole circle(at 0 0)(size 3.2 3.2)(drill 3.2)(layers "*.Cu" "*.Mask")))')
    boxes.append((0,2,x*10,y*10,30,30,1))
layout(part,label)
from logic import populate
populate(part,two,label,line)
# RF section extends 6 mm beyond north edge.
n=[v,'EN','DATA','CLK','LAT','','IO8','BOOT',g,'ARM','','','DM','DP','OE','IO2','','']
if c2:
    n[5]='IO7'
    n[10:12]=['RX','TX']
    n[16:]=['IO1','IO0']
lands=[(name,-8.75 if i<9 else 8.75,(i-4 if i<9 else 13-i)*1.5,1.6,.9) for i,name in enumerate(n)]
lands.extend((g,.96+1.1*i,.2+1.1*j,.7,.7,19) for i in [-1,0,1] for j in [-1,0,1])
part('U4','ESP32-C3-WROOM-02-N4',2934560,'WROOM02',37.5,7.1,0,lands,(18,20),(0,-3.1))
for i,(x,y,name) in enumerate([(25.4,3,'EN'),(21,4,'IO8'),(21,6,'BOOT'),(49.6,4.1,'IO2'),(49.6,5.6,'OE'),(49.6,13.1,'ARM')]):
    two(f'R{i+25}',25804,x,y,g if name=='OE' else v,name,180 if x>40 else 0)
two('C4',15849,25.4,4.6,g,'EN')
two('C5',19702,25.4,1.3,g,v)
two('C6',14663,25.4,6.2,g,v)
for i,(x,name) in enumerate([(33.5,'EN'),(42,'BOOT')]):
    part(f'SW{i+1}','TS-1187A-B-A-B',318884,'TACT',x,20,0,[(name,-3,-1.85,1.2,1),(name,3,-1.85,1.2,1),(g,-3,1.85,1.2,1),(g,3,1.85,1.2,1)],(7.2,5))
    label(x,24,name if i else 'RESET')
part('SW3','MS-22C01-G010',2837066,'DPDT',45,28.5,0,
     [(name,(i%3-1)*2.5,-2.8 if i<3 else 2.8,1,1.5) for i,name in enumerate(['','ARM',g,g,k,'OE'])]+[('',u,0,.9,.9,'','0.9') for u in [-1.5,1.5]],(7,7.1))
label(38.4,28,'SAFE');label(51.6,28,'ARM')
# USB-C receptacle, native USB Serial/JTAG.
lands=[(name,.5*i-1.75,-2.474,.3,1.3,num) for i,(num,name) in enumerate(zip('B8 A5 B7 A6 A7 B6 A8 B5'.split(),['','CC1','USB-','USB+','USB-','USB+','','CC2']))]
for s in [-1,1]:
    lands.extend([(g,s*3.2,-2.474,.6,1.3,'G'+str(s)),(p,s*2.4,-2.474,.6,1.3,'V'+str(s)),('',s*2.9,-1.206,.6,.6,'','0.6'),(g,s*4.325,2.474,1.2,1.8,'SH','oval 0.7 1.4'),(g,s*4.325,-1.706,1.2,2,'SH','oval 0.7 1.7')])
part('J3','TYPE-C-31-M-12',165948,'USBC',56.5,3.925,180,lands,(9.9,7.35))
two('R31',23186,59,11,'CC1',g)
two('R32',23186,54,11,'CC2',g)
two('R33',23345,49.6,7.5,'DP','USB+')
two('R34',23345,49.6,9.1,'DM','USB-')
from plugs import power
power(part,two,label)
supply='SYS5' if ax15 else p
part('U5','TLV1117LV33DCYR',15578,'SOT223',58,19,0,[(g,2.97,2.3,2.5,1.1),(v,2.97,0,2.5,1.1),(supply,2.97,-2.3,2.5,1.1),(v,-2.97,0,2.34,3.6)],(8.5,6.6))
for i,(x,y,name) in enumerate([(61,14,supply),(52,17,v),(52,19,v),(52,21,v)]):
    two(f'C{i+7}',19702,x,y,name,g,180 if i else 0)
label(57.8,24,'USB-C  PROG')
for i in range(4):
    a,b,c,d=[(-15,0,62,0),(65,3,65,67),(62,70,-15,70),(-18,67,-18,3)][i]
    items.append(f'(gr_line(start {a} {b})(end {c} {d})(layer "Edge.Cuts")(width .05))')
    ox,oy=[(62,3),(62,67),(-15,67),(-15,3)][i]
    items.append(f'(gr_arc(start {c} {d})(mid {ox+(c-ox+oy-d)*.70710678} {oy+(d-oy+c-ox)*.70710678})(end {ox+oy-d} {oy+c-ox})(layer "Edge.Cuts")(width .05))')
line(27.25,1.1,27.25,1.3,.4)
label(31.6,60,'SERVICE   /   C7',1)
label(17,22,'P8 SELECT')
label(17,39,'AUX')
label(17,56,'P9 SELECT')
label(47,49,'CARBON',1.55)
label(47,52,'AX-15',1)
label(63,27,'5V BUCK')
label(62,57,'J7   1-2-3')
label(57,56,'5V   G   8V',1,back=True)
def segment(n,x,y,a,b,z,w):
    items.append(f'(segment(start {x} {y})(end {a} {b})(width {w})(layer "{"B" if z else "F"}.Cu")(net {n}))')
def fixed(n,path,w=.2,z=0):
    if path[0][0]>40:path=[(x-5,y) for x,y in path]
    for (x,y),(a,b) in zip(path,path[1:]):
        segment(net(n),x,y,a,b,z,w)
        steps=math.ceil(math.dist((x,y),(a,b))*10)
        for j in range(steps+1):
            boxes.append((net(n),z,10*(x+(a-x)*j/steps),10*(y+(b-y)*j/steps),5*w,5*w,0))
fixed('USB+',[(56.75,6.399),(56.75,5.2),(55.75,5.2),(55.75,6.399),(55.75,7.23),(55.48,7.5),(50.35,7.5)])
fixed('USB-',[(57.25,6.399),(57.25,7.55),(56.25,7.55),(56.25,6.399)])
fixed('USB-',[(56.25,7.55),(55.7,8.1),(51.35,8.1),(50.35,9.1)])
fixed('DP',[(46.25,7.1),(48.45,7.1),(48.85,7.5)])
fixed('DM',[(46.25,8.6),(48.35,8.6),(48.85,9.1)])
fixed(p,[(54.1,6.399),(54.1,5.68),(54.4,5.38),(54.4,3.5),(58.6,3.5),(58.6,5.38),(58.9,5.68),(58.9,6.399)],.28)
pads[p].remove((491,64))
fixed('CC2',[(54.75,6.399),(54.75,5.65),(55.1,5.3),(55.1,4.6)])
fixed('CC2',[(55.1,4.6),(57.3,4.6),(58.3,5.6),(58.3,8.6),(56.9,10.0),(53.25,10.0)],.2,1)
fixed('CC2',[(53.25,10.0),(53.25,11)])
for x,y in [(55.1,4.6),(53.25,10.0)]:
    items.append(f'(via(at {x-5} {y})(size .6)(drill .3)(layers "F.Cu" "B.Cu")(net {net("CC2")}))')
    boxes.append((net('CC2'),2,(x-5)*10,y*10,3,3,1))
pads['CC2'].clear()
boxes.append((net(g),1,466,76,61,19,0))
# Stitch the module's ground land to the return plane without via-in-pad.
for x,y in [(36.3,7.3),(41,7.3),(28.8,14.3),(23.5,1.3),(23.5,6.2),(51,2.5),(62,6)]:
    items.append(f'(via(at {x-5} {y})(size .6)(drill .3)(layers "F.Cu" "B.Cu")(net {net(g)}))')
    boxes.append((net(g),2,(x-5)*10,y*10,3,3,1))
if ax15:
    # U6 ground pads return to the filled ground planes.
    for x,y in [(60.35,10),(63.6,12.9),(65.2,10.4)]:
        items.append(f'(via(at {x-5} {y})(size .6)(drill .3)(layers "F.Cu" "B.Cu")(net {net(g)}))')
        boxes.append((net(g),2,(x-5)*10,y*10,3,3,1))
    fixed(g,[(62.86,12.1),(64.34,12.1)])
    for pos in [(629,106),(629,121),(643,121),(613,108),(598,110)]: pads[g].remove((pos[0]-50,pos[1]))
if c2:
    from service import service
    service(items,boxes,pads,links,net,label)
fixed(g,[(14.25,52.175),(14.25,53.445)],.3)
fixed(g,[(33.05,44.82),(34.1,44.82)],.3)
items.append(f'(via(at 34.1 44.82)(size .6)(drill .3)(layers "F.Cu" "B.Cu")(net {net(g)}))')
boxes.append((net(g),2,341,448.2,3,3,1))
from sense import add
add(part,two,label)
jobs=[]
for name,points in pads.items():
    if not points or name in ['USB+','USB-','DP','DM']:continue
    iso=0
    w=5 if name in ['RAW','VIN','SW'] else 4 if name==v else 3 if name in [p,'SYS5',g] else 2
    order=0 if name in ('SW','BST','VIN','RAW','INT5',p,'SYS5') else 1 if name.startswith('CC') else 2 if name==v else 4 if name==g else 3
    if name in ("DIS","M5","NINE","SCLK","SLAT","CHAIN","SDATA"): order=2.4+__import__("random").Random(int(sys.argv[2] if len(sys.argv)>2 else 6)*100+net(name)).random()*.5
    if name in ("P1","P3","AOFF"):order=2.25
    rest=set(points);tree={rest.pop()}
    while rest:
        dist,a,b=min((math.dist(a,b),a,b) for a in tree for b in rest)
        rest.remove(b);tree.add(b)
        jobs.append((order,dist,net(name),*a,*b,w,iso))
data=''.join(' '.join(map(str,(n,z,x+120,y,w,h,b)))+'\n' for n,z,x,y,w,h,b in boxes)+'-1\n'
data+=''.join(' '.join(map(str,(j[2],j[3]+120,j[4],j[5]+120,*j[6:])))+'\n' for j in sorted(jobs))
# Freeze the reviewed routing order and reject stale jobs after layout edits.
from collections import Counter
header,unsorted=data.split("-1\n")
ordered=Path("routing.txt").read_text()
unsorted="".join((" ".join(l.split()[:5]+["2","0"]) if l.startswith(("24 320 88","24 198 118","24 198 458","24 142 364")) else l)+"\n" for l in unsorted.splitlines())
assert Counter(unsorted.splitlines())==Counter(ordered.splitlines())
data=header+"-1\n"+ordered

if len(sys.argv)>3:
    Path(sys.argv[3]).write_text(data)
    sys.exit()
route=subprocess.run([sys.argv[1]],input=data,text=True,capture_output=True,check=True)
if any(not line.startswith(f"failed {net(g)} ") for line in route.stderr.splitlines()):
    raise RuntimeError(route.stderr)
if route.stderr:print("GND remaining for filled planes",route.stderr)
out=route.stdout
# Run S12 under the connector body clear of resistor pads.
out=out.replace("71 130 602 0 65 602 0 2","71 130 602 0 0 602 0 2").replace("71 65 602 0 60 597 0 2","71 0 602 0 -10 592 0 2").replace("71 60 597 0 60 403 0 2","71 -10 592 0 -10 370 0 2").replace("71 60 403 0 105 358 0 2","71 -10 370 0 2 358 0 2\n71 2 358 0 105 358 0 2")
for s in out.splitlines():
    n,x,y,z,a,b,t,w=map(int,s.split())
    x-=120;a-=120
    if z!=t:items.append(f'(via(at {x/10} {y/10})(size .6)(drill .3)(layers "F.Cu" "B.Cu")(net {n}))')
    else:segment(n,x/10,y/10,a/10,b/10,z,w/10)
# Bridge narrow same-net etch gaps at the rear of the probe pads.
for signal,y,x2,y2 in [('P16',55,11.9,54.92),('P13',49,10.95,48.1),('P7',21,11.9,21)]:
    segment(net(signal),-1.05,y,round(x2-12,3),y2,1,.32)
ground_bottom=69.5
from artwork import draw
draw(items,label)
items.append(f'(via(at 42.75 6.35)(size .6)(drill .3)(layers "F.Cu" "B.Cu")(net {net(g)}))')
# Sense the buck output at the output capacitor. Broaden the long 5 V feed.
items.remove(f'(segment(start 53.8 41.2)(end 59.0 36.0)(width 0.2)(layer "F.Cu")(net {net("INT5")}))')
fixed('INT5',[(58.8,41.2),(59.1,40.9),(59.1,33)])
items.remove(f'(segment(start 60.0 11.8)(end 60.0 28.6)(width 0.2)(layer "F.Cu")(net {net("INT5")}))')
fixed('INT5',[(65,11.8),(65,13)])
fixed('INT5',[(65,13),(65,28.6)],.45)
# Give the regulator tab a local heat spreader on the 3.3 V net.
items.append(f'''(zone(net {net(v)})(net_name "3V3")(layer "F.Cu")(hatch edge 0.5)(priority 2)
(connect_pads yes(clearance .25))(min_thickness .25)(fill yes(thermal_gap .3)(thermal_bridge_width .4))
(polygon(pts(xy 48.5 14.8)(xy 54 14.8)(xy 54 23.5)(xy 48.5 23.5))))''')
# Keep the CODE2 diagonal clear of the neighboring SOIC land.
def tune(item):
    if item.startswith(('(segment','(via')) and item.endswith(f'(net {net(g)}))'):
        item=item.replace('23.8 14.3)','23.8 14.05)')
    if item.startswith('(segment') and item.endswith(f'(net {net("CODE2")}))'):
        item=item.replace('13.9 32.0)','13.85 32.0)').replace('12.8 33.1)','12.8 33.05)')
    return item
items=list(map(tune,items))
items.append(f'(via(at 10.48 8.81)(size .6)(drill .3)(layers "F.Cu" "B.Cu")(net {net(g)}))')
for side in ['F','B']:
    items.append(f'''(zone(net {net(g)})(net_name "GND")(layer "{side}.Cu")(hatch edge 0.5)
(connect_pads yes(clearance .22))(min_thickness .2)(fill yes(thermal_gap .3)(thermal_bridge_width .4))
(polygon(pts(xy -17.5 .5)(xy 64.5 .5)(xy 64.5 {ground_bottom})(xy -17.5 {ground_bottom}))))''')
# Translate board-space positions only. Pad coordinates remain footprint local.
import re
def relocate(item):
    if item.startswith('(pad ') or item.startswith('(fp_'):return item
    return re.sub(r'\((at|start|end|mid|xy) (-?[0-9.]+) ',lambda m:'('+m[1]+' '+str(round(float(m[2])+18,5))+' ',item,count=1 if item.startswith('(footprint') else 0)
# Keep the reviewed core routes. Move the JST pair into the new left strip.
for i,item in enumerate(items):
    if item.startswith('(footprint "JST_PH_12"'):
        assert '(at -6.8 ' in item
        items[i]=item.replace('(at -6.8 ','(at -12.8 ')
parts=[(r,m,c,f,x-6 if r in ('J8','J9') else x,y,a) for r,m,c,f,x,y,a in parts]
links=[(r,p,n,x-6 if r in ('J8','J9') else x,y) for r,p,n,x,y in links]
for ref,pin,n,x,y in list(links):
    if ref not in ('J8','J9') or not n:continue
    segment(net(n),x,y,-3.95,y,0,.25)
    if not n.startswith('P'):continue
    two('R'+str(37+int(n[1:])),23178,-6.2,y+1,g,n)
    segment(net(n),-5.45,y+1,-5.45,y,0,.2)
    segment(net(g),-6.95,y+1,-8.05,y+1,0,.25)
    items.append(f'(via(at -8.05 {y+1})(size .6)(drill .3)(layers "F.Cu" "B.Cu")(net {net(g)}))')
items=list(map(relocate,items))
links=[(r,p,n,round(x+18,4),y) for r,p,n,x,y in links]
parts=[(r,m,c,f,x+18,y,a) for r,m,c,f,x,y,a in parts]
head='''(kicad_pcb (version 20221018)(generator carbon)
(general(thickness 1.6))(paper "A4")
(layers(0 "F.Cu" signal)(31 "B.Cu" signal)(35 "F.Paste" user)(36 "B.SilkS" user)(37 "F.SilkS" user)(38 "B.Mask" user)(39 "F.Mask" user)(44 "Edge.Cuts" user)(47 "F.CrtYd" user)(49 "F.Fab" user))
(setup(pad_to_mask_clearance 0)(aux_axis_origin 0 70))
'''
Path('AX15-C7-RC2.kicad_pcb').write_text(head+'\n'.join(f'(net {net(n)} "{n}")' for n in pads)+'\n'+'\n'.join(items)+')\n')
def csvfile(file,rows):
    with open(file+'.csv','w',newline='') as f:csv.writer(f,lineterminator='\n').writerows(rows)
csvfile('connections',[('Reference','Pin','Net','X','Y down'),*links])

csvfile('CPL',[('Designator','Mid X','Mid Y','Layer','Rotation')]+[(r,f'{x:.3f}mm',f'{y:.3f}mm','Top',angle) for r,m,c,f,x,y,angle in parts])
groups=defaultdict(list)
for r,m,c,f,*_ in parts:groups[m,f,c].append(r)
csvfile('BOM',[('Comment','Designator','Footprint','LCSC Part #')]+[(m,','.join(rs),f,c) for (m,f,c),rs in groups.items()])
