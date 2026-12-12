import re, math, json
from svgelements import SVG, Shape, Path
from shapely.geometry import Polygon, Point, LineString, box
from shapely import affinity
from shapely.ops import unary_union
R='/home/user/corneliuskbd/'
k=25.4/96
# plate (SVG frame)
svg=SVG.parse(R+'plates/v1/switch-plate.svg')
polys=[]
for e in svg.elements():
    if isinstance(e,Shape):
        p=Path(e); pts=[]
        for s in p.segments():
            if s.end is None: continue
            if type(s).__name__ in ('Arc','CubicBezier','QuadraticBezier'):
                for t in [i/8 for i in range(1,9)]:
                    q=s.point(t); pts.append((q.x*k,q.y*k))
            else: pts.append((s.end.x*k,s.end.y*k))
        polys.append(Polygon(pts).buffer(0))
polys.sort(key=lambda p:-p.area)
plate_out=polys[0]; cut=polys[1:]
# PCB switch centres (KiCad frame)
s=open(R+'pcbs/v1/hotswap/cornelius.kicad_pcb').read()
sw=[(float(a),float(b),float(c or 0)) for a,b,c in re.findall(r'\(footprint "kbd:keyswitch[^"]*".*?\(at ([\d.-]+) ([\d.-]+) ?([\d.-]+)?\)',s,re.S)]
# align: match centroid sets
cx=sum(c.centroid.x for c in cut)/len(cut); cy=sum(c.centroid.y for c in cut)/len(cut)
sx=sum(a for a,b,c in sw)/len(sw); sy=sum(b for a,b,c in sw)/len(sw)
dx,dy=sx-cx,sy-cy
print('offset svg->kicad',round(dx,3),round(dy,3))
cut=[affinity.translate(c,dx,dy) for c in cut]; plate_out=affinity.translate(plate_out,dx,dy)
err=max(min(Point(a,b).distance(c.centroid) for c in cut) for a,b,_ in sw); print('max centre mismatch',round(err,3))
plate=plate_out.difference(unary_union(cut))
# PCB outline (inner loop)
pcb_pts=[(27.93,43.06),(142.48,43.06),(142.98,42.56),(142.98,42.06),(143.48,41.56),(153.48,41.56),(153.98,42.06),(153.98,42.56),(154.48,43.06),
 (268.54,43.07),(270.42,44.55),(284.35,123.21),(282.28,126.13),(260.125,130.05),(172.93,145.42),(124.08,145.42),(36.875,130.05),(14.26,126.04),(12.58,123.72),(26.65,44.19)]
pcb=Polygon(pcb_pts)
print('pcb bbox',[round(v,2) for v in pcb.bounds])
print('plate bbox',[round(v,2) for v in plate_out.bounds])
# plate body w/o tabs: hull minus tabs approx -> use plate_out with tabs removed via opening by big radius? build from tab bases
b=plate_out.bounds
# tabs = parts of plate_out outside the PCB-ish body; body = plate_out ∩ (pcb hull buffered 2.5) approximations
body=plate_out.intersection(pcb.convex_hull.buffer(1.2,join_style=2))
tabs=plate_out.difference(pcb.convex_hull.buffer(1.2,join_style=2))
tabs=[t for t in getattr(tabs,'geoms',[tabs]) if t.area>20]
print('tabs',len(tabs),[ (round(t.bounds[0],1),round(t.bounds[1],1),round(t.bounds[2],1),round(t.bounds[3],1)) for t in tabs])
# external outline: offset plate body hull (mitre) to reach 283.5 width
hull=body.convex_hull
# hull includes V bottom? the V bottom is concave -> build body outline w/o tabs as pcb-like shape: use plate_out minus tabs then simplify
bodyp=plate_out.difference(unary_union([t.buffer(0.01) for t in tabs])).buffer(0.3).buffer(-0.3)
bodyp=max(getattr(bodyp,'geoms',[bodyp]),key=lambda g:g.area)
bodyp=Polygon(bodyp.exterior).simplify(0.6)
for d in [x/20 for x in range(60,200)]:
    ext=bodyp.buffer(d,join_style=2,mitre_limit=5)
    w=ext.bounds[2]-ext.bounds[0]
    if w>=283.5: break
print('ext offset',d,'ext bbox size',round(ext.bounds[2]-ext.bounds[0],2),round(ext.bounds[3]-ext.bounds[1],2))
json.dump({'d':d},open('/tmp/w/d.json','w'))
import pickle; pickle.dump(dict(plate_out=plate_out,plate=plate,cut=cut,pcb=pcb,tabs=tabs,body=bodyp,sw=sw),open('/tmp/w/geo.pkl','wb'))
# plate vs pcb clearance: parts of plate body outside pcb
for o in [0,0.5,1.0]:
    a=bodyp.difference(pcb.buffer(o,join_style=2)).area; print('plate body outside PCB+%.1f: %.1f mm2'%(o,a))
