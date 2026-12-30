"""Plated field repair points. No paste, headers or assembly cost."""
def service(items,boxes,pads,links,net,label):
    def row(ref,x,y,names,legends):
        items.append(f'''(footprint "Service" (layer "F.Cu")(at {x} {y})(attr through_hole exclude_from_pos_files exclude_from_bom)
(fp_text reference "{ref}" (at 0 0)(layer "F.Fab") hide (effects(font(size 1 1)(thickness .15))))''')
        for i,(n,t) in enumerate(zip(names,legends)):
            u=round(i*2.54,2)
            a=round(x+u,2)
            items.append(f'(pad "{i+1}" thru_hole circle(at {u} 0)(size 1.7 1.7)(drill .9)(layers "*.Cu" "*.Mask")(net {net(n)} "{n}"))')
            boxes.append((net(n),2,a*10,y*10,8.5,8.5,1))
            pads[n].append((round(a*10),round(y*10)))
            links.append((ref,i+1,n,a,y))
        items.append(')')
        for i,t in enumerate(legends):label(x+i*2.54,y+2,t,.81)
    row('TP1',24,64,'GND 3V3 RX TX IO0 IO1 IO7'.split(),'G 3V3 RX TX 0 1 7'.split())
    for bank,x,count,start in [('A',-1.05,8,1),('B',-1.05,9,9)]:
        for i in range(count):
            y=round(9+i*2 if bank=='A' else 41+i*2,2)
            d=1.45
            name=f'P{start+i}'
            ref=f'TP{bank}{i+1}'
            items.append(f'''(footprint "Tap" (layer "F.Cu")(at {x} {y})(attr through_hole exclude_from_pos_files exclude_from_bom)
(fp_text reference "{ref}" (at 0 0)(layer "F.Fab") hide (effects(font(size 1 1)(thickness .15))))
(pad "1" thru_hole circle(at 0 0)(size {d} {d})(drill .9)(layers "*.Cu" "*.Mask")(net {net(name)} "{name}")))''')
            boxes.append((net(name),2,x*10,y*10,d*5,d*5,1))
            pads[name].append((round(x*10),round(y*10)))
            links.append((ref,1,name,x,y))
            if bank=='B':label(-4,y,bank+str(i+1),.83,back=True)
            else:label(-4,y,'A'+str(i+1),.83,back=True)
    label(32,56,'Simon Jonas Bührer 2026',1.15,back=True)
    label(32,52.5,'QWERTZILLA',1.65,back=True)
    # Rear view, eye and key details in a single stroked silhouette.
    def stroke(points,w=.24):
        for (x,y),(a,b) in zip(points,points[1:]):
            items.append(f'(gr_line(start {32-x} {y-1})(end {32-a} {b-1})(layer "B.SilkS")(width {w}))')
    stroke([(-5,40),(-5,34),(5,34),(5,40)])
    stroke([(-7,40),(7,40),(9,48),(9,50),(-9,50),(-9,48),(-7,40)])
    stroke([(-9,48),(9,48)])
    for x in [-2,2]:stroke([(x,36),(x,36.8)],.55)
    stroke([(-1,37.7),(0,38.4),(1,37.7)])
    for j in range(3):
        for i in range(-3,4):
            x=1.85*i+.4*(j%2)
            stroke([(x-.36,42+j*1.55),(x+.36,42+j*1.55)],.56)
    stroke([(-3,46.7),(3,46.7)],.55)
