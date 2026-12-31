import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib.path import Path; from matplotlib.patches import PathPatch, Rectangle, Circle, Polygon as MP
from shapely.geometry import LineString
from parts import *
plt.rcParams['font.family']='Inter'; plt.rcParams['font.size']=10
C3,C6='#ecd3a8','#d3a869'; EDGE='#5a4122'; INK='#222'; ACC='#b3401f'; PLQ='#5d6b78'; PCBC='#2f7d55'; JNT='#c65a9a'; MOU='#b9bec4'; MET='#d9a400'
def rings(g):
    for p in getattr(g,'geoms',[g]):
        yield p.exterior; yield from p.interiors
def pp(g,f=lambda c:c,**k):
    v=[];c=[]
    for r in rings(g):
        q=[tuple(f(p)) for p in r.coords]; v+=q; c+=[1]+[2]*(len(q)-2)+[79]
    return PathPatch(Path(v,c),**k)
def save(f,n): f.savefig(f'out/{n}.png',dpi=200,facecolor='white',bbox_inches='tight',pad_inches=.12); plt.close(f)
iso=lambda z:(lambda p:(p[0]+.28*p[1],.52*p[1]+z))
def dark(c,k=.72):
    from matplotlib.colors import to_rgb; return tuple(v*k for v in to_rgb(c))
def solid(ax,g,z,t,col,zo,holes=None,hc=None):
    for p in getattr(g,'geoms',[g]):
        for r in rings(p):
            c=list(r.simplify(.05).coords); segs=sorted(zip(c,c[1:]),key=lambda s:-(s[0][1]+s[1][1]))
            for a,b in segs:
                ax.add_patch(MP([iso(z)(a),iso(z)(b),iso(z+t)(b),iso(z+t)(a)],fc=dark(col),ec=dark(col),lw=.3,zorder=zo))
        ax.add_patch(pp(p,iso(z+t),fc=col,ec=EDGE,lw=.6,zorder=zo+.1))
    if holes:
        for s in screws:
            th=np.linspace(0,6.283,24); ax.add_patch(MP([iso(z+t)((s[0]+holes/2*np.cos(a),s[1]+holes/2*np.sin(a))) for a in th],fc=hc or '#3b2a14',ec='none',zorder=zo+.2))
# 1. eclate MDF
f,ax=plt.subplots(figsize=(9,9.6)); k=1.0
lev=[(cale,-62,9,C6,'P6 + P7','Cale arrière · 6 + 3 mm'),(ext,0,3,C3,'P1','Fond · 3 mm'),(ringB,48,6,C6,'P2','Anneau du bac, bas · 6 mm'),(ringB,98,3,C3,'P3','Anneau du bac, haut · 3 mm'),(ringA,158,6,C6,'P4','Anneau du cadre · 6 mm'),(top,208,3,C3,'P5','Dessus à fenêtres · 3 mm')]
for i,(g,z,t,c,n,l) in enumerate(lev):
    solid(ax,g,z,t,c,i*2,holes=None if n[:2] in('P5','P6') else (D_INS+.6 if n=='P4' else D_VIS+.6),hc=MET if n=='P4' else None)
    y=iso(z+t)((0,60))[1]; ax.text(338,y+2,n,fontsize=13,weight='bold',color=INK,va='bottom'); ax.text(338,y-1,l,fontsize=10,color=INK,va='top')
for z0,z1,t in((0,101,'BAC'),(158,211,'CADRE')):
    y0,y1=z0+10,z1+45; ax.plot([-12,-18,-18,-12],[y0,y0,y1,y1],color=ACC,lw=1.6); ax.text(-24,(y0+y1)/2,t,rotation=90,va='center',ha='right',color=ACC,weight='bold',fontsize=12)
ax.text(iso(208)((145,130))[0],290,'ARRIÈRE (USB)',ha='center',fontsize=9,color='.35'); ax.text(145,-46,'AVANT',ha='center',fontsize=9,color='.35')
ax.text(338,iso(164)((0,60))[1]-22,'(jaune : inserts)',fontsize=9,color='#8a6900')
ax.set_xlim(-38,470); ax.set_ylim(-70,298); ax.set_aspect('equal'); ax.axis('off'); save(f,'1-eclate-mdf')
# 2. planche des pieces
f,axs=plt.subplots(3,2,figsize=(12,10.2)); axs=axs.ravel()
def dim(ax,a,b,t,off=0,v=False):
    ax.annotate('',a,b,arrowprops=dict(arrowstyle='<->',lw=.8,color=INK,shrinkA=0,shrinkB=0)); m=((a[0]+b[0])/2,(a[1]+b[1])/2)
    ax.text(m[0]-(4 if v else 0),m[1]+(0 if v else 2),t,ha='right' if v else 'center',va='center' if v else 'bottom',fontsize=9,rotation=90 if v else 0)
