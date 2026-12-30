"""Route 102: one long ridge with two ledges behind it, woods and meadows; the square hills and the rows of little trees are gone.
Road, water, bridges, houses, people and the border with Bellin stay as they are."""
import sys;sys.path[:0]=['/home/claude/w/mount','/home/claude/w']
from kit import *
import subprocess
git=lambda p:subprocess.run(['git','-C',R,'show','backup-before-r102:'+p],capture_output=True).stdout
L_=next(l for l in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if l.get('id')=='LAYOUT_ROUTE102');W,H=77,45
d0=np.frombuffer(git(L_['blockdata_filepath']),'<u2').reshape(H,W).copy();ID=(d0&1023).astype(int);SD='data/tilesets/secondary/evermere_route'
open('/tmp/r102m','wb').write(git(SD+'/metatiles.bin'));open('/tmp/r102a','wb').write(git(SD+'/metatile_attributes.bin'))
k=Kit('EvermereAutumn','EvermereRoute',range(1024));sm=np.fromfile('/tmp/r102m','<u2').reshape(-1,12).astype(int);k.M[512:512+len(sm)]=sm;k.A[512:512+len(sm)]=np.fromfile('/tmp/r102a','<u2')
k.idx={};[k.idx.setdefault((tuple(int(v) for v in k.M[i]),int(k.A[i])),i) for i in range(1024) if k.M[i].any()];k.fm=[i for i in range(513,1008) if not k.M[i].any()];n0=len(k.fm)
LAWN=[0x7001,0x7002,0x7003,0x7004];k.map(W,H,LAWN);k.block=ID.copy();k.col=(d0>>10&3).astype(int);k.elev=(d0>>12).astype(int)
TREES={33,34,40,41,42,43,49,50,56,57,204,205,207,210,268,271,343,418,460,935};CLF={64,65,66,72,74,80,81,82,116,117,118,227,327,407,316};GRS={15:1,0:7,1:11,2:14,3:15,4:19,5:22,6:23,7:27,8:28,9:29,10:30,11:31,12:32,13:35,14:36};SOFT={2,3,4,5,6,319}|set(GRS.values())
clr=np.isin(ID,list(TREES|CLF|SOFT));clr[37:,44:]=0;clr[38:]=0;clr[:3,54:60]=0;clr[34:,44:]=0;clr[28:,47:49]&=~np.isin(ID[28:,47:49],[0])
for y,x in np.argwhere(clr):k.block[y,x]=-1;k.col[y,x]=0;k.elev[y,x]=3;k.att[y,x]=0
ev=json.load(open(R+'data/maps/Route102/map.json'));EV={(e['x'],e['y']) for q in('object_events','warp_events','bg_events') for e in ev[q]}
free=clr|(ID==0);free[38:]=0;free[37:,44:]=0;free[34:,44:]=0                        # where something new may stand
for x,y in EV:
    for a in(-1,0,1):
        for b in(-1,0,1):
            if 0<=y+b<H and 0<=x+a<W:free[y+b,x+a]=0
def ledge(prof,left,right,share=()):
    T=np.zeros((H,W),bool)
    for a,b,r in prof:T[:r+1,a:b+1]=1
    g=lambda x,y:bool(T[min(max(y,0),H-1),x]) if 0<=x<W else False
    for y,x in np.argwhere(T):
        n=1;e,s,w=g(x+1,y),g(x,y+1),g(x-1,y)
        i=80 if not s and not w else 82 if not s and not e else 81 if not s else 72 if not w else 74 if not e else 227 if not g(x-1,y+1) else 327 if not g(x+1,y+1) else None
        if x in share:i=(80 if x==min(share) else 82) if i in(80,81,82) else None if i in(227,327) else 72 if x==min(share) else 74
        if i is None:continue
        k.block[y,x]=i;k.col[y,x]=1;k.elev[y,x]=3;free[y,x]=0
    return T
U=ledge([(29,30,9),(31,42,11),(43,45,13),(46,49,14),(50,55,15),(56,66,16),(67,69,15),(70,71,13)],0,0)
B_=ledge([(44,48,9),(49,53,10),(54,61,11),(62,66,10),(67,71,9)],0,0,share=(44,71));C_=ledge([(44,49,6),(50,53,7),(54,60,8),(61,65,7),(66,71,5)],0,0,share=(44,71))
for x,y in((36,11),(56,8),(56,11),(62,16)):
    for q,i in enumerate((116,117,118)):k.block[y,x+q]=i;k.col[y,x+q]=0;free[y-1:y+2,x+q]=0
