"""Meridian: parks instead of tree rows (existing tree and flower blocks only), then round corners for every lawn.
Works on the installed map; run once on the map from git revision OLD."""
import sys,json,random;sys.path.insert(0,'/home/claude/w')
from mer2 import *
D='/home/claude/repo/';LAWN=3
tr=raw[6:10,65:69].copy();tb=tr&1023;F=[raw[18:20,21:24].copy(),raw[18:20,25:28].copy()]
print('flowers',[(f&1023).tolist() for f in F])
R0=reach(raw);n=raw.copy();blocked=np.zeros((H,W),bool)
for y in range(H):
    for x in range(W):
        if b[y,x]==LAWN and raw[y,x]&0xC00 and (x,y) not in R0:blocked[y,x]=1
OLD=[(x,y) for y in range(H-3) for x in range(W-3) if (b[y:y+4,x:x+4]==tb).all()]
j=json.load(open(D+'data/maps/Meridian/map.json'))
EV={(o['x'],o['y']) for k in('object_events','bg_events','coord_events','warp_events') for o in j[k]}
keep={(45,40)}                                            # the one beside the clock square
for x,y in OLD:
    if (x,y) in keep:continue
    n[y:y+4,x:x+4]=0x3003
    if (x,y) not in R0 and not any((x+i,y+j_) in R0 for i in range(4) for j_ in range(4)):n[y:y+4,x:x+4]=0x3403
    else:
        for q in range(4):
            if y+3>=64 or blocked[min(H-1,y+4),x+q]:n[y+3,x+q]=0x3403
# the line under the trunk sits in a fifth row
SH=raw[10,65:69].copy();print('shade',(SH&1023).tolist(),(raw[39,66:80]&1023).tolist(),(raw[43,66:80]&1023).tolist())
SB=set((SH&1023).tolist())-{LAWN}
for x,y in OLD:
    if (x,y) in keep or y+4>=H:continue
    for q in range(4):
        if b[y+4,x+q] in SB:n[y+4,x+q]=(n[y+4,x+q]&0xfc00)|LAWN
# two trees squeezed behind the museum make way for flowers
n[39,68:78]=raw[39,72];n[43,69]=n[43,76]=0x3003;n[40:43,68:78]=0x3003
# flower beds off the kerb, two benches off the corners: blocks for the round lawns
def cp(y,x,v):n[y,x]=(n[y,x]&0xfc00 if v==LAWN else raw[27,24]&0xfc00)|v
for x,c in((11,0),(16,1),(22,0),(60,1)):
    n[39,x:x+3]=raw[39,72];n[40:42,x:x+3]=F[c]
for q in range(2):n[55,81+q]=raw[27,24];n[56,81+q]=raw[56,79]
n[55,82]=(n[55,82]&0xfc00)|288
def free(x,y,w,h):return 0<=x and 0<=y and x+w<=W and y+h<=H and ((n[y:y+h,x:x+w]&1023)==LAWN).all() and not any((x+i,y+q) in EV for i in range(w) for q in range(h))
def tree(x,y):
    if not free(x,y,4,4):return 0
    s=tr.copy();o=n[y:y+4,x:x+4];s[:3]=(s[:3]&0x3ff)|(o[:3]&0xfc00);s[3,0]=(s[3,0]&0x3ff)|(o[3,0]&0xfc00);s[3,3]=(s[3,3]&0x3ff)|(o[3,3]&0xfc00);n[y:y+4,x:x+4]=s
    if y+4<H:
        for q in range(1,3):
            if n[y+4,x+1]&1023 in(LAWN,145) and n[y+4,x+2]&1023 in(LAWN,146):n[y+4,x+q]=(n[y+4,x+q]&0xfc00)|(SH[q]&1023)
    return 1
def bed(x,y,c):
    if not free(x,y,3,2):return 0
    n[y:y+2,x:x+3]=F[c]
    return 1
