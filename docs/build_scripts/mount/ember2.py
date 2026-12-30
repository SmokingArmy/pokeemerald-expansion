def put(n,x,y,p,dx=0,dy=0,over=0,solid=40,layer=1):return k.draw(layer,x*16+dx,y*16+dy,ART[n],p,over=over,solid=solid,name=n)
def tk(x0,y0,x1,y1):k.busy[max(0,y0):y1+1,max(0,x0):x1+1]=1
# rock: a high wall behind the town, one ledge through the middle
level(k,LO_,P_R,[(21,int(np.nonzero(LO_[:,22])[0].max()),3),(53,int(np.nonzero(LO_[:,54])[0].max()),3)]);k.busy[:]=0
# lava: four tiles that move, edges with a dark crust
P_L=2;k.colors(P_L,[(np.array(LV*3,np.uint8)[None],np.ones((1,21),bool))])
rs=np.random.RandomState(7);n1=nd.gaussian_filter(rs.rand(16,16),2.0,mode='wrap');n1=(n1-n1.min())/np.ptp(n1)
def lava(f,N=8):
    a=np.roll(n1,f*2,0);b=np.roll(np.roll(n1.T,-f*2,1),5,0);v=(a+b)/2;o=np.zeros((16,16,3),np.uint8);o[:]=LV[3];o[v>.52]=LV[4];o[v>.62]=LV[5];o[v>.71]=LV[6];o[v<.36]=LV[2];return o
