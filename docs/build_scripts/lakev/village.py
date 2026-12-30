"""Evermere as a lake village: own copy of the second tileset, two new houses, a landing with rowboats, a hut on the water, lily pads."""
import sys,re,os,json,shutil;sys.path[:0]=['/home/claude/w','/home/claude/w/harvest']
import mapr,numpy as np,art2
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
R='/home/claude/repo/';BL=[l for l in mapr.LAY.values() if l.get('id')=='LAYOUT_LITTLEROOT_TOWN'][0]['blockdata_filepath']
if not os.path.exists('old.bin'):shutil.copy(R+BL,'old.bin')
P=mapr.TS('gTileset_EvermereOutdoors');S=mapr.TS('gTileset_EvermereTown');PM=np.asarray(P.meta).reshape(-1,12);PA=np.asarray(P.attr);SM=np.asarray(S.meta).reshape(-1,12).copy();SA=np.asarray(S.attr).copy();T=np.asarray(S.tiles).copy();PT_=np.asarray(P.tiles)
m0=mapr.Map('LAYOUT_LITTLEROOT_TOWN');OLD=np.fromfile('old.bin','<u2').reshape(m0.h,m0.w).astype(int);d=OLD.copy()
EN={}
for i,l in enumerate(re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)):EN.setdefault(l,i)
CL=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
# ---- what goes
SM_OLD=SM.copy()
def ent_old(i):return [int(v) for v in(PM[i] if i<512 else SM_OLD[i-512])]
def lawn(x0,y0,x1,y1):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if (d[y,x]&1023) not in(8,9,10,12,13,16,17,18,20,21,24,25,26,319,51):d[y,x]=0|3<<12
lawn(23,18,27,23);lawn(32,31,36,35)
near={int(v)&1023 for v in mapr.Map('LAYOUT_ROUTE101').d[-10:].ravel()}|{int(v)&1023 for v in mapr.Map('LAYOUT_EVERMERE_LAKESIDE').d[:10].ravel()}
sc={int(q) for q in re.findall(r'setmetatile [^,]+, [^,]+, (\d+)',open(R+'data/maps/LittlerootTown/scripts.inc').read())}
keep={i for i in {int(v)&1023 for v in d.ravel()}|near|sc if i>511}|{704,705,708,709,710,711,712,713,714,715,553,593,597}
for i in range(512):
    if i+512 not in keep:SM[i]=0;SA[i]=0
tl={int(v)&1023 for r in np.vstack([SM,PM]) for v in r};free=[t for t in range(513,1024) if t not in tl and not 745<=t<=760]
for t in free:T[t-512]=0
fb=[i for i in range(513,1024) if i not in keep and not 716<=i<=720]
pu={int(v)>>12 for r in np.vstack([SM,PM]) for v in r if int(v)&1023};print('free tiles',len(free),'blocks',len(fb),'palettes in use',sorted(pu));assert 12 not in pu
# ---- art
def cutB(x,y):
    i=np.array(Image.open('/mnt/user-data/uploads/a034d183-image.png'));l,n=nd.label(i[...,3]>200,np.ones((3,3)))
    s=next(s for s in nd.find_objects(l) if s[1].start==x and s[0].start==y);k=np.bincount(l[s].ravel()[l[s].ravel()>0]).argmax();return i[s][...,:3].copy(),nd.binary_fill_holes(l[s]==k)
def rowboat():
    i=Image.new('RGBA',(48,24),(0,0,0,0));D=ImageDraw.Draw(i);K=CL('402818')
    D.polygon([(1,8),(8,5),(38,5),(46,8),(41,18),(35,21),(12,21),(6,18)],fill=K);D.polygon([(3,9),(9,6),(37,6),(44,9),(40,17),(34,20),(13,20),(7,17)],fill=CL('a87038'));D.polygon([(6,9),(11,7),(36,7),(41,9),(36,13),(11,13)],fill=CL('684020'))
    D.rectangle((15,7,18,13),fill=CL('d8a860'));D.rectangle((28,7,31,13),fill=CL('d8a860'));D.line((7,15,40,15),fill=CL('d8a860'));D.line((10,18,37,18),fill=CL('805028'))
    D.line((20,3,8,15),fill=K);D.line((21,3,9,15),fill=CL('d8a860'));a=np.array(i);return a[...,:3],a[...,3]>0
