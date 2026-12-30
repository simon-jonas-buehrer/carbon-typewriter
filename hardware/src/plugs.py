"""Identical side-entry plugs. Pins 10 and 12 carry a passive modifier pair."""
def layout(part,label,service=False):
    for bank,n,start,y in [('A',8,1,21),('B',9,9,53)]:
        mod='SHIFT' if bank=='A' else 'CODE'
        nets=[f'P{start+i}' for i in range(n)]+['']*(9-n)+[mod+'1','',mod+'2']
        pins=[(s,2*i-11,-2.85,1,3.5) for i,s in enumerate(nets)]
        pins.extend(('',sign*13.35,2.9,1.5,3.4,'MP') for sign in (-1,1))
        part('J'+str(n),'S12B-PH-SM4-TB(LF)(SN)',378994,'JST_PH_12',-6.8,y-1,-90,pins,(28,9.2))
        label(-10,y-14,'P'+str(n)+' 1',.81)
        label(-13,y+13.9,mod,.82,back=True)

def power(part,two,label,x=63.6,y=11.35):
    g="GND"
    nets=[g,'SYS5','VBUS',g,g,'INT5','SYS5','']
    lands=[(n,-.74 if i<4 else .74,(i if i<4 else 7-i)*.5-.75,.67,.30)
           for i,n in enumerate(nets)]
    part('U6','TPS2116DRLR',3235557,'SOT583',x,y,0,lands,(2.15,1.8))
    two('C11',15849,61.3,11.6,'VBUS',g,90)
    two('C12',15849,66.7,11.2,g,'INT5')
