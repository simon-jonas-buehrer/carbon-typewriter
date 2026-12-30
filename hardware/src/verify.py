"""Run with KiCad 9's Python. Independent pin checks on the saved board."""
import csv,pcbnew,math
from collections import Counter
def rows(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
import sys
if sys.platform == "darwin":
    import wx
    app = wx.App(False)
board=pcbnew.LoadBoard('AX15-C7-RC2.kicad_pcb')
B={f.GetReference():f for f in board.GetFootprints() if not f.GetReference().startswith(('H','TP'))}
bom=[r for line in rows('BOM') for r in line['Designator'].split(',')]
placements=rows('CPL')
assert Counter(bom)==Counter(B.keys())==Counter(row['Designator'] for row in placements)
nets={}
for row in placements:
    ref=row['Designator']
    f=B[ref]
    assert f.GetLayer()==pcbnew.F_Cu and row['Layer']=='Top'
    x,y=map(lambda n:float(row[n][:-2]),['Mid X','Mid Y'])
    assert abs(x-pcbnew.ToMM(f.GetPosition().x))<.001
    assert abs(70-y-pcbnew.ToMM(f.GetPosition().y))<.001
    if ref in ['J8','J9','J3','J7','U6','U4']:assert int(row['Rotation'])=={'J8':270,'J9':270,'J3':180,'J7':180,'U6':270,'U4':0}[ref]
    for pad in f.Pads():
        key=ref,pad.GetNumber()
        assert nets.setdefault(key,pad.GetNetname())==pad.GetNetname()
        for t in board.GetTracks():
            if isinstance(t,pcbnew.PCB_VIA):
                assert not pad.HitTest(t.GetPosition()),(ref,key)
def check(ref,*expected):
    for i,name in enumerate(expected,1):
        assert nets[ref,str(i)]==name,(ref,i,nets[ref,str(i)],name)
g='GND';v='3V3'
check('U4',v,'EN','DATA','CLK','LAT','IO7','IO8','BOOT',g,'ARM','RX','TX','DM','DP','OE','IO2','IO1','IO0',g)
check('U5',g,v,'SYS5',v)
check('J7','RAW',g,'M5')
check('D1','VIN','RAW')
check('U3','INT5','VIN','VIN',g,'SW','BST')
check('C13','BST','SW')
check('L1','SW','INT5')
for i in range(14,18):check('C'+str(i),'VIN' if i<16 else 'INT5',g)
check('U1','A1','A2','AOFF','B0','B1','B2','BOFF',g,'CHAIN','M5','SCLK','SLAT','DIS','SDATA','A0','M5')
check('U2','SHIFT','CODE','','','','','',g,'','M5','SCLK','SLAT','DIS','CHAIN','NINE','M5')
for i,s in enumerate(['DATA','CLK','LAT','DRIVE']):
    check('Q'+str(i+1),s,g,'S'+s if i<3 else 'DIS')
    check('R'+str(i+10),s,g)
check('SW3','','ARM',g,g,'DRIVE','OE')
check('R29',g,'OE')
for i,n in enumerate(['AOFF','BOFF','SHIFT','CODE','NINE']):
    check('R'+str(i+1),n,'M5' if i<2 else g)
for u,a,start in [('U7','A',1),('U8','B',9)]:
    for j,pin in enumerate([13,14,15,12,1,5,2,4]):
        assert nets[u,str(pin)]=='P'+str(start+j)
    for pin,n in [(3,'BUS'),(6,a+'OFF'),(7,g),(8,g),(9,a+'2'),(10,a+'1'),(11,a+'0'),(16,'M5')]:
        assert nets[u,str(pin)]==n
check('U9','SHIFT1','SHIFT2','CODE1','CODE2','CODE','NINE',g,'P17','BUS','','',g,'SHIFT','M5')
assert len(bom)==len(set(bom))
assert board.GetBoardEdgesBoundingBox().GetWidth()==83050000 and board.GetBoardEdgesBoundingBox().GetHeight()==70050000
data=[]
for a in range(8):
    for b in range(9):
        for mods in range(4):
            word=a | (b<<4 if b<8 else 0x180) | (mods<<9)
            assert not word&8 and bool(word&128)==bool(word&256)
            assert (word&7,8 if word&256 else (word>>4)&7,word>>9)==(a,b,mods)
            data.append((a+1,b+1,mods&1,mods>>1,hex(word)))
assert len({r[-1] for r in data})==288
print(len(B),'placements checked, 288 distinct static selections')
check('U6',g,'SYS5','VBUS',g,g,'INT5','SYS5','')
check('J8',*[f'P{i}' for i in range(1,9)],'','SHIFT1','','SHIFT2')
check('J9',*[f'P{i}' for i in range(9,18)],'CODE1','','CODE2')
check('SW1','EN','EN',g,g)
check('SW2','BOOT','BOOT',g,g)
for pin,n in zip('A5 B5 A6 B6 A7 B7 V1 V-1 G1 G-1 SH'.split(),['CC1','CC2','USB+','USB+','USB-','USB-','VBUS','VBUS',g,g,g]):
    assert nets['J3',pin]==n
for i,name in enumerate(['A0','A1','A2','B0','B1','B2']):
    check('R'+str(14+i),name,g)
for i in (18,22):check('C'+str(i),'INT5',g)
for i,name in enumerate(['SDATA','SCLK','SLAT','DIS']):
    check('R'+str(6+i),'M5',name)
    assert B['R'+str(6+i)].GetValue()=='0603WAF1001T5E'
for ref in ['Q1','Q2','Q3','Q4','U1','U2','U3','U6','U7','U8','U9']:
    assert next(r['Rotation'] for r in placements if r['Designator']==ref)=='270'
assert len(placements)==98
for i,name in enumerate(['EN','IO8','BOOT','IO2','OE','ARM']):
    check('R'+str(i+25),g if i==4 else v,name)
    assert B['R'+str(i+25)].GetValue()=='0603WAF1002T5E'
for ref,n in [('R31','CC1'),('R32','CC2')]:
    check(ref,n,g)
    assert B[ref].GetValue()=='0603WAF5101T5E'
for ref,n,u in [('R33','DP','USB+'),('R34','DM','USB-')]:
    check(ref,n,u)
    assert B[ref].GetValue()=='0603WAF220JT5E'
for i in [1,2,19,20,21]:
    check('C'+str(i),'M5',g)
    assert B['C'+str(i)].GetValue()=='CC0603KRX7R9BB104'
check('C4',g,'EN')
assert B['C4'].GetValue()=='CL10A105KB8NNNC'
for i in [5,6,8,9,10]:
    assert {nets['C'+str(i),j] for j in ('1','2')}=={g,v}
for i,name in [(7,'SYS5'),(11,'VBUS'),(12,'INT5')]:
    assert {nets['C'+str(i),j] for j in ('1','2')}=={g,name}
tp=board.FindFootprintByReference('TP1')
assert [tp.FindPadByNumber(str(i)).GetNetname() for i in range(1,8)]==['GND','3V3','RX','TX','IO0','IO1','IO7']
print('USB, reset RC, bootstrap resistors, machine bypass and UART recovery checked')
for i,(channels,si,so) in enumerate([
    (['P8','P7','P6','P5','P1','P2','P3','P4'],g,'S01'),
    (['P16','P15','P14','P13','P9','P10','P11','P12'],'S01','S12'),
    (['P17',v,g,v,g,v,g,v],'S12','MON')]):
    ref='U'+str(i+10)
    check(ref,'IO0','IO7',*channels[4:],'',g,so,si,*channels[:4],g,v)
    assert B[ref].GetValue()=='SN74LV165ADR'
    check('C'+str(23+i),v,g)
check('R35',v,'IO0')
check('R36',g,'IO7')
check('R37','IO1','MON')
print('17 parallel sense inputs, sync signature, pull resistors and serial chain checked')
assert {r['Designator']:r['Rotation'] for r in placements if r['Designator'] in ('U10','U11','U12')}==dict.fromkeys(('U10','U11','U12'),'270')
for i in range(1,18):check('R'+str(37+i),'GND','P'+str(i))