free[:12,44]=0
# ---- things that grow
Tt=([5,6,7,8],[0x406,0x405,0x408,0x407]);Tm=([0xd,0xe,0xf,0x10],[0x40e,0x40d,0x410,0x40f]);Tb=([0x11,0x12,0x13,0x14],[0x412,0x411,0x414,0x413]);OL=[0,0x80,0,0x81];OR=[0x480,0,0x481,0]
used=np.zeros((H,W),bool)
def tree(x,y,force=0):                                   # left column, middle row
    c=[(x+i,y+j) for i in(0,1) for j in(-1,0,1)]
    for a,b in c:
        if not(0<=a<W and b<H):return 0
        if b>=0 and (not free[b,a] or k.block[b,a]>=0 and ID[b,a]!=0 or (used[b,a]==1 and b>=y)) :return 0
    for i in(0,1):
        for r,q,l in((y-1,Tt[i],2),(y,Tm[i],1),(y+1,Tb[i],0)):
            if r<0:continue
            k.block[r,x+i]=-1
            for j,v in enumerate(q):k.L[l,r*2+j//2,(x+i)*2+j%2]=v|0x7000
            used[r,x+i]=1 if r>=y else max(used[r,x+i],0);k.col[r,x+i]=1
    for i,q in((-1,OL),(2,OR)):
        if 0<=x+i<W and free[y,x+i] and k.block[y,x+i]<=0 and k.col[y,x+i]==0:
            k.block[y,x+i]=-1
            for j,v in enumerate(q):
                if v:k.L[1,y*2+j//2,(x+i)*2+j%2]=v|0x7000
    return 1
rs=np.random.RandomState(8);nz=nd.gaussian_filter(rs.rand(H+8,W+8),1.7)[4:-4,4:-4];nz=(nz-nz.min())/(nz.max()-nz.min())
def woods(zone,thr):
    n=0
    for r,y in enumerate(range(0,H,2)):
        for x in range(r%2,W-1,2):
            if zone(x,y) and nz[y,x]>thr:n+=tree(x,y)
    return n
print('trees',woods(lambda x,y:45<=x<=70 and y<=2 and not 53<=x<=60,.0),woods(lambda x,y:39<=x<=43 and y<=10 or 45<=x<=48 and y<=4,.12),woods(lambda x,y:x>=66 and y<=4 or x>=72 and y<=16,.15),woods(lambda x,y:41<=x<=46 and 15<=y<=22,.3),woods(lambda x,y:66<=x<=74 and 17<=y<=22,.42),woods(lambda x,y:x<=8 and 21<=y<=28,.25),woods(lambda x,y:8<x<=17 and 21<=y<=27,.5),woods(lambda x,y:22<=x<=27 and 20<=y<=26,.45),woods(lambda x,y:9<=x<=19 and y<=11,.45),woods(lambda x,y:33<=x<=38 and 19<=y<=30,.35),woods(lambda x,y:x<30 and 34<=y<=36,.45),woods(lambda x,y:62<=x<=69 and 9<=y<=14,.55),woods(lambda x,y:30<=x<=33 and y<=4,.3))
def ok(x,y):return 0<=x<W and 0<=y<H and free[y,x] and not used[y,x] and k.col[y,x]==0 and k.block[y,x]<=0 and not k.L[1:,y*2:y*2+2,x*2:x*2+2].any()
def slim(x,y):                                           # a small conifer: tip above, foot solid
    if not(ok(x,y) and ok(x,y+1)):return
    for i,b in((56,y),(57,y+1)):k.block[b,x]=i;used[b,x]=1
    k.col[y+1,x]=1
def one(i,l,c=1):
    for x,y in l:
        if ok(x,y):k.block[y,x]=i;k.col[y,x]=c;used[y,x]=1
def meadow(*l):
    c={(x,y) for x in range(W) for y in range(H) if any(((x-a)/r)**2+((y-b)/s)**2<1 for a,b,r,s in l) and ok(x,y)}
    for _ in range(5):c={q for q in c if ((q[0]+1,q[1]) in c or (q[0]-1,q[1]) in c) and ((q[0],q[1]+1) in c or (q[0],q[1]-1) in c)}
    for x,y in c:k.block[y,x]=GRS[int((x,y-1) in c)|int((x+1,y) in c)<<1|int((x,y+1) in c)<<2|int((x-1,y) in c)<<3];used[y,x]=1
    print('grass',len(c),end=' ')
meadow((47.6,12.4,2.6,1.5),(51,13.4,3,1.5),(54,12.8,1.8,1.4));meadow((50.6,5,2.2,1.6),(52.4,6.0,1.6,1.4));meadow((31.6,8.4,1.7,1.5),(33.4,9.6,2.2,1.4));meadow((40.2,8.2,1.8,1.6),(39,9.8,1.8,1.3));meadow((36,14.4,3,1.5));meadow((11.6,24,2.4,1.7),(13.4,26,2.2,1.6));meadow((24.4,24,2.2,1.6),(26.6,25.8,2.2,1.6));meadow((66.4,20.4,2.2,1.6),(68.4,21.8,2.2,1.4));meadow((40.6,30.4,2.2,1.5),(43,31.6,2,1.4)) if 0 else None;meadow((14,35.4,3,1.4),(11.6,36,2,1.2));meadow((25.4,36,2.2,1.3),(28,35.6,2.4,1.2));meadow((63,13,2,1.4)) if 0 else None;meadow((63.8,5.4,1.8,1.5),(65.2,6.6,1.6,1.2))
print()
for x,y in((28,1),(28,6),(31,5),(41,12),(47,10),(52,9),(61,9),(63,11),(48,7),(62,3),(53,17),(46,17),(60,17),(73,19),(44,16),(28,12),(29,14),(39,14),(35,24),(34,28),(5,30),(12,29),(3,34),(8,35),(20,34),(34,36),(18,35),(32,35),(37,36),(1,34),(40,35),(66,12),(58,17),(49,17),(57,10),(24,29),(27,28),(36,30),(38,29),(45,30),(41,29),(11,3),(18,8),(10,10),(15,7),(69,12),(65,14)):slim(x,y)
one(319,[(50,11),(46,11),(65,12),(60,13),(67,17),(17,34),(33,36),(41,36),(2,36),(29,11),(10,28),(26,27),(13,4),(5,35),(37,29),(43,29),(70,19)]);one(2,[(48,11),(55,9),(64,9),(54,5),(61,6),(43,15),(32,13),(9,27),(6,29),(23,27),(35,29),(44,29),(68,17),(17,5),(14,10),(22,35),(33,35)])
for i,l in((3,((49,9),(62,9),(55,12),(31,11),(38,13),(12,28),(2,29),(25,28),(39,30),(42,32),(71,17),(14,8),(17,35),(65,22),(60,6),(55,6))),(4,((51,9),(59,9),(61,13),(41,10),(33,13),(4,29),(11,30),(27,30),(40,31),(38,31),(45,32),(63,17),(12,7),(6,34),(55,7))),(6,((53,11),(46,8),(63,14),(30,11),(35,13),(7,29),(14,29),(24,28),(41,32),(43,30),(66,18),(13,9),(24,35),(61,5)))):one(i,l,0)
k.block[2,54]=49;k.block[2,55]=50
k.finish();print('new blocks',n0-len(k.fm));d=k.d.copy();d[38:]=d0[38:];d[37:,44:]=d0[37:,44:]
# ---- can everything that could be reached still be reached?
def reach(d):
    ok_=(d>>10&3)==0;S={(50,43)};q=[(50,43)]
    while q:
        x,y=q.pop()
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            c=(x+a,y+b)
            if 0<=c[0]<W and 0<=c[1]<H and ok_[c[1],c[0]] and c not in S:S.add(c);q.append(c)
    return S
a,b=reach(d0),reach(d);near=lambda S,x,y:any((x+i,y+j) in S for i,j in((0,0),(1,0),(-1,0),(0,1),(0,-1)))
print('lost',[(x,y) for x,y in EV if near(a,x,y) and not near(b,x,y)],'shut under people',[(x,y) for x,y in EV if (d0[y,x]>>10&3)==0 and (int(d[y,x])>>10&3)])
W_=[(x,y) for x,y in a if (x,y) not in b and ID[y,x] in(16,17,18,9,25)];print('road lost',W_[:5]);k.show('/tmp/fr/r102.png',walk=int(os.environ.get('WALK','0')))
if len(sys.argv)>1 and sys.argv[1]=='install':
    d.astype('<u2').tofile(R+L_['blockdata_filepath']);k.M[512:].astype('<u2').tofile(R+SD+'/metatiles.bin');k.A[512:].astype('<u2').tofile(R+SD+'/metatile_attributes.bin');print('installed')
