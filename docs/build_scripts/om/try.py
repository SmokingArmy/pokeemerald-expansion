import numpy as np
from PIL import Image
R='/home/claude/repo/graphics/pokemon/omnexion/'
rp=lambda p:[tuple(map(int,l.split())) for l in open(p).read().replace('\r','').split('\n')[3:19]]
BP=np.array(rp(R+'normal.pal'),float);OP=np.array(rp(R+'overworld_normal.pal'),float)
f=np.array(Image.open(R+'anim_front.png'))[:64]&15;o=np.array(Image.open(R+'overworld.png'))&15
# battle index -> overworld index by role
MAP={0:0,1:1,2:2,3:2,4:4,5:5,6:6,7:7,8:13,9:8,10:9,11:10,12:11,13:14,14:15,15:12}
g=np.vectorize(MAP.get)(f)
def shr(a,sx,sy,W):
    H,Wd=a.shape;h,w=int(round(H*sy)),int(round(Wd*sx));r=np.zeros((h,w),int)
    for y in range(h):
        for x in range(w):
            c={};y0,y1,x0,x1=y/sy,(y+1)/sy,x/sx,(x+1)/sx
            for Y in range(int(y0),min(H,int(np.ceil(y1-1e-9)))):
                for X in range(int(x0),min(Wd,int(np.ceil(x1-1e-9)))):
                    k=(min(y1,Y+1)-max(y0,Y))*(min(x1,X+1)-max(x0,X));v=a[Y,X];c[v]=c.get(v,0)+k*W.get(v,1)
            r[y,x]=max(c,key=c.get)
    return r
def outline(r):
    p=np.pad(r,1);o=p.copy();n=((np.roll(p,1,0)>0)|(np.roll(p,-1,0)>0)|(np.roll(p,1,1)>0)|(np.roll(p,-1,1)>0));o[(p==0)&n]=1;return o
C=[]
for s,wt in((.62,{0:.9,1:.5,11:1.6,12:1.3,15:1.3}),(.66,{0:.9,1:.5,11:1.6,12:1.3,15:1.3}),(.7,{0:.9,1:.5,11:1.6,12:1.3,15:1.3})):
    r=shr(g,s,s,wt);C.append(outline(r))
W=Image.new('RGB',(1500,900),(120,176,120))
def put(a,x,y,z):
    ys,xs=np.where(a>0);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];im=OP.astype(np.uint8)[a];s=(a.shape[1]*z,a.shape[0]*z);W.paste(Image.fromarray(im).resize(s,0),(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize(s,0));print(a.shape[::-1])
for i,c in enumerate(C):put(c,10+i*480,10,9);put(c,10+i*200,500,3)
put(o[:,384:448],700,500,3);put(g,900,500,5)
W.save('/tmp/fr/try.png');np.save('/home/claude/w/om/side62.npy',C[0])