rnd=random.Random(5)
def belt(x0,x1,ys,step=4):                                 # a wavy edge of a wood
    x=x0;l=None
    while x<=x1:
        y=rnd.choice([q for q in ys if q!=l]);tree(x,y);l=y;x+=step+(rnd.random()<.18)
# the wood behind the southern parks
belt(10,47,(60,61,62));belt(59,82,(60,61,62));belt(11,46,(65,66,67));belt(60,82,(65,66,67))
# woods behind the northern houses
belt(10,45,(0,1,2));belt(57,82,(1,2,3));belt(58,82,(6,7,8))
for x,y in((57,11),(62,12),(81,11)):tree(x,y)
# parks: loose groups, with beds between them
for x,y in((10,55),(15,56),(21,55),(45,55),(40,60) if 0 else (44,56),(61,57),(70,57),(74,57),(82,57),(66,40),(74,41) if 0 else (75,40)):tree(x,y)
for x,y,c in((19,60-1,0),(26,57,1),(26,60-1,0),(29,59,1),(33,60,0),(38,60,1),(41,60,0),(66,58,1),(66,60,0),(78,58,0),(78,60,1),(59,58,0),(69,14,1),(73,13,0),(76,13,1),(66,11,0),(69,40,1),(74,40,0),(32,41,1),(36,41,0),(84,41,1)):bed(x,y,c)
# outside the wall
for x0 in(0,88):
    for a,e in((0,29),(40,71)):
        y=a+rnd.randint(0,2);s=rnd.randint(0,1)
        while y<=e-3:
            tree(x0+(0,4)[s],y)
            if rnd.random()<.45:bed(x0+(5,0)[s]+(rnd.randint(0,1) if s else 0),y+rnd.randint(0,2),rnd.randint(0,1))
            y+=rnd.choice((2,3,3,4));s^=1 if rnd.random()<.85 else 0
for a_,c_ in((145,LAWN),(146,LAWN),(1013,17)):
    q=(n&1023)==a_;q[1:]&=np.isin(n[:-1]&1023,[113,114,115,116,LAWN]) if a_==1013 else np.isin(n[:-1]&1023,[114,115]);n[q]=(n[q]&0xfc00)|c_   # no line under the trunks: every tree the same
st={int(v)&1023 for q in(145,146) for v in AM[q,4:] if int(v)&1023}
for q in(751,756):
    for z_ in range(4,12):
        if int(AM[q,z_])&1023 in st:AM[q,z_]=0
        else:
            a_=tile(int(AM[q,z_]));print('museum top',q,z_,int(AM[q,z_])&1023,a_[0].tolist())
