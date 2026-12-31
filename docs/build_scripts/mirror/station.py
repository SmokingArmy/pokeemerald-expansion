# ---- the lost station: a hall that came through the ring, and everything one man builds when he has time
c=lambda x,y,rx,ry,s,am=.1:crust(blob(x*16,y*16,rx*16,ry*16,s,am))
c(23,19,13.2,9.2,3,.08);c(12.5,24,4,3,4);c(34,24.5,4,3,5);c(23,29,3.2,2.6,6)
for x,y,rx,ry,s in((9,11,1.8,1.1,7),(37,12.5,2.1,1.2,8),(13,31,1.9,1.1,9),(35,31.5,1.6,1,10)):c(x,y,rx,ry,s)
finish_crust()
sh=lambda x0,y0,x1,y1,k:B(x0,y0+k*1607/3,x1,y1+k*1607/3)
HALL=sh(867,138,957,217,2)
def shade(a,m,k=.72):return a
def shadow(cx,by,w,h=5):                                 # soft shadow on the salt
    m=(np.abs(xx-cx)<w/2)&(yy>=by-h)&(yy<by+3)&CR;P.g[m]=C('c0a8e0')
def put(k,cx,by,over=0,foot=None,solid=1,sw=None):
    w=k[1].shape[1];by=int(by)//8*8;cx=int(cx-w/2)//8*8+w/2
    shadow(cx,by,sw or k[1].shape[1]*.95);P.put(k,cx,by,over=over,foot=foot,solid=solid)
put(HALL,20*16,17*16,over=40,foot=HALL[1].shape[1]-8)
# ---- the broken ring of the return gate, on a step of dark stone
def ring(fixed=0):
    a=np.zeros((64,64,3),np.uint8);m=np.zeros((64,64),bool);Y,X=np.mgrid[0:64,0:64];r=np.hypot(X-31.5,Y-29.5);th=np.degrees(np.arctan2(Y-29.5,X-31.5))
    b=(r<29)&(r>21)
    if not fixed:b&=~((th>-62)&(th<-28))
    m|=b;a[b]=C('6068a0');a[b&(r>27.4)]=C('302848');a[b&(r<22.4)]=C('302848');a[b&(r>25)&(r<=27.4)&(Y<34)]=C('98a8d8');a[b&(r>23.4)&(r<25)&(np.abs(((th+360)%30)-15)<4)]=C('58e0f8') if fixed else C('404878')
    f=(Y>=52)&(np.abs(X-31.5)<26-(Y<56)*4);m|=f;a[f]=C('706088');a[f&(Y<54)]=C('b0a0c8');a[f&(Y>=61)]=C('403058');a[f&((X-31.5).astype(int)%13==0)&(Y>=55)]=C('403058');m[:52]&=(r[:52]>=0)
    return a,m
RING_=1
# ---- the mast with its strings of lamps
def mast(h=104):
    a=np.zeros((h,24,3),np.uint8);m=np.zeros((h,24),bool);Y,X=np.mgrid[0:h,0:24]
    w=2.2+(Y/h)*5.5;l=np.abs(np.abs(X-11.5)-w)<.8;x1=np.abs((X-11.5)-w*np.sin(Y*np.pi/9))<.75;b=(Y>10)&(l|(x1&(np.abs(X-11.5)<=w)));m|=b;a[b]=C('6068a0');a[b&(X<11.5)&l]=C('98a8d8')
    t=(Y<=11)&(np.abs(X-11.5)<1);m|=t;a[t]=C('98a8d8');k=np.hypot(X-11.5,Y-3)<3.2;m|=k;a[k]=C('e05048');a[np.hypot(X-10.5,Y-2)<1.3]=C('f8f8f8')
    f=Y>=h-5;f&=np.abs(X-11.5)<10;m|=f;a[f]=C('706088');a[f&(Y==h-5)]=C('b0a0c8');a[f&(Y==h-1)]=C('403058');return a,m