for ax,(c,n,t,g,d) in zip(axs,PARTS):
    ax.add_patch(pp(g,fc=C3 if t==3 else C6,ec=EDGE,lw=1))
    if d:
        for s in screws: ax.add_patch(Circle(s,d/2+.3,fc=MET if c=='P4' else 'white',ec=INK,lw=.7))
    q={'P1':'9 trous Ø 2,4','P2':'9 trous Ø 2,4 · passage USB de 13 mm','P3':'identique à P2, en 3 mm','P4':'9 trous Ø 3,2 pour les inserts','P5':''}[c]
    ax.set_title(f'{c} · {n} · MDF {t} mm',fontsize=11.5,weight='bold',loc='left',color=INK); ax.text(145,-14,q,ha='center',fontsize=10)
    ax.set_xlim(-22,300); ax.set_ylim(-22,142); ax.set_aspect('equal'); ax.axis('off')
a=axs[0]; dim(a,(0,133),(290,133),'290'); dim(a,(-9,0),(-9,122.5),'122,5',v=True)
a.add_patch(pp(cale,fc='none',ec=ACC,ls='--',lw=1)); a.text(Xc,106,'cale collée dessous',ha='center',va='center',fontsize=8.5,color=ACC)
for p in pads: a.add_patch(Circle(p,4,fc='none',ec=ACC,ls='--',lw=1))
a.text(56,20,'patin',fontsize=8.5,color=ACC,va='center')
a=axs[1]; a.annotate('13 mm',(UX,119),(UX,138),ha='center',fontsize=9,arrowprops=dict(arrowstyle='-',lw=.7))
a=axs[3]; a.annotate('paroi fine\n2,8 mm',(100,6.5),(100,34),ha='center',fontsize=9,color=ACC,arrowprops=dict(arrowstyle='->',color=ACC,lw=1))
a=axs[4]; a.annotate('pont le plus étroit : 7,4 mm',(146,20),(222,-14),ha='center',fontsize=9,color=ACC,arrowprops=dict(arrowstyle='->',color=ACC,lw=1))
a=axs[5]; a.set_title('P6 et P7 · Cale arrière · MDF 6 mm + 3 mm',fontsize=11.5,weight='bold',loc='left',color=INK)
a.add_patch(Rectangle((55,78),180,14,fc=C6,ec=EDGE)); a.add_patch(Rectangle((55,48),180,14,fc=C3,ec=EDGE)); dim(a,(55,100),(235,100),'180'); dim(a,(48,78),(48,92),'14',v=True)
a.text(145,85,'P6 · 6 mm',ha='center',va='center',fontsize=9); a.text(145,55,'P7 · 3 mm',ha='center',va='center',fontsize=9); a.text(145,26,'collées ensemble : 9 mm',ha='center',fontsize=10); a.set_xlim(-22,300); a.set_ylim(-22,142); a.set_aspect('equal'); a.axis('off')
f.tight_layout(h_pad=1.2); save(f,'2-pieces')
# 3. coupes reelles, bord arriere
def cut(g,x,lo=88,hi=124):
    r=LineString([(x,lo),(x,hi)]).intersection(g); return [(l.bounds[1],l.bounds[3]) for l in getattr(r,'geoms',[r]) if l.length>.02]
