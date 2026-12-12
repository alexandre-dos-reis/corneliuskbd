import pickle, sys, math, cadquery as cq
from shapely.geometry import Polygon
var, F_front = sys.argv[1], float(sys.argv[2])
P=pickle.load(open(f'/tmp/w/{var}.pkl','rb'))
ext=P['ext']; E=ext.bounds
cx=(E[0]+E[2])/2
tf=lambda x,y:(x-cx, -(y-E[3]))   # CAD: origin front-centre, +y towards back
def clean(coords):
    out=[]
    for p in coords:
        q=tf(*p)
        if not out or (abs(q[0]-out[-1][0])>0.02 or abs(q[1]-out[-1][1])>0.02): out.append(q)
    if len(out)>1 and abs(out[0][0]-out[-1][0])<0.02 and abs(out[0][1]-out[-1][1])<0.02: out.pop()
    return out
def wp_poly(poly,z0,h):
    poly=poly.simplify(0.02)
    pts=clean(poly.exterior.coords)
    s=cq.Workplane('XY').workplane(offset=z0).polyline(pts).close().extrude(h)
    for r in poly.interiors:
        s=s.cut(cq.Workplane('XY').workplane(offset=z0-1).polyline(clean(r.coords)).close().extrude(h+2))
    return s
def geoms(g): return list(getattr(g,'geoms',[g]))
Z_SPLIT, Z_A, Z_TOP = 7.1, 11.6, 15.1
WEDGE=25
# --- tray (bac)
bac=wp_poly(ext,-F_front-WEDGE,F_front+WEDGE+Z_SPLIT)
for g in geoms(P['pocketB']): bac=bac.cut(wp_poly(g,0,Z_SPLIT+1))
# USB notch 13 wide, from z=-2.1 to top, through back wall
ux,uy=tf(148.5,E[1]); 
bac=bac.cut(cq.Workplane('XY').box(13,30,Z_SPLIT+2.1+1,centered=(True,False,False)).translate((ux,uy-15,-2.1)))
# --- frame (cadre)
cad=wp_poly(ext,Z_SPLIT,Z_TOP-Z_SPLIT)
for g in geoms(P['pocketA']): cad=cad.cut(wp_poly(g,Z_SPLIT-1,Z_A-Z_SPLIT+1))
for g in geoms(P['win']): cad=cad.cut(wp_poly(Polygon(g.exterior),Z_SPLIT-1,20))
cad=cad.cut(cq.Workplane('XY').box(13,30,2,centered=(True,False,False)).translate((ux,uy-15,Z_SPLIT-1)))  # USB clearance continue
# screws: through hole Ø2.8 + head counterbore Ø5 in tray, insert hole Ø3.6 x 6 in frame (M2.5 heat-set/threaded insert)
for (m,w) in P['screws']:
    x,y=tf(*m)
    bac=bac.cut(cq.Workplane('XY').circle(1.4).extrude(80).translate((x,y,-60)))
    cad=cad.cut(cq.Workplane('XY').circle(1.8).extrude(6).translate((x,y,Z_SPLIT)))
# reference parts
plate=None
for g in geoms(P['plate']): plate=wp_poly(g,8.6,1.5) if plate is None else plate.union(wp_poly(g,8.6,1.5))
pcb=wp_poly(P['pcb'],3.5,1.6)
# tilt 6.5° (back up) about X through origin, then flatten bottom with desk plane
th=6.5
def tilt(s): return s.rotate((0,0,0),(1,0,0),th)
bac,cad,plate,pcb=map(tilt,(bac,cad,plate,pcb))
# front-bottom: local point (y=0 front, z=-F_front) -> world z after rotation = -F*cos
z_desk=-F_front*math.cos(math.radians(th))
big=cq.Workplane('XY').box(600,600,100,centered=(True,True,False)).translate((0,0,z_desk-100))
bac=bac.cut(big)
# feet recesses Ø10 x1 under bottom
for f in P['feet']:
    x,y=tf(*f); bac=bac.cut(cq.Workplane('XY').circle(5).extrude(1).translate((x,y,z_desk)))
mv=lambda s:s.translate((0,0,-z_desk))
bac,cad,plate,pcb=map(mv,(bac,cad,plate,pcb))
bb=bac.union(cad).val().BoundingBox()
print(var,'size',round(bb.xlen,1),round(bb.ylen,1),round(bb.zlen,1))
# front/back heights
import OCP
out='/mnt/project-files/boitier-bois/3d/'
import os; os.makedirs(out,exist_ok=True)
cq.exporters.export(bac,f'{out}{var}-bac.step'); cq.exporters.export(cad,f'{out}{var}-cadre.step')
cq.exporters.export(bac,f'{out}{var}-bac.stl'); cq.exporters.export(cad,f'{out}{var}-cadre.stl')
asm=cq.Assembly().add(bac,name='bac',color=cq.Color(0.6,0.42,0.25)).add(cad,name='cadre',color=cq.Color(0.75,0.55,0.35)).add(plate,name='plaque_ref',color=cq.Color(0.2,0.2,0.2)).add(pcb,name='pcb_ref',color=cq.Color(0.1,0.4,0.1))
asm.save(f'{out}{var}-assemblage.step')
# checks
print('interf plate/cadre', round(plate.intersect(cad).val().Volume(),2) if plate.intersect(cad).vals() else 0)
print('interf plate/bac', round(plate.intersect(bac).val().Volume(),2) if plate.intersect(bac).vals() else 0)
print('interf pcb/bac', round(pcb.intersect(bac).val().Volume(),2) if pcb.intersect(bac).vals() else 0)
# front & back height via section