MX,MY=14.5*16,21*16
def wire(x0,y0,x1,y1,sag,n):
    L=int(max(abs(x1-x0),1))
    for i in range(L+1):
        t=i/L;x=int(x0+(x1-x0)*t);y=int(y0+(y1-y0)*t+sag*4*t*(1-t));P.o[y,x]=C('504878');P.oa[y,x]=1
    for i in range(1,n):
        t=i/n;x=int(x0+(x1-x0)*t);y=int(y0+(y1-y0)*t+sag*4*t*(1-t));c_=[C(h) for h in('f8d060','f89080','90e8f0','f8f8f8')][i%4]
        P.o[y+1:y+5,x-1:x+2]=c_;P.oa[y+1:y+5,x-1:x+2]=1;P.o[y+1,x-1:x+2]=C('504878');P.o[y+2,x-1]=C('f8f8f8')
M_=mast();put(M_,MX,MY,over=84,foot=14,sw=20)
wire(MX,MY-98,27.4*16+3,13.6*16,20,11);wire(MX,MY-98,6.4*16,20*16,10,7)
def pole(cx,by,h=40):
    a=np.zeros((h,6,3),np.uint8);m=np.zeros((h,6),bool);m[:,1:5]=1;a[:]=C('a87850');a[:,1]=C('e0b888');a[:,4]=C('604038');m[-3:]=1;a[-3:]=C('604038');put((a,m),cx,by,over=h-14,foot=6)
pole(6.4*16+1,22.5*16);pole(27.5*16,16*16)
# ---- a garden in soup tins
def bed(k):
    a=np.zeros((22,14,3),np.uint8);m=np.zeros((22,14),bool);Y,X=np.mgrid[0:22,0:14]
    t=(Y>=12)&(X>=2)&(X<12);m|=t;a[t]=C('b8b0c8');a[t&(Y>=14)&(Y<19)]=C(('e05048','f8d060','6068a0')[k%3]);a[t&(X<4)]=C('f8f8f8');a[t&(X>=11)]=C('584878');a[t&(Y==21)]=C('584878');a[t&(Y==12)]=C('604038')
    g=(np.hypot((X-6.5)/6,(Y-7)/5.5)<1)&(Y<12);m|=g;a[g]=C('58a048');a[g&((X+Y*2)%5==0)]=C('306830');a[g&((X*2+Y)%7==0)&(Y<8)]=C('98d868')
    for x,y in((4,5),(9,4),(7,8)):a[y:y+2,x:x+2]=C(('f89080','f8d060','e05048')[k%3])
    return a,m
for r in range(2):
    for i in range(5):put(bed(i+r),(28+i*1.5)*16,(23.2+r*1.8)*16,foot=10)
# ---- telescope on three legs, a line of washing, crates, barrels, a kite with a broken wing
def scope():
    a=np.zeros((34,26,3),np.uint8);m=np.zeros((34,26),bool);Y,X=np.mgrid[0:34,0:26]
    for x0,x1 in((13,4),(13,13),(13,21)):
        for y in range(14,34):x=int(x0+(x1-x0)*(y-14)/19);m[y,x:x+2]=1;a[y,x]=C('e0b888');a[y,x+1]=C('604038')
    d=(X-13)*.82-(Y-12)*-.57;e=(X-13)*.57+(Y-12)*.82;b=(np.abs(d)<12)&(np.abs(e)<2.6+(d>3)*.9);m|=b;a[b]=C('6068a0');a[b&(e<-1)]=C('98a8d8');a[b&(np.abs(e)>2.4+(d>3)*.9)]=C('302848');a[b&(d>10)]=C('90e8f0');a[b&(np.abs(d-3)<1)]=C('f8d060');return a,m
