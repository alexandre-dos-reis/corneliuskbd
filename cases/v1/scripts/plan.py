import pickle, math, ezdxf
from shapely.geometry import Polygon, Point, LineString, box, MultiPolygon
from shapely import affinity
from shapely.ops import unary_union, nearest_points
g=pickle.load(open('/tmp/w/geo.pkl','rb'))
plate_out,pcb,tabs,body,sw=g['plate_out'],g['pcb'],g['tabs'],g['body'],g['sw']
J=dict(join_style=2,mitre_limit=5)
import os
EXTRA=float(os.environ.get("EXTRA","0"))
OUT=os.environ.get("OUT","/mnt/project-files/boitier-bois/cornelius-bois-vue-dessus")
TITLE=os.environ.get("TITLE","Cornelius v1 – boîtier bois")
ext=body.buffer(5.15+EXTRA,**J)
ext_orig=body.buffer(5.15,**J)
# depth drawing 118.5 vs 116.47: extend back (USB side, min y) by 2.03 mm  [assumption]
mn=ext.bounds
ext=unary_union([ext, affinity.translate(ext,0,-2.03)]).convex_hull.intersection(
    unary_union([ext, box(mn[0],mn[1]-2.03,mn[2],mn[1]+20)])) if False else ext
# simpler: shift top edge only -> union with translated copy clipped to top band
band=box(mn[0]-1,mn[1]-3,mn[2]+1,mn[1]+30)

ext=Polygon(ext.exterior).simplify(0.05)
E0=ext.bounds; print('ext',[round(v,2) for v in E0], round(E0[2]-E0[0],2), round(E0[3]-E0[1],2))
pocketA=plate_out.buffer(0.75,**J)                 # plate+tabs seat (top piece underside)
pocketB=unary_union([pcb,body]).buffer(1.0,**J)    # PCB/foam pocket in tray
# windows in top frame: union of key squares 19.05 around switches, +0.75, closed
keys=[affinity.rotate(box(x-9.525,y-9.525,x+9.525,y+9.525),-a,origin=(x,y)) for x,y,a in sw]
win=unary_union(keys).buffer(0.75,**J).buffer(2,**J).buffer(-2,**J)
print('windows parts',len(getattr(win,'geoms',[win])))
print('win inside pocketA?', round(win.difference(pocketA).area,1),'mm2 outside')
# walls
def wall_at(pt):
    p=Point(pt); a=nearest_points(pocketA.exterior,p)[0]; b=nearest_points(ext.exterior,p)[0]
    return a,b
# screw anchors (on plate edge, KiCad frame): gaps between tabs + sides
anch=[(30,41.0),(86.5,41.0),(210.5,41.0),(267,41.0),   # back
      (20.5,85),(276.5,85),                            # sides
      (68.6,140.5),(228.4,140.5),(148.5,149.8)]        # front
screws=[]
for x,y in anch:
    p=Point(x,y); a=nearest_points(pocketA.exterior,p)[0]
    b=nearest_points(ext.exterior,a)[0]
    m=((a.x+b.x)/2,(a.y+b.y)/2); w=a.distance(b)
    screws.append((m,w))
for (m,w) in screws: print('screw',round(m[0]-E0[0],1),round(m[1]-E0[1],1),'wall',round(w,1))
# USB
usb=(148.5,41.56)
backwall=Point(usb).distance(LineString([(E0[0],E0[1]),(E0[2],E0[1])]))
print('USB x from left',148.5-E0[0],'back wall thickness at USB (PCB edge->outside)',round(usb[1]-E0[1],2),'pocketB edge->outside', round(pocketB.bounds[1]-E0[1],2))
# feet
cx=(E0[0]+E0[2])/2
feet=[(E0[0]+22,E0[1]+12),(E0[2]-22,E0[1]+12),(E0[0]+22,E0[3]-22),(E0[2]-22,E0[3]-22)]
feet=[f for f in feet]
pickle.dump(dict(ext=ext,pocketA=pocketA,pocketB=pocketB,win=win,screws=screws,feet=feet,pcb=pcb,plate=g['plate'],plate_out=plate_out),open(os.environ.get('PKL','/tmp/w/plan.pkl'),'wb'))
# ---- outputs: DXF (origin = ext bbox top-left, y up for CAD => flip)
ox,oy=E0[0],E0[3]
T=lambda x,y:(round(x-ox,3),round(oy-y,3))
doc=ezdxf.new('R2010'); msp=doc.modelspace()
layers={'EXTERIEUR':7,'POCHE_PLAQUE_A':1,'POCHE_PCB_B':5,'FENETRES_CADRE':3,'PLAQUE_REF':8,'PCB_REF':6,'VIS':2,'PIEDS':4,'USB':1}
for n,c in layers.items(): doc.layers.add(n,color=c)
def addpoly(geom,layer):
    for gg in getattr(geom,'geoms',[geom]):
        for ring in [gg.exterior,*gg.interiors]:
            msp.add_lwpolyline([T(*p) for p in ring.coords],close=True,dxfattribs={'layer':layer})
