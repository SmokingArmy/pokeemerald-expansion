from rf import *
from ref import final
from inst import F,png as _png,breathe,canvas
import pickle
SEED=[(12,8,24),(28,26,48),(42,48,84),(52,12,112),(72,92,144),(216,168,232),(250,248,252),(236,72,208),(88,16,176),(136,36,224),(184,88,248),(220,150,250),(232,176,72),(152,96,32),(250,228,136)]
def tr(a):q=np.argwhere(a>0);return a[q.min(0)[0]:q.max(0)[0]+1,q.min(0)[1]:q.max(0)[1]+1],q.min(0)
J=[]                                             # name, my indices, X0, Y0
for (n,(a,b,s)),x in zip(F.items(),(32,98,166)):J.append((n,'f',a,x-a.shape[1]//2,70-a.shape[0]))
for n,x in(('nexspark',32),('luminex',98),('omnexion',166)):
    a,_=tr(git(f'graphics/pokemon/{n}/back.png'));J.append((n,'b',a,x-a.shape[1]//2,142-a.shape[0]))
OW={n:np.array(Image.open('/home/claude/w/sf/his/base_%s.png'%n)) for n in('nexspark','luminex','omnexion')} if os.path.exists('/home/claude/w/sf/his/base_omnexion.png') else {n:np.array(Image.open(R+n+'/overworld.png')) for n in('nexspark','luminex','omnexion')}
if not os.path.exists('/home/claude/w/sf/his/base_omnexion.png'):
    import shutil
    for n in OW:shutil.copy(R+n+'/overworld.png','/home/claude/w/sf/his/base_%s.png'%n)
for (n,i),(x,b) in zip((('nexspark',0),('luminex',0),('omnexion',0),('nexspark',4),('luminex',4),('omnexion',6),('nexspark',2),('luminex',2),('omnexion',3)),((28,198),(66,198),(106,198),(146,198),(186,198),(226,198),(28,252),(66,252),(106,252))):
    a,_=tr(OW[n][:,i*64:i*64+64]);J.append((n,i,a,x-a.shape[1]//2,b-a.shape[0]))
S=[];
for n,k,a,X0,Y0 in J:
    s,p,ox,oy=find(a>0,X0,Y0);c=samp(X0,Y0,*a.shape,p,ox,oy);bad=(np.abs(c-BGC).sum(2)<90)&(a>0);S.append((n,k,a,c,bad))
allc=np.concatenate([c[(a>0)&~b] for n,k,a,c,b in S]);L=lab(allc);C_=lab(SEED)
for _ in range(12):
    l=((L[:,None]-C_[None])**2).sum(2).argmin(1)
    for k in range(15):
        if (l==k).sum()>6:C_[k]=.35*lab([SEED[k]])[0]+.65*np.median(L[l==k],axis=0)
from skimage.color import lab2rgb
NP2=[(120,176,120)]+[tuple(int(v) for v in q) for q in (np.round(lab2rgb(C_.reshape(-1,1,3)).reshape(-1,3)*255/8).clip(0,31)*8).astype(int)]
print(NP2)
SH2=[(120,176,120),(16,8,16),(40,40,48),(64,64,80),(112,0,72),(112,112,136),(240,184,200),(248,248,248),(248,208,88),(168,0,96),(232,16,112),(248,64,112),(248,152,184),(80,216,240),(24,112,136),(176,240,248)]
CP=lab(NP2)[1:]
def quant(a,c,bad):
    o=np.zeros(a.shape,int);m=a>0;o[m]=((lab(c[m])[:,None]-CP[None])**2).sum(2).argmin(1)+1;e=o.copy();h,w=o.shape                       # keep the closed dark edge of the refinement round
    p=np.pad(a,1)
    for y in range(h):
        for x in range(w):
            if not a[y,x]:continue
            out=0 in(p[y,x+1],p[y+2,x+1],p[y+1,x],p[y+1,x+2])
            if out and a[y,x]==1:e[y,x]=o[y,x] if (o[y,x]==4 or (o[y,x]==14 and any(v in(13,15) for v in o[max(0,y-1):y+2,max(0,x-1):x+2].ravel()))) else 1
            elif out and (bad[y,x] or o[y,x] in(3,5)) and a[y,x] in(2,3,4,9,10,11,14):e[y,x]={2:1,3:1,4:4,9:4,10:9,11:9,14:14}[a[y,x]]
            elif bad[y,x]:e[y,x]=15 if a[y,x] in(13,14,15) else 7
    f=e.copy()                                   # single odd dots
    for y in range(1,h-1):
        for x in range(1,w-1):
            q=e[y-1:y+2,x-1:x+2].ravel().tolist();v=q.pop(4)
            if v and v not in q:
                c_=np.bincount(q,minlength=16);k=c_.argmax()
                if k and c_[k]>=5 and v not in(7,8,12):f[y,x]=k
    e=f
    return e
Q={(n,k):(a,quant(a,c,b)) for n,k,a,c,b in S}
def sheet(n):
    A=OW[n];N=A.shape[1]//64;st={'nexspark':{0:0,1:0,2:2,3:2,4:4,5:4},'luminex':{0:0,1:0,2:2,3:2,4:4,5:4},'omnexion':{0:0,1:0,2:0,3:3,4:3,5:3,6:6,7:6,8:6}}[n];out={}
    for i,s in st.items():
        f=A[:,i*64:i*64+64];b=A[:,s*64:s*64+64];a,o=tr(b);new=np.zeros((64,64),int);new[o[0]:o[0]+a.shape[0],o[1]:o[1]+a.shape[1]]=Q[(n,s)][1]
        if i==s:out[i]=new;continue
        mp={v:np.bincount(new[(b==v)],minlength=16).argmax() for v in np.unique(b) if v};mp[0]=0;best=None
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                k=(np.roll(np.roll(b,dy,0),dx,1)==f)[(f>0)].sum()
                if best is None or k>best[0]:best=(k,dy,dx)
        _,dy,dx=best;B=np.roll(np.roll(b,dy,0),dx,1);NN=np.roll(np.roll(new,dy,0),dx,1)
        out[i]=np.where((B==f)&(f>0),NN,np.vectorize(lambda v:mp.get(v,v))(f))
    L_=[out[i] for i in sorted(out)]
    if n=='omnexion':
        L_+=[q[:,::-1] for q in L_[6:9]];L_+=[breathe(L_[i],48) for i in(0,3,6,9)]
    return L_
def png(p,ix):
    im=Image.fromarray(ix.astype(np.uint8),'P');im.putpalette([v for c in NP2 for v in c]+[0]*720);im.save(p,bits=4)
def pal(p,P_):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in P_))
if __name__=='__main__':
    B0={n:tr(git(f'graphics/pokemon/{n}/back.png'))[1] for n in OW}
    for n,(a,b,s) in F.items():
        z=canvas(Q[(n,'f')][1],b);g=np.roll(z,1,0) if s is None else breathe(z,s);png(R+n+'/anim_front.png',np.concatenate([z,g]))
        k=Q[(n,'b')][1];o=np.zeros((64,64),int);y,x=B0[n];o[y:y+k.shape[0],x:x+k.shape[1]]=k;png(R+n+'/back.png',o)
        png(R+n+'/overworld.png',np.concatenate(sheet(n),1))
        for t in('normal','overworld_normal'):pal(R+n+f'/{t}.pal',NP2)
        for t in('shiny','overworld_shiny'):pal(R+n+f'/{t}.pal',SH2)
    import cmp as C
    def c2(a,PP=NP2):
        r=np.zeros(a.shape+(4,),np.uint8);r[...,:3]=np.array(PP,np.uint8)[a];r[...,3]=(a>0)*255;return r
    sh=[tr(q)[0] for q in sheet('omnexion')];lx=[tr(q)[0] for q in sheet('luminex')];nx=[tr(q)[0] for q in sheet('nexspark')]
    C.rows([[c2(Q[(n,'f')][1]) for n in F]+[c2(Q[(n,'b')][1]) for n in F],[c2(Q[(n,'f')][1],SH2) for n in F]+[c2(Q[(n,'b')][1],SH2) for n in F]],5,'/tmp/c1.png')
    C.rows([[c2(sh[i]) for i in(0,1,2,3,4,5,6,7,8)],[c2(q) for q in lx]+[c2(nx[i]) for i in(0,2,4)]],6,'/tmp/c5.png',w=40,h=50)