put(scope(),9.6*16,25.6*16,foot=12)
def line():
    w=60;a=np.zeros((32,w,3),np.uint8);m=np.zeros((32,w),bool)
    for x in(0,w-4):m[:,x:x+4]=1;a[:,x:x+4]=C('a87850');a[:,x]=C('e0b888');a[:,x+3]=C('604038')
    for x in range(4,w-4):y=int(4+3*np.sin((x-4)/(w-8)*np.pi));m[y,x]=1;a[y,x]=C('504878')
    for x,l,h,h2 in((8,12,'e05048','a03038'),(24,9,'f8f8f8','c0a8e0'),(35,8,'f8d060','c89830'),(45,8,'f8f8f8','c0a8e0')):
        y=int(5+3*np.sin((x+4-4)/(w-8)*np.pi));m[y:y+l,x:x+8]=1;a[y:y+l,x:x+8]=C(h);a[y:y+l,x+6:x+8]=C(h2);a[y+l-1,x:x+8]=C(h2);a[y,x+1]=a[y,x+6]=C('604038')
    return a,m
put(line(),32.5*16,28.2*16,over=16,foot=56,sw=50)
CRT=sh(895+3+0,45+7,897+0,46,1) if 0 else None
BAR=[sh(931+0,45+35,941,45+52,1)] if 0 else None
def crate(s=0):
    a=np.zeros((20,18,3),np.uint8);m=np.ones((20,18),bool);a[:]=C('a87850');a[:6]=C('e0b888');a[[0,19]]=C('604038');a[:,[0,17]]=C('604038');a[6]=C('604038');a[8:18,2:4]=C('c89868');a[8:18,14:16]=C('c89868');a[12:14,4:14]=C('604038') if s else C('c89868');m[0,[0,17]]=0;return a,m
for x,y,s in((26,15,0),(27.2,18,1),(10.5,19.5,0),(11.7,19.5,1),(11,18.5,0)):put(crate(s),x*16,y*16,foot=16)
def stones():                                              # stones laid as a course for hopping
    for i,(x,y) in enumerate(((18.5,22),(18.5,23),(18,24),(19,24),(18.5,25),(18,26),(19,26))):
        X0,Y0=int(x*16),int(y*16);e=np.hypot((xx-X0-8)/7,(yy-Y0-8)/6);P.g[e<1]=C('b0a0c8');P.g[(e<.72)&(yy-Y0<8)]=C('d0c0e8');P.g[(e<1)&(e>.8)]=C('8870b8')
stones()
def kite():
    a=np.zeros((30,30,3),np.uint8);m=np.zeros((30,30),bool);Y,X=np.mgrid[0:30,0:30];u,v=X-14.5,Y-11.5;d=np.abs(u)/9+np.abs(v)/11;b=(d<1)&~((u>3)&(v<-2)&((X+Y)%5<3));m|=b;a[b]=C('e05048');a[b&(u<0)&(v<0)]=C('f8d060');a[b&(u>=0)&(v>=0)]=C('f8d060');a[b&((np.abs(u)<.8)|(np.abs(v)<.8))]=C('604038');a[b&(d>.88)]=C('604038')
    for i,y in enumerate(range(22,30)):x=int(14+3*np.sin(i*.9));m[y,x:x+2]=1;a[y,x:x+2]=C('604038') if i%3 else C('f89080')
    return a,m
put(kite(),21.5*16,20*16,foot=12)
# ---- what stands at the edge of the salt can be seen again in the water
def mirror(x0,x1,base,depth):
    for y in range(depth):
        for x in range(x0,x1):
            sy,ty=base-1-y,base+y
            src=P.o if P.oa[sy,x] else P.g if P.ga[sy,x] and not CR[sy,x] else None
            if src is not None and not P.ga[ty,x] and (y%4!=3):P.g[ty,x]=(src[sy,x]*.45+np.array((150,120,200))*.55).astype(int)//8*8;P.ga[ty,x]=1
mirror(5*16,8*16,22*16+8,40)

_s=(P.g.copy(),P.ga.copy(),P.o.copy(),P.oa.copy(),P.col.copy());shadow(31*16,18*16,64);P.put(ring(1),31*16,18*16,over=34,foot=52);FIX=(P.g.copy(),P.ga.copy(),P.o.copy(),P.oa.copy());P.g,P.ga,P.o,P.oa,P.col=_s;shadow(31*16,18*16,64);P.put(ring(),31*16,18*16,over=34,foot=52)
