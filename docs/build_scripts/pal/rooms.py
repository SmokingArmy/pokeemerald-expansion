# ---- the palace: a lobby, four rooms, and a garden under glass. One look for each
DOORS={'OPEN':(1,21)};CRY=[];LAMPS_=[]
KK=C('181420');r_=lambda x,y,w=1,h=1:(slice(y*16,(y+h)*16),slice(x*16,(x+w)*16));yy2,xx2=np.mgrid[0:HH,0:WW]
P5=lambda *h:[C(c) for c in h]
B_=lambda x0,y0,x1,y1:trim2(raw(x0,y0,x1,y1))
T=dict(
 lobby=dict(f=P5('f8f0e0','e8dcc8','d0c0a8','a89880','685848'),w=P5('f8f0e0','e0d0b8','c0a888','886850','483830'),t=P5('fff0a8','f0c048','c08828','704010')),
 stone=dict(f=P5('f0c890','d8a870','b88858','906040','583828'),w=P5('f0b080','d08858','a86040','784030','402020'),t=P5('f8f0d8','d8d0b8','a8a088','605848')),
 dojo=dict(f=P5('e8b878','c89058','a87040','805030','482818'),w=P5('f8f0e0','e8dcc0','b89868','805838','402818'),t=P5('f89080','d84840','982830','501820')),
 books=dict(f=P5('7870a8','585088','403868','302850','1c1838'),w=P5('9868a0','704878','503458','382440','201428'),t=P5('fff0b8','f8c858','c08030','603818')),
 stage=dict(f=P5('d89868','b87848','985c38','744028','402018'),w=P5('f06070','c83048','902038','601428','300c18'),t=P5('fff8c8','f8d858','d09830','785018')),
 garden=dict(f=P5('b0e078','88c858','68a848','488838','285828'),w=P5('f8fcf8','d8f0f8','a0d0e8','6098b8','305878'),t=P5('fff0a8','f0c048','c08828','704010')))[MODE]
