"""Validate physical pad orientation separately from assembler rotation conventions."""
from pathlib import Path
import csv
base=Path(__file__).resolve().parent
root=base.parent

def read(p):
    with p.open(newline='') as f:return list(csv.DictReader(f))

def require(ok,reason):
    if not ok:raise ValueError(reason)

def verify(rows):
    targets={r['Ref']:r for r in read(base/'orientation.csv')}
    require(len(targets)==len(rows)==98 and {r['Designator'] for r in rows}==set(targets),'RC2 designators changed')
    parts=[(ref,r['LCSC Part #']) for r in read(root/'order/BOM.csv') for ref in r['Designator'].split(',')]
    require(len(parts)==98 and dict(parts)=={k:r['LCSC'] for k,r in targets.items()},'BOM changed')
    pads={(r['Reference'],r['Pin']):(float(r['X']),float(r['Y down'])) for r in read(root/'connections.csv')}
    for row in rows:
        ref=row['Designator']
        t=targets[ref]
        x,y,angle=(row[k] for k in ('Mid X','Mid Y','Rotation'))
        require((x,y,angle,row['Layer'])==(t['SubmittedX'],t['SubmittedY'],t['SubmittedRotation'],'Top'),ref+' placement changed')
        cx,cy=float(x[:-2]),70-float(y[:-2])
        a,b=pads[ref,'G1' if ref=='J3' else '1']
        def pad(i):return pads[ref,str(i)]
        def direction():
            if ref=='U4':return a<cx and b<cy and pad(18)[0]>cx and abs(cy-7.1)<.001
            if ref=='U5':return a>cx and b>cy and pad(4)[0]<cx
            if ref.startswith('U'):return a<cx and b<cy and pad(2)[1]>b
            if ref.startswith('Q'):return a<cx and b>cy and pad(3)[1]<cy
            if ref=='D1':return a<cx<pad(2)[0]
            if ref=='J3':return a<cx and b>cy and pad('G-1')[0]>cx
            if ref=='J7':return a<cx<pad(3)[0] and b<cy
            if ref in ('J8','J9'):return a>cx and b<cy<pad(12)[1]
            if ref=='SW3':return a<cx<pad(3)[0] and b<cy<pad(4)[1]
            if ref.startswith('SW'):return a<cx<pad(2)[0] and b<cy<pad(3)[1]
            return ('horizontal' if abs(a-cx)>abs(b-cy) else 'vertical')==t['ApprovedTopView']
        require(direction(),ref+' physical direction changed')
if __name__=='__main__':
    if (root/'CPL.csv').exists(): verify(read(root/'CPL.csv'))
    verify(read(root/'order/CPL.csv'))
    print('98 RC2 placement records and physical pad directions checked')
