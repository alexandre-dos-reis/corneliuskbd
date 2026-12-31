import ezdxf, matplotlib; matplotlib.use('Agg')
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.pyplot as plt
from parts import *
def rings(g):
    for p in getattr(g,'geoms',[g]):
        yield p.exterior
        yield from p.interiors
for c,n,t,g,d in PARTS+[('P6','Cale',6,affinity.translate(cale,-(Xc-90),-99),None),('P7','Cale',3,affinity.translate(cale,-(Xc-90),-99),None)]:
    doc=ezdxf.new('R2010'); doc.units=4; m=doc.modelspace(); doc.layers.add('DECOUPE',color=1)
    for r in rings(g): m.add_lwpolyline(list(r.coords)[:-1],close=True,dxfattribs={'layer':'DECOUPE'})
    if d:
        for s in screws: m.add_circle(s,d/2,dxfattribs={'layer':'DECOUPE'})
    doc.saveas(f'out/dxf/{c}-mdf-{t}mm.dxf'); print(c,g.geom_type,g.is_valid,len(list(rings(g))),round(g.area/100),'cm2')
def draw(ax,c,n,t,g,d):
    for r in rings(g): ax.plot(*r.xy,'k-',lw=.6)
    if c=='P1':
        ax.plot(*cale.exterior.xy,'--',color='.5',lw=.5); ax.text(Xc,104.5,'cale P6 + P7 (dessous)',ha='center',fontsize=7,color='.4')
        for p in pads: ax.add_patch(plt.Circle(p,4,fill=False,ls='--',ec='.5',lw=.5))
    for x,y in screws:
        if c=='P5': break
        ax.add_patch(plt.Circle((x,y),D_VIS/2,fill=False,lw=.5))
        if c=='P4': ax.add_patch(plt.Circle((x,y),D_INS/2,fill=False,lw=.5,ls=':'))
        ax.plot([x-3.2,x+3.2],[y,y],'k-',lw=.25); ax.plot([x,x],[y-3.2,y+3.2],'k-',lw=.25)
def page(pdf,w,h,x0,y0,part,sub='',joint=None):
    c,n,t,g,d=part
    f=plt.figure(figsize=(w/25.4,h/25.4)); ax=f.add_axes([0,0,1,1]); ax.set_xlim(x0,x0+w); ax.set_ylim(y0,y0+h); ax.axis('off')
    draw(ax,*part)
    ax.plot([C,C],[-3,126],'-.',color='.6',lw=.35)
    tx=x0+15; ty=y0+h-14
    ax.text(tx,ty,f'{c} · {n} · MDF {t} mm · vue de dessus, arrière (USB) en haut {sub}',fontsize=11,weight='bold')
    note={'P4':'Perce Ø 2,4, puis agrandis au diamètre conseillé pour ton insert (Ø 3,2 en pointillé).','P5':'Pas de trous dans cette pièce.'}.get(c,'9 trous Ø 2,4.')
    ax.text(tx,ty-7,'Échelle 1:1. Imprime à 100 %, sans ajustement à la page. '+note,fontsize=8)
    ry=y0+14
    ax.plot([tx,tx+100],[ry,ry],'k-',lw=.8)
    for i in range(0,101,10): ax.plot([tx+i]*2,[ry,ry+(4 if i%50==0 else 2)],'k-',lw=.6)
    ax.text(tx+103,ry-1,'Cette règle doit mesurer 100 mm',fontsize=8)
    if joint is not None:
        ax.plot([joint]*2,[-6,128],'-.',color='.45',lw=.4)
        for yy in(-4,126): ax.plot([joint-4,joint+4],[yy]*2,'k-',lw=.4)
        ax.text(joint+1,-9,'ligne de raccord : coupe une feuille ici et superpose les croix',fontsize=6.5,color='.3',ha='center')
    pdf.savefig(f); plt.close(f)
with PdfPages('out/gabarits-A3.pdf') as p:
    for q in PARTS: page(p,420,297,-65,-80,q)
with PdfPages('out/gabarits-A4.pdf') as p:
    for q in PARTS:
        page(p,297,210,-14,-40,q,'(1/2, gauche)',150)
        page(p,297,210,8,-40,q,'(2/2, droite)',150)
