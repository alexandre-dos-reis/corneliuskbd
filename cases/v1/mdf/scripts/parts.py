# Pieces MDF du prototype Cornelius : contours tires du plan bois (geo.py + EXTRA=3 plan.py -> /tmp/w/plan.pkl)
# Repere : origine = coin avant gauche, x vers la droite, y vers l'arriere, mm
import pickle
from shapely import affinity
from shapely.geometry import box, Polygon, Point
P=pickle.load(open('/tmp/w/plan.pkl','rb')); E=P['ext'].bounds
def tf(g): return affinity.affine_transform(g,[1,0,0,-1,-E[0],E[3]])
ext,A,B,W,pcb,plate,plate_out=[tf(P[k]) for k in('ext','pocketA','pocketB','win','pcb','plate','plate_out')]
W=W.simplify(0.02)
# contour nettoye : aretes droites et symetriques (le plan bois garde de petites ondulations a l'arriere)
_c=(148.5-E[0]); _r=lambda pts:pts+[(2*_c-x,y) for x,y in reversed(pts)]
ext=Polygon(_r([(119.8,0),(8.6,19.75),(0.1,24.8),(17.3,122.5)]))
# fenetres : on supprime les pointes de moins de 5,8 mm, infaisables en MDF de 3 mm
W=W.buffer(2.9,join_style=2).buffer(-2.9,join_style=2).simplify(0.05)
screws=[(m[0]-E[0],E[3]-m[1]) for m,_ in P['screws']]
UX=148.5-E[0]; usb=box(UX-6.5,100,UX+6.5,130)
ringB=ext.difference(B).difference(usb); ringA=ext.difference(A); top=ext.difference(W)
D_VIS,D_INS=2.4,3.2
Xc=ext.bounds[2]/2
cale=box(Xc-90,99,Xc+90,113)
pads=[(45,20),(245,20),(Xc-80,106),(Xc+80,106)]
# (code, nom, epaisseur, contour, diametre des trous)
PARTS=[('P1','Fond',3,ext,D_VIS),('P2','Anneau du bac, bas',6,ringB,D_VIS),('P3','Anneau du bac, haut',3,ringB,D_VIS),
       ('P4','Anneau du cadre',6,ringA,D_INS),('P5','Dessus à fenêtres',3,top,None)]
