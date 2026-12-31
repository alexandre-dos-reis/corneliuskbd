# Gabarits A4 a assembler : 2 feuilles par piece, raccord a x = 165 mm, languette de collage de 15 mm
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Polygon as MP, Rectangle, Circle
from parts import *
plt.rcParams['font.family']='Inter'
J,TAB=165,15; YB,YT=-9,133; RED='#b3401f'
def rings(g):
    for p in getattr(g,'geoms',[g]):
        yield p.exterior; yield from p.interiors
def newpage(x0,y0,w=297,h=210):
    f=plt.figure(figsize=(w/25.4,h/25.4)); a=f.add_axes([0,0,1,1]); a.set_xlim(x0,x0+w); a.set_ylim(y0,y0+h); a.axis('off'); return f,a
def rules(a,x,y):
    a.plot([x,x+100],[y,y],'k-',lw=.8); a.plot([x,x],[y,y+50],'k-',lw=.8)
    for i in range(0,101,10): a.plot([x+i]*2,[y,y+(3.5 if i%50==0 else 2)],'k-',lw=.6)
    for i in range(0,51,10): a.plot([x,x+(3.5 if i%50==0 else 2)],[y+i]*2,'k-',lw=.6)
    a.text(x+50,y+6,'100 mm exactement',fontsize=8,ha='center'); a.text(x+5.5,y+42,'50 mm',fontsize=8,va='center')
def mark(a,x,y,s):
    # demi-losange : les deux moities forment un losange une fois raccordees
    a.add_patch(MP([(x,y-3),(x,y+3),(x+3*s,y)],fc='k',ec='none'))
def content(a,part,clip):
    c,n,t,g,d=part; art=[]
    for r in rings(g): art+=a.plot(*r.xy,'k-',lw=.6)
    art+=a.plot([C,C],[-5,128],'-.',color='.45',lw=.4)
    if c=='P1':
        art+=a.plot(*cale.exterior.xy,'--',color='.5',lw=.5); art.append(a.text(70,106,'cale P6 + P7 (dessous)',fontsize=7,color='.4',va='center'))
        for p in pads: art.append(a.add_patch(Circle(p,4,fill=False,ls='--',ec='.5',lw=.5)))
    if c!='P5':
        for x,y in screws:
            art.append(a.add_patch(Circle((x,y),D_VIS/2,fill=False,lw=.5)))
            if c=='P4': art.append(a.add_patch(Circle((x,y),D_INS/2,fill=False,lw=.5,ls=':')))
            art+=a.plot([x-3,x+3],[y,y],'k-',lw=.25); art+=a.plot([x,x],[y-3,y+3],'k-',lw=.25)
    if c in('P2','P3'): art.append(a.text(C,107,'USB',fontsize=7,ha='center',color='.4'))
    for x in(45,245):   # controle apres collage : 200 mm entre les deux croix
        art+=a.plot([x-3,x+3],[128.5]*2,color=RED,lw=1); art+=a.plot([x]*2,[125.5,131.5],color=RED,lw=1)
    if clip:
        r=Rectangle((clip[0],YB),clip[1]-clip[0],YT-YB,transform=a.transData)
        for q in art: q.set_clip_path(r); q.set_clip_on(True)
def left(pdf,i,part):
    c,n,t,g,d=part; f,a=newpage(-22,-52); a.add_patch(Rectangle((J,YB),TAB,YT-YB,fc='#eee',ec='.6',lw=.5,hatch='///',zorder=0))
    content(a,part,(-10,J+TAB)); a.plot([J,J],[YB,YT],color=RED,lw=1.3)
    for y in(0,62,124): mark(a,J,y,-1)
    a.text(J+TAB/2,45,'languette : encolle ici, la feuille D se pose dessus',rotation=90,ha='center',va='center',fontsize=8,bbox=dict(fc='white',ec='none',pad=1.5))
    a.text(J+TAB+6,100,f'{c}-G',fontsize=34,weight='bold'); a.text(J+TAB+6,90,'feuille gauche',fontsize=11); a.text(J+TAB+6,82,f'{n} · MDF {t} mm',fontsize=9.5)
    a.text(J+TAB+6,72,'Vue de dessus.\nArrière (USB) en haut.',fontsize=9,va='top'); a.text(J+TAB+6,55,{'P4':'Perce Ø 2,4 puis agrandis\nau diamètre de ton insert\n(Ø 3,2 en pointillé).','P5':'Aucun trou dans cette pièce.'}.get(c,'9 trous Ø 2,4.'),fontsize=9,va='top')
    a.text(0,140,'Imprime à 100 %, sans ajuster à la page',fontsize=8.5); rules(a,-10,-40); a.text(100,-34,'Ne coupe pas la languette grise.',fontsize=9)
    pdf.savefig(f); plt.close(f)