f,axs=plt.subplots(1,3,figsize=(13,5.6))
xs=[('Au droit d’une languette',54),('Au droit d’une vis',screws[1][0]),('Au droit de l’USB‑C',UX)]
for ax,(ti,x) in zip(axs,xs):
    R=lambda g,z,t,c,zo=2,**k:[ax.add_patch(Rectangle((a,z),b-a,t,fc=c,ec=EDGE,lw=.7,zorder=zo,**k)) for a,b in cut(g,x)]
    R(ext,0,3,C3);R(ringB,3,6,C6);R(ringB,9,3,C3);R(ringA,12,6,C6);R(top,18,3,C3);R(cale,-9,6,C3);R(cale,-3,3,C6) if False else None
    R(cale,-6,6,C6);R(cale,-9,3,C3)
    zp=12+2.25; zc=zp+1.5-5-1.6
    R(plate,zp,1.5,PLQ,3);R(pcb,zc,1.6,PCBC,3)
    R(B.buffer(-1.5),3,3,MOU,1)
    if 'languette' in ti:
        g=plate_out.difference(B); 
        for a,b in cut(g,x):
            if b-a>1: ax.add_patch(Rectangle((a,12),b-a,2.25,fc=JNT,ec=EDGE,lw=.5,zorder=3)); ax.add_patch(Rectangle((a,15.75),b-a,2.25,fc=JNT,ec=EDGE,lw=.5,zorder=3)); yj=(a+b)/2
        ax.annotate('joints',(yj,13.1),(119.5,25.5),fontsize=9.5,color=JNT,ha='center',arrowprops=dict(arrowstyle='-',color=JNT)); ax.annotate('',(yj,17),(119.3,25.2),arrowprops=dict(arrowstyle='-',color=JNT))
        for z,t,l in((0,3,'P1'),(3,6,'P2'),(9,3,'P3'),(12,6,'P4'),(18,3,'P5')): ax.text(124.3,z+t/2,f'{l} · {t}',va='center',fontsize=9.5)
        ax.text(98,zp+.75,'plaque 1,5',color=PLQ,fontsize=9,va='center',ha='center',zorder=5); ax.text(98,zc+.8,'PCB 1,6',color='white',fontsize=8,va='center',ha='center',zorder=5); ax.text(98,4.5,'mousse 3',fontsize=8,va='center',ha='center',zorder=5)
    if 'vis' in ti:
        ax.text(106,-3,'cale',fontsize=9,va='center',ha='center',zorder=5)
        y=screws[1][1]
        ax.add_patch(Rectangle((y-1.2,0),2.4,12,fc='white',ec=EDGE,lw=.5,zorder=4)); ax.add_patch(Rectangle((y-1.6,12),3.2,6,fc='white',ec=EDGE,lw=.5,zorder=4))
        ax.add_patch(Rectangle((y-1.6,12),3.2,4,fc=MET,ec=INK,lw=.7,zorder=5)); ax.add_patch(Rectangle((y-1,0),2,16,fc='#8c939a',ec=INK,lw=.6,zorder=6)); ax.add_patch(Rectangle((y-1.9,-2),3.8,2,fc='#8c939a',ec=INK,lw=.6,zorder=6))
        ax.annotate('insert M2\ncollé dans P4',(y+1.5,14.5),(126,24.6),fontsize=9.5,ha='center',color='#8a6900',arrowprops=dict(arrowstyle='-',color='#8a6900')); ax.annotate('vis M2 × 16',(y+1.8,-1),(125,-6),fontsize=9.5,ha='center',arrowprops=dict(arrowstyle='-'))
        ax.annotate('plan de joint',(122.6,12),(130,12),fontsize=9.5,va='center',ha='center',color=ACC,arrowprops=dict(arrowstyle='-',color=ACC)); ax.plot([112,123.5],[12,12],color=ACC,lw=1.8,zorder=7)
    if 'USB' in ti:
        ze=zc-1.6; ax.add_patch(Rectangle((105.5,zc-3.2),7.6,3.2,fc='#c9ced3',ec=INK,lw=.7,zorder=4)); ax.plot([104,127],[ze,ze],'-.',color=ACC,lw=1,zorder=6)
        ax.annotate('ouverture\n13 × 9 mm',(118,7.6),(128,16.5),fontsize=9.5,ha='center',color=ACC,arrowprops=dict(arrowstyle='->',color=ACC)); ax.text(127.3,ze,'axe USB',fontsize=9,va='center',color=ACC)
    ax.set_title(ti,fontsize=12,weight='bold'); ax.set_xlim(90,133); ax.set_ylim(-11,29); ax.set_aspect('equal'); ax.axis('off')
