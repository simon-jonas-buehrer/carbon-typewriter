"""Machine-domain switch matrix and current-limited design target for the radio supply."""
def populate(part,two,label,line):
    g,m='GND','M5'
    def so(i,name,code,x,y,n):
        h=len(n)//2
        lands=[(s,-2.75 if j<h else 2.75,(j if j<h else 2*h-1-j)*1.27-(h-1)*.635,1.8,.6) for j,s in enumerate(n)]
        part('U'+str(i),name,code,'SOIC'+str(2*h),x,y,0,lands,(7.4,h*1.27))
        line(x-3,y-h*.635-.45,x-2.6,y-h*.635-.45,.35)
        two('C'+str(i+12 if i>2 else i),14663,x+2.3,y-h*.635-1.1,m,g)
    for i,start,y in [(0,1,15),(1,9,49)]:
        p=['P'+str(start+j) for j in range(8)]
        a='AB'[i]
        so(7+i,'74HCT4051D,118',87239,17,y,[p[4],p[6],'BUS',p[7],p[5],a+'OFF',g,g,a+'2',a+'1',a+'0',p[3],p[0],p[1],p[2],m])
    so(9,'74HCT4066D,118',5998,17,32,['SHIFT1','SHIFT2','CODE1','CODE2','CODE','NINE',g,'P17','BUS','','',g,'SHIFT',m])
    for i,names in enumerate([['A0','A1','A2','AOFF','B0','B1','B2','BOFF'],['NINE','SHIFT','CODE','','','','','']]):
        so(i+1,'74HC595D,118',5947,30,35+16*i,names[1:]+[g,'' if i else 'CHAIN',m,'SCLK','SLAT','DIS','CHAIN' if i else 'SDATA',names[0],m])
    for i,n in enumerate(['AOFF','BOFF','SHIFT','CODE','NINE']):
        two('R'+str(i+1),25804,23,24+i*3,n,m if i<2 else g)
    # Open-drain inverters. DIS defaults high when the ESP has no supply.
    for i,n in enumerate(['DATA','CLK','LAT','DRIVE']):
        x,y=37+i*4,40
        part('Q'+str(i+1),'AO3400A',20917,'SOT23',x,y,0,[(n,-.95,1.05,.65,1.2),(g,.95,1.05,.65,1.2),('S'+n if i<3 else 'DIS',0,-1.05,.65,1.2)],(3.1,3.35))
        two('R'+str(6+i),21190,x,y-3,m,'S'+n if i<3 else 'DIS')
        two('R'+str(10+i),25804,x,y+3,n,g)
    for i,name in enumerate(('A0','A1','A2','B0','B1','B2')):
        two('R'+str(14+i),25804,23,[15,17,19,48,50,52][i],name,g)
    part('J7','S3B-PH-SM4-TB(LF)(SN)',265101,'JST_PH_3',62,64.8,0,
         [('RAW',-2,-2.85,1,3.5),(g,0,-2.85,1,3.5),(m,2,-2.85,1,3.5)]+[('',s*4.35,2.9,1.5,3.4,'MP') for s in (-1,1)],(10,9.2))
    label(62,59,'8V  G  5V',.85)
    part('D1','SS34',8678,'SMA',61,54,0,[('VIN',-2.1,0,2,2),('RAW',2.1,0,2,2)],(6.3,2.7))
    line(57.6,53,57.6,55,.3)
    part('U3','AP63205WU-7',2071056,'TSOT26',60,46,0,[(n,-1.15 if i<3 else 1.15,(i if i<3 else 5-i)*.95-.95,1.1,.55) for i,n in enumerate(['INT5','VIN','VIN',g,'SW','BST'])],(3.5,3))
    two('C13',14663,63.5,45.4,'BST','SW',-90)
    for i,(x,y,n) in enumerate([(60,50,'VIN'),(65,50,'VIN'),(65,33,'INT5'),(60,33,'INT5'),(60,30,'INT5'),(65,30,'INT5')]):
        part('C'+str([14,15,16,17,18,22][i]),'CL31A106KBHNNNE',13585,'1206',x,y,0,[(n,-1.4,0,1.5,1.9),(g,1.4,0,1.5,1.9)],(4.35,2))
    part('L1','MWSA0603S-100MT',132141,'IND_7x6.6',64,39,90,[('SW',-3.025,0,2.35,3.5),('INT5',3.025,0,2.35,3.5)],(8.4,6.8))
