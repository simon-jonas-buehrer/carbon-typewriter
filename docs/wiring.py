"""Generate the printable contact diagram and blank bench worksheet from the ordered pin map."""
from pathlib import Path
import csv
out=Path(__file__).resolve().parent
pcb=out.parent/'hardware/ax15/C7-RC2'
with (pcb/'Harness.csv').open() as f:
    harness={(p,int(n)):(net,dest) for p,n,net,dest,_ in list(csv.reader(f))[1:]}
with (pcb/'connections.csv').open() as f:
    pads={(p,int(n)):net for p,n,net,*_ in list(csv.reader(f))[1:] if p in ('J7','J8','J9') and n.isdigit()}
assert len(harness)==27 and pads=={k:v[0] for k,v in harness.items()}
rows=[]
svg=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 640" width="1040" height="640" role="img">
<title>AX-15 solder side and Carbon top side. Match numbered contacts with the same color and letter.</title>
<rect width="1040" height="640" fill="#f4f3ec" rx="16"/>
<g font-family="Arial, sans-serif" fill="#163538">''']
def t(x,y,s,size=18,color='#163538',align='start',weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{align}" fill="{color}">{s}</text>')
def box(x,y,w,h,c,r=6):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
t(30,44,'CARBON    /    AX-15     +     C7 RC2',23,weight=700)
t(1000,44,'POWER OFF   •   USB OUT',17,'#9b3519','end',700)
t(30,93,'BROTHER   /   solder side',21,weight=700)
t(677,93,'CARBON   /   component side',21,weight=700)
box(30,116,602,450,'#163c38',16)
box(670,116,340,450,'#163c38',16)
box(738,116,155,10,'#f4f3ec',0)
t(330,154,'Ribbon connector edge at top',16,'white','middle')
t(838,163,'USB-C ↑',18,'white','middle',700)
for bank,k,count,y,c in [('A',8,8,0,'#8ff0d3'),('B',9,9,173,'#ffda85')]:
    plug='J'+str(k)
    t(56,198+y,f'P{k}   •   {count} socket joints',20,c,weight=700)
    t(610,198+y,'LEFT TO RIGHT',14,c,'end')
    t(713,204+y,plug+'   ↓   TOP TO BOTTOM',16,c,weight=700)
    for n in range(1,13):
        net,dest=harness[plug,n]
        label=bank+str(n) if n<=count else '–'
        if n<=count:
            assert dest==f'P{k}.{n}'
            rows.append([label,plug+'.'+str(n),net,dest,'','','',''])
            x=83+61*(n-1)
            box(x-22,220+y,44,44,c,22)
            t(x,248+y,label,18,align='middle',weight=700)
        box(692,224+y+10*(n-1),18,7,c if n<=count else '#7a8a86',1)
    t(724,234+y,bank+'1',15,c)
    t(724,234+y+10*(count-1),bank+str(count),15,c)
    t(837,257+y,f'1–{count} wired',17,'white')
    t(837,285+y,f'{count+1}–12 empty',16,'white')
    t(56,301+y,'Leave the resistor row below untouched',16,'#c6d5d1')
t(55,538,'Count each bank separately. Confirm pin 1 by continuity.',18,'white')
t(837,542,'J7   •   keep unplugged',17,'#ffda85','middle',700)
t(30,610,'Diagram only   /   Identify the actual joints in points.html before soldering.',18)
(out/'wiring.svg').write_text('\n'.join(svg+['</g></svg>']))
for n,net in enumerate(('RAW','GND','M5'),1):
    assert harness['J7',n][0]==net
    rows.append([net,'J7.'+str(n),net,'HOLD / qualify '+harness['J7',n][1],'','','',''])
if (out/'commission.csv').exists():
    print('Preserved existing worksheet')
    raise SystemExit(0)
with (out/'commission.csv').open('x',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['Sleeve','Carbon cavity','RC2 net','Brother candidate','Cut mm','Continuity ohm','Adjacent checked','Notes'])
    w.writerows(rows)