def right(pdf,i,part):
    c,n,t,g,d=part; x0=J-125; f,a=newpage(x0,-52)
    content(a,part,(J,300)); a.plot([J,J],[YB,YT],color=RED,lw=1.3)
    for y in(0,62,124): mark(a,J,y,1)
    a.text(J-4,62,'coupe sur la ligne rouge, puis pose ce bord sur celle de la feuille G',rotation=90,ha='center',va='center',fontsize=8,color=RED)
    a.text(x0+15,100,f'{c}-D',fontsize=34,weight='bold'); a.text(x0+15,90,'feuille droite',fontsize=11); a.text(x0+15,82,f'{n} · MDF {t} mm',fontsize=9.5)
    a.text(x0+15,72,'Après collage, vérifie :\n· 200 mm entre les deux\n  croix rouges du haut'+'\n· 290 mm entre les deux\n  pointes des côtés',fontsize=9,va='top')
    a.text(J,140,'Imprime à 100 %, sans ajuster à la page',fontsize=8.5); rules(a,x0+15,-40)
    pdf.savefig(f); plt.close(f)
def cover(pdf):
    f,a=newpage(0,0); a.text(15,190,'Gabarits A4 à assembler · Cornelius en MDF',fontsize=17,weight='bold')
    a.text(15,181,'10 feuilles : une gauche (G) et une droite (D) pour chacune des pièces P1 à P5. Papier A4, format paysage, échelle 100 %.',fontsize=10)
    T=['1. Coupe la feuille D','2. Encolle la languette de G','3. Pose D sur la ligne rouge']; sc=.27
    from shapely.geometry import box as bx
    for k in range(3):
        ox=15+k*92; oy=122
        a.text(ox,oy+44,T[k],fontsize=11.5,weight='bold'); S=lambda g,dx=0:affinity.translate(affinity.scale(g,sc,sc,origin=(0,0)),ox+dx,oy)
        def dr(g,dx=0,**kw):
            for q in getattr(g,'geoms',[g]): a.add_patch(MP(list(S(q,dx).exterior.coords),**kw))
        L=bx(-10,-9,J+TAB,133); R=bx(J,-9,300,133); wh=dict(fc='white',ec='.3',lw=.8)
        if k==0:
            dr(bx(120,-9,300,133),-22,**wh); dr(bx(120,-9,J,133),-22,fc='#ddd',ec='.5',lw=.5,hatch='xx'); dr(ext.intersection(R),-22,fc='#ecd3a8',ec='k',lw=.7)
            x=ox-22+J*sc; a.plot([x,x],[oy-5,oy+39],color=RED,lw=1.8); a.text(x-1,oy-8,'coupe ici',color=RED,fontsize=9,ha='center',va='top')
        else:
            dr(L,0,**wh); dr(ext.intersection(bx(-10,-9,J,133)),0,fc='#ecd3a8',ec='k',lw=.7)
            if k==1: dr(bx(J,-9,J+TAB,133),0,fc='#6fb7d6',ec='.4',lw=.5); a.text(ox+(J+8)*sc,oy-6,'colle',fontsize=9,ha='center',va='top',color='#1d5fa8')
            else: dr(R,0,**wh); dr(ext.intersection(R),0,fc='#ecd3a8',ec='k',lw=.7)
            x=ox+J*sc; a.plot([x,x],[oy-2.4,oy+36],color=RED,lw=1.4)
            for y in(0,62,124):
                a.add_patch(MP([(x,oy+y*sc-1.4),(x,oy+y*sc+1.4),(x-1.4,oy+y*sc)],fc='k'))
                if k==2: a.add_patch(MP([(x,oy+y*sc-1.4),(x,oy+y*sc+1.4),(x+1.4,oy+y*sc)],fc='k'))
    a.text(15,103,'Les trois demi-losanges noirs doivent former des losanges entiers, et les traits de la pièce se prolonger sans décrochement.\nTravaille à plat, une règle métallique posée le long du bord arrière des deux feuilles pour les garder alignées.',fontsize=10,va='top',linespacing=1.5)
    a.text(15,84,'Contrôle avant de coller sur le MDF : 100 mm et 50 mm sur les règles, 200 mm entre les croix rouges, 290 mm de large.\nSi une cote est fausse, réimprime : l’imprimante a mis la page à l’échelle.',fontsize=10,va='top',linespacing=1.5)
    for y,l in((52,'P6 · cale arrière · MDF 6 mm · 180 × 14 mm'),(32,'P7 · cale arrière · MDF 3 mm · 180 × 14 mm')):
        a.add_patch(Rectangle((15,y),180,14,fill=False,lw=.6)); a.text(105,y+7,l,ha='center',va='center',fontsize=9)
    a.text(203,50,'Ces deux pièces tiennent\nsur cette feuille, à l’échelle 1:1.',fontsize=9,va='center',linespacing=1.5)
    pdf.savefig(f); plt.close(f)
with PdfPages('out/gabarits-A4.pdf') as pdf:
    cover(pdf)
    for i,q in enumerate(PARTS): left(pdf,i,q); right(pdf,i,q)
