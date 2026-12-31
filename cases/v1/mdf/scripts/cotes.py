import matplotlib; matplotlib.use('Agg')
from figs_base import *
from matplotlib.backends.backend_pdf import PdfPages
fr=lambda v:(f'{v:.1f}' if round(v*100)%10==0 else f'{v:.2f}').replace('.',',')
def edge_angle(a,b):
    t=(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])))%180
    return min(t,180-t)
def sheet(n,title,sub,geom,col,pts,closed,holes=False,ang=(),extra=None,cols=1):
    f=plt.figure(figsize=(12.6,6.3)); ax=f.add_axes([0,0,.74,.9]); tb=f.add_axes([.75,.0,.25,.86]); tb.axis('off')
    ax.add_patch(pp(geom,fc=col,ec=EDGE,lw=1.1))
    ax.plot([C,C],[-7,H+7],'-.',color=ACC,lw=1); ax.text(C,H+8,'axe : x = 0',ha='center',color=ACC,fontsize=10)
    ax.plot([-4,294],[H,H],color=ACC,lw=2); ax.text(294,H+3,'bord arrière : y = 0',ha='right',color=ACC,fontsize=10)
    if holes:
        for i,(x,y) in enumerate(VIS):
            for s in((-1,1) if x else(1,)): ax.add_patch(Circle(xy(s*x,y),1.6,fc='white',ec=INK,lw=.9))
            X,Y=xy(-x,y); ax.text(X+(3 if x else 4),Y+(0 if x else 0),'ABCDE'[i],fontsize=9.5,weight='bold',color='#1d5fa8',va='center')
    P0=[xy(-x,y) for x,y in pts]; cen=Polygon(P0+([(C,P0[-1][1]),(C,P0[0][1])] if not closed else []))
    for i,p in enumerate(P0):
        # etiquette du cote matiere retiree (interieur) ou dehors
        a=P0[i-1] if (i or closed) else (C,p[1]); b=P0[(i+1)%len(P0)] if (i<len(P0)-1 or closed) else (C,p[1])
        u=np.array(p)-np.array(a);v=np.array(p)-np.array(b); u=u/np.hypot(*u);v=v/np.hypot(*v); w=u+v; w=w/(np.hypot(*w) or 1)
        if n=='cotes-P2-P3' and i==1: w=np.array([.6,1.])
        if n=='cotes-P2-P3' and i==2: w=np.array([1.3,.35])
        if np.hypot(*(u+v))<.05: w=np.array([-u[1],u[0]])
        q=np.array(p)+w*4.4; inside=cen.contains(Point(*q)); want=(n!='cotes-P1')
        if inside!=want: q=np.array(p)-w*4.4
        ax.plot(*p,'o',ms=3.6,color=INK); ax.text(*q,str(i+1),fontsize=9.5,ha='center',va='center',weight='bold',color=INK)
    for (a,b,t,dx,dy) in ang: ax.text((P0[a][0]+P0[b][0])/2+dx,(P0[a][1]+P0[b][1])/2+dy,t,fontsize=10,color='#1b7a4b',weight='bold',ha='center',va='center')
    if extra: extra(ax)
    ax.set_xlim(-16,306); ax.set_ylim(-25,H+18); ax.set_aspect('equal'); ax.axis('off')
    f.text(.012,.955,title,fontsize=15,weight='bold'); f.text(.012,.915,sub,fontsize=10.5,color='.25')
    rows=[(str(i+1),fr(x),fr(y)) for i,(x,y) in enumerate(pts)]+([('ABCDE'[i],fr(x),fr(y)) for i,(x,y) in enumerate(VIS)] if holes else [])
    h=min(.052,.94/(len(rows)+2)); 
    for x,t in((.12,'Point'),(.5,'x'),(.82,'y')): tb.text(x,.985,t,weight='bold',fontsize=10.5,ha='center',transform=tb.transAxes)
    tb.plot([.02,.95],[.965,.965],color=INK,lw=1,transform=tb.transAxes)
    for i,r in enumerate(rows):
        y=.945-i*h
        for x,t in zip((.12,.5,.82),r): tb.text(x,y,t,fontsize=10,ha='center',va='center',weight='bold' if x==.12 else 'normal',color='#1d5fa8' if r[0].isalpha() else INK,transform=tb.transAxes)
    f.savefig(f'out/{n}.png',dpi=170,facecolor='white'); pdf.savefig(f); plt.close(f)
def dm(ax,a,b,t,off=2.5,v=False,c=INK):
    ax.annotate('',a,b,arrowprops=dict(arrowstyle='<->',lw=.8,color=c,shrinkA=0,shrinkB=0)); ax.text((a[0]+b[0])/2-(3 if v else 0),(a[1]+b[1])/2+(0 if v else off),t,fontsize=9.5,ha='right' if v else 'center',va='center',color=c)
def e1(ax):
    a,b=xy(127.8,0),xy(-145,97.7); 
    ax.annotate('',a,b,arrowprops=dict(arrowstyle='<->',lw=.9,color='#7a4fa3',ls='--')); ax.text(205,96,f'diagonale de contrôle\n{fr(round(math.dist(a,b),1))} (égale à l’autre)',fontsize=9.5,color='#7a4fa3',ha='center',va='center',bbox=dict(fc=C3,ec='none',pad=1))
    dm(ax,xy(-127.8,-13),xy(127.8,-13),'255,6'); dm(ax,xy(-145,122.5+16),xy(145,122.5+16),'290',off=-3.8); dm(ax,xy(-25.3,122.5+5),xy(25.3,122.5+5),'50,6',off=-3.5)
S='Dans chaque pièce, x se mesure depuis l’axe et y depuis le bord arrière, en mm. Points numérotés à gauche ; à droite, mêmes cotes en miroir.'
with PdfPages('out/plans-cotes.pdf') as pdf:
    sheet('cotes-P1','P1 · Contour extérieur (commun à P1 à P5) et trous',S,ext,C3,EXT,False,True,[(0,1,'10°',12,18),(1,2,'31°',9,6),(2,3,'10°',22,6)],e1)
    sheet('cotes-P2-P3','P2 et P3 · Intérieur du bac',S+' Contour : voir P1.',ringB,C6,BAC,False,True,[(0,1,'10°',9,0),(2,3,'10°',2,7)],
          lambda ax:(dm(ax,xy(-6.5,17),xy(6.5,17),''),ax.text(*xy(0,23),'13 (USB)',ha='center',va='center',fontsize=9.5,bbox=dict(fc='white',ec='none',pad=1))))
    sheet('cotes-P4','P4 · Intérieur du cadre',S+' Contour : voir P1.',ringA,C6,CAD,False,True,[(8,9,'10°',9,0),(11,12,'10°',4,14),(15,16,'10°',4,14)])
    sheet('cotes-P5','P5 · Fenêtres',S+' Contour : voir P1.',top,C3,FEN,True,False,[(22,0,'10°',8,0),(9,10,'10°',-8,0),(12,13,'40°',-6,-1) if False else (11,12,'40°',-7,-5),(13,14,'40°',-8,-6),(14,15,'25°',2,8)])
