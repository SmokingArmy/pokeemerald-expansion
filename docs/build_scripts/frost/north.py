# ---- Northveil: a town around a frozen lake, and in the lake a ship that has no business up here
import json
land=blob(36,29,33.5,25,81,.045);ground(land,fall=20)
hill=blob(36,7.4,20,6.6,82,.05);raised(hill,24)
LK=Q(blob(33,37,13.5,9.4,83,.07)|blob(44,33,9.6,6.6,86,.07))&land
road(way([(30,56),(30,51),(21,48),(16,42),(14.4,35),(16,28),(21,24.4),(28,23),(37,22.4),(47,21.6),(55,24.4),(59,30)],1.2)|way([(37,22.4),(37,8.6)],1.2)|way([(25,19),(25,23.6)],1.1)|way([(50.5,18.6),(50.5,22.6)],1.1)|way([(11,28),(16,30)],1)|way([(14.4,35),(9,34.4),(5,35)],1.1)|way([(37,22.4),(37,27)],1)|way([(59,30),(59,38),(55,43)],1.1)|way([(30,51),(30,46.4)],1)|blob(37,22,4.4,2,84,.04))
steps(36,12.4,2,3)
bridge(0,34,5,36)
# the ice
IC=[C(c) for c in('b8e0f0','a8d4ec','d0ecf8','f0f8f8','88b8d8','6090c0')]
I_=np.zeros((32,32),int)
for x0,y0,L_ in((3,9,9),(18,4,6),(22,20,8),(6,27,7),(14,15,4)):
    for k in range(L_):I_[(y0-k)%32,(x0+k)%32]=2;I_[(y0-k+1)%32,(x0+k)%32]=1 if k%3 else 2
