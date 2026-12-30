# ---- what stands on the sea floor
def mir(v):
    a,m=v;w=m.shape[1]
    if w%2:a,m=a[:,:-1],m[:,:-1];w-=1
    a=a.copy();m=m.copy();a[:,w//2:]=a[:,:w//2][:,::-1];m[:,w//2:]=m[:,:w//2][:,::-1];g=(-w%8)//2;return np.pad(a,((0,0),(g,g),(0,0))),np.pad(m,((0,0),(g,g)))
SE=lambda v,f=.3:sea(v,f)
def stone(v):                                             # brown pillars become sea-washed marble
    a,m=v;L=(a.astype(float)@[.3,.59,.11])[...,None]/255;c0,c1=np.array([24,48,88.]),np.array([216,240,240.]);return q8(c0+(c1-c0)*np.clip((L-.08)*1.25,0,1)),m
pc=B(930,1112,1010,1190);hm=B(1340,1558,1412,1642);print('hut',hm[1].shape)
AR={}
AR['pc']=mir(rgba(dome([(pc,17,8)])));AR['hm']=mir(rgba(dome([(hm,(112-hm[1].shape[1])//2,14)])));AR['tem']=mir(rgba(temple()));AR['lift']=mir(rgba(lift()));AR['sta']=rgba(statue())
AR['co1']=stone(B(863,893,898,962));AR['co2']=stone(B(910,893,954,962));AR['co3']=stone(B(967,893,1011,962));AR['co4']=stone(B(910,962,943,1010));AR['co5']=stone(B(863,962,898,1027))
AR['bush']=B(527,328,560,368,thr=120);AR['red']=SE(B(481,352,496,370,thr=120),.12);AR['pink']=SE(B(450,368,465,387,thr=120),.12);AR['grey']=SE(B(480,369,498,386,thr=120),.2);AR['rock']=SE(B(479,320,502,337,thr=120),.2);AR['shell']=SE(B(464,368,481,379,thr=120),.1);AR['wood']=SE(B(499,346,525,371,thr=120),.25)
AR['spo']=SE(A(1798,814,1830,860),.1);AR['ten']=SE(A(1842,811,1857,830),.05);AR['ten2']=SE(A(1841,829,1857,848),.05)
AR['kelp']=rgba(kelp());AR['kelp2']=rgba(kelp(64,3));AR['ribs']=rgba(ribs());AR['lamp']=rgba(lamp());AR['cb']=rgba(coral(0));AR['cf']=rgba(coral(1))
print({a:v[1].shape for a,v in AR.items()})
P_CO,P_ST,P_KE,P_LI=P_C,P_R,P_T,P_X
k.colors(P_D1,[AR['pc']]);k.colors(P_D2,[AR['hm']]);k.colors(P_Y,[AR['tem']]);k.colors(P_LI,[AR['lift'],AR['lamp'],AR['ribs']]);k.colors(P_ST,[AR['sta']]+[AR[f'co{i}'] for i in(1,3,4)])
k.colors(P_KE,[AR['kelp'],AR['bush'],AR['spo'],AR['ten'],(weed()[None].reshape(1,-1,3),np.ones((1,256),bool))]);CLP=[rgba(clam(f)) for f in range(4)];k.colors(P_CO,CLP+[AR['red'],AR['pink'],AR['grey'],AR['rock'],AR['shell'],AR['wood'],AR['cb'],AR['cf']])
def step(t):print(t,'left',len(k.free),'over',getattr(k,'over',0))
k.busy|=nd.binary_dilation(k.col>0);TB=float(os.environ.get('TB','24'))
def tk(x0,y0,x1,y1):k.busy[max(0,y0):y1+1,max(0,x0):x1+1]=1
BL={}
def place(n,art,cx,by,p,over=None,deep=48):
    a,m=art;h,w=m.shape;X=int(cx*16)//8*8-w//2//8*8;Y=(by+1)*16-h;k.tolc=TB;k.draw(1,X,Y,art,p,over=max(0,h-deep) if over is None else over,solid=30,name=n);k.tolc=0;y0=max(0,(Y+max(0,h-deep))//16)
    k.col[y0+1:by+1,(X+6)//16:(X+w-7)//16+1]=1;tk(X//16-1,Y//16,(X+w)//16,by+1);BL[n]=(X,Y,w,h);return X,Y
place('tem',AR['tem'],32,17,P_Y);step('temple');place('pc',AR['pc'],20,40,P_D1);place('hm',AR['hm'],43,40,P_D2);step('domes');place('hm2',AR['hm'],42,53,P_D2);place('lift',AR['lift'],32,53,P_LI,over=50,deep=38);step('lift');place('sta',AR['sta'],32,41,P_ST);step('statue')
# sea grass in soft patches
WM=np.zeros((H,W),bool)
def patch(x0,y0,x1,y1,sd):                                 # round, a little uneven, never a square corner
    r=np.random.RandomState(sd);cx,cy=(x0+x1-1)/2,(y0+y1-1)/2;ph=r.rand(3)*6.3
    for y in range(y0,y1):
        for x in range(x0,x1):
            u,v=(x-cx)/((x1-x0)/2),(y-cy)/((y1-y0)/2);t=np.arctan2(v,u)
            if np.hypot(u,v)<.93+.16*np.sin(2*t+ph[0])+.10*np.sin(3*t+ph[1]) and not k.busy[y,x]:WM[y,x]=1
for q in((3,33,14,40,1),(8,46,17,54,2),(53,31,61,37,3),(52,45,58,52,4),(4,18,12,23,5),(13,5,23,12,6),(50,5,60,13,7),(21,50,27,55,8)):patch(*q)
WS=soften(np.kron(WM,np.ones((16,16),bool)),0,5,12);WC=WS.reshape(H,16,W,16).mean((1,3));we=np.tile(weed(),(PY//16,PX//16,1));edg=WS&~nd.binary_erosion(WS);we[edg]=C('184858');zz=k.enc(we,WS,P_KE)
for y in range(H*2):
    for x in range(W*2):
        q=zz[y*8:y*8+8,x*8:x*8+8]
        if q.any():k.put(1,y,x,k.tile(q,P_KE),'weed')
k.att[(WC>.55)]=EN['MB_TALL_GRASS'];k.busy|=WC>.2;step('grass')
def put(n,x,y,p,over=None,solid=60,cells=None):
    a,m=AR[n];h,w=m.shape;cw=max(1,round(w/16));
    if k.busy[y,x:x+cw].any():print('busy',n,x,y);return 0
    k.draw(1,x*16+(cw*16-w)//2//8*8,(y+1)*16-h,AR[n],p,over=max(0,h-20) if over is None else over,solid=solid,name=n);k.col[y,x:x+cw]=1;tk(x,y,x+cw-1,y);return 1
for i,(x,y) in enumerate(((3,41),(6,43),(9,42),(12,40),(4,46),(7,49),(3,50),(12,45),(15,49),(18,53),(4,56),(10,56),(14,35),(16,33),(3,7),(9,14),(5,15),(13,16),(24,14),(19,6),(24,5),(57,40),(60,44),(54,43),(60,54),(53,54),(47,32),(39,33),(24,33),(28,33),(42,14),(46,7),(61,8),(48,14),(60,19),(38,5),(25,56),(47,55),(37,56),(3,24),(11,24))):put('kelp' if i%3 else 'kelp2',x,y,P_KE)
for n,L in dict(red=((16,42),(25,46),(38,36),(56,38),(59,47),(53,41),(35,48),(10,8),(44,18),(54,17),(21,16),(29,30),(12,32)),pink=((17,46),(24,37),(39,47),(58,42),(55,49),(28,48),(8,10),(47,20),(53,16),(26,15),(18,24),(36,31),(45,47)),grey=((22,47),(46,45),(9,17)),rock=((14,42),(37,46),(59,39),(6,12),(49,18),(43,48),(24,24),(38,24),(28,54),(18,48),(54,23)),shell=((27,46),(36,52),(56,44),(11,11),(41,17),(14,22),(33,31),(47,49)),wood=(),cb=((24,42),(35,31),(38,48),(16,46),(54,46),(58,46),(8,33),(3,12),(18,16),(46,12),(60,21),(41,6),(25,19),(24,54)),cf=((39,43),(26,34),(28,45),(18,51),(54,41),(60,50),(12,51),(11,17),(22,10),(39,14),(48,17),(60,14),(35,7),(40,31))).items():
    for x,y in L:put(n,x,y,P_CO,over=0)
for n,L in dict(spo=((22,34),(47,41),(57,33),(15,9),(44,6),(3,28),(26,50),(53,50)),ten=((25,41),(38,42),(59,50),(12,13),(50,14),(21,8)),bush=((11,52),(20,46),(36,55),(60,31),(25,9),(56,14),(37,8),(5,36))).items():
    for x,y in L:put(n,x,y,P_KE,over=0)
step('plants')
for n,x,y in(('co1',22,19),('co3',18,18),('co4',14,20),('co3',40,18),('co1',37,20),('co1',45,17),('co4',50,20),('co4',26,24),('co5',38,22) if 0 else ('co4',9,20),('co1',6,9),('co1',12,7),('co3',8,6),('co4',10,12),('co4',27,42),('co1',37,42),('co1',26,37),('co4',36,37)):put(n,x,y,P_ST)

for x,y in((29,47),(34,47),(29,50) if 0 else (18,42),(22,42),(41,42),(45,42),(29,20),(35,20)):put('lamp',x,y,P_LI);LP.append((x,y)) if 'LP' in globals() else globals().__setitem__('LP',[(x,y)])
step('ruins')
# ---- clams: two cells wide, open and close by themselves
CL=[(5,54),(57,54),(8,9) if 0 else (4,10),(57,16)];CT=RUN0+24;cz=[]
for f in range(4):a,m=CLP[f];z_=k.enc(a,m,P_CO);cz.append([z_[r*8:r*8+8,c*8:c*8+8] for r in range(3) for c in range(4)])
STC=k.reserve(12)
for n_ in range(24):k.T[RUN0+n_]=FR[0][n_]
for n_ in range(12):k.T[CT+n_]=cz[0][n_];k.T[STC+n_]=cz[0][n_]
CB={}
for x,y in CL:
    k.busy[y,x:x+2]=1
    for r in range(3):
        for c in range(4):
            if k.L[1,y*2-1+r,x*2+c]:print('clam covers',x,y)
            k.L[1,y*2-1+r,x*2+c]=(CT+r*4+c)|P_CO<<12
    k.col[y,x:x+2]=1
# cells of a clam that was emptied: the same with still tiles
DOORS=json.load(open('doors.json')) if os.path.exists('doors.json') else []
for x,y,b in DOORS:k.col[y,x]=0;k.att[y,x]=EN[b]
for l,v in(('N','MB_WALK_NORTH'),('S','MB_WALK_SOUTH'),('E','MB_WALK_EAST'),('W','MB_WALK_WEST')):k.att[lane==l]=EN[v]
for y,xs in((17,(31,32)),(53,(31,32))):
    for x in xs:k.col[y,x]=0
k.finish()
SH={}
for x,y in CL:
    for cy in(y-1,y):
        for cx in(x,x+1):
            e=list(k.M[int(k.d[cy,cx])&1023]);e=[int(v) if not(CT<=(int(v)&1023)<CT+12) else int(v)-CT+STC for v in e];key=(tuple(e),int(k.att[cy,cx]))
            if key not in k.idx:i=k.fm.pop(0);k.idx[key]=i;k.M[i]=e;k.A[i]=key[1]
            SH[cx,cy]=k.idx[key]|int(k.col[cy,cx])<<10
k.show('/tmp/fr/thal.png',walk=int(os.environ.get('WALK','0')))
RUN=[np.array(FR[f]).reshape(24,64) for f in range(8)]
for m in('enc','tile'):k.__dict__.pop(m,None)
pickle.dump(dict(k=k,BL=BL,LP=LP,RUN0=RUN0,RUN=RUN,CT=CT,CZ=np.array(cz).reshape(4,12,64),CL=CL,SH=SH,lane=lane,WC=WC),open('thal.pkl','wb'))
