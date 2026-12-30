import sys,os,json;sys.path[:0]=['/home/claude/w/harvest','/home/claude/w/coast'];sys.argv=['x'];HERE=os.getcwd();os.chdir('/home/claude/w/coast')
from route import *
import core,art2,json
from art import box,sheet2
os.chdir(HERE)
SRC='/home/claude/w/harvest/old.bin'
if not os.path.exists(SRC):import shutil;shutil.copy('/home/claude/repo/data/layouts/OldaleTown/map.bin' if os.path.exists('/home/claude/repo/data/layouts/OldaleTown/map.bin') else '/home/claude/repo/'+MR.LAY['LAYOUT_OLDALE_TOWN']['blockdata_filepath'],SRC)
if not os.path.exists('oldart.pkl'):                   # the town's own buildings, taken from the map as it stood
    import pickle;o=MR.Map('LAYOUT_OLDALE_TOWN');r=np.array(o.render().convert('RGB'));L0=np.asarray(o.metat(0));D={}
    for k,(x0,y0,x1,y1) in dict(blue=(9,10,15,16),tower=(31,10,37,18),center=(28,23,35,29),marts=(9,24,15,28),brown=(9,31,15,36),orange=(35,21,41,27)).items():
        q=r[y0*16:y1*16,x0*16:x1*16];b=np.tile(L0,(y1-y0,x1-x0,1));d=np.abs(q.astype(int)-b).sum(2)>12;sand=(q[...,0]>q[...,2]+60)&(q[...,0]>200)&(q[...,1]>170)&(q[...,1]<215)
        d&=~sand;d[:18 if k=='tower' else 0]=False;l,n=nd.label(d);s=np.bincount(l.ravel());s[0]=0;m=nd.binary_fill_holes(l==s.argmax() if k!='tower' else nd.binary_closing(np.pad(d&(np.arange(d.shape[1])<81)[None],3),iterations=2)[3:-3,3:-3]);m=nd.binary_opening(m,np.ones((3,3)));l,n=nd.label(m);s=np.bincount(l.ravel());s[0]=0;m=l==s.argmax();yy,xx=np.nonzero(m)
        D[k]=(q[yy.min():yy.max()+1,xx.min():xx.max()+1],m[yy.min():yy.max()+1,xx.min():xx.max()+1],x0*16+int(xx.min()),y0*16+int(yy.min()))
    pickle.dump(D,open('oldart.pkl','wb'))