LF=[];ST1=k.reserve(4,1)
for f in range(8):z=k.enc(lava(f),np.ones((16,16),bool),P_L);LF.append([z[j*8:j*8+8,i*8:i*8+8] for j in(0,1) for i in(0,1)])
for j in range(4):k.T[ST1+j]=LF[0][j]
LC=set()
for y in range(H):
    for x in range(W):
        q=(LV_[y,x],LV_[y,x+1],LV_[y+1,x],LV_[y+1,x+1])
        if not any(q):continue
        LC.add((x,y));k.busy[y,x]=1;k.L[1:,y*2:y*2+2,x*2:x*2+2]=0;m=NC(q)
        if all(q):
            for j in range(4):k.L[0,y*2+j//2,x*2+j%2]=(ST1+j)|P_L<<12
        else:
            d=nd.distance_transform_cdt(np.pad(m,3,mode='edge'),'chessboard')[3:-3,3:-3];a=np.zeros((16,16,3),np.uint8);a[:]=LV[3];a[d<=6]=LV[2];a[d<=3]=LV[1];a[d<=1]=LV[0];a[(d==5)]=LV[4];k.draw(1,x*16,y*16,(a,m),P_L,name='lava')
        k.col[y,x]=1;k.busy[y,x]=1
level(k,HI_,P_R,h=3)
for x,y in LC:                                           # the fall over the high wall and over the ledge
    if y<13 and any(LV_[y,x:x+2]) and LV_[y+1,x:x+2].all():
        for j in range(4):k.L[0,y*2+j//2,x*2+j%2]=(ST1+j)|P_L<<12
        k.L[1:,y*2:y*2+2,x*2:x*2+2]=0
# bridges of iron
for x0,y0,w in((34,20,7),(27,38,5)):
    ART['g%d'%x0]=grate(w)
k.colors(P_WD,[ART[n] for n in('g34','railH','tun','barrel','barrel2','crate','lampx','cart')])
for x0,y0,w in((34,20,7),(27,38,5)):
    for y in range(y0,y0+4):
        for x in range(x0,x0+w):k.L[1:,y*2:y*2+2,x*2:x*2+2]=0
    k.draw(1,x0*16,y0*16,ART['g%d'%x0],P_WD,name='grate');k.col[y0:y0+4,x0:x0+w]=0;k.col[y0,x0:x0+w]=1;k.col[y0+3,x0:x0+w]=1;tk(x0-1,y0,x0+w,y0+3)
for n,ps in((('pc',),3),(('fdy','chim'),4),(('mart',),5),(('bell','town','row'),6),(('stat',),7),(('pineD','spA'),8)):k.colors(ps,[ART[a] for a in n])
BL={}
def house(n,cx,by,p):                                    # centred on the edge between two cells or on a cell; by: last row it covers
    a,m=ART[n];h,w=m.shape;X=int(cx*16)//8*8-w//2;Y=(by+1)*16-h;k.draw(1,X,Y,ART[n],p,over=max(0,h-44),solid=30,name=n);tk(X//16-1,Y//16,(X+w)//16,by+1);BL[n]=(X,Y,w,h);k.col[max(0,Y//16+2):by+1,X//16+(X%16>8):(X+w-1)//16+(((X+w)%16) in range(1,8) and 0 or 1)]=1
house('fdy',46,17,4);house('pc',17,20,3);house('mart',28,19,5);house('bell',47,37,6);house('town',16.5,37,6);house('stat',61,38,7);house('row',39.5,37,6)
for x,by in((42,9),(50,9)):pass
k.draw(1,53*16,11*16,ART['chim'],4,over=50,solid=40,name='chim');k.draw(1,56*16,13*16-8,ART['chim'],4,over=50,solid=40,name='chim');tk(52,10,59,18)
k.draw(1,8*16-12,10*16-2,ART['tun'],P_WD,name='mouth');tk(6,8,10,14)
q,qm=ART['railH'];q,qm=q[:,16:32],qm[:,16:32]
for x in range(50,W):k.draw(1,x*16,45*16,(q,qm),P_WD,name='rail')
tk(49,44,W-1,47)
for x,y in((11,20),(24,24),(33,24),(42,24),(52,20),(63,20),(11,38),(21,42),(35,42),(43,37),(53,37),(66,42)):
    if not k.busy[y,x]:k.draw(1,x*16,y*16-24,ART['lampx'],P_WD,over=26,solid=20,name='lamp');tk(x,y-1,x,y)
for n,x,y in(('barrel',51,19),('barrel2',52,18),('crate',32,20),('barrel2',57,20),('crate',69,41),('barrel',70,41),('crate',10,24)):
    if not k.busy[y,x]:k.draw(1,x*16+1,y*16-(8 if 'bar' in n else 0),ART[n],P_WD,over=0,solid=50,name=n);tk(x,y,x,y)
def pine(x,y):
    a,m=ART['pineD'];h,w=m.shape;X=(x*16+24)//8*8-w//2;Y=(y+1)*16-h+4
    if k.busy[max(0,Y//16):y+1,max(0,X//16):X//16+4].any() or SM[max(0,Y):y*16+16,max(0,X):X+w].any():return
    k.draw(1,X,Y,ART['pineD'],8,over=h-20,solid=30,name='pine');k.col[y,x+1:x+3]=1;tk(X//16,y-2,X//16+3,y)
for x,y in((1,3),(5,5),(12,3),(18,4),(24,3),(44,3),(50,2),(56,4),(63,6),(69,9),(1,20),(2,31),(6,34),(1,43),(6,46),(10,50),(15,46),(38,48),(44,51),(52,51),(60,51),(68,51),(69,24),(68,33),(28,29),(9,29),(24,35),(33,47)):pine(x,y)
for x,y in((30,5),(66,18),(4,38),(48,47),(70,38),(3,26),(20,48),(60,27),(12,33)):
    if not k.busy[y-2:y+1,x:x+3].any():k.draw(1,x*16+4,y*16-36+8,ART['spA'],8,over=20,solid=40,name='rock');k.col[y,x:x+2]=1;tk(x,y-2,x+2,y)
for x,y in((3,2),(8,3),(21,3),(27,2),(47,4),(53,3),(60,4),(66,5),(71,8),(0,24),(4,46),(8,47),(3,50),(12,48),(17,50),(41,49),(47,51),(56,51),(64,51),(71,51),(35,51),(71,29),(66,31),(25,30),(12,29),(70,20),(41,46)):pine(x,y)
for x,y in((12,16),(60,16),(48,44)):
    if not k.busy[y-1:y+1,x:x+2].any():k.draw(1,x*16,y*16-16,ART['cart'],P_WD,over=4,solid=60,name='cart');tk(x,y-1,x+1,y)
for n,x,y in(('q4',10,16),('q1',22,18),('q2',23,16),('q4',62,19),('q1',64,20),('q2',44,30),('q1',36,44),('q4',44,45),('q2',19,45),('q1',7,38),('q2',2,22),('q1',52,33),('q4',50,32),('q1',68,22),('q2',21,31),('q1',10,33),('q4',26,28),('q2',58,48),('q1',40,43),('q2',34,46),('q1',31,16),('q2',33,14)):
    if not k.busy[y,x:x+2].any() and k.col[y,x]==0 and not SM[y*16+8,x*16+8]:put(n,x,y,P_R,dy=0 if ART[n][1].shape[0]<=18 else 16-ART[n][1].shape[0]%16,solid=60);tk(x,y,x+1,y)
r2=np.random.RandomState(4)
for y in range(H):
    for x in range(W):
        if r2.rand()<.13 and not k.busy[y,x] and k.col[y,x]==0 and not SM[y*16:y*16+16,x*16:x*16+16].any() and not k.L[1:,y*2:y*2+2,x*2:x*2+2].any() and not (D_[y*16+8,x*16+8]<44):k.draw(1,x*16,y*16,ART['b%d'%r2.randint(3)],P_R,name='bits')
# smoke over the chimneys and steam from the ground
def smoke(f,N=6):
    a=np.zeros((32,16,3),np.uint8);m=np.zeros((32,16),bool);yy,xx=np.mgrid[:32,:16]
    for q in range(4):
        t=((f/N+q/4)%1);cy=30-t*27;cx=7.5+2.4*np.sin(t*6.3+q*1.6);r=2.6+t*4.6;e=((xx-cx)/r)**2+((yy-cy)/(r*.85))**2;s=(e<1)&(np.ones_like(m) if t<.5 else ((xx+yy)%2==0) if t<.85 else ((xx%2==0)&(yy%2==0)));a[s]=C('b0a8b8');a[s&(yy<cy)]=C('e0d8e0') if t<.6 else C('b0a8b8');m|=s
    return a,m
k.colors(P_SM,[(np.array([C('b0a8b8'),C('e0d8e0')]*2,np.uint8)[None],np.ones((1,4),bool))]);SM0=k.reserve(8,1);SF=[]
for f in range(6):z=k.enc(*smoke(f),P_SM);SF.append([z[j*8:j*8+8,i*8:i*8+8] for j in range(4) for i in(0,1)])
for j in range(8):k.T[SM0+j]=SF[0][j]
def puff(px,py):
    for j in range(8):
        ty,tx=py//8-4+j//2,px//8+j%2
        if not k.L[2,ty,tx]:k.L[2,ty,tx]=(SM0+j)|P_SM<<12
puff(53*16+8,11*16+8);puff(56*16+8,13*16)
for x,y in((33,17),(41,33),(20,29),(65,26),(12,44)):puff(x*16,y*16)
print(sorted(getattr(k,'use_',{}).items(),key=lambda v:-v[1]));k.finish();k.show('/tmp/fr/em.png')
