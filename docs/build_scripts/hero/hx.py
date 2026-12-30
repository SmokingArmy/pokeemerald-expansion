from PIL import Image,ImageDraw
import numpy as np
PAL=[(0,255,0),(16,0,0),(40,32,48),(72,48,64),(104,72,88),(144,104,120),(40,48,60),(60,72,88),(88,100,114),(24,88,112),(16,136,152),(40,208,224),(184,120,80),(216,160,120),(248,208,184),(240,240,248)]
OUT,H1,H2,H3,H4,C1,C2,C3,T1,T2,T3,S0,S1,S2,W=range(1,16)
def poly(pts,w=64,h=64,t=112):
    SS=8;im=Image.new('L',(w*SS,h*SS));ImageDraw.Draw(im).polygon([((x+.5)*SS,(y+.5)*SS) for x,y in pts],fill=255)
    return np.array(im).reshape(h,SS,w,SS).mean((1,3))>=t
def bez(p,c,q,n=16):
    return [((1-t)**2*p[0]+2*t*(1-t)*c[0]+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*c[1]+t*t*q[1]) for t in np.linspace(0,1,n)]
def sh(m,dx,dy):
    r=np.zeros_like(m);H,Wd=m.shape
    r[max(0,dy):H+min(0,dy),max(0,dx):Wd+min(0,dx)]=m[max(0,-dy):H+min(0,-dy),max(0,-dx):Wd+min(0,-dx)];return r
def edge(m):return m&~(sh(m,1,0)&sh(m,-1,0)&sh(m,0,1)&sh(m,0,-1))
def show(gs,p,z=9,pal=PAL,bg=(120,150,170)):
    n=len(gs);W_=Image.new('RGB',(64*z*n+10*(n-1),64*z),(255,255,255));q=np.array([bg]+list(pal[1:]),np.uint8)
    for i,g in enumerate(gs):W_.paste(Image.fromarray(q[g]).resize((g.shape[1]*z,g.shape[0]*z),0),(i*(64*z+10),0))
    W_.save(p)
