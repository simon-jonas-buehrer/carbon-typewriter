"""Convert geometric body centers to JLC library origins and zero angles."""
import csv
from reorder.check import verify, read, base
def convert():
    with open('CPL.csv') as src:
        reader=csv.DictReader(src)
        rows=list(reader)
    # Do not apply library offsets twice to an already converted order.
    if rows == read(base.parent/'JLCPCB/CPL.csv'):
        verify(rows)
        return
    for r in rows:
        ref=r['Designator']
        if ref=='U4':
            assert r['Mid Y']=='66.000mm'
            r['Mid Y']='62.900mm'
        turn={'Q1':270,'Q2':270,'Q3':270,'Q4':270,'U3':270,'U7':270,'U8':270,'U9':270,'U6':270,'U10':270,'U11':270,'U12':270,'U1':270,'U2':270,'J7':180}.get(ref,0)
        r['Rotation']=str((int(r['Rotation'])+turn)%360)
    verify(rows)
    with open('CPL.csv','w') as f:
        writer=csv.DictWriter(f,reader.fieldnames,lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
if __name__=='__main__':convert()
