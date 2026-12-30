# the lake that glows
yy_,xx_=np.mgrid[:H*16,:W*16]/16.;LM=lk(xx_,yy_)&np.kron(F,np.ones((16,16),bool));
for y,x in np.argwhere(~F):                             # water stays off the walls
    if y+1<H and F[y+1,x]:LM[(y+1)*16:(y+1)*16+6,x*16:x*16+16]=0
LD=nd.distance_transform_edt(LM);LKC=set()
for y in range(H):
    for x in range(W):
        s_=(slice(y*16,y*16+16),slice(x*16,x*16+16));m=LM[s_]
        if not m.any():continue
        d_=LD[s_];a=np.zeros((16,16,3),np.uint8);a[:]=LK[1]
        for yy,xx in((3,2),(3,3),(3,4),(4,5),(10,9),(10,10),(10,11),(11,12)):a[yy,xx]=LK[2]
        a[d_<=7]=LK[2];a[d_<=4]=LK[3];a[d_<=2.2]=LK[4];a[d_<=1]=LK[5];k.draw(0 if m.all() else 1,x*16,y*16,(a,m),P_W,name='lake')
        if m.sum()>60:k.col[y,x]=1;k.busy[y,x]=1;LKC.add((x,y))
        elif m.any():k.busy[y,x]=1
# rails along the hall, on a trestle over the water
RY=10;q,qm=ART['railH'];q,qm=q[:,16:32],qm[:,16:32]
for x in range(9,41):
    if any((x,y) in LKC for y in(RY,RY+1,RY+2)):
        k.L[1:,RY*2:RY*2+6,x*2:x*2+2]=0;k.draw(1,x*16,RY*16,trestle(),P_WD,name='bridge');k.col[RY:RY+2,x]=1;a,m=trestle();a=a.copy();rr=q.shape[0]
        A2=a[:32].copy();M2=m[:32].copy();yo=(32-rr)//2;A2[yo:yo+rr][qm]=q[qm]
        for j in(0,1):k.L[1,RY*2+j*2:RY*2+j*2+2,x*2:x*2+2]=0
        k.draw(1,x*16,RY*16,(A2,M2|True),P_WD,name='br')
    else:k.draw(1,x*16,RY*16,(q,qm),P_WD,name='rail')
    k.busy[RY:RY+2,x]=1
put('great',23,14,P_CR,dx=8,dy=-4,over=30,solid=40)
# crystals along the walls and in the open
GL=[]
def cr(n,x,y,dx=0,p=None):
    p=dict(v=P_CR,p=P_CP,a=P_CA)[n[0]];t=n.endswith('t')
    cs=[(x,y)] if t else [(x,y),(x+1,y)]
    if any(k.busy[q[1],q[0]] or not F[q[1],q[0]] for q in cs):print('no room',n,x,y);return
    k.draw(1,x*16+dx,(y if t else y-1)*16,ART[n],p,over=0 if t else 14,solid=30,name=n)
    for q_ in cs:k.busy[q_[1],q_[0]]=1
    GL.append((x*16+dx+(8 if t else 16),y*16+(12 if t else 10),18 if t else 34,{P_CR:1,P_CP:2,P_CA:3}[p]))
for n,x,y in(('violet',5,13),('pink',14,14),('violet2',16,9),('ambert',10,14),('violett',8,16),
 ('amber',5,29),('violet2',12,25),('pinkt',6,25),('violett',13,31),('ambert',7,31),
 ('pink',19,28),('violet',31,27),('amber2',22,31),('violett',28,31),('ambert',30,26),('pinkt',23,21),('violet2',27,21),
 ('amber',44,15),('violet2',37,16),('pink',44,10),('violett',39,15),('ambert',45,13),('pinkt',36,14),('violett',43,18),('pinkt',42,23),('ambert',39,27),('violett',35,28),('amber2',34,30)):cr(n,x,y)
for x,y in((16,30),(11,18),(41,20),(29,24)):
    if not k.busy[y,x] and F[y,x]:k.draw(1,x*16-8 if 0 else x*16,y*16-14,ART['bold'],P_R,over=8,solid=60);k.busy[y,x]=1
# ways out
k.draw(0,40*16,5*16-32,(np.concatenate([MOUTH[:32,:16],MOUTH[:32,16:32],MOUTH[:32,32:48]],1),np.ones((32,48),bool)),P_R,name='mouth');DOOR=(41,4);k.col[4,41]=0;k.att[4,41]=EN['MB_NON_ANIMATED_DOOR']
for x in(8,9,10,11):
    if F[34,x]:
        k.att[34,x]=EN['MB_SOUTH_ARROW_WARP']
        a=np.zeros((16,16,3),np.uint8);[a.__setitem__((slice(j*4,j*4+4),slice(None)),C(h)) for j,h in enumerate(('786858','988870','c0b090','f0e8d0'))];k.draw(0,x*16,34*16,(a,one8),P_R)
# twinkles: four tiles that change with time
def twinkle(f):
    a=np.zeros((8,8,3),np.uint8);a[:]=C('f8f0f8');m=np.zeros((8,8),bool);r=[0,1,3,2,1,0][f]
    if r:m[4,4-r:5+r]=1;m[4-r:5+r,4]=1
    return k.enc(a,m[:8,:8],P_CR)
TW0=k.reserve(3,1);TW=[[twinkle((f+j*2)%6) for j in range(3)] for f in range(6)]
for j in range(3):k.T[TW0+j]=TW[0][j]
def tw(tx,ty,j):
    if not k.L[2,ty,tx]:k.L[2,ty,tx]=(TW0+j)|P_CR<<12
for i,(tx,ty) in enumerate([(49,27),(52,31),(46,33),(12,25),(29,27),(33,17),(9,57),(26,49),(39,55),(63,53),(89,29),(75,31),(89,19),(55,41),(44,25),(58,25),(42,33),(62,35),(48,38)]):tw(tx,ty,i%3)
