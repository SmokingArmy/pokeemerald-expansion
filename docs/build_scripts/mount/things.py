# railway: out of the closed tunnel, past the halt, to the buffer
RX=47*16;rv_=ART['railV'];one=(rv_[0][32:48],rv_[1][32:48])
for y in range(7,20):k.draw(1,RX,y*16,one,P_WOOD,name='rail')
for y in(16,17):                                        # planks to cross on
    for x in(46,47,48,49):
        _i=Image.new('RGBA',(16,16),C('a87850')+(255,));_d=ImageDraw.Draw(_i);[(_d.line((0,q,15,q),fill=C('583820')),_d.line((0,q+1,15,q+1),fill=C('d8a870'))) for q in(0,5,10)];_d.line((0,15,15,15),fill=C('583820'))
        k.L[1,y*2:y*2+2,x*2:x*2+2]=0;k.draw(1,x*16,y*16,rgba(_i),P_WOOD,name='cross')
tk(45,5,50,20)
put('tun',46,4,P_WOOD,dx=11,dy=2+16);k.col[5:7,46:50]=1
put('engine',46,7,P_ENG,dx=2,dy=14,over=24,name='engine') if 0 else k.draw(1,46*16+3,7*16+14,ART['engine'],P_ENG,over=26,solid=40,name='engine');k.col[8:16,46:50]=1
k.draw(1,47*16-4,19*16-2,ART['buffer'],P_WOOD,solid=20,name='buffer');k.col[19,47:49]=1
k.draw(1,51*16,8*16,slab(2,8),P_STAT,name='slab');k.busy[8:16,51:53]=1
k.draw(1,53*16+2,7*16-4,ART['station'],P_STAT,over=44,solid=40,name='station');tk(52,5,60,14)
put('dozer',40,5,P_ENG,dx=2,dy=4,over=20);tk(39,4,45,9)
for x,y in((44,7),(44,9)):put('bar',x-1,y,P_WOOD,dx=0,dy=-6,solid=30) if 0 else None
put('barrel',60,11,P_WOOD,dx=4,dy=-6,solid=60);put('barrel2',61,12,P_WOOD,dy=-8,solid=60)
# hot springs
sp=lambda x,y:(((x-60.6)/4.6)**2+((y-24.6)/2.4)**2+.13*np.sin(x*1.9)+.09*np.sin(y*2.7+1)<1)|(((x-66.4)/2.7)**2+((y-22.6)/1.9)**2+.12*np.sin(x*2.3)+.1*np.sin(y*2.1)<1)
yy_,xx_=np.mgrid[:H*16,:W*16]/16.;SM_=sp(xx_,yy_);SD=nd.distance_transform_edt(SM_);SPR=set()   # water drawn in one piece
for y in range(H):
    for x in range(W):
        c=(slice(y*16,y*16+16),slice(x*16,x*16+16));m=SM_[c]
        if not m.any():continue
        d_=SD[c];a=np.zeros((16,16,3),np.uint8);a[:]=C('48b0b0')
        for yy,xx in((3,2),(3,3),(3,4),(10,9),(10,10),(10,11),(11,12)):a[yy,xx]=C('70ccc4')
        a[d_<=5]=C('70ccc4');a[d_<=2.5]=C('a8e4d8');a[d_<=1.2]=C('e0f8f0');k.draw(0 if m.all() else 1,x*16,y*16,(a,m),P_WAT,name='spring');k.busy[y,x]=1
        if m.sum()>130:SPR.add((x,y));k.att[y,x]=EN['MB_PUDDLE']
        elif m.sum()>20:SPR.add((x,y))