import pickle;OA=pickle.load(open('oldart.pkl','rb'))
for k,(a,m,x,y) in OA.items():ART[k]=(a.copy(),m.copy())
C_=art2.cut
def white(a,m):b=(a>=250).all(2);return a,m&~b
ART.update(bigtree=art2.pick(585,195)[:2],atree=C_(369,62,416,114),hay1=art2.pick(465,262)[:2],hay2=art2.pick(505,262)[:2],stack=white(*art2.pick(565,285)[:2]),logs=art2.pick(470,137)[:2],stumpA=C_(331,113,364,147),stallw=C_(1153,17,1217,65),stallg=C_(1137,81,1201,134),cloth=art2.pick(1400,105)[:2])
def tidy(k):a,m=ART[k];l,n=nd.label(m,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;ART[k]=(a,l==s.argmax())
for k in('atree','stumpA'):tidy(k)
a,m=sheet2(1920,1394);ART['orange']=box(a[:80,::-1],m[:80,::-1],34,70,(88,56,32),(168,96,40),(216,128,64),(248,248,248))
a,m=ART['bigtree'];f=a.astype(float);y=np.arange(a.shape[0])[:,None]<56;g=np.clip(f*np.array([1.18,.92,.42])+np.array([10,6,0]),0,255);ART['bigtree']=(np.where(y[...,None],g,f).astype(np.uint8),m)
def leafpile():
    i=Image.new('RGBA',(32,24),(0,0,0,0));d=ImageDraw.Draw(i);r=np.random.RandomState(3);K='70301c'
    d.ellipse((2,14,29,23),fill=CL('a05828'));L=[]
    for k in range(120):
        x=r.randint(3,28);h=9*(1-((x-15.5)/13)**2);y=20-r.rand()*max(1,h+6)*.95;L.append((y,x))
    for y,x in sorted(L):c=CL(('d86028','e88830','c04028','f0b848','a83820')[r.randint(5)]);y=int(y);d.rectangle((x-1,y-1,x+1,y),fill=CL(K));d.rectangle((x-1,y-2,x,y-1),fill=c);d.point((x-1,y-2),fill=CL('f8d880') if r.rand()<.25 else c)
    a=np.array(i);return a[...,:3],a[...,3]>0
ART['pile']=leafpile()
WH=art2.cut(321,289,369,337)
ORANGE=dict(zip((1,5,6,7,8,9,10,11,12),('ffe080','f8b048','f09838','e08030','e88828','c86828','b05020','904020','602820')))
RED=dict(zip((1,5,6,7,8,9,10,11,12),('f8c070','e87848','d85838','c84830','d04828','b03828','982828','782028','501820')))
GOLD=dict(zip((1,5,6,7,8,9,10,11,12),('fff8a8','f0d858','e0c040','d0a830','d8b028','b08828','907020','705820','504018')))
swap=lambda e,p:[(int(v)&0xFFF|p<<12) if int(v) and int(v)>>12==7 else int(v) for v in e]
class Town2(Town):
    def __init__(s,w,h):super().__init__(w,h);s.tp={}
    def bake(s,zone,primrows=()):
        s.tr=sorted(set(s.tr),key=lambda t:(t[1],t[0]));C={}
        for x,y in s.tr:
            f=lambda e:swap(e,s.tp.get((x,y),7))
            for k in(0,1):C.setdefault((x+k,y-1),{})['top']=f(T_TOP[k]);C.setdefault((x+k,y),{})['mid']=f(T_MID[k]);C.setdefault((x+k,y+1),{})['bot']=f(T_BOT[k])
            C.setdefault((x-1,y),{}).setdefault('ov',[]).append(f(OL));C.setdefault((x+2,y),{}).setdefault('ov',[]).append(f(OR))
        for y in range(s.h):
            for x in range(s.w):
                gi=int(s.g[y,x]);e=ENT(gi);a=ATT(gi);col=int(s.col[y,x]);c=C.get((x,y));el=getattr(s,'elev',{}).get((x,y),3);pr=y in primrows;ps=s.ps.get((x,y))
                if ps and gi in(2,56,57):gi=block(swap(e,ps),a);e=ENT(gi)
                if c:
                    base,mid,top=e[:4],e[4:8],e[8:]
                    if not any(base) or full(mid):base,mid=(mid if full(mid) else base),[0]*4
                    if 'bot' in c:base,mid,top=list(c['bot']),[0]*4,[0]*4;col=1;a=0
                    if 'mid' in c:base,mid,top=LAWN,list(c['mid']),[0]*4;col=1;a=0
                    elif 'ov' in c and not (col==1 and gi!=0 and gi not in(2,56,57,319)):
                        o=[0]*4
                        for q in c['ov']:o=[p or r for p,r in zip(q,o)]
                        if not any(mid):mid=o
                        elif not any(top):top=o
                    if 'top' in c:top=list(c['top']);col=col or 0
                    if base==LAWN and not any(mid) and not any(top):e=ENT(0)
                    elif base==LAWN and not any(mid) and any(top):e=[0]*4+LAWN+top
                    elif not any(mid):e=[0]*4+list(base)+list(top)
                    else:e=list(base)+list(mid)+list(top)
                    gi=block(e,a,pr)
                s.d[y,x]=gi|col<<10|el<<12
OR_,RD_,GD_=4,6,4;PILES=[(15,15),(7,30),(38,20),(17,36),(28,37)]
OLD=np.fromfile(SRC,'<u2').reshape(49,50)
P_OLD=np.asarray(TS('gTileset_EvermereOutdoors').meta).reshape(-1,12)
TREEIDS={v for v in[0x7005,0x7006,0x7007,0x7008,0x700d,0x700e,0x700f,0x7010,0x7011,0x7012,0x7013,0x7014,0x7080,0x7081]}
def town2():
    t=Town2(50,49);t.special={};t.plank={};t.taken=set();t.warn=[];t.ps={};old=MR.Map('LAYOUT_ROUTE102');old.d=OLD;old.h,old.w=OLD.shape;old.P=TS('gTileset_EvermereOutdoors');old.S=TS('gTileset_BellinTown')
    OS=np.asarray(old.S.meta).reshape(-1,12);trees=[]
    for y in range(49):
        for x in range(50):
            i=int(OLD[y,x])&1023;c=int(OLD[y,x])>>10&3;e=[int(v)&~0xC00 for v in(P_OLD[i] if i<512 else OS[i-512])]
            if any(int(v)==0x700d for v in(P_OLD[i] if i<512 else OS[i-512])):trees.append((x,y))
            if i>=512 or any(v in TREEIDS for v in e) or i in(88,89,90,96,97,98,92,93,100,101,104,105,106,94,112,113,120,121,131,132,136,319,3,4,5,6):t.put(x,y,0,0)
            else:t.put(x,y,i,c)
            if i in(131,132,136):t.put(x,y,0,0)
    for y in range(9,40):                              # lawn that carried a tree's edge over a path
        for x in range(50):
            if t.g[y,x]==0 and int(OLD[y,x])&1023>=512:pass
    for y in range(29,40):
        for x in range(25,46):
            if t.g[y,x] in(2,56,57):t.put(x,y,0,0)
    for y in range(9,40):
        for x in range(50):
            if t.g[y,x]==56 and t.g[y+1,x]!=57 or t.g[y,x]==57 and t.g[y-1,x]!=56:t.put(x,y,0,0)
    U=[(x,y) for x,y in trees]
    keepout=[(16,22,18,25),(14,31,17,33),(41,27,43,30),(44,20,46,23),(5,24,7,27),(28,14,30,17),(9,10,14,16),(30,10,36,18),(28,23,35,29),(9,23,14,28),(9,31,14,36),(35,21,40,27),(21,18,28,25),(26,29,45,39)]
    tr=[q for q in U if not any(a<=q[0]+1 and q[0]<=c and b<=q[1]+1 and q[1]-1<=d for a,b,c,d in keepout)]
    tr+=[(44,31),(46,32),(44,37),(46,38),(46,34),(15,12),(28,12)];tr=[q for i,q in enumerate(tr) if not any(abs(q[0]-r[0])<2 and abs(q[1]-r[1])<2 for r in tr[:i])]
    # the woods at both sides: staggered rows without gaps, and an uneven edge
    ed_=np.random.RandomState(21);tr=[q for q in tr if not(9<q[1]<40 and (q[0]<7 or q[0]>41))];bl=lambda x,y:any(a<=x+1 and x<=c and b<=y+1 and y-1<=d for a,b,c,d in keepout+[(7,30,9,32),(38,20,41,22)])
    for r_,y in enumerate(range(10,39,2)):
        o_=r_%2;li=4+int(round(1.4*np.sin(y*.55)+ed_.rand()*1.2));ri=43-int(round(1.5*np.sin(y*.47+1)+ed_.rand()*1.2))
        for x in range(-1+o_,50,2):
            if (x+1<=li or x>=ri) and not bl(x,y):tr.append((x,y))
    rnd=np.random.RandomState(5)
    for x,y in tr:
        t.tree((x,y))
        if 10<=y<=38:
            edge=min(1,(min(y-9,39-y))/4.)
            if rnd.rand()<.35+.6*edge:t.tp[x,y]=int(rnd.choice([OR_,RD_,GD_],p=[.35,.4,.25]))
    PI={8,9,10,12,13,16,17,18,20,21,24,25,26};m=np.zeros((51,50),bool)
    for y in range(49):
        for x in range(50):m[y,x]=int(OLD[y,x])&1023 in PI
    m[49:]=m[48];n=m.copy();n[35:37,24:36]=1
    for y in range(33,39):
        for x in range(20,38):
            if n[y,x]:t.put(x,y,path_id(n,x,y),0)
    for k in('blue','tower','center','marts','brown'):
        a,mm,px,py=OA[k];t.add(k,px//16,py//16,dx=px%16,dy=py%16,over=1,door={'blue':(11,15),'center':(31,28),'marts':(11,27),'brown':(11,35)}.get(k) and (dict(blue=11,center=31,marts=11,brown=11)[k]-px//16,dict(blue=15,center=28,marts=27,brown=35)[k]-py//16))
    t.add('orange',36,22,over=1)
    t.add('bigtree',22,19,dx=5,dy=0,over=3)
    t.add('stallg',26,31,dy=11,over=2);t.add('stallw',31,32,dy=0,over=1)
    t.add('stack',40,31,dx=0,dy=8,over=1);t.add('hay2',37,33,dx=2,dy=0,over=0);t.add('hay1',35,32,dx=2,dy=4,over=0);t.add('hay1',25,37,dx=2,dy=4,over=0);t.add('logs',8,30,dx=6,dy=12,over=1) if 0 else t.add('logs',14,31,dx=6,dy=12,over=1);t.add('stumpA',41,27,dx=6,dy=0,over=0);t.add('cloth',32,37,dx=5,dy=2,over=0,solid=False)
    t.add('atree',16,22,dx=0,dy=12,over=2);t.add('atree',44,20,dx=0,dy=12,over=2);t.add('atree',5,24,dx=0,dy=12,over=2);t.add('atree',28,14,dx=0,dy=12,over=2);t.add('atree',43,25,dx=0,dy=12,over=2) if 0 else None
    for x,y in PILES:t.add('pile',x,y,dy=8,over=1)
    # the wheat: rounded block of any size from the nine pieces
    def wheat(x0,y0,x1,y1):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                q=(0 if y==y0 else 2 if y==y1 else 1,0 if x==x0 else 2 if x==x1 else 1);k='wh%d%d'%q;ART[k]=(WH[0][q[0]*16:q[0]*16+16,q[1]*16:q[1]*16+16],WH[1][q[0]*16:q[0]*16+16,q[1]*16:q[1]*16+16]);t.add(k,x,y,over=0);t.taken.add((x,y))
    wheat(33,30,43,31) if 0 else wheat(36,36,43,38)
    wheat(33,38,41,39) if 0 else None
    for x,y,i in((22,16,0),(14,25,0),(21,33,0),(25,32,0),(34,25,0),(40,27,0)):
        for k,j in enumerate((607,615,623)):t.put(x,y+k-1 if 0 else y+k,j,int(k==2));t.taken.add((x,y+k))
    t.put(34,28,int(OLD[28,34])&1023 if int(OLD[28,34])&1023<512 else 51,1);t.put(35,18,51,1)
    for k,x,y,dx,dy,ov,dr,op,so in t.obj:
        A,M=padded(k,dx,dy)
        for ty in range(A.shape[0]//16):
            for tx in range(A.shape[1]//16):t.taken.add((x+tx,y+ty))
    for x,y in list(t.taken):                          # nothing old under the new things
        if 9<=y<40 and t.g[y,x] in(2,3,4,5,6):t.put(x,y,0,0)
    # planting; people and the ways to the leaf piles keep their room
    import json as _j;ROOM={(o['x'],o['y']) for o in _j.load(open('/home/claude/repo/data/maps/OldaleTown/map.json'))['object_events']}|{(x,y) for y in(22,23) for x in range(33,41)}|{(35,20),(35,21),(35,19),(37,19),(37,20),(36,21)}
    free=[(x,y) for y in range(10,39) for x in range(3,47) if t.g[y,x]==0 and (x,y) not in t.taken and (x,y) not in ROOM and not any(a<=x<=a+1 and b-1<=y<=b+1 for a,b in t.tr)]
    near=lambda x,y:min([abs(x-a)+abs(y-b) for a,b in list(t.tp)+[(24,23)]*3]+[99])
    t.leaf={}
    for x,y in free:
        r=rnd.rand();n_=near(x,y)
        if (x-24)**2+((y-23)*1.3)**2<16 and r<.75 or n_<=3 and r<.38 or r<.06:t.leaf[x,y]=int(rnd.randint(3)),int(rnd.choice([OR_,RD_,GD_]))
    fr=[q for q in free if q not in t.leaf];rnd.shuffle(fr)
    for x,y in fr[:46]:t.put(x,y,int(rnd.choice([3,4,5,6],p=[.35,.1,.45,.1])),0)
    for x,y in fr[46:62]:t.put(x,y,2,1);t.ps[x,y]=int(rnd.choice([OR_,RD_,GD_,7]))
    for x,y in fr[62:]:
        if len([1 for q in t.ps if q[1]<0])>9 or rnd.rand()>.08:continue
        if (x,y+1) in fr[62:] and t.g[y+1,x]==0 and t.g[y,x]==0:t.put(x,y,56,0);t.put(x,y+1,57,1);t.ps[x,y]=t.ps[x,y+1]=int(rnd.choice([OR_,GD_]))
    return t,trees

def leaves():                                          # three scatterings of fallen leaves, colour numbers of the tree palettes
    r=np.random.RandomState(8);o=[]
    for k in range(3):
        z=np.zeros((16,16),np.uint8)
        for x,y in((3,4),(11,2),(7,9),(13,11),(2,13),(9,14)) if k==0 else ((5,2),(12,6),(3,9),(10,12)) if k==1 else ((8,5),(2,3),(13,13),(5,12),(12,1)):z[y,x]=6;z[y,x+1]=r.choice([5,7]);z[min(15,y+1),x]=9
        o.append(z)
    return o
if __name__=='__main__':
    orig={k:v.copy() for k,v in POOL.pals.items()}
    # what the neighbours and the border rows show keeps its place
    keep={int(v)&1023 for v in OLD[:9].ravel()}|{int(v)&1023 for v in OLD[40:].ravel()}|{int(v)&1023 for v in MR.Map('LAYOUT_ROUTE101').d[:10].ravel()}|{int(v)&1023 for v in MR.Map('LAYOUT_ROUTE102').d[-10:].ravel()}
    assert max(keep)<512;keep|={0,2,3,4,5,6,8,9,10,12,13,16,17,18,20,21,24,25,26,51,56,57,64,65,66,72,74,80,81,82,116,117,118}
    print('palettes the kept blocks need',sorted({int(v)>>12 for k in keep for v in PM[k] if int(v)&1023}))
    tl={int(v)&1023 for k in keep for v in PM[k]}|{v&1023 for q in list(T_TOP)+list(T_MID)+list(T_BOT)+[OL,OR] for v in q}|{int(v)&1023 for r in SM for v in r}
    for k in range(1,512):
        if k not in keep:PM[k]=0;PA[k]=0
    IDX.clear()
    for i in range(1024):
        e=ENT(i)
        if any(e) or i==0:IDX.setdefault((tuple(e),ATT(i)),i)
    pt.FP[:]=[k for k in range(1,512) if k not in keep];fr=[t for t in range(1,512) if t not in tl]
    for q in fr:POOL.TP[q]=0;[POOL.seen.pop(b) for b in [b for b,v in POOL.seen.items() if v==q]]
    POOL.free+=fr;print('tiles',len(POOL.free),'blocks',len(pt.FP)+len(pt.FS))
    p7=np.array(POOL.pals[7])
    for n,R_ in((OR_,ORANGE),(RD_,RED)):
        p=p7.copy()
        for i,h in R_.items():p[i]=CL(h)
        POOL.pals[n]=p
    GR={9:['marts','blue','tower'],10:['center','brown','orange','stallw','stallg','cloth'],12:['hay1','hay2','stack','wheat','bigtree','atree','logs','stumpA','pile']}
    ART['wheat']=WH;GL=(88,152,232)
    for k in('tower','marts'):                         # window glass in a colour of its own, to light up at night
        a,m=ART[k];a=a.copy();q=m&(a[...,2].astype(int)>a[...,0].astype(int)+50)&(np.arange(m.shape[0])[:,None]>(50 if k=='tower' else 36));a[q]=GL;ART[k]=(a,m)
    for g,ks in GR.items():
        zz=[]
        for k in ks:
            a,m=ART[k];u,n=np.unique(a[m].astype(float),axis=0,return_counts=True);n=np.ceil(np.sqrt(n/n.sum()*4000)).astype(int);zz.append(np.repeat(u,n,0));POOL.lock[k]=[g]
        X=np.concatenate(zz)*np.array([1.18,1.41,1.18]);bst=None
        for sd in range(12):
            np.random.seed(sd);c,l=kmeans2(X,15,minit='++',seed=sd,iter=80);e=((X-c[l])**2).sum(1).mean()
            if bst is None or e<bst[0]:bst=(e,c,l)
        c=bst[1]/np.array([1.18,1.41,1.18]);POOL.pals[g]=np.r_[[[0,0,0]],np.round(c/8).clip(0,31)*8];
        if g==9:i=int(np.abs(POOL.pals[g][1:]-np.array(GL)).sum(1).argmin())+1;pop=np.bincount(bst[2],minlength=15);D9=[(np.abs(POOL.pals[g][1:]-POOL.pals[g][q]).sum(1)+(np.arange(1,16)==q)*999).min()*max(1,pop[q-1])*(9 if q==i else 1) for q in range(1,16)];i=int(np.argmin(D9))+1;POOL.pals[g][i]=GL;POOL.lock['blue']=[9,-i];json.dump({9:[i],10:[j for j in range(1,16) if POOL.pals[10][j][2]>POOL.pals[10][j][0]+60]} if 10 in POOL.lock.get('center',[]) and 0 else {9:[i]},open('lit.json','w'))
        if g==10:q=json.load(open('lit.json'));q['10']=[j for j in range(1,16) if POOL.pals[10][j][2]>POOL.pals[10][j][0]+60];json.dump(q,open('lit.json','w'))
        print('palette',g,ks,round(bst[0]**.5,1))
    for a in(0,1,2):
        for b in(0,1,2):POOL.lock['wh%d%d'%(a,b)]=[12]
    POOL.tol=float(os.environ.get('TOL','5'))
    t,tr=town2();t.finish()
    LV=leaves()
    def raw(z):
        if not z.any():return 0
        for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
            if v.tobytes() in POOL.seen:return POOL.seen[v.tobytes()]|f
        q=POOL.free.pop(0);POOL.store(q,z);POOL.seen[z.tobytes()]=q;return q
    for (x,y),(k,p) in t.leaf.items():
        v=int(t.d[y,x]);i=v&1023
        if i!=0:continue
        t.d[y,x]=block([int(q) for q in LAWN]+[(raw(LV[k][a*8:a*8+8,b*8:b*8+8].copy()) or 0)|(p<<12 if LV[k][a*8:a*8+8,b*8:b*8+8].any() else 0) for a in(0,1) for b in(0,1)]+[0]*4,0)|3<<12
    d=np.asarray(t.d);d[:9]=OLD[:9];d[40:]=OLD[40:]
    for y in range(9,40):
        for x in range(50):
            if int(d[y,x])>>12==0:d[y,x]=int(d[y,x])|3<<12
    for x,y in((11,15),(11,35),(31,28),(11,27)):
        i=int(d[y,x])&1023;d[y,x]=int(d[y,x])|0x400
        if i>511:SA[i-512]=EN_['MB_ANIMATED_DOOR']
        else:PA[i]=EN_['MB_ANIMATED_DOOR']
    print('OVER',getattr(POOL,'over',0),'tiles',len(POOL.free),'folded',POOL.fold,'metas',len(pt.FS),len(pt.FP))
    np.savez('final.npz',d=d,PM=PM,PA=PA,SM=SM,SA=SA,TP=POOL.TP,T=POOL.T,**{'pal%d'%k:v for k,v in POOL.pals.items()})
    P.tiles=POOL.TP;P.meta=PM.ravel();S.meta=SM.ravel();S.tiles=POOL.T
    for k,v in POOL.pals.items():(P if k<6 else S).pals[k]=[tuple(int(q) for q in c) for c in v]
    m=Map('LAYOUT_ROUTE102');m.P=P;m.S=S;m.cache={};i=m.render(d).convert('RGB');i.save('/tmp/fr/b2.png');i=i.resize((1600,1568),0);D=ImageDraw.Draw(i,'RGBA')
    for y,x in np.ndindex(d.shape):
        if int(d[y,x])>>10&3:D.rectangle((x*32,y*32,x*32+31,y*32+31),fill=(255,0,0,60))
    for x in range(0,50,2):D.text((x*32+2,0),str(x),fill=(255,255,0))
    for y in range(0,49,2):D.text((0,y*32+2),str(y),fill=(255,255,0))
    i.save('/tmp/fr/b2c.png')
