from parts import *
g=pickle.load(open('/tmp/w/geo.pkl','rb'))
print('valides',[x.is_valid for x in(ext,A,B,W,ringA,ringB,top)],ringB.geom_type)
free=B.union(usb)
print('PCB hors bac',round(pcb.difference(free).area,3),'jeu PCB/bac',round(min(pcb.distance(p) for p in [ringB]),2))
print('plaque hors P4',round(plate_out.difference(A).area,3),'jeu plaque/P4',round(plate_out.distance(ringA),2))
j=[]
for x,y,a in g['sw']:
    k=tf(affinity.rotate(box(x-9.05,y-9.05,x+9.05,y+9.05),-a,origin=(x,y))); j.append(k.distance(top))
print('jeu keycap 18,1 / P5 min',round(min(j),2))
print('paroi P4 mini',round(A.distance(ext.exterior),2),'P2',round(B.distance(ext.exterior),2),'P5 bord',round(W.distance(ext.exterior),2),'pont',round(W.geoms[0].distance(W.geoms[1]),2))
f=[min(Point(s).distance(ringA.exterior),*(Point(s).distance(r) for r in ringA.interiors)) for s in screws]
print('chair inserts',[round(v-D_INS/2,2) for v in f],'M2.5',round(min(f)-2,2)); print('chair trous bac',round(min(Point(s).distance(B) for s in screws)-1.2,2))
s8=plate_out.difference(B); print('appui bas',[(round(q.area),round(q.area/37,1)) for q in s8.geoms if q.area>40])
s9=plate_out.difference(W); print('fenetre dans poche',round(W.difference(A).area,2))
print('cale/vis',min(cale.distance(Point(s)) for s in screws),'patins/vis',min(Point(p).distance(Point(s)) for p in pads for s in screws))
d=math.dist
print('diag',round(d((-127.8,0),(145,97.7)),1),round(d((-127.8,0),(25.3,122.5)),1))
