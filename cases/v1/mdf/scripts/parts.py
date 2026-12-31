# Pieces MDF du prototype Cornelius, contours en segments droits et symetriques
# Cotes saisies en (x = distance a l'axe, y = distance au bord arriere), mm.
# Repere des fichiers : origine = coin avant gauche, x vers la droite, y vers l'arriere.
# /tmp/w/plan.pkl (geo.py puis EXTRA=3 plan.py) ne sert qu'a verifier les jeux avec la plaque et le PCB.
import pickle, math
from shapely import affinity
from shapely.geometry import box, Polygon, Point
P=pickle.load(open('/tmp/w/plan.pkl','rb')); E=P['ext'].bounds
C=148.5-E[0]; H=122.5; Xc=C
def tf(g): return affinity.affine_transform(g,[1,0,0,-1,-E[0],E[3]])
pcb,plate,plate_out=[tf(P[k]) for k in('pcb','plate','plate_out')]
xy=lambda x,y:(C+x,H-y)
sym=lambda pts:Polygon([xy(-x,y) for x,y in pts]+[xy(x,y) for x,y in reversed(pts)])
EXT=[(127.8,0),(145,97.7),(136.5,102.75),(25.3,122.5)]
BAC=[(122.7,9.6),(137.2,91.9),(134.7,95.0),(24.6,114.4)]
CAD=[(13.2,8.3),(13.2,4.4),(52.7,4.4),(52.7,8.3),(71.2,8.3),(71.2,4.4),(110.7,4.4),(110.7,8.3),(121.8,8.3),
     (137.2,95.9),(127.2,97.6),(127.9,101.4),(89.6,108.2),(88.9,104.4),(70.9,107.6),(71.6,111.3),(33.3,118.1),(32.6,114.3),(24.1,115.8)]
# fenetre gauche (x = distance a l'axe) ; la droite est son miroir
FEN=[(121.9,10.7),(84.4,17.4),(83.1,10.3),(64.4,13.6),(63.6,8.9),(43.3,12.5),(43.7,14.9),(25.0,18.2),(25.4,20.5),(6.5,23.8),(16.8,81.6),(28.2,79.6),
     (3.7,100.1),(16.9,115.9),(32.0,103.2),(49.2,95.2),(68.5,91.8),(64.4,68.4),(72.3,67.0),(76.4,90.4),(95.2,87.1),(96.4,94.1),(135.4,87.3)]
VIS=[(118.0,4.2),(61.6,4.2),(133.3,51.8),(78.6,109.5),(0,119.15)]
ext,B,A=sym(EXT),sym(BAC),sym(CAD)
from shapely.geometry import MultiPolygon
W=MultiPolygon([Polygon([xy(s*x,y) for x,y in FEN]) for s in(-1,1)])
screws=[xy(s*x,y) for x,y in VIS for s in((-1,1) if x else(1,))]
screws=sorted(screws,key=lambda s:(-round(s[1]),s[0]))
UX=C; usb=box(UX-6.5,100,UX+6.5,130)
ringB=ext.difference(B).difference(usb); ringA=ext.difference(A); top=ext.difference(W)
D_VIS,D_INS=2.4,3.2
cale=box(Xc-90,99,Xc+90,113)
pads=[(45,20),(245,20),(Xc-80,106),(Xc+80,106)]
# (code, nom, epaisseur, contour, diametre des trous)
PARTS=[('P1','Fond',3,ext,D_VIS),('P2','Anneau du bac, bas',6,ringB,D_VIS),('P3','Anneau du bac, haut',3,ringB,D_VIS),
       ('P4','Anneau du cadre',6,ringA,D_INS),('P5','Dessus à fenêtres',3,top,None)]