def lily(fl):
    i=Image.new('RGBA',(16,16),(0,0,0,0));D=ImageDraw.Draw(i);G,L,K=CL('50a048'),CL('90d068'),CL('286830')
    for x,y,r in((1,6,8),(8,1,6))if fl else((3,3,9),(1,11,4)):
        D.ellipse((x,y,x+r,y+int(r*.75)),fill=K);D.ellipse((x+1,y,x+r-1,y+int(r*.75)-1),fill=G);D.line((x+2,y+1,x+r-3,y+1),fill=L);D.point((x+r//2,y+r//3),fill=K)
    if fl:D.rectangle((4,5,7,7),fill=CL('f0a0c0'));D.point([(3,6),(8,6),(5,4),(6,4)],fill=CL('f0a0c0'));D.point([(5,6),(6,6)],fill=CL('f8f0d8'))
    a=np.array(i);return a[...,:3],a[...,3]>0
ART=dict(hut=cutB(1258,1559),thatch=cutB(547,1541),tree=cutB(1154,1565),boat=rowboat(),lilyA=lily(1),lilyB=lily(0))
def blues(k):                                          # the sheet's violet glass is ours in blue
    a,m=ART[k];a=a.astype(int);q=(a[...,2]>a[...,0]+40)&(a[...,2]>150);a[q]=np.stack([a[q][:,1]*.6,a[q][:,1]*1.0+20,a[q][:,2]*.92],1).clip(0,248);ART[k]=(a.astype(np.uint8),m)
blues('thatch')
X=[]
for k,w in dict(hut=1,thatch=1.2,tree=1,boat=.7,lilyA=.5,lilyB=.3).items():
    a,m=ART[k];u,n=np.unique(a[m].astype(float),axis=0,return_counts=True);X.append(np.repeat(u,np.ceil(np.sqrt(n/n.sum()*4000)*w).astype(int),0))
X=np.concatenate(X)*np.array([1.18,1.41,1.18]);b=None
for sd in range(20):
    np.random.seed(sd);c,l=kmeans2(X,15,minit='++',seed=sd,iter=80);e=((X-c[l])**2).sum(1).mean()
    if b is None or e<b[0]:b=(e,c)
PAL=np.r_[[[0,0,0]],np.round(b[1]/np.array([1.18,1.41,1.18])/8).clip(0,31)*8];print('palette',round(b[0]**.5,1))
seen={}
for t in range(1,1024):
    z=PT_[t] if t<512 else T[t-512]
    if z.any() and not(t>511 and t in free):seen.setdefault(z.astype(np.uint8).tobytes(),t)
def tile(q,m,p=12,pal=PAL,ban=()):
    if not m.any():return 0
    e_=((q.astype(float)[:,:,None]-pal[None,None,1:])**2*np.array([1.4,2,1.4])).sum(3)
    for b_ in ban:e_[:,:,b_-1]=1e9
    z=np.where(m,e_.argmin(2)+1,0).astype(np.uint8)
    for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
        if v.tobytes() in seen:return seen[v.tobytes()]|f|p<<12
    t=free.pop(0);T[t-512]=z;seen[z.tobytes()]=t;return t|p<<12
IDX={}
def ent(i):return [int(v) for v in(PM[i] if i<512 else SM[i-512])]
def att(i):return int(PA[i] if i<512 else SA[i-512])
for i in range(1024):
    if any(ent(i)) or i==0:IDX.setdefault((tuple(ent(i)),att(i)),i)
def block(e,a):
    k=(tuple(e),a)
    if k not in IDX:i=fb.pop(0);SM[i-512]=e;SA[i-512]=a;IDX[k]=i
    return IDX[k]
def add(k,x,y,dx=0,dy=0,over=1,free_=()):
    a,m=ART[k];h,w=m.shape;H,W=-(-(h+dy)//16),-(-(w+dx)//16);A=np.zeros((H*16,W*16,3),np.uint8);M=np.zeros((H*16,W*16),bool);A[dy:dy+h,dx:dx+w]=a;M[dy:dy+h,dx:dx+w]=m
    for ty in range(H):
        for tx in range(W):
            q=(slice(ty*16,ty*16+16),slice(tx*16,tx*16+16))
            if not M[q].any():continue
            v=int(d[y+ty,x+tx]);e=ent(v&1023);col=v>>10&3
            if not any(e[:4]):e=e[4:8]+[0]*4+e[8:]
            for i in range(4):
                s=(slice(i//2*8,i//2*8+8),slice(i%2*8,i%2*8+8));t=tile(A[q][s],M[q][s])
                if not t:continue
                if ty<over:e[8+i]=t
                elif M[q][s].all():e[i]=t;e[4+i]=0
                elif not e[4+i]:e[4+i]=t
                else:e[8+i]=t
            if ty>=over and (tx,ty) not in free_:col=1
            d[y+ty,x+tx]=block(e,att(v&1023))|col<<10|v&0xF000
# ---- the yard's south side opens to the lake
def put(x,y,i,c=0,e=3):d[y,x]=i|c<<10|e<<12
for x in(23,24,25):put(x,35,0)
for k,i in enumerate((116,117,118)):put(23+k,40,i)
for x,y in((23,39),(24,39),(25,39)):put(x,y,0)
for y in range(36,40):                                 # the yard was closed before, nobody could stand here
    for x in range(19,27):
        i=int(d[y,x])&1023
        if i in(0,3,4,5,6,39,40,41,42) or x>=24:d[y,x]=int(d[y,x])&~0xC00
for x in range(16,28):
    if int(d[41,x])&1023==0:d[41,x]=int(d[41,x])&~0xC00
# ---- the hidden path to the first portal: whole trees in even rows, a small clearing
T_TOP=([0x7005,0x7006,0x7007,0x7008],[0x7406,0x7405,0x7408,0x7407]);T_MID=([0x700d,0x700e,0x700f,0x7010],[0x740e,0x740d,0x7410,0x740f]);T_BOT=([0x7011,0x7012,0x7013,0x7014],[0x7412,0x7411,0x7414,0x7413]);OL=[0,0x7080,0,0x7081];OR=[0x7480,0,0x7481,0];LAWN=[0x7001,0x7002,0x7003,0x7004]
TREES=[(4,y) for y in(5,7,9,11,13)]+[(6,y) for y in(4,6,8,10,12)]+[(7,1)]+[(x,2) for x in range(9,27,2)]+[(x,4) for x in range(12,26,2)]+[(x,9) for x in range(8,28,2)]+[(x,11) for x in range(9,27,2)]+[(x,13) for x in(10,12,14,16)]
C={}
for x,y in TREES:
    for k in(0,1):C.setdefault((x+k,y-1),{})['top']=T_TOP[k];C.setdefault((x+k,y),{})['mid']=T_MID[k];C.setdefault((x+k,y+1),{})['bot']=T_BOT[k]
    C.setdefault((x-1,y),{}).setdefault('ov',[]).append(OL);C.setdefault((x+2,y),{}).setdefault('ov',[]).append(OR)
TT={v&0x3FF for q in T_TOP+T_MID+T_BOT+(OL,OR) for v in q if v}
GRASS={(x,6) for x in range(15,27)}|{(x,7) for x in range(13,25)};GR={15:1,0:7,1:11,2:14,3:15,4:19,5:22,6:23,7:27,8:28,9:29,10:30,11:31,12:32,13:35,14:36}
for y in(9,10,11,12):d[y,28]=16|3<<12
FLW={(20,13):3,(23,13):5,(25,12):2,(21,12):2,(8,12):2,(26,13):4,(8,4):3,(11,8):0,(27,3):4,(27,5):6,(12,7):0,(8,7):5}
for y in range(3,15):
    for x in range(6,28):
        o=int(OLD[y,x]);g=0
        if y>=13 and not any((int(v)&1023) in TT for v in ent_old(o&1023)):g=o&1023
        if (x,y) in GRASS:g=GR[int((x,y-1) in GRASS)|int((x+1,y) in GRASS)<<1|int((x,y+1) in GRASS)<<2|int((x-1,y) in GRASS)<<3]
        elif FLW.get((x,y)) and not C.get((x,y)):g=FLW[x,y]
        elif (x,y)==(27,4):g=2
        e=ent(g);a=att(g);col=1 if g==2 or y>=12 or (x<8 and y<12) else 0;c=C.get((x,y))
        if c:
            base,mid,top=e[:4],e[4:8],e[8:]
            if not any(base):base,mid=mid,[0]*4
            if 'bot' in c:base,mid,top=list(c['bot']),[0]*4,[0]*4;col=1;a=0
            if 'mid' in c:base,mid,top=LAWN,list(c['mid']),[0]*4;col=1;a=0
            elif 'ov' in c:
                q=[0]*4
                for v in c['ov']:q=[p or r for p,r in zip(v,q)]
                if not any(mid):mid=q
                elif not any(top):top=q
            if 'top' in c:top=list(c['top'])
            if base==LAWN and not any(mid) and any(top):e=[0]*4+LAWN+top
            elif not any(mid):e=[0]*4+list(base)+list(top)
            else:e=list(base)+list(mid)+list(top)
            g=block([int(v) for v in e],a)
        d[y,x]=g|col<<10|3<<12
SEA=ent(97)

W_=lambda x,y,c=1,e=0:put(x,y,97,c,e)
sys.path.insert(0,'/home/claude/w/coast');os.chdir('/home/claude/w/coast');import art as CA;os.chdir('/home/claude/w/lakev')
pa,pm=CA.comp(4418,795)
PLKA={r+c:(pa[y:y+16,x:x+16],pm[y:y+16,x:x+16]) for r,y in(('t',0),('m',19),('b',41)) for c,x in(('l',0),('c',16),('r',32))}
u=np.concatenate([pa[pm]]).astype(float);pbest=None;src={**{k:np.array(P.pals[k],float) for k in range(6)},**{k:np.array(S.pals[k],float) for k in range(6,12)}};src[12]=PAL
kp=int(np.bincount([v>>12 for v in ent(902) if v&1023]).argmax());km=min(src,key=lambda k:((u[:,None]-src[k][None,1:])**2).sum(2).min(1).mean());print('planks use palette',kp,((u[:,None]-src[kp][None,1:])**2).sum(2).min(1).mean()**.5)
def plank(x,y,k):
    A,M=PLKA[k];e=[0]*12;w=SEA[:4] if any(SEA[:4]) else SEA[4:8]
    for i in range(4):
        q=(slice(i//2*8,i//2*8+8),slice(i%2*8,i%2*8+8));t=tile(A[q],M[q],kp,src[kp],[i for i in range(1,16) if src[kp][i][1]>=src[kp][i][0] and src[kp][i][2]<src[kp][i][1]+20])
        if M[q].all():e[i]=t
        else:e[i]=w[i];e[4+i]=t
    if k[0]=='b':d[y,x]=block(e,EN['MB_OCEAN_WATER'])|1<<12
    else:d[y,x]=block(e,0)|3<<12
for x,y in((24,43),(18,46),(19,46),(18,47),(19,47)):W_(x,y)
for x in range(12,26):
    for y in(43,44):plank(x,y,'m'+('l' if x==12 else 'r' if x==25 else 'c'))
    plank(x,45,'b'+('l' if x==12 else 'r' if x==25 else 'c'))
for y in(41,42):
    for k,x in enumerate((23,24,25)):plank(x,y,'m'+'lcr'[k])
add('hut',12,39,dx=2,dy=9,over=2)
add('boat',17,46,dx=0,dy=0,over=0);add('boat',8,41,dx=4,dy=2,over=0)
add('thatch',23,18,dx=5,dy=5,over=2);add('tree',32,31,dx=2,dy=13,over=2)
rnd=np.random.RandomState(4);wat=[(x,y) for y in range(14,48) for x in range(7,53) if all((int(d[b,a])&1023)==97 for a in(x-1,x,x+1) for b in(y-1,y,y+1))]
near=[(x,y) for x,y in wat if any((int(d[b,a])&1023)!=97 for a in range(max(0,x-2),x+3) for b in range(max(0,y-2),y+3))]
rnd.shuffle(near);used=[]
for x,y in near:
    if len(used)>=30:break
    c=[q for q in used if abs(q[0]-x)+abs(q[1]-y)<=1];g=[q for q in used if abs(q[0]-x)+abs(q[1]-y)<=6]
    if c or (g and rnd.rand()<.35) or (not g and len(used)>16) or 26<=x<=32:continue
    add('lilyA' if rnd.rand()<.4 else 'lilyB',x,y,over=0);used.append((x,y))
    for a,b in((1,0),(0,1),(1,1)):
        if (x+a,y+b) in near and rnd.rand()<.45 and (int(d[y+b,x+a])&1023)==97:add('lilyB' if rnd.rand()<.6 else 'lilyA',x+a,y+b,over=0);used.append((x+a,y+b))
# lanes for the Pokemon that swim: open water one step lower than the shore, closed all around
LANE=[((9,24),(13,24)),((47,28),(51,28)),((34,43),(38,43)),((9,34),(12,34)),((41,14),(45,14))]
for (x0,y),(x1,_) in LANE:
    for x in range(x0,x1+1):
        if int(d[y,x])&1023==97:W_(x,y,0,1)
        else:print('lane blocked',x,y,int(d[y,x])&1023)
print('left',len(free),'tiles',len(fb),'blocks')
np.savez('final.npz',d=d,SM=SM,SA=SA,T=T,PAL=PAL)
m=mapr.Map('LAYOUT_LITTLEROOT_TOWN');m.d=d;m.S.meta=SM.ravel();m.S.tiles=T;m.S.pals[12]=[tuple(int(v) for v in c) for c in PAL];m.cache={};i=m.render(d).convert('RGB');i.save('/tmp/fr/ev.png')