axs[0].annotate('',(91,0),(91,21),arrowprops=dict(arrowstyle='<->',lw=.8)); axs[0].text(91.5,23,'21 mm',fontsize=9.5)
f.tight_layout(w_pad=.5); save(f,'3-coupes')
# 4. ordre de fabrication
f,axs=plt.subplots(2,2,figsize=(12,7.6)); axs=axs.ravel(); big=ext.buffer(4,join_style=2).intersection(box(-50,-50,350,122.5))
bl=box(-10,-9,300,132)
def base(ax,t): ax.set_title(t,fontsize=11.5,weight='bold',loc='left'); ax.set_xlim(-24,316); ax.set_ylim(-22,146); ax.set_aspect('equal'); ax.axis('off')
a=axs[0]; base(a,'A. Percer P1 à P4 ensemble, en paquet')
for i in(3,2,1,0): a.add_patch(Rectangle((-5+i*3,-4.5+i*3),300,127,fc=[C3,C6,C3,C6][i],ec=EDGE,lw=.8))
a.add_patch(pp(ext,fc='none',ec=INK,ls='--',lw=.9))
for s in screws: a.add_patch(Circle(s,2.4,fc='white',ec=ACC,lw=1.6))
a.text(145,64,'Ø 2,4 à travers tout le paquet\n(9 trous, foret bien droit)',ha='center',va='center',fontsize=10.5)
a=axs[1]; base(a,'B. Découper l’intérieur, garder 4 mm devant et aux côtés')
g=big.difference(A); a.add_patch(pp(g,fc=C6,ec=EDGE,lw=1)); a.add_patch(pp(ext,fc='none',ec=INK,ls='--',lw=.9)); a.add_patch(pp(A,fc='white',ec=ACC,lw=1.8))
for s in screws: a.add_patch(Circle(s,1.9,fc=MET,ec=INK,lw=.7))
a.text(145,66,'Trait rouge : à scier maintenant\nPointillé : contour final, scié à l’étape D\nPose les inserts tant que le bord est large',ha='center',va='center',fontsize=10.5)
a=axs[2]; base(a,'C. Coller deux blocs séparés')
for z,t,c,l in((8,8,C3,'P1'),(16,16,C6,'P2'),(32,8,C3,'P3'),(66,16,C6,'P4'),(82,8,C3,'P5')):
    if l in('P1','P5'): a.add_patch(Rectangle((30,z),200,t,fc=c,ec=EDGE,lw=.8))
    else:
        for x in(30,206): a.add_patch(Rectangle((x,z),24,t,fc=c,ec=EDGE,lw=.8))
    a.text(22,z+t/2,l,ha='right',va='center',fontsize=9.5)
a.text(240,24,'BAC',weight='bold',color=ACC,va='center',fontsize=11); a.text(240,78,'CADRE',weight='bold',color=ACC,va='center',fontsize=11)
a.plot([26,234],[53,53],'--',color=ACC,lw=1.2); a.text(130,56,'jamais de colle ici',ha='center',fontsize=9.5,color=ACC)
for x in(42,218):
    a.annotate('',(x,91),(x,112),arrowprops=dict(arrowstyle='-|>',lw=1.8,color=INK)); a.annotate('',(x,7),(x,-13),arrowprops=dict(arrowstyle='-|>',lw=1.8,color=INK))
