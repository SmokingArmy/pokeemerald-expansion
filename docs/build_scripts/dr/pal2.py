import numpy as np,pickle
from PIL import Image
z=np.load('conv.npz');tl,alive,R,b5,a5=[z[k] for k in('tl','alive','R','b5','a5')]
live=np.where(alive)[0];w=np.sqrt(np.array([2,4,1.5],np.float32))
dfr=np.load('doorframes.npz')['f'].astype(int)
allc,inv=np.unique(np.concatenate([tl[live].reshape(-1,3),dfr.reshape(-1,3)]),axis=0,return_inverse=True);C=allc.astype(np.float32)*w;nc=len(allc)
inv=inv.ravel();NL=len(live);dinv=inv[NL*64:].reshape(3,16,16);inv=inv[:NL*64].reshape(NL,64);cnt=np.bincount(R[:,:,0].ravel(),minlength=len(tl))[live]
h=np.zeros((len(live),nc),np.float32)
for i in range(len(live)):h[i]=np.bincount(inv[i],minlength=nc)
hd=np.stack([np.bincount(dinv[:,q//2*8:q//2*8+8,q%2*8:q%2*8+8].ravel(),minlength=nc) for q in range(4)]).astype(np.float32)
h=np.concatenate([h,hd]);cnt=np.append(cnt,[60]*4)
hw=h*np.sqrt(cnt)[:,None].astype(np.float32)
for i,q in enumerate(live):
    if q in z['door']:hw[i]*=3
boost=np.ones(len(cnt),np.float32)
root='/mnt/user-data/uploads/Users/Al3ct/OneDrive/Desktop/Forge-AI-Research/Forge_MapKit/recovered/Dresco_City_v22_from_Downloads/tilesets/'
g=[np.fromfile(root+n+'/palettes.gbapal','<u2').reshape(16,16) for n in('002D4A94','002D4B0C')]
op=np.concatenate([g[0][:7],g[1][7:]]);P0=np.stack([op&31,op>>5&31,op>>10&31],-1)[:,1:]
D2=((C[:,None]-C[None])**2).sum(2)
K=13
def run(seed,init=None):
    r=np.random.RandomState(seed)
    # palettes hold indices into real colours
    near=lambda pal:np.array([[((C-c*w)**2).sum(1).argmin() for c in p] for p in pal])
    pool=near(P0);P=[list(dict.fromkeys(p)) for p in pool[np.r_[:13] if seed==0 else r.permutation(16)[:13]]]
    if init is not None:
        P=[list(p) for p in init]
        for k in r.permutation(13)[:r.randint(1,5)]:
            i=r.randint(len(hw));P[k]=list(np.where(h[i]>0)[0][:15])
    last=1e18
    for it in range(60):
        E=np.stack([D2[:,p].min(1) for p in P]);cost=hw@E.T;asg=cost.argmin(1);tot=cost.min(1).sum()
        if tot>last*0.9995 and it>12:break
        last=tot
        for k in range(K):
            m=asg==k
            if m.sum()<2:
                bad=cost.min(1).argmax();u=np.where(h[bad]>0)[0];P[k]=list(u[:15]);continue
            u=hw[m].sum(0);cand=np.where(u>0)[0]
            # greedy build + swap refine (k-medoids on real colours)
            S=[];cur=np.full(nc,4000.,np.float32)
            for _ in range(min(15,len(cand))):
                gain=(u[cand][:,None]*np.maximum(cur[cand][:,None]-D2[np.ix_(cand,cand)],0)).sum(0);b=cand[gain.argmax()];S.append(b);cur=np.minimum(cur,D2[:,b])
            P[k]=S
    return last,P,asg
base=hw.copy()
DT=np.sqrt(D2)
def score(P,asg):
    e=np.zeros(len(asg));wst=np.zeros(len(asg))
    for i in range(len(asg)):
        d=DT[:,P[asg[i]]].min(1);m=h[i]>0;wst[i]=(h[i]*np.maximum(d-5,0)).sum();e[i]=d[m].max()
    return wst,e
DOORT={int(np.where(live==R[y,x,0])[0][0]) for y in(60,61) for x in(88,89)};NOV=27
wc=np.sqrt(cnt)
def layered(P):
    e=np.stack([(lambda d:d*d+np.maximum(d-5,0)**2*3)(DT[:,p].min(1)) for p in P])      # palette x colour
    single=h@e.T;a=single.argmin(1);s1=single.min(1);gain=[]
    for i in np.argsort(-(s1*wc))[:70]:
        if s1[i]<=0 or i>=NL or int(i) in DOORT:continue
        c=np.where(h[i]>0)[0];ec=e[:,c];pr=np.minimum(ec[:,None],ec[None])@h[i][c];k,q=np.unravel_index(pr.argmin(),pr.shape);gain.append(((s1[i]-pr[k,q])*wc[i],int(i),int(k),int(q),pr[k,q]))
    gain.sort(reverse=True);ov={g[1]:(g[2],g[3]) for g in gain[:NOV] if g[0]>0};tot=float((s1*wc).sum()-sum(g[0] for g in gain[:NOV]))
    return tot,a,ov
import time;t0=time.time();best=None;bs=1e18;boost=np.ones(len(base),np.float32);s=0
while time.time()-t0<330:
    s+=1;rr=np.random.RandomState(s);hw=base*boost[:,None]
    r=run(s,best[1] if best and rr.rand()<.6 else None);tot,a,ov=layered(r[1])
    if tot<bs:bs=tot;best=(tot,r[1],a,ov);print(s,round(time.time()-t0),'visible error',round(tot),'overlays',len(ov),flush=True)
    if s%12==0:
        e=np.stack([np.maximum(DT[:,p].min(1)-4,0)**2 for p in best[1]]);w1=(h@e.T).min(1);m=np.array([i in best[3] for i in range(len(h))]);w1[m]=0
        boost=np.where(m,.35,np.clip(boost**.7*(1+np.minimum(w1/200,.6)),1,5)).astype(np.float32)
OV=best[3];best=best[:3]
last,P,asg=best;print('cost',last,[len(p) for p in P],np.bincount(asg,minlength=13))
T4=np.zeros((len(live),8,8),np.uint8)
for i in range(len(live)):
    p=P[asg[i]];T4[i]=(D2[inv[i]][:,p].argmin(1)+1).reshape(8,8)
pal=np.zeros((13,16,3),int)
for k,p in enumerate(P):pal[k,1:1+len(p)]=allc[p]
T4=list(T4);OT={}
for i,(k,q) in OV.items():
    ek=D2[inv[i]][:,P[k]].min(1);eq=D2[inv[i]][:,P[q]].min(1)
    bt=(D2[inv[i]][:,P[k]].argmin(1)+1);ot=np.where(eq<ek-1e-6,D2[inv[i]][:,P[q]].argmin(1)+1,0)
    T4[i]=bt.reshape(8,8).astype(np.uint8);asg[i]=k;OT[i]=(len(T4),q);T4.append(ot.reshape(8,8).astype(np.uint8))
T4=np.array(T4);ent2=np.zeros(R.shape[:2],int)
pos={int(t):i for i,t in enumerate(live)};F=[lambda t:t,lambda t:t[:,::-1],lambda t:t[::-1],lambda t:t[::-1,::-1]]
c5=np.zeros_like(a5);ent=np.zeros(R.shape[:2],int)
for y in range(R.shape[0]):
    for x in range(R.shape[1]):
        i=pos[int(R[y,x,0])];f=int(R[y,x,1]);c5[y*8:y*8+8,x*8:x*8+8]=pal[asg[i]][F[f](T4[i])];ent[y,x]=i|(f<<10)|(asg[i]<<12)
        if i in OT:
            o,q=OT[i];ent2[y,x]=(o+1)|(f<<10)|(q<<12);tt=F[f](T4[o]);mk=tt>0;c5[y*8:y*8+8,x*8:x*8+8][mk]=pal[q][tt][mk]
d=np.abs(c5-a5);print('mean diff /31',d.mean(),'pixels off by >3',(d.max(2)>3).mean(),'exact',(d.max(2)==0).mean())
up=lambda q:(q*8+(q>>2)).astype(np.uint8)
Image.fromarray(up(c5)).save('final.png');
anim=np.zeros((3,16,16),np.uint8);ap=[int(asg[NL+q]) for q in range(4)]
for k in range(3):
    for q in range(4):
        y,x=q//2*8,q%2*8;anim[k,y:y+8,x:x+8]=D2[dinv[k,y:y+8,x:x+8].ravel()][:,P[ap[q]]].argmin(1).reshape(8,8)+1
np.savez('native.npz',T4=T4,pal=pal,ent=ent,ent2=ent2,anim=anim,ap=ap)
A=up(a5)[430:510,660:760];B=up(c5)[430:510,660:760].copy()
for k in range(3):
    for q in range(4):
        y,x=q//2*8,q%2*8;B[2+y:10+y,2+k*18+x:10+k*18+x]=up(pal[ap[q]])[anim[k,y:y+8,x:x+8]];Image.fromarray(np.concatenate([A,B],1)).resize((1200,480),0).save('cmp2.png')