R1=reach(n);print('reach',len(R0),len(R1),'new cells',[p for p in sorted(R1-R0)][:20])
near=lambda S,p:any((p[0]+a,p[1]+c) in S for a in(-1,0,1) for c in(-1,0,1))
print('events lost',[p for p in EV if near(R0,p) and not near(R1,p)])
# ---- round corners
b2=n&1023
def bottom(m):
    g=np.zeros((H*2,W*2),int)
    for y in range(H):
        for x in range(W):
            for i in range(4):g[y*2+i//2,x*2+i%2]=int(AM[m[y,x],i])
    return g
G=bottom(b2);P0=(G>>12);LI={2,6,13};PV={1,3,12,15,11};px=np.zeros((H*16,W*16),int)-1
for y in range(H*2):
    for x in range(W*2):
        if P0[y,x]==0:px[y*8:y*8+8,x*8:x*8+8]=tile(G[y,x])
L=np.isin(px,list(LI))
pave=px[27*16:28*16,24*16:25*16].copy();print('pave',np.unique(pave))
new=px.copy();C_=[];r=9
def edge(dy,dx,y,x):                                       # is this lawn pixel a sharp corner of the lawn?
    return L[y,x] and not L[y-dy,x] and not L[y,x-dx] and L[y:y+dy*14:dy,x].all() and L[y,x:x+dx*14:dx].all() and np.isin(px[y-dy*3,x:x+dx*14:dx],list(PV)).all() and np.isin(px[y:y+dy*14:dy,x-dx*3],list(PV)).all()
for y in range(20,H*16-20):
    for x in range(20,W*16-20):
        if not L[y,x]:continue
        for dy in(1,-1):
            for dx in(1,-1):
                if edge(dy,dx,y,x) and px[y-dy*3,x-dx*3] in PV:C_.append((y,x,dy,dx))
C_=[c for c in C_ if (c[1],c[0]) not in((1392,503),(1023,799))]
print(len(C_),'sharp corners',[(x,y) for y,x,_,_ in C_])
for y,x,dy,dx in C_:
    cy,cx=y+dy*(r-1),x+dx*(r-1)
    for i in range(-1,r):
        for k in range(-1,r):
            Y,X=y+dy*i,x+dx*k;d=((Y-cy)**2+(X-cx)**2)**.5
            if px[Y,X]<0:continue
            if d>r-.4:new[Y,X]=8 if d<=r+.7 else pave[Y%16,X%16]
ch=[(y,x) for y in range(H*2) for x in range(W*2) if (new[y*8:y*8+8,x*8:x*8+8]!=px[y*8:y*8+8,x*8:x*8+8]).any()]
# room in the tileset
used={int(v)&1023 for i in range(1024) if i in set(b2.ravel().tolist())|{0,1,2,3} for v in AM[i]}
mus=json.load(open(D+'data/layouts/layouts.json'))['layouts'];ml=[l for l in mus if l and l.get('id')=='LAYOUT_MERIDIAN_MUSEUM'][0];mb=set((np.fromfile(D+ml['blockdata_filepath'],'<u2')&1023).tolist());print('museum blocks',ml['primary_tileset'],ml['secondary_tileset'],max(mb))
if ml['primary_tileset']=='gTileset_Meridian':used|={int(v)&1023 for i in mb if i<512 for v in AM[i]}
ident={}
for v in sorted(set(b2.ravel().tolist())):
    k=AM[v].tobytes()
    if k in ident and ident[k]!=v:b2[b2==v]=ident[k]
    else:ident[k]=v
n=(n&0xfc00)|b2
busyB=set(b2.ravel().tolist())|mb|{0,3}
freeT=[t for t in range(1,1007) if t not in used and AT[t].max()==0];freeT+=[t for t in range(1,1007) if t not in used and t not in freeT]
freeB=[i for i in range(1023) if i not in busyB]
from collections import Counter
ct=Counter(b2.ravel().tolist());print('rare blocks',sum(v==1 for v in ct.values()));need={};blk={}
lib={}
for t in used:
    if t<1007:
        a=AT[t]
        for v,q in((0,a),(1024,a[:,::-1]),(2048,a[::-1]),(3072,a[::-1,::-1])):lib.setdefault(q.tobytes(),t|v)
print('free tiles',len(freeT),'blocks',len(freeB),'changed 8x8',len(ch))
anim=set()
import re
AT2=AT.copy();AM2=AM.copy();src={}
for y,x in ch:
    z=new[y*8:y*8+8,x*8:x*8+8].astype(AT.dtype);k=z.tobytes()
    if k not in lib:
        t=freeT.pop();AT2[t]=z
        for v,q in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):lib.setdefault(q.tobytes(),t|v)
        need[k]=t
    src[y,x]=lib[k]
