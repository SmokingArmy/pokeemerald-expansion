import sys;sys.path[:0]=['/home/claude/w/rd','/home/claude/w']
from PIL import Image
import numpy as np
from collections import deque,Counter
N=np.array(Image.open('/home/claude/w/cy/neb.png').convert('RGB'));S=np.array(Image.open('/home/claude/w/assets/5589bf25-image.png').convert('RGB'))[36:310,360:502]
cell=lambda x,y,w=1,h=1:N[y*16:(y+h)*16,x*16:(x+w)*16].copy()
G=cell(28,7)
brown={tuple(v) for q in((28,7),(7,14),(7,13),(39,8)) for v in cell(*q).reshape(-1,3)}
isb=lambda a:(a[...,0].astype(int)>a[...,2].astype(int)+30)
def rgba(a,m):return np.dstack([a,np.where(m,255,0).astype(np.uint8)])
def flood(a,ok,seeds):
    h,w=a.shape[:2];s=np.zeros((h,w),bool);q=deque(seeds)
    while q:
        y,x=q.popleft()
        if 0<=y<h and 0<=x<w and not s[y,x] and ok[y,x]:s[y,x]=True;q+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    return s
def border(h,w):return [(y,x) for y in range(h) for x in(0,w-1)]+[(y,x) for y in(0,h-1) for x in range(w)]
def obj(x0,y0,w,h):          # object standing on brown ground: remove ground
    a=N[y0:y0+h,x0:x0+w].copy();ok=np.array([[tuple(v) in brown for v in r] for r in a]);return rgba(a,~flood(a,ok,border(h,w)))
def edge(x,y):               # island rim: remove space outside the blue outline
    a=cell(x,y).astype(int);space=(a[...,2]<112)&~isb(a.astype(np.uint8));out=flood(a,space,border(16,16));return rgba(a.astype(np.uint8),~out)
E={'NW':(29,1),'N':(31,1),'NE':(39,1),'W':(25,5),'E':(44,6),'SW':(3,19),'S':(4,19),'SE':(14,19)}
TREE=obj(544,19,32,40);CRY=None;LAMP=obj(97,160,15,46);SIGN=obj(176,176,16,16);FLO=None;ROCKB=obj(48,144,16,16);ROCKU=obj(240,176,16,16)

def clean(a):      # enclosed specks of the old orange ground -> plant's own dark outline
    b=np.array([[tuple(v[:3]) in brown and v[3]>0 for v in r] for r in a]);a[b]=(40,40,56,255);return a
CRY=clean(obj(640,641,32,32));FLO=clean(obj(352,176,16,16));FLO[:2,:2,3]=0;CRY[:1,:,3]=0
_y,_x=np.where((LAMP[...,3]>0)&(LAMP[...,:3].astype(int).min(2)>=72)&(np.arange(46)[:,None]>30));LAMP[_y,_x,3]=0
GRASS=cell(4,17);yy,xx=np.mgrid[0:16,0:16];GLY=rgba(N[320:336,552:568].copy(),(yy-7.5)**2+(xx-7.5)**2<=60)
sb=lambda a:rgba(a,~(a==np.array([0,24,80])).all(2))
if __name__=='__main__':
    from PIL import ImageDraw
    W=Image.new('RGB',(1300,900),(120,0,120));D=ImageDraw.Draw(W);x=4
    def show(a,x,y,s=5):
        im=Image.fromarray(a).resize((a.shape[1]*s,a.shape[0]*s),0);W.paste(im,(x,y),im if a.shape[2]==4 else None)
    for k,(cx,cy) in E.items():show(edge(cx,cy),x,20);D.text((x,4),k);x+=90
    x=4
    for q in((5,5),(13,5),(29,2),(39,2),(3,18),(14,18),(27,16),(42,17),(43,16),(4,8),(17,10),(34,21),(33,21)):show(edge(*q),x,120);D.text((x,106),str(q));x+=90
    x=4
    for a in(TREE,CRY,LAMP,SIGN,FLO,ROCKB,ROCKU,GRASS,GLY):show(a,x,220);x+=a.shape[1]*5+14
    print('sheet colours',Counter(map(tuple,S[20:].reshape(-1,3))).most_common(24));print('neb dark',Counter(tuple(v) for v in N.reshape(-1,3) if v[2]>v[0]+20).most_common(24))
    show(S[160:192],4,460,4);show(S[80:132],600,460,4);W.save('p.png')