a.text(130,103,'serrage',ha='center',fontsize=10); a.text(130,30,'(vue en coupe, hauteurs agrandies)',ha='center',fontsize=9,color='.35')
a=axs[3]; base(a,'D. Visser, puis scier et poncer le contour d’un bloc')
a.add_patch(pp(big.difference(ext),fc='#f3e6cf',ec='.55',lw=.8,hatch='///')); a.add_patch(pp(top,fc=C3,ec=EDGE,lw=1.2)); a.add_patch(pp(ext,fc='none',ec=ACC,lw=2))
a.text(145,-19,'Zone hachurée : à enlever après collage. Le bord arrière est déjà fini.',ha='center',fontsize=10)
f.tight_layout(h_pad=1.4); save(f,'4-fabrication')
# 5. inserts
f,axs=plt.subplots(1,4,figsize=(13,3.9))
T=['1. Percer','2. Encoller','3. Enfoncer','4. Laisser sécher']; S=['Trou droit au diamètre\nconseillé (≈ 3,2 mm)','Un film d’époxy lente\nsur la paroi, pas de flaque','Insert au ras, guidé par\nune vis M2 graissée','12 à 24 h, puis retirer\nla vis et scier le contour']
for i,a in enumerate(axs):
    a.add_patch(Rectangle((-9,0),18,6,fc=C6,ec=EDGE)); a.add_patch(Rectangle((-1.6,0),3.2,6,fc='white',ec=EDGE,lw=.8))
    if i==0: a.add_patch(Rectangle((-1.6,.2),3.2,11,fc='#8c939a',ec=INK,hatch='//')); a.annotate('',(3.4,7),(3.4,11),arrowprops=dict(arrowstyle='-|>',lw=1.6))
    if i==1:
        for x in(-1.6,1.25): a.add_patch(Rectangle((x,1),.35,4.6,fc='#6fb7d6',ec='none'))
    if i>=2:
        d=0 if i==3 else 2.6
        a.add_patch(Rectangle((-1.75,2+d),3.5,4,fc=MET,ec=INK,zorder=3,hatch='xx' ,lw=.8)); a.add_patch(Rectangle((-1,2.4+d),2,7.6,fc='#8c939a',ec=INK,zorder=4,lw=.7)); a.add_patch(Rectangle((-1.9,10+d),3.8,2,fc='#8c939a',ec=INK,zorder=4,lw=.7))
        if i==2: a.annotate('',(3.8,6.6),(3.8,11),arrowprops=dict(arrowstyle='-|>',lw=1.6))
    if i==0: a.text(-9,6.5,'P4, face\nde joint\nen haut',fontsize=8.5,color='#3b2a14',va='bottom')
    a.set_title(T[i],fontsize=12,weight='bold'); a.text(0,-1.1,S[i],ha='center',va='top',fontsize=10); a.set_xlim(-10,10); a.set_ylim(-4.6,15.2); a.set_aspect('equal'); a.axis('off')
f.tight_layout(w_pad=.4); save(f,'5-inserts')
# 6. assemblage final
f,ax=plt.subplots(figsize=(9,9.4))
bas=plate_out.difference(B); bas=bas.intersection(box(0,0,C-13.5,130)).union(bas.intersection(box(C+13.5,0,300,130))); bas=[g for g in getattr(bas,'geoms',[bas]) if g.area>60]
solid(ax,ext,0,3,C3,0); solid(ax,ringB,3,9,C6,1,holes=D_VIS+.6)
for g in bas: ax.add_patch(pp(g,iso(12),fc=JNT,ec='none',zorder=2.5))
solid(ax,B.buffer(-1.5),95,3,MOU,4); solid(ax,pcb,135,2,PCBC,6); solid(ax,plate,172,2,PLQ,8); solid(ax,ringA,222,6,C6,10); solid(ax,top,228,3,C3,12)
for i,(z,n,l) in enumerate([(6,'1','Bac, avec 8 joints de 3 mm\n(rose) sous les languettes'),(96,'2','Mousse de fond 3 mm'),(136,'3','PCB (composants dessous)'),(173,'4','Plaque + switches, clipsés\ndans le PCB'),(228,'5','Cadre, avec 8 joints\nsur sa face de dessous')]):
    y=iso(z)((0,60))[1]; ax.add_patch(Circle((345,y),7,fc=ACC,ec='none')); ax.text(345,y,n,color='white',weight='bold',ha='center',va='center',fontsize=11); ax.text(357,y,l,va='center',fontsize=10)
for s in(screws[6],screws[7],screws[8]):
    x,y=iso(0)(s); ax.annotate('',(x,y-6),(x,y-30),arrowprops=dict(arrowstyle='-|>',color=INK,lw=1.6))
ax.text(iso(0)((145,0))[0]+92,-22,'9 vis M2 × 16 par dessous',fontsize=10.5,va='center')
ax.set_xlim(-6,478); ax.set_ylim(-34,298); ax.set_aspect('equal'); ax.axis('off'); save(f,'6-assemblage')

# 7. precision
f,axs=plt.subplots(2,2,figsize=(12,8)); axs=axs.ravel()
G='#1b7a4b'; BL='#1d5fa8'
def b7(a,t,x,y): a.set_title(t,fontsize=11.5,weight='bold',loc='left'); a.set_xlim(*x); a.set_ylim(*y); a.set_aspect('equal'); a.axis('off')
a=axs[0]; b7(a,'1. Tracer par points, jamais au rapporteur',(-20,310),(-22,160))
a.add_patch(Rectangle((-5,-4.5),300,127,fc=C3,ec=EDGE)); a.plot([-12,302],[H,H],color=ACC,lw=2.4); a.plot([C,C],[-4,H],'-.',color=ACC)
a.add_patch(pp(ext,fc='none',ec=INK,lw=1.2))
for x,y in EXT:
    for s in(-1,1): a.plot(*xy(s*x,y),'o',color=INK,ms=5)
