"""15 colours, all taken from the owner's sheet: 1 line, 2-4 hair, 5 red, 6-8 hoodie, 9-11 trim, 12-14 skin, 15 white"""
import pickle,numpy as np,sys
from PIL import Image
from scipy import ndimage as nd
from grid import BG
O=pickle.load(open('raw.pkl','rb'));ch='.#abcRjklxyz123W'
def lab(c):
    c=np.asarray(c,float)/255;c=np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92);x=c@np.array([[.4124,.2126,.0193],[.3576,.7152,.1192],[.1805,.0722,.9505]])/np.array([.9505,1,1.089]);f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
allp=np.concatenate([o.reshape(-1,3) for o in O]);L=lab(allp);ab=np.hypot(L[:,1],L[:,2])
def km(m,k,seed=0):
    r=np.random.RandomState(seed);x=allp[m];c=np.percentile(x,np.linspace(8,92,k),axis=0)
    for _ in range(40):a=((x[:,None]-c[None])**2).sum(2).argmin(1);c=np.array([x[a==i].mean(0) if (a==i).any() else c[i] for i in range(k)])
    return c[np.argsort(c.sum(1))]
bgm=np.abs(allp-BG).sum(1)<70;gray=~bgm&(ab<16)&(L[:,0]>14)&(L[:,0]<58);cy=~bgm&(L[:,2]<-14)&(L[:,1]<2);pk=~bgm&(L[:,1]>30)&(L[:,2]<12);sk=~bgm&(L[:,2]>22)&(L[:,0]>40)
Gc,Cc,Pc,Sc=km(gray,3),km(cy,3),km(pk,3),km(sk,3);print(Gc.round(),Cc.round(),Pc.round(),Sc.round())
sn=lambda c:tuple(int(min(31,round(v/8.226)))*8 for v in c)
BOY=[(120,168,200),(16,8,16)]+[sn(c) for c in Gc]+[(224,40,40)]+[sn(c) for c in Gc]+[sn(c) for c in Cc]+[sn(c) for c in Sc]+[(240,240,248)]
GIRL=BOY[:9]+[sn(c) for c in Pc]+BOY[12:]
def neck(i,g):return {0:25,1:30,2:30,3:30,4:30,5:28,6:32,7:32,8:32,9:32}[i]
def conv(i,o):
    pal=BOY if i<5 else GIRL;d=((lab(o)[...,None,:]-lab(np.array(pal,float)))**2).sum(-1);d[...,0]=1e9;d[...,6:9]=1e9;g=d.argmin(-1);g[np.abs(o-BG).sum(2)<75]=0
    l,n=nd.label(g>0,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;g[l!=s.argmax()]=0;return g
if __name__=='__main__':
    Q=[conv(i,o) for i,o in enumerate(O)];pickle.dump((Q,BOY,GIRL),open('q.pkl','wb'));s=6;W=Image.new('RGB',(5*66*s,2*68*s),tuple(int(v) for v in BG))
    for i,g in enumerate(Q):
        p=np.array(BOY if i<5 else GIRL,np.uint8);p[0]=BG;im=Image.fromarray(p[g]).resize((g.shape[1]*s,g.shape[0]*s),0);W.paste(im,(i%5*66*s+6,(i//5+1)*68*s-6-im.height))
    W.save('/tmp/fr/q7.png')
    def dump(i,y0,y1,x0,x1):
        g=Q[i];print(i,g.shape);print('    '+''.join(str(x%10) for x in range(x0,x1)));[print('%2d  '%y+''.join(ch[v] for v in g[y,x0:x1])) for y in range(y0,y1)]
    dump(0,12,30,0,35);dump(5,14,34,0,39)
    for i in(1,2,3,4):dump(i,16,34,18,40)
    for i in(6,7,8,9):dump(i,16,36,20,48)
