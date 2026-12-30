import sys;sys.path[:0]=['/home/claude/w/five','/home/claude/w/cubi']
from install5 import *
from ow import *
def icons():
    A,W=pickle.load(open('/home/claude/w/five/art.pkl','rb'));out={}
    for i in range(5):
        F_=frames(i)
        for s in range(3):
            if s==0:o=W[i,s][:,:32];o=o[np.where(o.any(1))[0].min():]
            else:
                q,z=F_[s,0];p=max(z.shape[0]/(24 if s==1 else 26),z.shape[1]/31);o=line(down(q,z,p,i),i,None,True)
            ys,xs=np.where(o);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1];out[i,s]=o
    return out
def write():
    I=icons()
    for i,s,n in ALL:
        k,m=IC[i];t=np.zeros(32,int);nm=list(CAN[i])
        for a,v in m.items():t[nm.index(a)+1]=v
        o=t[I[i,s]];h,w=o.shape;c=np.zeros((64,32),np.uint8);x=(32-w)//2;y=30-h;c[y:y+h,x:x+w]=o
        if i==0:                                       # step: sinks by a pixel at the chest
            hip=int(h*.7);c[32+y+1:32+y+hip,x:x+w]=o[:hip-1];c[32+y+hip:32+y+h,x:x+w]=o[hip:]
        else:c[32+y-1:32+y+h-1,x:x+w]=o
        save(c,IP[k],G+n.lower()+'/icon.png')
write()
W_=Image.new('RGB',(15*70,150),(72,216,248))
for j,(i,s,n) in enumerate(ALL):
    im=Image.open(G+n.lower()+'/icon.png');a=np.array(im);p=np.array(im.getpalette()[:48],np.uint8).reshape(16,3);r=np.zeros((64,32,4),np.uint8);r[...,:3]=p[a];r[...,3]=(a>0)*255;q=Image.fromarray(r).resize((64,128),0);W_.paste(q,(j*70,10),q)
W_.resize((1890,270),0).save('/tmp/fr/icn.png')