q=xy(-145,97.7); a.annotate('',(q[0],q[1]),(C,q[1]),arrowprops=dict(arrowstyle='<->',color=BL)); a.text(75,q[1]+5,'x = 145',color=BL,ha='center',fontsize=10)
a.annotate('',(q[0]+4,q[1]),(q[0]+4,H),arrowprops=dict(arrowstyle='<->',color=BL)); a.text(q[0]+22,82,'y = 97,7',color=BL,fontsize=10)
a.text(C,H+6,'bord d’usine = bord arrière, seule référence',ha='center',color=ACC,fontsize=10); a.text(C,-17,'Relie les points à la règle : les angles sont justes d’office',ha='center',fontsize=10)
a=axs[1]; b7(a,'2. Scier à 1 mm du trait, finir contre une butée',(-4,64),(-9,29))
a.add_patch(Rectangle((0,0),34,6,fc=C6,ec=EDGE)); a.add_patch(Rectangle((34,0),4,6,fc='#f3e6cf',ec='.5',hatch='///',lw=.6)); a.add_patch(Rectangle((8,6),26,6,fc='#cfd8e3',ec=INK)); a.text(21,9,'butée droite',ha='center',va='center',fontsize=9.5); a.text(17,3,'pièce',ha='center',va='center',fontsize=9.5)
a.add_patch(Rectangle((38,-3),9,17,fc='#8c939a',ec=INK)); a.plot([38,38],[-3,14],color=ACC,lw=3); a.text(42.5,5.5,'cale\nà\nponcer',ha='center',va='center',fontsize=8.5,color='white')
a.annotate('',(48,17),(38.5,17),arrowprops=dict(arrowstyle='<-',lw=1.6)); a.plot([34,34],[-3,16],'--',color=G,lw=1.4); a.text(34,17.5,'trait final',ha='center',color=G,fontsize=10)
a.text(36,-6,'à poncer : 1 mm',ha='center',fontsize=9.5); a.text(3,20,'Butée collée au double face,\npile sur le trait. La cale\ns’arrête quand elle la touche.',fontsize=10,va='bottom')
a=axs[2]; b7(a,'3. Un seul gabarit d’angle : 10°',(-20,230),(-30,75))
a.add_patch(MP([(0,0),(200,0),(200,35.3)],fc=C3,ec=EDGE,lw=1.2)); dimc=dict(arrowstyle='<->',color=BL)
a.annotate('',(0,-7),(200,-7),arrowprops=dimc); a.text(100,-14,'200 mm',ha='center',color=BL,fontsize=10,va='center'); a.annotate('',(207,0),(207,35.3),arrowprops=dimc); a.text(210,17,'35,3',color=BL,fontsize=10,va='center'); a.text(48,3.6,'10°',color=G,weight='bold',fontsize=11,va='center')
a.text(0,50,'Il contrôle tous les biais à 10° : côtés, avant et presque\ntoutes les arêtes des fenêtres. Trace-le par ses cotes.',fontsize=10)
a=axs[3]; b7(a,'4. Contrôler avec la vraie plaque et une carte bancaire',(-14,304),(-26,150))
a.add_patch(pp(ringA,fc=C6,ec=EDGE)); a.add_patch(pp(plate,fc=PLQ,ec=INK,lw=.5))
for x,y,w,h in((269.5,72,3,26),): a.add_patch(Rectangle((x,y),w,h,fc='#f2c230',ec=INK,lw=.8,zorder=5))
a.text(C,H+8,'jaune : carte bancaire (0,76 mm), côté opposé à la poussée',ha='center',fontsize=10); a.text(C,-19,'Elle passe dans les 4 sens : P4 est bonne. Elle coince : ponce là.',ha='center',fontsize=10)
a.annotate('',(112,64),(178,64),zorder=9,arrowprops=dict(arrowstyle='simple,head_width=1.6,head_length=1.4,tail_width=.6',fc=ACC,ec='white',lw=1));
f.tight_layout(h_pad=1.5); save(f,'7-precision')
