TC=float(os.environ.get('TC','19'))
def put(n,x,y,p,dx=0,dy=0,over=0,solid=40,layer=1):return k.draw(layer,x*16+dx,y*16+dy,ART[n],p,over=over,solid=solid,name=n)
def tk(x0,y0,x1,y1):k.busy[max(0,y0):y1+1,max(0,x0):x1+1]=1
# rock: a high wall behind the town, one ledge through the middle
level(k,LO_,P_R,[(14,20,3),(58,20,3)]);k.busy[:]=0
# the near rim of the crater closes the view in the south
RIM=np.zeros((H,W),bool)
for a_,b_,t_ in((0,1,42),(2,3,47),(4,6,50),(7,13,52),(14,24,53),(25,30,55),(31,43,55),(44,52,54),(53,60,52),(61,67,51),(68,70,49),(71,73,44)):RIM[t_:,a_:b_+1]=1
level(k,RIM,P_R);k.busy[RIM]=0
# lava: four tiles that move, edges with a dark crust
P_L=2;k.colors(P_L,[(np.array(LV*3,np.uint8)[None],np.ones((1,21),bool))])
rs=np.random.RandomState(7);n1=nd.gaussian_filter(rs.rand(32,32),2.6,mode='wrap');n1=(n1-n1.min())/np.ptp(n1);n2=nd.gaussian_filter(rs.rand(32,32),1.6,mode='wrap');n2=(n2-n2.min())/np.ptp(n2)
def lava(f):                                            # slow swell: dark crust drifting over bright melt
    v=.62*np.roll(n1,f*4,0)+.38*np.roll(np.roll(n2,-f*4,1),f*4,0);o=np.zeros((32,32,3),np.uint8);o[:]=LV[3];o[v>.53]=LV[4];o[v>.61]=LV[5];o[v>.69]=LV[6];o[v<.42]=LV[2];o[v<.32]=LV[1];return o
fc=nd.gaussian_filter1d(rs.rand(16),1.0,mode='wrap');fc=(fc-fc.min())/np.ptp(fc);fr_=nd.gaussian_filter(rs.rand(16,16),(3.0,.6),mode='wrap');fr_=(fr_-fr_.min())/np.ptp(fr_)
def fall(f):                                            # long bright threads that rush down
    v=.45*fc[None]+.55*np.roll(fr_,f*4,0);o=np.zeros((16,16,3),np.uint8);o[:]=LV[4];o[v>.5]=LV[5];o[v>.62]=LV[6];o[v<.4]=LV[3];o[v<.27]=LV[2];return o
def splash(f):                                          # where the fall meets the river: 16 x 16, foam of fire
    o=np.zeros((16,16,3),np.uint8);m=np.zeros((16,16),bool);r=np.random.RandomState(20)
    for q in range(9):
        x=r.rand()*16;ph=(f/8+r.rand())%1;y=9-np.sin(ph*np.pi)*7;s=1+int(ph<.6);X,Y=int(x),int(y);o[Y:Y+s+1,X:X+s+1]=LV[6] if ph<.5 else LV[5];m[Y:Y+s+1,X:X+s+1]=1
    h=(11+1.5*np.sin((np.arange(16)+f*2)*np.pi/4)).astype(int)
    for x in range(16):o[h[x]:,x]=LV[6];o[h[x]+2:,x]=LV[5];m[h[x]:h[x]+4,x]=1
    return o,m
def smoke(f,N=8):
    a=np.zeros((32,16,3),np.uint8);m=np.zeros((32,16),bool);yy,xx=np.mgrid[:32,:16]
    for q in range(4):
        t_=((f/N+q/4)%1);cy=30-t_*27;cx=7.5+2.4*np.sin(t_*6.3+q*1.6);r=2.6+t_*4.6;e=((xx-cx)/r)**2+((yy-cy)/(r*.85))**2;s=(e<1)&(np.ones_like(m) if t_<.5 else ((xx+yy)%2==0) if t_<.85 else ((xx%2==0)&(yy%2==0)));a[s]=C('b0a8b8');a[s&(yy<cy)]=C('e0d8e0') if t_<.6 else C('b0a8b8');m|=s
    return a,m
k.colors(P_L,[(np.array((LV+[C('b0a8b8'),C('e0d8e0')])*2,np.uint8)[None],np.ones((1,18),bool))]);one8=np.ones((8,8),bool)
def sl(a,m,h,w):z=k.enc(a,m,P_L);return [z[j*8:j*8+8,i*8:i*8+8] for j in range(h) for i in range(w)]
def flame(f):
    o=np.zeros((16,16,3),np.uint8);m=np.zeros((16,16),bool);y,x=np.mgrid[:16,:16]
    sw=1.6*np.sin(f*np.pi/4);h=12+1.5*np.sin(f*np.pi/2+1)
    for s_,c_ in((1.0,LV[2]),(.78,LV[3]),(.55,LV[5]),(.32,LV[6])):
        t_=(15-y)/(h*s_);z=(t_>=0)&(t_<1)&(np.abs(x+.5-8-sw*t_**2*1.4)<5.6*s_*np.sqrt(np.clip(1-t_,0,1))*(1-.25*np.sin(t_*7+f*np.pi/4)));o[z]=c_;m|=z
    return o,m
