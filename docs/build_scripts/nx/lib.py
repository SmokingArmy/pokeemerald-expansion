import numpy as np, math
from PIL import Image, ImageDraw
from shapely.geometry import Polygon, Point, LineString, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity as AF
# palette: index -> colour
PAL=[(255,255,255),(14,10,28),(31,27,56),(52,46,92),(84,76,140),(140,130,196),(200,192,236),(255,255,255),(62,22,124),(122,44,206),(182,96,255),(255,92,196),(255,186,240),(44,66,200),(92,214,255),(255,218,96)]
BODY=(2,3,4,5);GAL=(8,9,10,12);SIL=(5,6,7,7);NEB=(13,9,10,12)
def cr(P,closed=True,n=14):
    P=np.array(P,float);N=len(P);o=[]
    for i in range(N if closed else N-1):
        g=(lambda k:P[k%N]) if closed else (lambda k:P[min(max(k,0),N-1)])
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(P[-1])
    return np.array(o)
def blob(P):return Polygon(cr(P)).buffer(0)
def poly(P):   # corners stay sharp; points given as (x,y) or (x,y,1) for smooth
    return Polygon([p[:2] for p in P]).buffer(0)
def bez(d):    # small svg path: M L C Z
    import re
    t=re.findall(r'[MLCZ]|-?[\d.]+',d);i=0;o=[];cur=None
    while i<len(t):
        c=t[i] if t[i] in 'MLCZ' else c
        if t[i] in 'MLCZ':i+=1
        if c=='Z':break
        if c in 'ML':cur=(float(t[i]),float(t[i+1]));i+=2;o.append(cur);c='L' if c=='M' else c
        else:
            p=[cur]+[(float(t[i+2*k]),float(t[i+2*k+1])) for k in range(3)];i+=6
            for s in np.linspace(0,1,22)[1:]:o.append(tuple((1-s)**3*np.array(p[0])+3*(1-s)**2*s*np.array(p[1])+3*(1-s)*s*s*np.array(p[2])+s**3*np.array(p[3])))
            cur=p[3]
    return Polygon(o).buffer(0)
def limb(P):   # (x,y,r) along a smooth line
    Q=cr(P,False,16);return unary_union([MultiPolygon([Point(a[:2]).buffer(max(a[2],.5)),Point(b[:2]).buffer(max(b[2],.5))]).convex_hull for a,b in zip(Q[:-1],Q[1:])])
def ell(x,y,rx,ry,rot=0):return AF.rotate(AF.scale(Point(x,y).buffer(1,64),rx,ry),rot)
def ringp(x,y,rx,ry,t,rot=0):return ell(x,y,rx,ry,rot).difference(ell(x,y,rx-t,ry-t,rot))
def star(x,y,r,k=.28,n=4,rot=0):
    return Polygon([(x+(r if i%2==0 else r*k)*math.sin(math.pi*i/n+rot),y-(r if i%2==0 else r*k)*math.cos(math.pi*i/n+rot)) for i in range(2*n)])
class Art:
    def __init__(s,ow=9):s.L=[];s.ow=ow
    def raw(s,g,c):
        if not g.is_empty:s.L.append((g,c))
    def line(s,g,w=None,c=1):s.raw(g.buffer(s.ow if w is None else w),c)
    def part(s,g,ramp,d=16,hi=.55,lx=-.6,ly=-.8,ow=None,mid=None):
        """outline, base, shadow on the far side, light on the near side"""
        s.line(g,ow);s.raw(g,ramp[1])
        s.raw(g.difference(AF.translate(g,lx*d,ly*d)),ramp[0])
        h=g.buffer(-d*.28);h=h.difference(AF.translate(h,-lx*d*hi*1.5,-ly*d*hi*1.5));s.raw(h,ramp[2])
        return g
    def draw(s,W,H,sc,ox=0,oy=0):
        I=Image.new('L',(W,H),0);D=ImageDraw.Draw(I)
        for g,c in s.L:
            for p in getattr(g,'geoms',[g]):
                if p.geom_type!='Polygon' or p.is_empty:continue
                f=lambda r:[((x+ox)*sc,(y+oy)*sc) for x,y in r.coords]
                if p.interiors:
                    M=Image.new('1',(W,H),0);m=ImageDraw.Draw(M);m.polygon(f(p.exterior),fill=1)
                    for q in p.interiors:m.polygon(f(q),fill=0)
                    I.paste(c,(0,0),M)
                else:D.polygon(f(p.exterior),fill=c)
        return np.array(I)
def smooth(a,ss,pal=PAL):   # antialiased picture
    im=Image.fromarray(np.array(pal,np.uint8)[a]);return im.resize((a.shape[1]//ss,a.shape[0]//ss),Image.LANCZOS)
def pixel(a,k,wt={}):       # majority vote per pixel
    h,w=a.shape[0]//k,a.shape[1]//k;b=a[:h*k,:w*k].reshape(h,k,w,k).transpose(0,2,1,3).reshape(h,w,-1)
    c=np.stack([(b==v).sum(2)*wt.get(v,1.) for v in range(16)],2);return c.argmax(2).astype(np.uint8)
