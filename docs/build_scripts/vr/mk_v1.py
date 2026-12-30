s=open('/home/claude/w/gx/gal.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:80];s=s.replace(a,b)
r("from parts import *\n","import sys;sys.path[:0]=['/home/claude/w/vr','/home/claude/w/gx','/home/claude/w/rd','/home/claude/w']\nfrom parts import *\nfrom tint import *\n")
r("W,H=62,62;random.seed(4)","W,H=68,66;random.seed(7)")
i=s.index("ISL={'A'");j=s.index("def seg(p,q):")
s=s[:i]+'''ISL={'A':isl(2,48,21,62,2),'B':isl(27,44,47,63,5),'C':isl(51,32,65,58,9),'D':isl(27,21,46,39,11),'E':isl(2,25,21,42,17),'F':isl(2,2,22,18,8),'G':isl(28,2,66,16,17)}
UPS=[(isl(29,43,45,49,3,[(33,47,38,49)]),35,49),(isl(3,22,19,29,4,[(6,27,13,29)]),9,29)]
ISL['C']-={(x,y) for y in range(44,49) for x in range(57,61)}
UP=set().union(*[u for u,_,_ in UPS]);HIGH={'F','G'}
land=set().union(*ISL.values())
HB=[(19,29,53)]   # metal: x0,x1,top row
VB=[(15,16,27)]
LH={'BC':(44,54,51,0),'CD':(43,54,36,1),'DE':(19,29,34,0),'FG':(20,31,9,0)}   # light bridges, colour 0 pink 1 blue
LV_={'BD':(41,36,45,1),'AE':(12,40,50,1)}
KONS=[(63,50),(5,37),(5,6)]
BOXES=[(34,55),(35,24),(19,55),(44,5)]                                                    # x (2 wide), y0,y1
GX=25
PATH={'A':[(5,56),(9,58),(13,55),(17,53.5),(24,53.5)],'A2':[(13,55),(13,49)],
'B':[(24,53.5),(31,54),(34,58),(40,59),(43,55),(46,51.5),(50,51.5)],'B2':[(31,54),(35.5,52),(35.5,46),(41.5,45)],
'C':[(50,51.5),(54,52),(58,55),(62,51),(62.5,45),(61,40),(56,41),(54.5,45),(54,52)],'C2':[(56,41),(54,37),(50,36.5)],
'D':[(50,36.5),(41.5,36.5),(38,33),(41,27),(36,25),(31,28),(30,34),(24,34.5)],
'E':[(24,34.5),(17,35),(13,40),(7,38),(6,33),(9.5,31),(9.5,26),(12,25),(15.5,25),(15.5,16)],
'F':[(15.5,16),(15,12),(8,12),(6,7),(12,6),(17,9),(25,9.5)],'G':[(25,9.5),(33,10),(37,6),(43,6),(46,11),(51,11)]}
'''+s[j:]
i=s.index("PORT={'A0'");j=s.index("SIGNA,SIGNE");s=s[:i]+"PORT={'A0':(5,56)}\n"+s[j:]
r("SIGNA,SIGNE,GATE=(9,54)","SIGNA,SIGNE,GATE=(8,56)")
i=s.index("SKYC=np.array(");j=s.index("\n",i);s=s[:i]+"SKYC=np.array([(8,0,24),(24,0,48),(40,8,72),(64,16,96),(104,24,120)],np.uint8)"+s[j:]
i=s.index("MR=np.array(");j=s.index("\n",i);s=s[:i]+"MR=np.array([(32,24,48),(40,32,64),(56,40,80),(72,56,96)],np.uint8)"+s[j:]
r("EC={k:moss(v) for k,v in EC.items()};IC={k:moss(v) for k,v in IC.items()}","EC={k:RC(moss(v),MR) for k,v in EC.items()};IC={k:RC(moss(v),MR) for k,v in IC.items()}\nstrip,big,TREE,CRY,FLO,ROCKU,ROCKB,GLY=[RC(q) for q in(strip,big,TREE,CRY,FLO,ROCKU,ROCKB,GLY)];G=ASH(G);LAMP,SIGN=PINK(LAMP),PINK(SIGN);PV0=None")
r("TREE=RC","TREE=RC") if 'TREE=RC' in s else None
r("ax,ay=29+GX,3;add(np.array(ARCH)","ax,ay=29+GX,3;add(PINK(np.array(ARCH))")
r("c=(80,200,232,255)","c=(248,64,152,255)")
r("BOULD=sb(S[135:167,7:39])","BOULD=RC(sb(S[135:167,7:39]))")
i=s.index("for i,(x,y) in enumerate(((9,52)");j=s.index("\n",i)
s=s[:i]+'''DECK={(x,y+k) for a,b,y in HB for x in range(a,b+1) for k in(0,1)}|{(x+k,y) for x,a,b in VB for y in range(a,b+1) for k in(0,1)}
LDK={(x,y+k):(c,'h',x,k) for a,b,y,c in LH.values() for x in range(a,b+1) for k in(0,1)};LDK.update({(x+k,y):(c,'v',y,k) for x,a,b,c in LV_.values() for y in range(a,b+1) for k in(0,1)})
LAND_B=set(blocked);occ|=DECK|set(LDK)
for x,y in KONS:
    assert free([(x,y)]),(x,y);PV_=cell(34,16)
    for j in(0,1):
        q=PV_.copy();q[:,0]=q[:,15]=(248,64,152);q[0 if j==0 else 15]=(248,64,152);put(L1,q,x*16,(y+j)*16);occ.add((x,y+j))
    add(CONS,x,y,[(x,y)],[(x,y-1)],oy=-16)
occ|=set(BOXES)|{(x,y+1) for x,y in KONS}
for a,x,y,cs in PROPS:          # the villain's gear, thicker the closer the gate
    cs=[(x+i,y+j) for i,j in cs]
    if free(cs):add(a,x,y,cs,oy=len({c[1] for c in cs})*16-a.shape[0] if a.shape[0]<=16*len({c[1] for c in cs}) else 0,can=())
    else:print('no room',x,y)
for i,(x,y) in enumerate(((4,58),(10,55),(16,56),(30,57),(37,55),(44,58),(32,42),(43,43),(56,56),(63,49),(63,38),(57,36),(34,30),(44,30),(30,24),(4,36),(10,35),(18,39),(5,24),(4,9),(11,9),(19,12),(20,5),(33,6),(40,10),(47,6),(38,13),(31,13))):two(CRY if i%3 else BOULD,x,y)'''+s[j:]
r("GC=[(8,80,120),(40,144,176),(128,224,232)]","GC=[(112,16,96),(192,40,136),(248,136,200)]");r("GRS[gk&nb]=(16,56,104,255)","GRS[gk&nb]=(72,8,80,255)")
i=s.index("for must,cx,cy,rx,ry in(");j=s.index("\n",i)
s=s[:i]+"for must,cx,cy,rx,ry in((0,8,54.6,3,2),(0,16.5,58.5,3.4,2.4),(1,37.5,58.8,2,2.6),(0,40,55,2.8,2.4),(0,43,46,2.6,2),(0,59,41.5,2.4,2.4),(1,62.4,46,2.2,2.4),(0,56,49,2.4,3),(1,39.4,30.4,2.4,2),(0,34,34,3.2,3.2),(0,35,28,2.6,2),(0,11,36,2.6,2.2),(1,6.6,35.6,2.2,2.4),(0,16,26.4,2.4,1.8),(0,11,8.6,3.6,2),(1,6.8,9.6,2,2.2),(0,41,8.6,3.2,2.2),(1,39.6,5.8,1.6,2)):"+s[j:]
r("not(x>27+GX and y<18)","not(x>25+GX and y<18)")
r("KEEP=set(PORT.values())","KEEP=set(BOXES)|{(x,y-1) for x,y in KONS}|{(x,y+1) for x,y in KONS}|set(PORT.values())")
r("DK=np.array([(8,16,48),(16,24,56),(16,32,72),(24,40,80)],np.uint8)","DK=np.array([(16,8,32),(24,16,40),(32,24,56),(40,32,64)],np.uint8)")
r("def ontrail(x,y):\n","def ontrail(x,y):\n    if any((x-a,y-b) in DECK and (x-a,y-b) not in land0 for a in(0,1) for b in(0,1)):return False\n")
r("BS=[sb(","BS=[sb(");r("rk=[(x,y)","BS=[RC(q) for q in BS]\nplanet(L0,L1,(57,24),4.6,allland)\nbridges(L0,L1,L2,HB,VB,allland,land0,RIM0,FLOOR,pix)\nwalk|=DECK;solid-=DECK\nLON=light(LDK,L0,L1,L2,land0,RIM0)\nwalk|={c for c in LDK if c not in LON};walk-=set(LON);DECK|=set(LDK)\nrk=[(x,y)")
r("any(math.hypot(x-p,y-q)<6 for p,q in done)","math.hypot(x+.5-57,y+1-24)<8 or any((x+p,y+q) in DECK for p in(-1,0,1,2) for q in range(-1,hh+2)) or any(math.hypot(x-p,y-q)<6 for p,q in done)")
r("STAR[1][d]=c\n","STAR[1][d]=c\n");r("STAR[2][5,5]=(40,88,168,255)\n","STAR[2][5,5]=(40,88,168,255)\nSTAR=[RC(q) for q in STAR]\nPL={(x,y) for x in range(W) for y in range(H) if math.hypot(x+.5-57,y+.5-24)<5.6}\n")
r("if (x,y) not in allland and not L1","if (x,y) not in allland and (x,y) not in PL and not L1")
r("im.save('gal.png')","im.save('/tmp/fr/route.png')");r("ov.save('ov.png')","ov.save('/tmp/fr/route_ov.png')")
r("lk={'A1':'B0','B1':'L0','U1':'C0','C1':'D0','Cx':'H0','D1':'E0'}","lk={}")
open('route.py','w').write(s)
