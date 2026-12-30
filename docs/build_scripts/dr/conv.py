import numpy as np,collections
from PIL import Image
a=np.array(Image.open('/mnt/user-data/uploads/cfeb8678-image.png').convert('RGB'))
a=a.copy()
from door2 import meta,frames
# story building: original source art, moved 8px so its door sits on one square; door = real FRLG panel door in its red frame colours
b=np.array(Image.open('/mnt/user-data/uploads/Users/Al3ct/OneDrive/Desktop/Forge-AI-Research/Forge_MapKit/recovered/Dresco_City_v22_from_Downloads/Story_X_Door_Source.png').convert('RGBA'))
pave=a[448:464,656:672].copy();X0,Y0=688,439
for y in range(439,498):
    for x in range(680,729):
        if not(x>=712 and y<453):a[y,x]=pave[y%16,x%16]
from bldg import build
b,FR,_=build();m=b[...,3]>127;a[Y0:Y0+57,X0:X0+48][m]=b[...,:3][m]
for f in FR:
    k=f[...,0]<0;f[k]=a[480:496,704:720][k]
np.savez('doorframes.npz',f=np.array(FR).astype(int)>>3)
a5=(a>>3).astype(np.int32);H,W=a5.shape[:2]
tl=[];idx={}
F=[lambda t:t,lambda t:t[:,::-1],lambda t:t[::-1],lambda t:t[::-1,::-1]]
ref=np.zeros((H//8,W//8,2),int);cnt=[]
for y in range(H//8):
    for x in range(W//8):
        t=a5[y*8:y*8+8,x*8:x*8+8];ks=[f(t).tobytes() for f in F];k=min(ks);f=ks.index(k)
        if k not in idx:idx[k]=len(tl);tl.append(F[f](t).copy());cnt.append(0)
        ref[y,x]=idx[k],f;cnt[idx[k]]+=1
tl=np.array(tl);cnt=np.array(cnt);cnt0=cnt.copy();DOOR={int(ref[y,x,0]) for y in range(54,62) for x in range(86,92)};N=len(tl);print('tiles',N,'colours',len(np.unique(a5.reshape(-1,3),axis=0)))
# lossy merge of the cheapest near-duplicates
wt=np.array([2,4,1.5])
V=np.stack([np.stack([F[f](t) for f in range(4)]) for t in tl]).reshape(N,4,-1,3).astype(np.float32)*np.sqrt(wt).astype(np.float32)
B=V[:,0].reshape(N,-1);D=np.full((N,N),1e9,np.float32);DF=np.zeros((N,N),int)
for f in range(4):
    A=V[:,f].reshape(N,-1);d=(A**2).sum(1)[:,None]+(B**2).sum(1)[None]-2*A@B.T
    m=d<D;D[m]=d[m];DF[m]=f       # F[f](tile i) ~ tile j
ch=np.stack([tl[...,0]-tl[...,2],tl[...,1]-(tl[...,0]+tl[...,2])/2],-1).reshape(N,64,2).mean(1);D+=64*9*((ch[:,None]-ch[None])**2).sum(2)
np.fill_diagonal(D,1e9)
TARGET=985;alive=np.ones(N,bool);to=np.arange(N);tf=np.zeros(N,int);n=N;worst=[]
while n>TARGET:
    C=D*np.minimum(cnt,60)[:,None];C[list(DOOR)]=1e17;C[~alive]=1e18;C[:,~alive]=1e18
    i,j=np.unravel_index(C.argmin(),C.shape);worst.append((float(D[i,j]),int(cnt[i])))
    alive[i]=False;to[i]=j;tf[i]=DF[i,j];cnt[j]+=cnt[i];n-=1
def res(i,f):
    while not alive[i]:f^=tf[i];i=to[i]
    return i,f
b5=np.zeros_like(a5);R=np.zeros_like(ref)
for y in range(H//8):
    for x in range(W//8):
        i,f=res(*ref[y,x]);R[y,x]=i,f;b5[y*8:y*8+8,x*8:x*8+8]=F[f](tl[i])
print('merged',N-n,'worst rms',max(np.sqrt(d/64/7.5) for d,_ in worst),'pixels changed',(a5!=b5).any(2).mean())
np.savez('conv.npz',tl=tl,alive=alive,R=R,b5=b5,a5=a5,door=np.array(sorted(DOOR)))
Image.fromarray((np.concatenate([a5,b5],1)*8).astype(np.uint8)).save('cmp.png')