F_,W_,TR_=T['f'],T['w'],T['t']
def fl(x,y):
    a=np.zeros((16,16,3),np.uint8);a[:]=F_[1];Y,X=np.mgrid[0:16,0:16]
    if MODE=='lobby':a[:]=F_[1] if (x+y)%2 else F_[0];a[15]=F_[2];a[:,15]=F_[2];a[(X+Y==9)&(X>2)&(X<8)]=F_[0] if (x+y)%2 else F_[1]
    elif MODE=='stone':
        q=np.random.RandomState(5+(x*3+y*5)%4)
        for _ in range(5):i,j=q.randint(1,15),q.randint(1,13);a[i,j:j+2]=F_[2]
        for _ in range(3):i,j=q.randint(1,15),q.randint(1,14);a[i,j]=F_[0]
        if (x*3+y*5)%4==1:
            j=3
            for i in range(3,14):a[i,j]=F_[3];a[i,j+1]=F_[0];j=min(13,max(2,j+q.randint(-1,2)))
    elif MODE in('dojo','stage'):
        for i in(0,4,8,12):a[i+3]=F_[2];a[i]=F_[0] if (i//4+x)%3==0 else F_[1]
        a[0:4,(5+x*7)%16]=F_[3];a[8:12,(11+x*5)%16]=F_[3]
        if MODE=='stage':a[(Y%4==1)&(X%8<3)]=F_[2]
    elif MODE=='books':a[:]=F_[2];a[0]=F_[1];a[:,0]=F_[1];a[15]=F_[3];a[:,15]=F_[3];d=np.abs(X-7.5)+np.abs(Y-7.5);a[(d<5)&(d>=4)]=F_[1];a[d<2]=TR_[2]
    else:
        q=np.random.RandomState(3+(x+y*2)%3)
        for _ in range(7):i,j=q.randint(1,15),q.randint(1,14);a[i,j]=F_[2];a[i-1,j+1]=F_[2]
        for _ in range(4):i,j=q.randint(1,15),q.randint(1,14);a[i,j]=F_[0]
    return a
def floor(x0,y0,x1,y1):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):P.g[r_(x,y)]=fl(x,y);P.ga[r_(x,y)]=1;LAND[r_(x,y)]=1
RX=W//2;floor(1,4,W-2,15)
def put_(k,cx,by,over=None,w=1,solid=1):
    h=k[1].shape[0];P.put(k,cx,by,over=over if over is not None else max(0,(h-18)//8*8),solid=0)
    if solid:
        for a in range(w):P.col[int(by-1)//16,int(cx/16-w/2+.01)+a]=1
def outline(a,m,c=None):e=m&~nd.binary_erosion(m,border_value=0);a[e]=KK if c is None else c;return a,m
# ---- the back wall, three cells high
WL=np.zeros((48,WW,3),np.uint8);Y,X=np.mgrid[0:48,0:WW]
if MODE=='lobby':
    WL[:]=W_[1];WL[:4]=TR_[1];WL[3]=TR_[2];WL[4]=W_[4];WL[(X%48<2)]=W_[2];WL[:,::][(X%48==2)]=W_[0];WL[34:46]=W_[2];WL[34]=W_[3];WL[35]=W_[0];WL[46:]=W_[3];WL[47]=W_[4]
elif MODE=='stone':
    for y in range(48):WL[y]=(W_[1],W_[2],W_[1],W_[3],W_[2],W_[2])[(y//6)%6]
    for x in range(WW):
        o=int(2.4*np.sin(x*2*np.pi/64)+1.5*np.sin(x*2*np.pi/21.33));WL[:,x]=np.roll(WL[:,x],o,0)
    WL[(X%32<2)&(Y%12<9)]=W_[3];WL[(X%32==2)]=W_[0];WL[:3]=W_[0];WL[44:]=W_[3];WL[47]=W_[4]
elif MODE=='dojo':
    WL[:]=W_[1];WL[:5]=W_[3];WL[4]=W_[4];WL[40:]=W_[2];WL[40]=W_[4];WL[47]=W_[4]
    for x0 in range(8,WW-30,48):
        if abs(x0+16-WW/2)<44:continue
        a=WL[9:36,x0:x0+34];a[:]=C('f8b868');a[:9]=C('f89868');a[18:]=C('f8d888')
        yy_,xx_=np.mgrid[0:27,0:34];a[np.hypot(xx_-17,yy_-17)<7]=C('fff8d8');a[(yy_%9==0)|(xx_%11==0)]=W_[3];a[0]=a[-1]=W_[4];a[:,0]=a[:,-1]=W_[4]
    WL[(X%48==0)&(Y>4)]=W_[3];WL[(X%48==1)&(Y>4)]=W_[4]
elif MODE=='books':
    WL[:]=W_[2];WL[:3]=W_[0];WL[3]=W_[4];BC=P5('c04848','4878c0','d8a840','489868','8858b0','c87840','d8d0c0')
    for s,(y0,y1) in enumerate(((5,17),(19,31),(33,45))):
        WL[y0:y1]=W_[4];x=0;q=np.random.RandomState(s+3)
        while x<WW//2+16:
            w=q.randint(2,5);h=q.randint(8,12);c=BC[q.randint(0,7)];
            for X0 in(x,WW-x-w):
                if 0<=X0<WW:WL[y1-h:y1,X0:X0+w]=c;WL[y1-h:y1,X0:X0+1]=(c.astype(int)*13//10).clip(0,248)//8*8;WL[y1-h+2,X0:X0+w]=TR_[1]
            x+=w+(1 if q.rand()<.3 else 0)
        WL[y1]=W_[0];WL[y1+1]=W_[3]
    WL[(X%48<3)]=W_[1];WL[(X%48==0)]=W_[0];WL[(X%48==3)]=W_[4];WL[47]=W_[4]
elif MODE=='stage':
    f=(X+2*np.sin(Y/9.))%12;WL[:]=W_[1];WL[f<3]=W_[2];WL[(f>=3)&(f<4)]=W_[3];WL[(f>=8)&(f<10)]=W_[0];WL[42:]=W_[3];WL[42:44]=TR_[1];WL[47]=W_[4]
    s=7+5*np.abs(np.sin(X/16.*np.pi/1.0/1.0*.5));m=Y<s;WL[m]=TR_[1];WL[m&(Y<3)]=TR_[0];WL[(Y>=s)&(Y<s+1.6)]=TR_[3]
else:
    WL[:]=C('a8e0f8');WL[24:]=C('c8f0f8');q=np.random.RandomState(2)
    for cx,cy,r in((26,16,7),(36,14,9),(47,17,6),(200,20,7),(212,17,9),(222,21,6),(110,26,5)):WL[np.hypot(X-cx,(Y-cy)*1.4)<r]=C('f8fcf8')
    for k in range(0,WW,16):h_=6+(k//16*7)%5;m=(np.abs(X-k-8)<9-np.maximum(0,40-Y-0)*.0)&(Y>=40-h_)&(np.hypot((X-k-8)/9.,(Y-40)/h_)<1);WL[m]=C('68a848');WL[m&(X<k+7)&(Y<38)]=C('88c858')
    WL[(X%32<2)]=W_[0];WL[(X%32==2)]=W_[3];WL[(Y%20==0)]=W_[0];WL[(Y%20==1)]=W_[3];WL[40:]=W_[1];WL[40]=W_[3];WL[41]=W_[0];WL[46:]=W_[3];WL[47]=W_[4]
P.g[16:64,16:WW-16]=WL[:,16:WW-16];P.ga[16:64,16:WW-16]=1;LAND[16:64,16:WW-16]=1;P.col[1:4,:]=1
X0,X1,Y1=16,WW-16,256
for i,c in((0,KK),(1,W_[2]),(2,W_[1]),(3,W_[4])):P.g[16:Y1,X0+i]=c;P.g[16:Y1,X1-1-i]=c;P.g[Y1-1-i,X0:X1]=c
# ---- the door in the wall, shut and open
def door(on):
    a=np.zeros((40,32,3),np.uint8);Y,X=np.mgrid[0:40,0:32];d=np.abs(X-15.5);a[:]=0;m=(d<15.6)&((Y>=12)|(np.hypot(d,(Y-12)*1.25)<15.6));a[m]=TR_[1];a[m&(X<4)]=TR_[0];a[m&(X>27)]=TR_[2];z=(d<11.6)&((Y>=13)|(np.hypot(d,(Y-13)*1.3)<11.6));a[z]=KK;z=(d<10.6)&((Y>=13)|(np.hypot(d,(Y-13)*1.3)<10.6))
    if on:a[z]=C('f8ecc8');a[z&(Y<12)]=C('d8b888');a[z&(Y>32)]=C('fff8e8')
    else:
        a[z]=W_[2] if MODE!='garden' else C('a87040');a[z&(d<.6)]=KK;a[z&(np.abs(d-5.5)<.6)]=W_[3] if MODE!='garden' else C('704028');a[z&(np.abs(d-2.5)<1)&(np.abs(Y-26)<1.6)]=TR_[0];a[z&((Y==18)|(Y==34))]=TR_[2]
    e=m&~nd.binary_erosion(m,border_value=0)&(Y<39);a[e]=KK;return a,m
def setdoor(gx,gy,on):a,m=door(on);t=P.g[gy:gy+40,gx:gx+32];t[m]=a[m]
bx=RX*16-8;back_=P.g[1*16+8:4*16,bx:bx+32].copy()
tmp=P.g[16:64,(RX-1)*16:(RX+2)*16].copy();a,m=door(1);tmp[8:48,8:40][m]=a[m]
setdoor(bx,24,0)
OPENPIC=tmp                                                # 48x48, goes into the spare corner below
# the mat
mx=RX;Y0=15*16;P.g[Y0+2:Y0+14,mx*16-10:mx*16+26]=KK;P.g[Y0+3:Y0+13,mx*16-9:mx*16+25]=TR_[1];P.g[Y0+5:Y0+11,mx*16-7:mx*16+23]=TR_[2];MAT=[(RX-1,15),(RX,15),(RX+1,15)]
def ring(cx,cy,rx,ry,cs):
    r=np.hypot((xx2-cx)/rx,(yy2-cy)/ry)
    for q_,c in cs:P.g[(r<q_)&(yy2>=64)&P.ga]=c
cx_,cy_=RX*16+7.5,10*16-.5
if MODE=='lobby':
    for y in range(4,16):                                   # a red carpet with golden rims
        r=(slice(y*16,y*16+16),slice((RX-1)*16,(RX+2)*16));P.g[r]=C('b83840');P.g[r][:,0:2]=TR_[1];P.g[r][:,46:]=TR_[1];P.g[r][:,2]=C('702028');P.g[r][:,45]=C('702028')
        P.g[r][(np.arange(16)%8==3)[:,None]&((np.arange(48)%8)==3)[None]]=C('d85858')
    def counter(x0,y0,n,c):
        a=np.zeros((28,n*16,3),np.uint8);m=np.ones((28,n*16),bool);a[:12]=W_[0];a[10:12]=W_[2];a[12:]=c[1];a[12]=KK;a[13:15]=c[0];a[24:]=c[2];Y,X=np.mgrid[0:28,0:n*16];a[(X%16==0)&(Y>14)&(Y<24)]=c[2];q=np.hypot((X%48)-23.5,Y-19)<4;a[q&(X//48*48+48<=n*16)]=W_[0];outline(a,m);P.put((a,m),(x0+n/2)*16,(y0+1)*16,over=8,solid=0);P.col[y0,x0:x0+n]=1
    counter(2,7,5,P5('f08888','d04850','902838'));counter(14,7,5,P5('88b8f0','3878c8','204888'))
    P.col[4:7,1:2]=0
    for i,x in enumerate((2,5,15,18)):                      # portraits of champions
        a=np.zeros((22,16,3),np.uint8);m=np.ones((22,16),bool);a[:]=TR_[1];a[2:20,2:14]=(C('88a0c0'),C('b08860'),C('88b088'),C('a888b8'))[i];Y,X=np.mgrid[0:22,0:16];hd=np.hypot(X-7.5,Y-9)<3.6;bd=(np.hypot((X-7.5)/6,(Y-20)/7)<1)&(Y<20);a[bd]=(C('704838'),C('385080'),C('784078'),C('386848'))[i];a[hd]=C('f0c8a0');a[hd&(Y<8)]=(C('c0c0c8'),C('402820'),C('d8a848'),C('883828'))[i];outline(a,m);P.g[24:46,x*16:x*16+16]=a
    PL=B_(1355,1115,1396,1152) if 0 else None
elif MODE=='stone':
    # the bones of something very big, half in the sand
    BN=TR_
    def bone(L,w):
        pts=curve(L);m=np.zeros((HH,WW),bool)
        for (a,b),(c,d) in zip(pts,pts[1:]):
            n=int(max(abs(c-a),abs(d-b)))+1
            for i in range(n+1):x,y=a+(c-a)*i/n,b+(d-b)*i/n;m|=np.hypot(xx2-x,yy2-y)<w
        sh=np.roll(m,2,0)&~m;P.g[sh]=F_[3];P.g[m]=BN[0];P.g[m&~np.roll(m,1,0)]=C('fffcf0');P.g[m&~np.roll(m,-1,0)]=BN[2]
        e=m&~nd.binary_erosion(m);P.g[e&~(m&~np.roll(m,1,0))]=BN[2]
    bone([(44,210),(70,170),(120,150),(170,150),(214,172),(232,206)],3.2)
    for i,(x,y) in enumerate(((68,176),(84,166),(102,158),(120,154),(138,152),(156,152),(174,154),(192,162))):
        s=1-abs(i-3.5)*.09;bone([(x,y),(x-10*s,y+14*s),(x-4*s,y+30*s)],1.6);bone([(x,y),(x+2*s,y-16*s),(x+14*s,y-26*s)],1.6)
    CAC=B_(616,150,645,190) if 0 else None
    sk=(np.hypot((xx2-47)/17.,(yy2-214)/12.)<1)|((np.abs(xx2-33)<10)&(np.abs(yy2-219)<7));sk=Q(sk) if 0 else sk;P.g[np.roll(sk,3,0)&~sk]=F_[3];P.g[sk]=BN[0];P.g[sk&(yy2>220)]=BN[1];P.g[sk&~nd.binary_erosion(sk)]=BN[2]
    P.g[np.hypot((xx2-47)/4.6,(yy2-210)/3.8)<1]=F_[4];P.g[np.hypot(xx2-29,yy2-216)<1.6]=F_[4]
    for x in range(26,42,4):P.g[223:226,x:x+2]=F_[4]
    def warmrock(k):
        a,m=k;l=(a.astype(int)*(.3,.59,.11)).sum(2);z=np.digitize(l,(60,90,125,165,205));halo=(l>165)&(a[...,2].astype(int)>a[...,0]+6);return np.array(P5('402020','704030','985038','b87048','d89868','f0c890'),np.uint8)[z],m&~halo
    for x,y in((2,5),(14,5),(14,12),(2,8),(12,14)):k=warmrock(S_[(x+y)%2]);put_(k,x*16+8,(y+1)*16,over=0)
elif MODE=='dojo':
    a,b=(3*16+8,6*16),(13*16+8,14*16);P.g[a[1]:b[1],a[0]:b[0]]=C('c8d090')
    for y in range(a[1],b[1],2):P.g[y,a[0]:b[0]]=C('b8c080')
    for x in range(a[0],b[0]+1,40):P.g[a[1]:b[1],x-1:x+2 if x<b[0] else x]=C('386048')
    for y in range(a[1],b[1]+1,64):P.g[y:y+2,a[0]:b[0]]=C('386048')
    for i,c in((0,KK),(1,TR_[1]),(2,TR_[1]),(3,TR_[1]),(4,TR_[2]),(5,KK)):P.g[a[1]+i,a[0]+i:b[0]-i]=c;P.g[b[1]-1-i,a[0]+i:b[0]-i]=c;P.g[a[1]+i:b[1]-i,a[0]+i]=c;P.g[a[1]+i:b[1]-i,b[0]-1-i]=c
    def bag(x,by):
        a=np.zeros((44,16,3),np.uint8);m=np.zeros((44,16),bool);m[0:12,7:9]=1;a[0:12,7:9]=C('808088');m[10:42,2:14]=1;a[10:42,2:14]=TR_[1];a[10:42,2:5]=TR_[0];a[10:42,11:14]=TR_[2];a[18:20,2:14]=C('f8f0e0');a[32:34,2:14]=C('f8f0e0');outline(a,m);put_((a,m),x*16+8,by*16,over=24)
    for x,y in((2,8),(14,8),(2,13),(14,13)):bag(x,y)
    def scroll(x,k):
        a=np.zeros((34,14,3),np.uint8);a[:]=C('f8f0e0');a[:2]=TR_[2];a[-2:]=TR_[2];a[:,0]=a[:,-1]=W_[2];q=np.random.RandomState(k)
        for _ in range(3):i,j=q.randint(5,24),q.randint(3,8);a[i:i+2,j:j+5]=KK;a[i-2:i+5,j+2:j+4]=KK
        P.g[19:53,x:x+14]=a
    scroll(RX*16-30,2);scroll(RX*16+32,5)
elif MODE=='books':
    ring(cx_,cy_,62,48,((1,TR_[2]),(.965,F_[4]),(.93,F_[3]),(.7,TR_[2]),(.675,F_[2])))
    t=np.arctan2(yy2-cy_,(xx2-cx_)*.78);r=np.hypot((xx2-cx_)/62,(yy2-cy_)/48);P.g[(r<.93)&(r>.7)&(np.abs(((t/np.pi*6)%1)-.5)<.09)]=TR_[1]
    c1=np.hypot((xx2-cx_)/26,(yy2-cy_)/20);c2=np.hypot((xx2-cx_-9)/22,(yy2-cy_+2)/17);P.g[(c1<1)&(c2>1)]=TR_[1];P.g[(c1<1)&(c2>1)&(c1>.86)]=TR_[2]
    def shelf(x,by):
        a=np.zeros((56,32,3),np.uint8);m=np.ones((56,32),bool);a[:]=W_[1];a[:3]=W_[0];q=np.random.RandomState(x)
        for y0,y1 in((5,17),(20,32),(35,47)):
            a[y0:y1,3:29]=W_[4];X=3
            while X<28:w=q.randint(2,5);h=q.randint(8,12);c=BC[q.randint(0,7)];a[y1-h:y1,X:min(29,X+w)]=c;a[y1-h+2,X:min(29,X+w)]=TR_[1];X+=w
            a[y1]=W_[0]
        a[48:]=W_[2];a[48]=W_[4];outline(a,m);put_((a,m),x*16,by*16,over=40,w=2)
    shelf(3,8);shelf(14,8);shelf(3,13);shelf(14,13)
    def candle(x,y):
        a=np.zeros((30,16,3),np.uint8);m=np.zeros((30,16),bool);Y,X=np.mgrid[0:30,0:16];d=np.abs(X-7.5);q=(d<1.6)&(Y>10)&(Y<28)|(d<5)&(Y>=26)|(d<4)&(Y>=9)&(Y<12);m|=q;a[q]=TR_[1];a[q&(X>8)]=TR_[2];q=(d<2)&(Y>=3)&(Y<10);m|=q;a[q]=C('f8f0e0');outline(a,m);put_((a,m),x*16+8,(y+1)*16,over=8);LAMPS_.append((x*16+8,(y+1)*16-28))
    for x,y in((5,5),(11,5),(5,14),(11,14)):candle(x,y)
elif MODE=='stage':
    for cx0,cy0,rx in((cx_,cy_,66),):ring(cx0,cy0,rx,rx*.7,((1,F_[0]),(.965,C('f0c890')),(.9,C('e8b078'))))
    for k in range(5):                                      # a star inlaid in the boards
        pass
    t=np.arctan2(yy2-cy_,(xx2-cx_)*.72);r=np.hypot((xx2-cx_)*.72,(yy2-cy_));s=(np.cos((((t+np.pi/2)*5/(2*np.pi))%1-.5)*2*np.pi)*-1);R_=17+13*np.clip(1-2*np.abs(((t+np.pi/2)*5/(2*np.pi))%1-.0-np.round(((t+np.pi/2)*5/(2*np.pi))%1)),0,1);P.g[r<R_]=TR_[1];P.g[(r<R_)&(r>R_-1.6)]=TR_[2]
    def moon(X0,Y0):
        a=np.zeros((40,40,3),np.uint8);m=np.zeros((40,40),bool);Y,X=np.mgrid[0:40,0:40];q=(np.hypot(X-19.5,Y-19.5)<19)&(np.hypot(X-28,Y-15)>15);m|=q;a[q]=TR_[0];a[q&(np.hypot(X-19.5,Y-19.5)>16)]=TR_[1];outline(a,m);P.g[Y0:Y0+40,X0:X0+40][m]=a[m]
    moon(38,17)
    for x,y in((206,24),(226,40),(190,44),(86,24)):
        for dx,dy in((0,0),(1,0),(-1,0),(0,1),(0,-1),(2,0),(-2,0),(0,2),(0,-2),(3,0),(-3,0),(0,3),(0,-3)):P.g[y+dy,x+dx]=TR_[0]
    def spot(x,y):
        a=np.zeros((26,16,3),np.uint8);m=np.zeros((26,16),bool);Y,X=np.mgrid[0:26,0:16];q=(np.abs(X-7.5)<1.2)&(Y>10)|(np.abs(X-7.5)<6)&(Y>=23);m|=q;a[q]=C('505058');q=(np.hypot(X-7.5,Y-7)<7);m|=q;a[q]=C('404048');a[np.hypot(X-7.5,Y-7)<5]=TR_[1];a[np.hypot(X-7,Y-6)<3]=TR_[0];outline(a,m);put_((a,m),x*16+8,(y+1)*16,over=8)
    for x,y in((2,5),(14,5),(2,14),(14,14)):spot(x,y)
else:
    # paths, beds of flowers from the tile sheet, a pond
    m=way([(RX+.5,16),(RX+.5,3)],1.35)|blob(RX+.5,9.6,3.6,2.8,9,.05);m=Q(m)&(yy2>=64)&P.ga;P.g[m]=C('f0dcb0');q=np.random.RandomState(4);sp=q.rand(16,16)<.07;P.g[m&np.tile(sp,(H,W))[:HH,:WW]]=C('d8b888');e=m&~nd.binary_erosion(m,iterations=2);P.g[e]=C('c8a070');e=m&~nd.binary_erosion(m);P.g[e]=C('886040')
    FLW=[B_(1408,706,1431,732),B_(1408,738,1431,764),B_(1408,767,1431,812)]
    def flower(k,x,y):put_(FLW[k],x*16+8,(y+1)*16,over=0)
    for i,(x,y) in enumerate(((2,5),(3,5),(4,5),(12,5),(13,5),(14,5),(2,8),(2,9),(14,8),(14,9),(2,13),(3,14),(4,14),(12,14),(13,14),(14,13))):flower((i//3)%2,x,y)
    pd=Q(blob(12.6,11.4,1.7,1.2,5,.06));P.g[nd.binary_dilation(pd,iterations=2)&~pd]=C('886040');P.g[nd.binary_dilation(pd,iterations=1)&~pd]=C('c8a070');P.g[pd]=C('58b0e8');P.g[pd&~np.roll(pd,3,0)]=C('3080c0');P.g[pd&(yy2%8==5)&((xx2+yy2)%16<5)]=C('b8e8f8')
    for y in range(H):
        for x in range(W):
            if pd[r_(x,y)].mean()>.25:P.col[y,x]=1
    TREE=B_(881,802,956,878);put_(TREE,4*16,12*16,over=48,w=2)
P.g[19*16:22*16,0:48]=OPENPIC;P.ga[19*16:22*16,0:48]=1;LAND[19*16:22*16,0:48]=1
np.savez('/home/claude/w/pal/wall_%s.npz'%MODE,wall=WL,f=np.array(F_),w=np.array(W_),t=np.array(TR_))