for x0,y0 in((12,22),(27,11)):I_[y0,x0:x0+3]=3
IT=np.tile(np.array(IC)[I_],(HH//32+1,WW//32+1,1))[:HH,:WW]
P.g[LK]=IT[LK];sh1=LK&~np.roll(LK,5,0);P.g[sh1]=IC[4];P.g[LK&~np.roll(LK,2,0)]=IC[5]
rim_=nd.binary_dilation(LK,iterations=1)&~LK;P.g[rim_]=IC[4];rim2=nd.binary_dilation(LK,iterations=3)&~LK&~rim_;P.g[rim2]=C('f8f8f8')
_ro=ROAD.copy();gate=np.zeros((HH,WW),bool)                       # a bank of ploughed snow; the ice is open where the paths meet it
for x0,x1,y0,y1 in((28.4,31.6,43,49),(35.4,38.6,24,30)):gate|=(xx>=x0*16)&(xx<x1*16)&(yy>=y0*16)&(yy<y1*16)
bk=nd.binary_dilation(LK,iterations=8)&~LK&~gate;P.g[bk]=C('f8f8f8');b2=bk&~nd.binary_dilation(LK,iterations=5);P.g[b2]=C('d8e4f4');b3=bk&~nd.binary_dilation(LK,iterations=7);P.g[b3]=C('98b0d0');P.g[rim_&~gate]=IC[5]
lk=LK.reshape(H,16,W,16).mean((1,3));ICEC=(lk>.55);GC=gate.reshape(H,16,W,16).mean((1,3))>.5
for y in range(1,H-1):
    for x in range(1,W-1):
        if not ICEC[y,x] and not GC[y,x] and ICEC[y-1:y+2,x-1:x+2].any():P.col[y,x]=1
def raw2(o,k,dx=0,dy=0):return trim2(over_(raw(*o),raw(*k),dx,dy))
CEN=trim2(raw(1105,1108,1186,1192));MRT=trim2(raw(1200,1108,1265,1192))
HA=raw2((643,1396,738,1488),(99,1692,193,1790));HB=raw2((1040,1396,1121,1474),(896,1692,977,1790),0,-7);HC=raw2((1312,1383,1377,1474),(1344,1673,1409,1790),0,-13);HD=raw2((1472,1376,1552,1474),(1505,1673,1584,1790),0,-6)
CEN=even(CEN);HA=even(HC);HD=even(HD);HB=even(HB);DOORS={}
def house(n,k,x,by,dx):h,w=k[1].shape;put(k,x*16,by*16,over=max(0,h-34)//8*8,foot=w-8,sw=w+4);DOORS[n]=(dx,by-1)
house('CENTER',CEN,25,19,24);house('MART',MRT,50.5,18,50);house('HA',HA,10,28,9);house('HB',HB,42,51.6,41) if 0 else house('HB',HB,62,40,61);house('HD',HD,37,9,36)
for n in('CENTER','HA','HB','HD'):DOORS[n+'2']=(DOORS[n][0]+1,DOORS[n][1])
SHIP=raw(1793,912,1904,973)
# the ship, and the ice it broke before it stopped
sx,sy=42,35                                                # middle, bottom row
a_=np.hypot((xx-sx*16)/70,(yy-sy*16+6)/24);w1=(a_<1+.09*np.sin(np.arctan2(yy-sy*16,xx-sx*16)*7))&LK;P.g[w1]=C('e8f4f8');w2=(a_<.9+.09*np.sin(np.arctan2(yy-sy*16,xx-sx*16)*7))&LK;P.g[w2]=C('70a8d0');P.g[w2&((xx+yy)%16<3)]=C('98c8e4')
put(trim2(SHIP),sx*16,sy*16,over=24,solid=0,sw=0)
for y in range(sy-3,sy+1):
    for x in range(sx-4,sx+5):
        if w1[y*16:y*16+16,x*16:x*16+16].mean()>.4 or (y in(sy-2,sy-1) and sx-4<x<sx+3):P.col[y,x]=1
RK=json.load(open('/home/claude/w/frost/ice.json')) if os.path.exists('/home/claude/w/frost/ice.json') else dict(rocks=[],spots=[])
def rock_(x,y,i=0,s=1):
    put(S_[i],x*16+8,y*16+16,solid=0);P.col[y,x]=1
for x,y in RK['rocks']:rock_(x,y,0)
for x,y in RK['spots']:                                    # snow that has blown into a heap: here you can stand
    r=(slice(y*16,y*16+16),slice(x*16,x*16+16));Y_,X_=np.mgrid[0:16,0:16];d=np.hypot((X_-7.5)/8.2,(Y_-8)/7.4);P.g[r][d<1]=C('d0e4f4');P.g[r][d<.86]=C('f0f8f8');P.g[r][(d<.3)]=C('5890c8');P.g[r][(d<.18)]=C('183058');ICEC[y,x]=0
heath(blob(60,46,3.4,2,91),1) if 0 else None
q=np.random.RandomState(5);RC=ROAD.reshape(H,16,W,16).any((1,3));CC=CLIFF.reshape(H,16,W,16).any((1,3))|EDGE.reshape(H,16,W,16).any((1,3));GA=P.ga.reshape(H,16,W,16).all((1,3));LQ=nd.binary_dilation(lk>0);QA=(P.qa|P.oa).reshape(H,16,W,16).any((1,3));done=[]
cand=[(x,y) for y in range(3,54) for x in range(2,70)];q.shuffle(cand)
for x,y in cand:
    if not(GA[y,x] and GA[y,min(W-1,x+1)]) or CC[max(0,y-1):y+2,x-1:x+3].any() or RC[y-3:y+2,x-1:x+3].any() or LQ[y-3:y+2,x-1:x+3].any() or QA[y-3:y+2,x-1:x+3].any() or P.col[y,x]:continue
    if any(abs(y-DOORS[n][1])<=1 and abs(x-DOORS[n][0])<4 for n in DOORS):continue
    if any(abs(x-a)<3 and abs(y-b)<5 for a,b in done) or any(abs(x-a)<4 and abs(y-b)<2 for a,b in done):continue
    done.append((x,y))
for x,y in sorted(done,key=lambda v:v[1]):
    if (x*7+y*3)%8==0:rock_(x,y,0)
    else:
        k=(PINE,PINW)[(x*3+y*5)%2];put(k,x*16+8,y*16+16,over=(k[1].shape[0]-20)//8*8,solid=0);P.col[y,x]=1
