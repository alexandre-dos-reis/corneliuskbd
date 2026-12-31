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