tk(55,21,70,28)
# steam
VENTS=[(54,21),(56,28),(69,18),(68,26),(52,18)]
for x,y in VENTS:put('vent',x,y,P_ROCK,solid=20);tk(x,y-1,x,y)
# pines on the heights, round trees of the valley below
def pine(n,x,y,dx=0):
    a,m=ART[n];h,w=m.shape;X=x*16+dx;Y=(y+1)*16-h+4;c=[(cx,cy) for cy in range(Y//16,(Y+h-1)//16+1) for cx in range(X//16,(X+w-1)//16+1)]
    if any(0<=cx<W and 0<=cy<H and k.busy[cy,cx] for cx,cy in c[len(c)//4 if len(c)>4 else 0:]):return False
    k.draw(1,X,Y,ART[n],P_PINE,over=h-20,solid=30,name=n);b=(Y+h-8)//16;k.col[b,X//16+(1 if w>32 else 0):(X+w-1)//16+(0 if w>32 else 1)]=1;return True
for x,y in((29,1),(33,3),(36,2),(40,1),(44,2),(49,1),(54,2),(58,2),(62,3),(65,2),(68,4),(71,2),(73,6),(65,8),(74,12),(73,18),(73,23)):pine('pineD',x,y)
for x,y in((30,8),(41,15),(64,16),(50,28),(69,23)):pine('pineL',x,y)
for x,y in((24,8),(33,9),(41,10),(61,15),(70,15),(44,22),(54,30),(65,29),(35,6),(39,33),(48,35),(63,34),(29,33)):pine('pineS',x,y)
def rocks(l):
    for n,x,y in l:
        if not k.busy[y,x]:put(n,x,y,P_ROCK if n!='bo' else P_GREY,dx=1,dy=0 if ART[n][0].shape[0]<=17 else 16-ART[n][0].shape[0]%16,solid=60);k.busy[y,x]=1
rocks([('r1',29,18),('r5',40,16),('r4',38,19),('r6',36,17),('r1',30,21) if 0 else ('r6',42,20),('r5',29,6),('r6',45,14),('r4',59,15),('r1',72,19),('r5',66,14),('r6',63,19),('r1',53,27),('r6',69,25),('r1',48,28),('r4',41,33),('r6',38,34),('r5',70,33)])
for n,x,y in(('spA',74,15),('spB',26,19),('spA',41,27),('spB',72,26)):k.draw(1,x*16-10,y*16-20,ART[n],P_GREY,over=20,solid=40,name=n);tk(x-1,y-2,x+1,y+1)
# the way on: a cave in the high wall
k.draw(1,68*16+4,11*16+2,ART['cave'],P_GREY,name='cave');k.col[12:14,67:72]=1;k.col[13,69]=0;k.att[13,69]=EN['MB_NON_ANIMATED_DOOR'];tk(66,10,72,16)
# the prospector's camp in the lower field
put('log',57,42,P_WOOD,dx=2,dy=-2);put('stump',60,43,P_WOOD,dx=-6,dy=2) if 0 else None;put('crate',55,42,P_WOOD);put('barrel',54,41,P_WOOD,dy=2);tk(53,40,60,45)
put('dead',37,25,P_WOOD,dy=-6,over=40);tk(36,24,41,29)
put('log',46,33+3,P_WOOD) if 0 else None
# woods
def woods(cells,clear,phase=0):
    b=np.zeros((H+4,W+4),bool);b[2:-2,2:-2]=k.busy|(k.col>0);b[:,:11]=0;b[21+2:26+2,:11]=1
    for r,y in enumerate(range(0,H+2,2)):
        for x in range(8+(r%2),W,2):
            if not(cells(x,y) and cells(x+1,y)) or clear(x,y) or clear(x+1,y):continue
            if b[max(0,y+1):y+4,x+2:x+4].any():continue
            if rock(x,y):continue
            tree(x,y);b[y+1:y+4,x+2:x+4]=0
rock=lambda x,y:any(RK[min(max(y+j,0),H),min(max(x+i,0),W)] for i in(0,1,2) for j in(-1,0,1,2))
woods(lambda x,y:(y<=17 and x<21+np.sin(y)) or (y>=28 and x<17+wob(y,1.4)+(y-28)*.55) or y>=46+wob(x,1) or (x>=69 and y>32),lambda x,y:False)
# tall grass
def blob(cx,cy,rx,ry,s=0):
    c={(x,y) for x in range(9,W) for y in range(H) if ((x-cx)/rx)**2+((y-cy)/ry)**2+.16*np.sin(x*2.1+s)+.14*np.sin(y*1.7+s*2)<1 and not k.busy[y,x] and not k.col[y,x] and not RK[y:y+2,x:x+2].any()}
    for _ in range(4):c={q for q in c if ((q[0]+1,q[1]) in c or (q[0]-1,q[1]) in c) and ((q[0],q[1]+1) in c or (q[0],q[1]-1) in c)}
    for x,y in c:
        i=GRS[int((x,y-1) in c)|int((x+1,y) in c)<<1|int((x,y+1) in c)<<2|int((x-1,y) in c)<<3];k.block[y,x]=i|3<<12;k.busy[y,x]=1
    print('grass',len(c),end=' ')
blob(27.5,32.5,0,0) if 0 else None
blob(16.5,18.5,4.2,1.8,1);blob(13,29.5,3.4,2.0,2);blob(33.5,34.2,3.6,1.7,3);blob(39,45,5,1.9,4);blob(49,38.2,4.4,2.1,5);blob(62,40.5,4.4,3.0,6);blob(29.5,43.5,3.2,2.0,8);blob(57.5,18.6,3.6,1.6,1);blob(47.7,27.6,1.7,2.2,3);blob(26.8,4.6,1.9,2.0,1)

# mountain flowers, white and teal
def flower(v):
    i=Image.new('RGBA',(16,16),(0,0,0,0));d=ImageDraw.Draw(i)
    for x,y in(((3,4),(10,9)) if v else ((9,3),(4,10),(12,11))):
        d.line((x,y+1,x,y+4),fill=C('307070'));d.point((x-1,y+3),fill=C('307070'));d.rectangle((x-1,y-1,x+1,y+1),fill=C('f8f8f8'));d.point((x,y),fill=C('48b0b0'))
        for q in((-1,-1),(1,-1),(-1,1),(1,1)):d.point((x+q[0],y+q[1]),fill=C('a8e4d8'))
    return rgba(i)
for n,(x,y) in enumerate([(24,20),(18,21),(26,29),(28,28),(38,36),(43,37),(45,39),(51,37),(53,37),(60,37),(64,37),(34,38),(30,40),(24,37),(36,43),(47,44),(52,45),(58,45),(65,45),(37,8),(39,9),(52,23),(62,28),(65,28),(44,26),(12,27),(16,27),(20,40),(19,17),(26,43)]):
    if not k.busy[y,x] and not k.col[y,x] and not RK[y:y+2,x:x+2].any():k.draw(1,x*16,y*16,flower(n%2),P_WAT,name='fl');k.busy[y,x]=1
rocks([('r2',41,37),('r1',57,38),('r3',30,37),('r6',22,35),('r5',66,37),('r2',48,46),('r1',45,43)])
for x,y in((25,24),(66,42),(33,41),(56,46),(43,34)):pine('pineS',x,y)
# steam: eight tiles that change with time
def steam(f,N=6):
    a=np.zeros((32,16,3),np.uint8);m=np.zeros((32,16),bool);yy,xx=np.mgrid[:32,:16]
    for q in range(4):
        t=((f/N+q/4)%1);cy=30-t*27;cx=7.5+2.2*np.sin(t*6.3+q*1.6);r=2.4+t*4.6;e=((xx-cx)/r)**2+((yy-cy)/(r*.85))**2;s=e<1;keep_=np.ones_like(s) if t<.5 else ((xx+yy)%2==0) if t<.85 else ((xx%2==0)&(yy%2==0));s&=keep_
        a[s]=C('c8e8e8');a[s&(yy<cy)]=C('f8f8f8') if t<.6 else C('c8e8e8');m|=s
    return a,m
ST0=k.reserve(8,513);FR=[]
for f in range(6):a,m=steam(f);z=k.enc(a,m,P_WAT);FR.append([z[j*8:j*8+8,i*8:i*8+8] for j in range(4) for i in(0,1)])
for j in range(8):k.T[ST0+j]=FR[0][j]
def puff(x,y):                                          # rises from the top edge of cell (x,y)
    for j in range(8):
        ty,tx=(y-2)*2+j//2,x*2+j%2
        if not k.L[2,ty,tx]:k.L[2,ty,tx]=(ST0+j)|P_WAT<<12
for x,y in VENTS:puff(x,y+1)
for x,y in((58,24),(62,26),(60,23),(67,23)):puff(x,y+1)
