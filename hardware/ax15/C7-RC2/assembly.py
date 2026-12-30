"""Top-side assembly drawing, in physical millimeters. Gold dots identify pad 1."""
import csv
from pathlib import Path
def read(file):
    with open(file+'.csv') as f:return list(csv.DictReader(f))
pads=read('connections')
out=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="960" viewBox="-10 -13 98 96">']
def rect(x,y,w,h,color,r=.25):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')
def text(x,y,t,size=1.1,color='#f3f6ee',rot=0):
    out.append(f'<text transform="translate({x} {y}) rotate({rot})" dominant-baseline="central" text-anchor="middle" fill="{color}" font-family="Arial, sans-serif" font-size="{size}">{t}</text>')
def dot(x,y,r,c):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
ink='#152b32';gold='#fbc767'
rect(-10,-13,110,108,'#f3f4ef')
rect(0,0,83,70,'#104a43',3)
for x,y in [(10,2.9),(79,3.4),(35,65),(64,65)]:dot(x,y,1.6,'white')
text(39,-10,'AX-15   /   C7 RC2      +      TOP ASSEMBLY',2,ink)
text(39,76,'83 × 70 mm   /   antenna extends 6 mm   /   gold = pin 1',1.35,ink)
text(39,80,'J8.1-8 to P8, J9.1-9 to P9. Pins 10 and 12 for Shift (J8) and Code (J9).',1.28,ink)
for row in pads:
    x,y=float(row['X']),float(row['Y down'])
    if row['Reference'].startswith('TP'):
        dot(x,y,.69,'#cfdbcc');dot(x,y,.36,ink);continue
    rect(x-.35,y-.35,.7,.7,'#b2c7ba')
    if row['Reference'] in ['J8','J9'] and row['Net']:
        text(-4 if x<45 else 94,y,row['Reference']+'.'+row['Pin'],1.1,ink)
        text(10 if x<45 else 80,y,row['Pin'],1)
for row in read('CPL'):
    r=row['Designator'];x,y=(float(row[h][:-2]) for h in ['Mid X','Mid Y']);y=70-y
    a=int(row['Rotation'])
    w,h={'J8':(28,8.6),'J9':(28,8.6),'J7':(10,8.6),'U3':(2.9,1.6),'U9':(8.7,4),'L1':(7,6.6),'D1':(4.5,2.6),'J5':(10,8.6),'J6':(10,8.6),'U6':(1.2,1.65),'J3':(9,7.35),'U4':(18,20),'U5':(6.5,3.5),'SW3':(7,3.5)}.get(r,{'K':(4.6,4.4),'U':(10,4),'S':(5.1,5.1)}.get(r[0],(1.65,.85)))
    if r=='U4':y-=3.1
    if r=='U6':a=0
    if r.startswith('Q'):w,h=2.9,1.4;a=0
    if r in ('C14','C15','C16','C17','C18','C22'):w,h=3.2,1.6
    if a%180:w,h=h,w
    if r=='U5':w,h=h,w
    rect(x-w/2,y-h/2,w,h,ink if r[0]!='C' else '#b88857')
    if r in ['J8','J9','J7']:
        for i in range(12 if r!='J7' else 3):
            if r=='J7':rect(x-2.5+i*2,y+2,1,2,'#809994')
            else:rect(x-4,y-11.5+i*2,2,1,'#809994')
    if r=='U4':
        rect(x-9,-6,18,6,'#397564')
        text(x,-3,'ANTENNA',1.35)
        text(x,y+4,'ESP32-C3')
    text(x,y,r,.68 if r[0] in 'RC' else (.82 if r in ('U6','U3') else 1.3),rot=-90 if h>w*1.4 else 0)
    if r[0] in 'KUJQD' and r!='J3':
        pin=next(p for p in pads if p['Reference']==r and p['Pin']=='1')
        dot(pin['X'],pin['Y down'],.38,gold)
for x,y,t in [(46.5,24,'RESET'),(55,24,'BOOT'),(51.5,26.5,'SAFE'),(64.6,28,'ARM'),(69.5,-2,'USB-C')]:
    text(x,y,t,1.25,ink if y<0 else 'white')
text(59.75,49,'CARBON',2)
text(59.75,52,'AX-15  /  C7 RC2',1.15)
text(49.7,60,'SERVICE',1.2)
for i,t in enumerate('G 3V3 RX TX 0 1 7'.split()):text(42+2.54*i,66,t,.95)

Path('Assembly.svg').write_text('\n'.join(out+['</svg>']))
