"""Run with uv run --with manifold3d --with trimesh --with reportlab python mount.py"""
from manifold3d import Manifold as M
import trimesh,zipfile,re
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
with zipfile.ZipFile('AX15-C7-RC2-Gerbers.zip') as z:
    drill=z.read(next(f for f in z.namelist() if f.endswith('NPTH.drl'))).decode()
tool=re.search(r'(T\d+)C3\.200',drill)[1]
holes=[(float(x),round(70-float(y),3)) for x,y in re.findall(r'X([\d.]+)Y([\d.]+)',drill.split('\n'+tool+'\n')[1].split('T')[0])]
assert sorted(holes)==[(10,2.9),(35,65),(64,65),(79,3.4)]
def cylinder(x,y,z,r,h):
    return M.cylinder(h,r,quality=64).translate((x,y,z))
plate=M.cube((77,70,2)).translate((3,0,0))+M.cube((83,64,2)).translate((0,3,0))
for x in (3,80):
    for y in (3,67):plate+=cylinder(x,y,0,3,2)
for x,y_down in holes:
    y=70-y_down
    plate+=cylinder(x,y,2,2.4,4)
    plate-=cylinder(x,y,1,1.05,7)
m=plate.to_mesh()
mesh=trimesh.Trimesh(m.vert_properties[:,:3],m.tri_verts)
assert mesh.is_volume and list(mesh.extents)==[83,70,6]
mesh.export('AX15-C7-RC2-carrier.stl')
import numpy as np
actual=trimesh.load('AX15-C7-RC2-carrier.stl')
assert actual.is_volume
top=actual.vertices[actual.vertices[:,2]==6,:2]
for x,y in holes:
    radius=np.linalg.norm(top-[x,70-y],axis=1)
    for r in (1.05,2.4):
        assert np.isclose(radius,r,atol=.00001).sum()==64
print('Four STL posts and bores verified against NPTH drills')
c=Canvas('Fit.pdf',pagesize=A4)
c.setTitle('QWERTZILLA  /  AX-15 C7 RC2  /  Actual size')
def text(x,y,s,size=10,font='Helvetica'):
    c.setFillColor(HexColor('#173b41'))
    c.setFont(font,size)
    c.drawCentredString(x*mm,(297-y)*mm,s)
text(105,22,'QWERTZILLA    /    AX-15 C7 RC2',18,'Helvetica-Bold')
text(105,31,'Print A4 at actual size. Check the 50 mm line before cutting.')
c.saveState()
c.translate(60*mm, (297-82)*mm)
c.scale(mm,-mm)
c.setLineWidth(.22)
c.setStrokeColor(HexColor('#14716b'))
c.setDash(1,1)
c.rect(26.5,-21,48,21)
for x,y,w,h in [(-20,6,20,62),(63,-20,12,20),(69,70,12,20)]:
    c.rect(x,y,w,h)
c.setDash()
c.setStrokeColorRGB(0,0,0)
c.roundRect(0,0,83,70,3)
c.rect(41.5,-6,18,6)
for x,y in holes:
    c.circle(x,y,1.6)
    c.line(x-2,y,x+2,y)
    c.line(x,y-2,x,y+2)
for x,y,w,h in [(64.55,0,9.9,7.6),(70,60,10,10),(0,6,10,28),(0,38,10,28),(54,24,8,8)]:
    c.rect(x,y,w,h)
c.setLineWidth(.45)
c.line(20,105,70,105)
for x in (20,70):c.line(x,103,x,107)
c.restoreState()
for x,y,s in [(50.5,-2,'ANTENNA'),(50,-12,'15 mm RF margin'),(69.5,4,'USB'),(75,66,'J7'),(5,20,'P8'),(5,52,'P9'),(58,29,'Safe'),(45,109,'50 mm')]:
    text(60+x,82+y,s,8)
text(94,123,'83 × 70 mm',14,'Helvetica-Bold')
text(94,130,'Four 3.2 mm holes')
text(94,136,'Component side up')
text(105,205,'Cut the solid perimeter including the antenna tab.',12,'Helvetica-Bold')
for i,s in enumerate(['Dashed areas show provisional plug space and antenna clearance.',
'Try the paper model in the empty plastic bay beside the controller.',
'Allow 6 mm for the carrier, 1.6 mm for the board and room for parts,',
'adhesive and cables. Check with a 20 mm tall dummy first.',
'Check the closed keyboard, carriage travel, ribs and cable bends.',
'The template cannot confirm clearance inside your machine.']):
    text(105,217+6*i,s)
c.save()
