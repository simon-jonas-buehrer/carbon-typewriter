"""High impedance 3.3 V parallel snapshot. Negative x is west of C6 in layout coordinates."""
def add(part,two,label):
    g,v='GND','3V3'
    for i,(y,data,si,so) in enumerate([
        (15,[f'P{j}' for j in (8,7,6,5,1,2,3,4)],g,'S01'),
        (49,[f'P{j}' for j in (16,15,14,13,9,10,11,12)],'S01','S12'),
        (32,['P17',v,g,v,g,v,g,v],'S12','MON')]):
        a,b,c,d,e,f,h6,h=data
        pins=['IO0','IO7',e,f,h6,h,'',g,so,si,a,b,c,d,g,v]
        lands=[(n,-2.75 if j<8 else 2.75,((j if j<8 else 15-j)-3.5)*1.27,1.8,.6) for j,n in enumerate(pins)]
        part('U'+str(i+10),'SN74LV165ADR',273656,'SOIC16',5,y,0,lands,(7.4,10.16))
        two('C'+str(i+23),14663,7.25,y-6.2,v,g)
        label(5,y+7,['READ A','READ B','SYNC'][i])
    two('R35',25804,8.4,3,v,'IO0')
    two('R36',25804,8.4,5,g,'IO7')
    two('R37',21190,8.4,40,'IO1','MON')
