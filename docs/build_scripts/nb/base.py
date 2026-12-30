from cut import *
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import gal
from gal import sky,skycell,STAR,hsh,SKYC,strip
from parts import TREE,G
op=TREE[...,3]>0;th,tw=op.shape
trees=[];TM=np.zeros((HH,WW),bool)
yo=19%16
for y in range(0,HH-th+1):
    for x in range(0,WW-tw+1,16 if 0 else 8):
        d=N[y:y+th,x:x+tw]
        if (d[4:9,14:18]==TREE[4:9,14:18,:3]).all():
            m=(d==TREE[...,:3]).all(2)&op
            if m.sum()>.45*op.sum():trees.append((x,y));TM[y:y+th,x:x+tw]|=m
cbl=cb&~TM.reshape(H,16,W,16).any((1,3))
# space = blue cells that join the outside, plus enclosed gaps of open space
OUT=np.zeros((H,W),bool);seen=np.zeros((H,W),bool)
for y in range(H):
    for x in range(W):
        if cbl[y,x] and not seen[y,x]:
            q=[(y,x)];seen[y,x]=True;c=[]
            while q:
                j,i=q.pop();c.append((j,i))
                for a,b_ in((1,0),(-1,0),(0,1),(0,-1)):
                    v,u=j+a,i+b_
                    if 0<=v<H and 0<=u<W and cbl[v,u] and not seen[v,u]:seen[v,u]=True;q.append((v,u))
            roof=all(34<=j<=36 and 4<=i<=17 for j,i in c)
            if not roof:
                for j,i in c:OUT[j,i]=True
SP={(0,0,32),(0,16,88),(8,32,80),(8,56,112),(8,72,144),(40,88,168),(8,64,112),(48,88,112),(40,72,88),(16,24,40),(40,56,80)}
SPK=np.isin(key,[(a>>3)*1024+(b_>>3)*32+(c>>3) for a,b_,c in SP])&~TM
for y in range(H):          # star specks and the thin planet outline are sky too
    for x in range(W):
        c=(slice(y*16,y*16+16),slice(x*16,x*16+16))
        if not OUT[y,x] and not(34<=y<=36 and 4<=x<=17) and SPK[c].mean()>.84 and not TM[c].any():OUT[y,x]=True
sp=np.repeat(np.repeat(OUT,16,0),16,1);Q=deque(zip(*np.where(sp)))
while Q:
    y,x=Q.popleft()
    for v,u in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
        if 0<=v<HH and 0<=u<WW and not sp[v,u] and SPK[v,u]:sp[v,u]=True;Q.append((v,u))
# the thin planet outline behind the top right islands is sky art: drop it
def blank():return np.zeros((HH,WW,4),np.uint8)
L0=blank();L1=blank()
tip=(N==np.array([0,120,208])).all(2)
for y in range(H):
    for x in range(W):
        s=(slice(y*16,y*16+16),slice(x*16,x*16+16))
        L0[s]=np.dstack([sky(x-8,y-1),np.full((16,16),255,np.uint8)])
        if OUT[y,x]:
            if tip[s].any() and y and not OUT[y-1,x]:
                run=0
                while x-run-1>=0 and OUT[y,x-run-1] and not OUT[y-1,x-run-1] and tip[y*16:y*16+16,(x-run-1)*16:(x-run)*16].any():run+=1
                a=strip[:16,(run%2)*16:(run%2)*16+16];L1[s]=a
        else:
            c=N[s];o=~sp[s]
            if o.all():
                e=(c==G).all(2)
                if e.mean()>.25:L0[s]=np.dstack([G,np.full((16,16),255,np.uint8)]);o=o&~e
            L1[s]=np.where(o[...,None],np.dstack([c,np.full((16,16),255,np.uint8)]),0)
from parts import edge,E,isb
EC={k:edge(*v) for k,v in E.items()};IC={'NW':edge(5,5),'NE':edge(17,10),'SE':edge(42,17)};IC['SW']=IC['SE'][:,::-1]
for k in('S','SW','SE'):
    a=EC[k]
    for x in range(16):
        ys=np.where(a[:,x,3]>0)[0]
        if len(ys):
            for y in range(ys.max()+1):
                if a[y,x,3]==0 and y>ys.min():a[y,x]=(0,0,56,255)
            if 1<=x<=14 or k=='S' or (k=='SW' and x>2) or (k=='SE' and x<13):a[ys.max()+1:,x]=(0,0,16,255)
LAND=np.zeros((H,W),bool)       # bare earth or bare rim
for y in range(H):
    for x in range(W):
        c=(slice(y*16,y*16+16),slice(x*16,x*16+16));p=N[c];br=isb(p);bl=blue[c]|bright[c]
        LAND[y,x]=not OUT[y,x] and br.mean()>.3 and (br|bl).mean()>.985 and (p[...,0][br]<120).mean()<.12 and not TM[c].any()
n_=0
for y in range(H):
    for x in range(W):
        if not LAND[y,x]:continue
        I=lambda a,b_:not(0<=y+b_<H and 0<=x+a<W) or not OUT[y+b_,x+a]
        k=('' if I(0,-1) else 'N')+('' if I(0,1) else 'S')+('' if I(-1,0) else 'W')+('' if I(1,0) else 'E');c=(slice(y*16,y*16+16),slice(x*16,x*16+16));g4=np.dstack([G,np.full((16,16),255,np.uint8)])
        orig=blue[c].mean()+bright[c].mean()
        if k in EC:L1[c]=EC[k];L0[c]=np.dstack([sky(x-8,y-1,0),np.full((16,16),255,np.uint8)]);n_+=1
        elif k=='' and orig>.02:
            q=[c_ for c_,(a,b_) in dict(NW=(-1,-1),NE=(1,-1),SW=(-1,1),SE=(1,1)).items() if not I(a,b_)]
            if len(q)==1:L1[c]=IC[q[0]];L0[c]=np.dstack([sky(x-8,y-1,0),np.full((16,16),255,np.uint8)]);n_+=1
print('rims redrawn',n_,'of',LAND.sum())
def flat():
    o=L0.copy();m=L1[...,3]>0;o[m]=L1[m];return Image.fromarray(o[...,:3])
if __name__=='__main__':
    print('trees',len(trees));im=flat();im.save('base.png');im.resize((WW*3//2,HH*3//2),0).save('/tmp/v.png')
    F=[lambda t:t,lambda t:t[:,::-1],lambda t:t[::-1],lambda t:t[::-1,::-1]];st=set();me=set()
    for y in range(0,HH,8):
        for x in range(0,WW,8):
            for L in(L0,L1):
                t=L[y:y+8,x:x+8]>>3;st.add(min(f(t).tobytes() for f in F))
    for y in range(H):
        for x in range(W):me.add(L0[y*16:y*16+16,x*16:x*16+16].tobytes()+L1[y*16:y*16+16,x*16:x*16+16].tobytes())
    print('tiles',len(st),'metatiles',len(me))
