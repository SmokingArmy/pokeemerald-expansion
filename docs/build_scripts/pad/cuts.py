import sys;sys.path[:0]=['/home/claude/w/ship','/home/claude/w']
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from board import B
P1,P2,P6=B[4:508,4:508],B[4:508,516:1020],B[516:1020,1028:1532]
K=504/240
def res(P,x0,y0,x1,y1,s=1.):                       # box given at 240 scale; s enlarges
    a=Image.fromarray(P.astype(np.uint8)).crop(tuple(int(round(v*K)) for v in(x0,y0,x1,y1)));return np.array(a.resize((round((x1-x0)*s),round((y1-y0)*s)),Image.BOX)).astype(float)
def flood(a,thr,seeds=None,grow=0):                # everything the outside can reach without crossing the dark outline
    dark=a.max(2)<thr;free=~dark;l,n=nd.label(free);h,w=dark.shape;e=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);e.discard(0);return ~np.isin(l,list(e))
def rgba(a,m):return np.dstack([a,m*255.]).clip(0,255).astype(np.uint8)
def mir(a):return a[:,::-1]
def show(items,fn,k=4,W=1500):
    I=Image.new('RGB',(W,1200),(200,60,160));x=y=mh=0
    for a in items:
        q=Image.fromarray(a.astype(np.uint8));q=q.resize((q.width*k,q.height*k),0)
        if x+q.width>W:x=0;y+=mh+6;mh=0
        I.paste(q,(x,y),q if q.mode=='RGBA' else None);x+=q.width+6;mh=max(mh,q.height)
    I.crop((0,0,W,y+mh)).save(fn)
if __name__=='__main__':
    for n,(x,y) in dict(floor=(45,190),floor2=(25,115),pad=(70,140),padline=(134,165),wall=(60,3),dark=(20,230),step=(110,215)).items():
        q=res(P1,x,y,x+14,y+8).astype(int);print(n);print('\n'.join(' '.join('%02x%02x%02x'%tuple(v) for v in r) for r in q[:5]))
    show([res(P1,62,38,206,158),res(P2,58,32,192,130,134/123),res(P1,0,12,48,106),res(P1,38,12,78,56),res(P1,0,136,32,200),res(P1,188,30,240,60),res(P1,218,70,240,112),res(P1,62,70,78,94),res(P1,15,195,95,240),res(P1,108,183,156,215)],'/tmp/fr/cut.png')
