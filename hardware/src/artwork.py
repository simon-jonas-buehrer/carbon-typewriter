"""Board artwork in top-view millimetres. Back lettering is mirrored on export."""
def draw(items, label):
    def stroke(coords, width=.20, face='F'):
        for (x,y),(u,v) in zip(coords,coords[1:]):
            items.append(f'(gr_line(start {x} {y})(end {u} {v})(layer "{face}.SilkS")(width {width}))')
    def rear(coords, width=.20):stroke(coords,width,'B')
    # Carriage return arrow and three rising key strikes.
    stroke([(36,46.2),(47.5,46.2),(48.5,47.2),(48.5,54),(36,54),(35,53),(35,47.2),(36,46.2)],.24)
    stroke([(47.3,51.3),(47.3,52),(45.8,52)])
    stroke([(46.4,51.5),(45.8,52),(46.4,52.5)])
    for x in [36.6,37.5,38.4]:
        stroke([(x,51.5),(x+.35,52.35)],.37)
    for x,y in [(17,22),(17,39),(17,56)]:
        stroke([(x-4.5,y+1.2),(x+4.5,y+1.2)])
    for x in [28.5]:
        stroke([(x-3,23.4),(x-3,25.1),(x+3,25.1),(x+3,23.4)])
    # Rear panel gives a bench reference even when the cable plugs cover the top.
    def legend(x,y,s,size=1.0):label(x,y,s,size,back=True)
    legend(32,5,'CARBON',2.35)
    legend(32,9,'AX-15   /   C7 RC2',1.25)
    legend(32,14,'J8  P8  1-8     +     SHIFT    10 / 12')
    legend(32,17,'J9  P9  1-9     +     CODE     10 / 12')
    legend(32,22,'SAFE BEFORE USB',1.2)
    legend(32,25,'UNPLUG J7   J8   J9')
    legend(32,59,'TYPEWRITER INTERFACE')
    legend(56.5,52.7,'J7   DC')
    legend(56.5,59,'3    2    1')
    for y in [11.5,19.5,29.2,61]:rear([(15,y),(49,y)],.22)
    for x in [14,50]:
        rear([(x,11.5),(x,61)])
    # Platen, paper margins, carriage knob and speed lines.
    rear([(24,36),(26.7,36),(26.7,38.5),(24,38.5),(24,36)],.32)
    rear([(37.3,36),(40,36),(40,38.5),(37.3,38.5),(37.3,36)],.32)
    rear([(27,33),(27,31),(37,31),(37,33)])
    for j in range(3):
        for x,d in [(21,1),(43,-1)]:
            rear([(x,41+2*j),(x+d*(3-j*.7),41+2*j)],.34)