RUN=16+4+4+8+4;ST1=k.reserve(RUN,1);LF=[sl(lava(f),np.ones((32,32),bool),4,4)+sl(fall(f),np.ones((16,16),bool),2,2)+sl(*splash(f),2,2)+sl(*smoke(f),4,2)+sl(*flame(f),2,2) for f in range(8)]
for j in range(RUN):k.T[ST1+j]=LF[0][j]
FALL,SPL,SM0,FLM=ST1+16,ST1+20,ST1+24,ST1+32
def setlava(x,y,kind='flow'):
    for j in range(4):k.L[0,y*2+j//2,x*2+j%2]=(ST1+((y%2)*2+j//2)*4+(x%2)*2+j%2 if kind=='flow' else FALL+j)|P_L<<12
LC=set()
for y in range(H):
    for x in range(W):
        q=(LV_[y,x],LV_[y,x+1],LV_[y+1,x],LV_[y+1,x+1])
        if not any(q):continue
        LC.add((x,y));k.busy[y,x]=1;k.L[1:,y*2:y*2+2,x*2:x*2+2]=0;m=NC(q)
        if all(q):
            setlava(x,y)
        else:
            d=nd.distance_transform_cdt(np.pad(m,3,mode='edge'),'chessboard')[3:-3,3:-3];a=np.zeros((16,16,3),np.uint8);a[:]=LV[3];a[d<=6]=LV[2];a[d<=3]=LV[1];a[d<=1]=LV[0];a[(d==5)]=LV[4];k.draw(1,x*16,y*16,(a,m),P_L,name='lava')
        k.col[y,x]=1;k.busy[y,x]=1
LT=(23,51)                                              # the crater wall behind the lake: ten rows of rock
level(k,HI_,P_R,h=3)
def rockrows(x,top,bot,i=1):
    for y in range(top+1,bot+1):
        r=y-top;k.L[1:,y*2:y*2+2,x*2:x*2+2]=0;k.draw(1,x*16,y*16,CL_[i,2] if r in(1,5) else CL_[i,3] if y==bot or r==4 else TR.MID[i],P_R);k.col[y,x]=1;k.busy[y,x]=1
for x in range(LT[0],LT[1]+1):rockrows(x,int(np.nonzero(HI_[:,x])[0].max()),18)
def fallcol(x,y0,y1):
    for y in range(y0,y1+1):setlava(x,y,'fall');k.L[1:,y*2:y*2+2,x*2:x*2+2]=0;k.col[y,x]=1;k.busy[y,x]=1
def rimcol(x,y0,y1,left):                               # crust along the side of the fall
    for y in range(y0,y1+1):
        a=np.zeros((16,16,3),np.uint8);m=np.zeros((16,16),bool);xs=np.arange(16) if left else 15-np.arange(16);e=(6+1.4*np.sin(np.arange(16)*np.pi/8)+.8*np.sin(np.arange(16)*np.pi/4+1)).astype(int)
        for r in range(16):
            o_=xs-e[r];a[r,o_>=0]=LV[0];a[r,o_>=1]=LV[1];a[r,o_>=3]=LV[3];a[r,o_>=5]=LV[4];a[r,o_>=8]=LV[5];m[r]=o_>=0
        s2=(slice(y*2,y*2+2),slice(x*2,x*2+2))
        if y>=19:
            setlava(x,y);k.L[(slice(1,3),)+s2]=0
        else:k.L[0][s2]=np.where(k.L[1][s2]>0,k.L[1][s2],k.L[0][s2]);k.L[1][s2]=0
        k.draw(1,x*16,y*16,(a,m),P_L,name='rim');k.col[y,x]=1;k.busy[y,x]=1
for a_,b_ in FALLS:
    for x in(a_,b_):fallcol(x,9,19)
    rimcol(a_-1,9,19,1);rimcol(b_+1,9,19,0)
    for x in(a_-1,a_,b_,b_+1):
        for j_ in range(4):k.L[2,20*2-1+j_//2,x*2+j_%2]=(SPL+j_)|P_L<<12
# iron walkways: two across the lake, one from the south
BR=((18,28,10),(46,28,10));VB=(35,34,6)
ART['g34']=grate(10);ART['gfall']=grate(35);ART['gv']=gratev(VB[2])
k.colors(P_WD,[ART[n] for n in('g34','railH','tun','barrel','barrel2','crate','lampx','cart','bowl')])
for x0,y0,w in BR:
    k.L[1:,y0*2:y0*2+8,x0*2:x0*2+w*2]=0;k.draw(1,x0*16,y0*16,ART['g34'],P_WD,name='grate');k.col[y0:y0+4,x0:x0+w]=0;k.col[y0,x0:x0+w]=1;k.col[y0+3,x0:x0+w]=1;tk(x0,y0,x0+w-1,y0+3)
x0,y0,w=20,14,35;k.L[1:,y0*2:y0*2+8,x0*2:x0*2+w*2]=0;k.draw(1,x0*16,y0*16,ART['gfall'],P_WD,name='falls walk');k.col[y0:y0+4,x0:x0+w]=0;k.col[y0,x0:x0+w]=1;k.col[y0+3,x0:x0+w]=1;tk(x0-1,y0,x0+w,y0+3)
x0,y0,h_=VB;k.L[1:,y0*2:(y0+h_)*2,x0*2:x0*2+8]=0;k.draw(1,x0*16,y0*16,ART['gv'],P_WD,name='gratev');k.col[y0:y0+h_,x0+1:x0+3]=0;k.col[y0:y0+h_,x0]=1;k.col[y0:y0+h_,x0+3]=1;tk(x0,y0,x0+3,y0+h_-1)
for n,ps in((('pc',),3),(('fdy','chim'),4),(('mart','town'),5),(('bell',),6),(('row','noodle'),10),(('stat',),7),(('pineD','spA'),8)):k.colors(ps,[ART[a] for a in n])
BL={}
def house(n,cx,by,p):                                    # centred on the edge between two cells or on a cell; by: last row it covers
    a,m=ART[n];h,w=m.shape;X=int(cx*16)//8*8-w//2;Y=(by+1)*16-h;k.draw(1,X,Y,ART[n],p,over=max(0,h-44),solid=30,name=n);tk(X//16-1,Y//16,(X+w)//16,by+1);BL[n]=(X,Y,w,h);k.col[max(0,Y//16+2):by+1,X//16+(X%16>8):(X+w-1)//16+(((X+w)%16) in range(1,8) and 0 or 1)]=1
k.tolc=TC;house('fdy',37,31,4);house('pc',8,15,3);house('mart',7,29,5);house('bell',67,30,6);house('town',7.5,40,5);k.tolc=TC*1.45;house('stat',64,17,7);exec(open('station_front.py').read())
k.tolc=3;house('row',19,47,10);k.tolc=0
k.draw(1,53*16,45*16+4,ART['noodle'],10,over=14,solid=30,name='noodle');tk(52,44,56,48)
k.draw(1,30*16-4,26*16+8,ART['chim'],4,over=50,solid=40,name='chim');k.draw(1,43*16-12,26*16+8,ART['chim'],4,over=50,solid=40,name='chim');tk(29,26,31,31);tk(42,26,44,31)
k.draw(1,15*16-12,6*16+8,ART['tun'],P_WD,name='mouth');tk(13,5,17,10);k.draw(1,55*16-12,6*16+8,ART['tun'],P_WD,name='mouth');tk(53,5,56,10)      # the second one leads into the service tunnel
LAMPS=((12,15),(13,24),(18,24),(14,34),(19,41),(29,45),(45,45),(56,41),(61,34),(56,24),(61,24),(12,43),(62,44),(32,49),(42,49))
for x,y in LAMPS:
    if not k.busy[y,x]:k.draw(1,x*16,y*16-24,ART['lampx'],P_WD,over=26,solid=20,name='lamp');tk(x,y-1,x,y)
    else:print('no lamp',x,y)
for n,x,y in(('barrel',12,28),('barrel2',13,28),('crate',11,27),('barrel2',33,33),('crate',60,29),('barrel',61,28),('crate',71,16),('barrel',72,17),('barrel2',57,17),('crate',50,46),('barrel',16,45)):
    if not k.busy[y,x]:k.draw(1,x*16+1,y*16-(8 if 'bar' in n else 0),ART[n],P_WD,over=0,solid=50,name=n);tk(x,y,x,y)
def brazier(x,y):
    if k.busy[y,x]:print('no brazier',x,y);return
    k.draw(1,x*16,y*16-2,ART['bowl'],P_WD,solid=20,name='bowl');k.col[y,x]=1;tk(x,y,x,y)
    for j in range(4):k.L[2,(y-1)*2+j//2+0,x*2+j%2]=(FLM+j)|P_L<<12
for x,y in((34,32),(40,32),(34,36) if 0 else (31,33),(43,33),(17,27),(17,32),(56,27),(56,32),(33,40),(40,40),(13,8),(17,8)):brazier(x,y)
def pine(x,y):
    a,m=ART['pineD'];h,w=m.shape;X=(x*16+24)//8*8-w//2;Y=(y+1)*16-h+4
    if k.busy[max(0,Y//16):y+1,max(0,X//16):X//16+4].any() or SM[max(0,Y):y*16+16,max(0,X):X+w].any():return
    k.draw(1,X,Y,ART['pineD'],8,over=h-20,solid=30,name='pine');k.col[y,x+1:x+3]=1;tk(X//16,y-2,X//16+3,y)
for x,y in((1,3),(6,2),(16,3),(20,4),(24,3),(32,3),(40,4),(49,3),(53,4),(57,3),(63,2),(69,3),(72,5),(0,13),(1,25),(0,36),(2,45),(6,48),(11,51),(24,51),(30,52),(41,52),(47,51),(62,50),(67,47),(71,51),(71,38),(70,25),(1,17),(12,24),(26,44),(47,44),(13,46),(60,46),(66,37),(10,34),(1,30),(3,52),(18,52),(54,52)):pine(x,y)
for x,y in((10,2),(60,4),(43,2),(3,22),(66,23),(2,41),(69,43),(22,44),(50,41),(28,49)):
    if not k.busy[y-2:y+1,x:x+3].any():k.draw(1,x*16+4,y*16-36+8,ART['spA'],8,over=20,solid=40,name='rock');k.col[y,x:x+2]=1;tk(x,y-2,x+2,y)
for x,y in((68,19),(12,31),(31,33)):
    if not k.busy[y-1:y+1,x:x+2].any():k.draw(1,x*16,y*16-16,ART['cart'],P_WD,over=4,solid=60,name='cart');tk(x,y-1,x+1,y)
for n,x,y in(('q4',19,24),('q1',52,23),('q2',55,35),('q4',11,37),('q1',62,37),('q2',24,48),('q4',50,49),('q1',45,49),('q2',4,33),('q1',63,26),('q4',3,37),('q2',70,33),('q1',21,49),('q4',66,51),('q2',35,52),('q1',28,32),('q2',45,33)):
    if not k.busy[y,x:x+2].any() and k.col[y,x]==0 and not SM[y*16+8,x*16+8]:put(n,x,y,P_R,dy=0 if ART[n][1].shape[0]<=18 else 16-ART[n][1].shape[0]%16,solid=60);tk(x,y,x+1,y)
r2=np.random.RandomState(4)
for y in range(H):
    for x in range(W):
        if r2.rand()<.13 and not k.busy[y,x] and k.col[y,x]==0 and not SM[y*16:y*16+16,x*16:x*16+16].any() and not k.L[1:,y*2:y*2+2,x*2:x*2+2].any() and not (D_[y*16+8,x*16+8]<44):k.draw(1,x*16,y*16,ART['b%d'%r2.randint(3)],P_R,name='bits')
def puff(px,py):
    for j in range(8):
        ty,tx=py//8-4+j//2,px//8+j%2
        if not k.L[2,ty,tx]:k.L[2,ty,tx]=(SM0+j)|P_L<<12
puff(30*16+4,26*16+8);puff(43*16-4,26*16+8)
for x,y in((20,23),(53,25),(17,44),(57,45),(5,24),(68,35),(27,36),(47,36)):puff(x*16,y*16)
k.col[6:9,54:57]=1;k.col[8,55]=0;k.att[8,55]=EN['MB_NON_ANIMATED_DOOR'];k.col[6:9,13:18]=1;k.col[8,15]=0;k.att[8,15]=EN['MB_NON_ANIMATED_DOOR']
for x in(7,8):
    k.col[14,x]=k.col[15,x]=0;k.att[14,x]=EN['MB_NON_ANIMATED_DOOR']
for x,y in((66,30),(67,30),(7,40),(18,47),(19,47),(63,15),(64,15),(36,30),(37,30)):k.col[y,x]=0;k.att[y,x]=EN['MB_NON_ANIMATED_DOOR']
k.col[31,36:38]=0
for x in(6,7):k.col[29,x]=0;k.att[29,x]=EN['MB_NON_ANIMATED_DOOR']
k.col[51:]=1;k.col[:5]=1;k.col[:,:1]=1;k.col[:,-1:]=1
print(sorted(getattr(k,'use_',{}).items(),key=lambda v:-v[1]));k.finish();k.show('/tmp/fr/em.png',walk=int(os.environ.get('WALK','0')))
import pickle;pickle.dump(dict(d=k.d,k=k,LF=LF,ST1=ST1,RUN=RUN,LC=sorted(LC)),open('ember.pkl','wb'))
