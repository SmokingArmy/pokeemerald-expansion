from PIL import Image,ImageDraw
import numpy as np
PAL=[(0,255,0),(16,0,0),(40,32,48),(72,48,64),(104,72,88),(48,56,72),(68,76,92),(96,104,116),(24,88,112),(16,136,152),(40,208,224),(120,64,64),(201,146,105),(218,167,129),(248,208,184),(240,240,248)]
OUT,H1,H2,H3,C1,C2,C3,T1,T2,T3,S0,S1,S2,S3,W=range(1,16)
def bez(p,c,q,n=14):
    return [((1-t)**2*p[0]+2*t*(1-t)*c[0]+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*c[1]+t*t*q[1]) for t in np.linspace(0,1,n)]
SS=8
def fill(poly,w=64,h=64):
    im=Image.new('L',(w*SS,h*SS));ImageDraw.Draw(im).polygon([((x+.5)*SS,(y+.5)*SS) for x,y in poly],fill=255)
    a=np.array(im).reshape(h,SS,w,SS).mean((1,3));return a>=112
def sh(m,dx,dy):
    r=np.zeros_like(m);H,Wd=m.shape
    r[max(0,dy):H+min(0,dy),max(0,dx):Wd+min(0,dx)]=m[max(0,-dy):H+min(0,-dy),max(0,-dx):Wd+min(0,-dx)];return r
def lock(g,a,b,tip,ca,cb,cols=(H1,H2,H3),hl=.45):
    """a = upper base, b = lower base, tip; ca/cb curve controls. shade: light along upper edge, dark along lower edge"""
    m=fill(bez(a,ca,tip)+bez(tip,cb,b))
    mid=((a[0]*(1-hl)+b[0]*hl),(a[1]*(1-hl)+b[1]*hl));cm=((ca[0]*(1-hl)+cb[0]*hl),(ca[1]*(1-hl)+cb[1]*hl))
    li=fill(bez(a,ca,tip)+bez(tip,cm,mid))
    lo=m&~sh(m,0,-1)
    g[m]=cols[1];g[li&m]=cols[2];g[lo]=cols[0]
    return m
def hair(g):
    """boy's head, frame-0 coordinates"""
    M=np.zeros(g.shape,bool)
    def L(*a,**k):
        nonlocal M;M|=lock(g,*a,**k)
    # skull mass  (y is +2 so spikes can rise above the old hairline)
    m=fill([(20,11),(26,5),(34,3),(42,7),(46,13),(41,18),(36,19),(35,24),(32,29),(26,29),(21,24),(17,17)]);g[m]=H2;M|=m
    L((23,20),(32,27),(21,31),(20,26),(28,31),hl=.35)
    L((19,16),(29,24),(13,27),(14,21),(23,27))
    L((18,11),(28,20),(8,19),(11,13),(19,21))
    L((22,6),(30,16),(9,9),(14,5),(21,15))
    L((27,5),(34,13),(14,2),(21,1),(24,10))
    L((36,4),(42,10),(46,4),(43,2),(45,8),hl=.4)
    L((31,5),(40,11),(38,0),(35,1),(43,4),hl=.45)
    L((27,6),(36,11),(24,1),(27,1),(36,4),hl=.45)
    return M
if __name__=='__main__':
    F=np.load('mb.npy');f=F[0]
    lut=np.array([0,OUT,H1,C1,C2,C3,T1,T2,T3,T1,T2,T3,S0,S1,S2,S3])
    g=lut[f]
