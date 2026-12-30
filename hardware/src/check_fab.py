"""From C7 run uv run --with gerbonara --with shapely python check_fab.py"""
import csv
from collections import Counter, defaultdict
from gerbonara import LayerStack
from gerbonara.utils import MM
from shapely import Point, Polygon, LineString, box, union_all, STRtree

stack = LayerStack.open("AX15-C7-RC2-Gerbers.zip")

def shapes(layer):
    for obj in layer.objects:
        for p in obj.to_primitives(unit=MM):
            assert p.polarity_dark
            if type(p).__name__ == 'Rectangle':
                assert not p.rotation
                yield box(p.x-p.w/2,p.y-p.h/2,p.x+p.w/2,p.y+p.h/2)
            elif type(p).__name__ == 'Circle':
                yield Point(p.x,p.y).buffer(p.r)
            elif type(p).__name__ == 'Line':
                yield LineString([(p.x1,p.y1),(p.x2,p.y2)]).buffer(p.width/2)
            else:
                assert type(p).__name__ == 'ArcPoly' and not any(p.arc_centers)
                yield Polygon(p.outline).buffer(0)

copper = [union_all(list(shapes(stack[side,'copper']))) for side in ('top','bottom')]
parts = [polygon for layer in copper for polygon in layer.geoms]
tree = STRtree(parts)
top_tree = STRtree(list(copper[0].geoms))
parent = list(range(len(parts)))
def root(i):
    while parent[i] != i:
        i = parent[i]
    return i

holes = list(shapes(stack.drill_pth))
for hole in holes:
    ids = tree.query(hole, predicate='intersects')
    assert len(ids)==2 and all(parts[i].covers(hole) for i in ids), hole.bounds
    parent[root(ids[0])] = root(ids[1])
for hole in shapes(stack.drill_npth):
    assert not len(tree.query(hole,predicate='intersects'))

nets = defaultdict(set)
groups = defaultdict(set)
with open('connections.csv') as f:
    for ref,pin,net,x,y in list(csv.reader(f))[1:]:
        if not pin and not net: continue
        ids = top_tree.query(Point(float(x),70-float(y)),predicate='intersects')
        assert len(ids) and len(set(map(root,ids)))==1,(ref,pin)
        if not net: net = f"unused-{ref}-{pin}-{x}-{y}"
        if net:
            nets[net].add(root(ids[0]))
            groups[root(ids[0])].add(net)
for mapping in (nets,groups):
    assert all(len(v)==1 for v in mapping.values()), [v for v in mapping.values() if len(v)>1]
print(sum(not n.startswith("unused-") for n in nets),'named nets match;',len(holes),'plated holes/slots linked')
paste = list(shapes(stack['top','paste']))
mask = union_all(list(shapes(stack['top','mask'])))
for pad in paste:
    assert copper[0].covers(pad.centroid) and mask.covers(pad.centroid),pad.bounds
print(len(paste),'paste centers over exposed copper')
# Inspect full apertures including their corners, and actual drill-to-stencil clearance.
for pad in paste:
    assert pad.difference(mask).area<1e-7, pad.bounds
    assert pad.difference(copper[0]).area<1e-7, pad.bounds
vias=[h for h in holes if abs(h.bounds[2]-h.bounds[0]-.3)<.001]
stencil=union_all(paste)
gap=min(stencil.distance(via) for via in vias)
print(len(paste),'complete stencil apertures on copper and mask openings, min via bore gap',round(gap,4),'mm')
assert gap>.2
for layer in copper:
    islands=list(layer.geoms)
    query=STRtree(islands)
    gap=min(islands[i].distance(islands[j]) for i,j in zip(*query.query(islands,predicate='dwithin',distance=.3)) if i<j)
    print('Minimum island gap',round(gap,4),'mm')
    assert gap>=.1499

# KiCad can reorder drawing commands. Compare every plotted primitive, including drills.
original = LayerStack.open("order/AX15-C7-RC2-Gerbers.zip")
def primitives(layer):
    return Counter(repr(p) for o in layer.objects for p in o.to_primitives(unit=MM))
assert original.graphic_layers.keys() == stack.graphic_layers.keys()
for key in original.graphic_layers:
    assert primitives(original[key]) == primitives(stack[key]), key
for name in ('drill_pth', 'drill_npth'):
    assert primitives(getattr(original, name)) == primitives(getattr(stack, name)), name
print("All eight plotted layers and both drill files match the order geometrically")