out=n.copy()
def count(D):
    s=set();E={}
    for y,x,dy,dx in C_:
        if (x,y) in D:continue
        for i in(-1,8):
            for k_ in(-1,8):E[((y+dy*i)//8,(x+dx*k_)//8)]=1
    for by,bx in {(y//2,x//2) for y,x in E}:
        e=[int(v) for v in AM[b2[by,bx]]]
        for i in range(4):
            q=(by*2+i//2,bx*2+i%2)
            if q in E and q in src:e[i]=src[q]
        s.add(tuple(e))
    return len(s-{tuple(int(v) for v in AM[q]) for q in range(1024)})
D_=set()
while count(D_)>len(freeB):
    c=min(((x,y) for y,x,_,_ in C_ if (x,y) not in D_),key=lambda q:(count(D_|{q}),abs(q[0]-800)*-1));D_.add(c)
print('blocks needed',count(set()),'free',len(freeB),'corners left square',D_)
drop=set()
for y,x,dy,dx in C_:
    if (x,y) in D_:
        for i in(-1,8):
            for k_ in(-1,8):drop.add(((y+dy*i)//8,(x+dx*k_)//8))
for q in drop:src.pop(q,None)
ch=[q for q in ch if q in src]
OWN={}
for y,x,dy,dx in C_:
    for q in {((y+dy*i)//16,(x+dx*k_)//16) for i in(-1,8) for k_ in(-1,8)}:OWN[q]=(x,y)
for (by,bx) in sorted({(y//2,x//2) for y,x in ch}):
    e=AM2[b2[by,bx]].copy()
    for i in range(4):
        if (by*2+i//2,bx*2+i%2) in src:e[i]=src[by*2+i//2,bx*2+i%2]
    key=(e.tobytes(),b2[by,bx] in(-1,))
    if key not in blk:
        i=freeB.pop() if freeB else 4;MISS=globals().get('MISS',0)+(i==4);AM2[i]=e;blk[key]=(i,int(b2[by,bx]))
    out[by,bx]=(n[by,bx]&0xfc00)|blk[key][0];globals().setdefault('WHO',{}).setdefault(key,set()).add(OWN.get((by,bx)))
print('new tiles',len(need),'new blocks',len(blk),sorted(need.values()))
if __name__=='__main__':
    # picture
    NP=np.zeros((H*16,W*16,3),np.uint8);tl=lambda v:(lambda g:(g[:,::-1] if v&1024 else g)[::(-1 if v&2048 else 1)])(AT2[v&1023])
    for y in range(H):
        for x in range(W):
            e=AM2[out[y,x]&1023]
            for i in range(12):
                g=tl(int(e[i]));Y=y*16+(i%4)//2*8;X=x*16+i%2*8;m=g>0;NP[Y:Y+8,X:X+8][m]=PAL[int(e[i])>>12][g[m]]
    Image.fromarray(NP).save('/tmp/mer_new.png')
    if 'write' in sys.argv:
        out.astype('<u2').tofile(D+'data/layouts/Meridian/map.bin')
        for k,d in enumerate(dirs):
            AM2[k*512:k*512+512].astype('<u2').tofile(d+'/metatiles.bin')
            im=Image.open(d+'/tiles.png');h,w=np.array(im).shape;q=AT2[k*512:k*512+512].reshape(h//8,w//8,8,8).swapaxes(1,2).reshape(h,w).astype(np.uint8);o=Image.fromarray(q,'P');o.putpalette(im.getpalette());o.save(d+'/tiles.png',bits=4)
            at=np.fromfile(d+'/metatile_attributes.bin','<u2');ALL=np.concatenate([np.fromfile(q+'/metatile_attributes.bin','<u2') for q in dirs]) if k==0 else ALL
            for i,s in blk.values():
                if i//512==k:at[i%512]=ALL[s]
            at.tofile(d+'/metatile_attributes.bin')
    print('blocks missing',globals().get('MISS',0))
    d={};dup=0
    for i in sorted(set(b2.ravel().tolist())):
        k=AM[i].tobytes()
        if k in d:dup+=1
        d.setdefault(k,i)
    print('duplicate blocks',dup)
    # blocks made only of ground (no upper layers) used once
    print('rows of rare blocks',{y:int(sum(ct[int(v)]==1 for v in b2[y])) for y in range(H) if sum(ct[int(v)]==1 for v in b2[y])>14})

    for k_,v in WHO.items():
        if len(v)==1:print('only for',v)