addpoly(ext,'EXTERIEUR');doc.layers.add('EXTERIEUR_ORIGINAL',color=9);addpoly(ext_orig,'EXTERIEUR_ORIGINAL');addpoly(pocketA,'POCHE_PLAQUE_A');addpoly(pocketB,'POCHE_PCB_B');addpoly(win,'FENETRES_CADRE')
addpoly(g['plate'],'PLAQUE_REF');addpoly(pcb,'PCB_REF')
for m,w in screws: msp.add_circle(T(*m),1.5,dxfattribs={'layer':'VIS'})
for f in feet: msp.add_circle(T(*f),5,dxfattribs={'layer':'PIEDS'})
u0=T(148.5-6.5,E0[1]); msp.add_lwpolyline([u0,(u0[0]+13,u0[1]),(u0[0]+13,u0[1]-6),(u0[0],u0[1]-6)],close=True,dxfattribs={'layer':'USB'})
doc.saveas(OUT+'.dxf')
# SVG
W,H=E0[2]-E0[0]+20,E0[3]-E0[1]+40
def path(geom):
    d=''
    for gg in getattr(geom,'geoms',[geom]):
        for ring in [gg.exterior,*gg.interiors]:
            c=[(x-ox+10,y-E0[1]+10) for x,y in ring.coords]; d+='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in c)+'Z '
    return d
el=[]
el.append(f'<path d="{path(ext)}" fill="#e9d8bf" stroke="#000" stroke-width="0.4"/>')
el.append(f'<path d="{path(ext_orig)}" fill="none" stroke="#777" stroke-width="0.3" stroke-dasharray="3 1.5"/>')
el.append(f'<path d="{path(pocketA)}" fill="#c9a77c" stroke="#b00" stroke-width="0.3"/>')
el.append(f'<path d="{path(pocketB)}" fill="#a98256" stroke="#05a" stroke-width="0.3"/>')
el.append(f'<path d="{path(g["plate"])}" fill="none" stroke="#555" stroke-width="0.2" stroke-dasharray="1 0.6"/>')
el.append(f'<path d="{path(win)}" fill="none" stroke="#080" stroke-width="0.45"/>')
el.append(f'<path d="{path(pcb)}" fill="none" stroke="#909" stroke-width="0.25" stroke-dasharray="2 1"/>')
for m,w in screws: el.append(f'<circle cx="{m[0]-ox+10:.2f}" cy="{m[1]-E0[1]+10:.2f}" r="1.5" fill="#fc0" stroke="#000" stroke-width="0.2"/>')
for f in feet: el.append(f'<circle cx="{f[0]-ox+10:.2f}" cy="{f[1]-E0[1]+10:.2f}" r="5" fill="none" stroke="#08a" stroke-width="0.3" stroke-dasharray="1 0.5"/>')
el.append(f'<rect x="{148.5-6.5-ox+10:.2f}" y="{10-1:.2f}" width="13" height="8" fill="#f33" opacity="0.6"/>')
leg=[('#000','Contour extérieur'),('#777','Contour alu original (réf.)'),('#b00','Poche A : plaque + languettes (+0,75 mm)'),('#05a','Poche B : PCB + mousse (+1 mm)'),('#080','Fenêtres du cadre (touches + 0,75 mm)'),('#909','Contour PCB (réf.)'),('#555','Plaque (réf.)'),('#fc0','Vis (inserts dans le cadre)'),('#08a','Pieds caoutchouc (dessous)'),('#f33','Ouverture USB‑C')]
for i,(c,t) in enumerate(leg):
    y=E0[3]-E0[1]+16+ (i//3)*6; x=10+(i%3)*95
    el.append(f'<rect x="{x}" y="{y-2.5}" width="4" height="3" fill="{c}"/><text x="{x+6}" y="{y}" font-size="3.2" font-family="sans-serif">{t}</text>')
el.append(f'<text x="10" y="6" font-size="4" font-family="sans-serif">{TITLE}, vue de dessus 1:1 (mm). Arrière (USB) en haut.</text>')
open(OUT+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H+12}mm" viewBox="0 0 {W} {H+12}" style="background:#fff">{"".join(el)}</svg>')
