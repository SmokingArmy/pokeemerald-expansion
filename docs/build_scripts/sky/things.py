
AR={k:B(*v) for k,v in dict(jung=(762,98,815,184),jung2=(890,192,945,280),plat=(182,525,236,584),pyr=(447,1375,527,1470),tent=(311,1418,343,1470),col1=(580,600,597,642),col2=(612,600,638,642),col3=(583,645,597,685),pal=(443,96,468,130),fern=(480,101,518,140),lav=(945,473,975,490),bushy=(590,535,642,588),hut=(773,1047,825,1093),stump=(177,130,200,152),dome=(895,1045,940,1092),torch=(675,672,686,706),sun=(945,515,975,545),arch=(1085,368,1130,390)).items()}
def onb(a):                                               # a thing from the first map: everything that is not grass colour
    q,m=a;gc={tuple(c) for c in GT.reshape(-1,3)};b=np.array([[tuple(p) not in gc for p in r] for r in q])&m;l,n=nd.label(b,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;b=l==s.argmax();b=nd.binary_fill_holes(b);return trim((q,b))
_a,_m=lay(31,6,35,10);_m[:,:13]=0;AR['blue']=onb((_a,_m));AR['cy']=onb(lay(12,17,16,21));AR['pink']=onb(lay(25,17,30,21));AR['bush']=onb(lay(29,9,32,13));AR['stone']=onb(lay(10,33,14,39));AR['box']=onb(lay(31,14,37,19));AR['green']=onb(lay(29,4,32,8))
AR['blue'][1][:15,:7]=0;AR['green'][1][34:,33:]=0;AR['blue']=trim(AR['blue']);AR['green']=trim(AR['green'])
for k,v in AR.items():print(k,v[1].shape,end='  ')
def twin(a,frm=0):                                       # right half = left half turned over, from this row down; 144 wide
    q,m=a;h,w=m.shape;Q=np.zeros((h,144,3),np.uint8);M=np.zeros((h,144),bool);o=(144-w)//2;Q[:,o:o+w]=q;M[:,o:o+w]=m
    Q[frm:,72:]=Q[frm:,:72][:,::-1];M[frm:,72:]=M[frm:,:72][:,::-1];return Q,M
AR['pyr']=tuple(v[:-9] for v in AR['pyr']);AR['pyr']=twin(AR['pyr'],int(os.environ.get('FRM','48')))
R_=lambda k,x,y,**o:P.put(AR[k],(x+OX)*16,(y+OY)*16,**o)
def edge_things():
    for r in range(-6,7):                                 # the wood: rows 1.5 apart, every other one half a tree on
        y=r*1.5
        for i in range(-4,27):
            x=i*2+(r%2)
            if 19<x<25 or (r>=1 and 11<x<33) or (r>=2 and 5<x<39) or (r>=3 and 0<x<44):continue
            R_('green',x+.5,y+2,over=16)
    P.col[:,:OX]=1;P.col[:,W-OX:]=1
    for x,y in((4,10.5),(40,10.5)):R_('jung',x,y,over=62,foot=20)
    for x,y in((8,8.5),(36,8.5),(15.5,5),(28.5,5)):R_('blue',x,y,over=16)
    R_('tent',12,8,over=20);R_('box',32.5,8,over=6,foot=62);R_('dome',17.4,6,over=26,foot=50)
    for k,x,y in(('pink',18.4,11),('cy',26,11.5),('cy',9,11),('fern',29.6,10.5),('fern',37.6,11),('pink',34,11),('stump',14.4,10.5)):R_(k,x,y)
def isl_things():
    R_('pyr',32.5,36,over=28,foot=110);y0=36*16-AR['pyr'][1].shape[0];P.col[(y0+44)//16:36,32]=0;P.col[30:32,31:34]=1;global STAIR;STAIR=(32,(y0+44)//16,35)
    R_('jung',26,35,over=62,foot=20);R_('jung',39,35,over=62,foot=20)
    for x,y in((28,37.5),(37,37.5)):R_('col3',x,y,over=22,foot=16)
FALL=np.zeros((H*16,W*16),bool);LP=[];LAMPS={}
# four islands, four looks
def nest():
    q=np.zeros((34,60,3),np.uint8);m=np.zeros((34,60),bool);yy,xx=np.mgrid[0:34,0:60];r=np.hypot((xx-29.5)/29,(yy-17)/16);r2=np.hypot((xx-29.5)/19,(yy-14)/9);S_=[C(c) for c in('f0d890','d0a850','a07838','704820','402810')];n=nd.gaussian_filter(np.random.RandomState(2).rand(34,60),(.5,1.4));n=(n-n.min())/(n.max()-n.min())
    for y in range(34):
        for x in range(60):
            if r[y,x]<1:
                m[y,x]=1;k=1+int(n[y,x]*3)-(1 if y<9 else 0);k=min(4,max(0,k))
                if r2[y,x]<1:k=3 if n[y,x]>.45 else 2
                if r[y,x]>.93 or .97<r2[y,x]<1.08:k=4
                q[y,x]=S_[k]
    for cx,cy in((23,12),(33,11),(28,16)):
        e=np.hypot((xx-cx)/4.6,(yy-cy)/5.6);q[e<1]=C('f8f0e0');q[(e<1)&(xx-cx+yy-cy>3)]=C('d0c0b0');q[(e<1.12)&(e>.88)]=C('705848')
        for a,b in((-1,-2),(1,1),(2,-1)):q[cy+b,cx+a]=C('88a8b8')
    return q,m
AR['nest']=nest()
if MODE=='edge':edge_things()
else:
    isl_things()
    R_('plat',9.7,17,over=52,foot=78);R_('blue',14.6,16.6,over=16);R_('sun',8,19.5)
    R_('fern',56,20)
    for x,y,k in((8.6,38.5,'col1'),(14.4,38.5,'col3'),(11.5,37.5,'col3')):R_(k,x,y,over=30 if k!='col3' else 20,foot=16)
    R_('jung',50.5,38,over=62,foot=20);R_('nest',54.5,38,foot=56);R_('sun',50.6,41)
    R_('pink',45,52.5);R_('pink',33,8.5)
if MODE=='isl':
    # a spring that runs over the edge
    pd=blob(53.4*16,16.4*16,38,20,21,.10)&nd.binary_erosion(P.land,iterations=7);e1=pd&~nd.binary_erosion(pd,iterations=2);e2=pd&~nd.binary_erosion(pd,iterations=4)&~e1
    P.g[pd]=C('48a0e0');P.g[pd&((yy+(xx//7)*3)%11==0)&((xx//5)%3!=0)]=C('88c8f0');P.g[e2]=C('3880c0');P.g[e1]=C('a87850');P.g[e1&~nd.binary_erosion(pd,iterations=1)]=C('604038')
    fx=53*16;y0=int(17.2*16)//8*8;lip=(int(np.nonzero(P.land[:30*16,fx+16])[0].max())-3)//8*8
    for x in range(fx+2,fx+30):
        for y in range(y0,lip+8):P.g[y,x]=C('604038') if x in(fx+2,fx+29) else C('a87850') if x in(fx+3,fx+28) else C('88c8f0') if (x*5+y*3)%23==0 or (y%9==4 and (x//4)%3==0) else C('48a0e0')
    y1=lip+10*8;FALL[lip+8:y1,fx:fx+32]=1;P.ga[lip+8:y1,fx:fx+32]=1
    P.col[15:18,51:56]=1
    P.col[18:lip//16+1,53:55]=1
    for k,(dx,dy,r) in enumerate(((2,0,7),(30,0,7),(9,2,8),(23,2,8),(16,4,9))):       # it ends in a small cloud
        d=np.hypot(xx-fx-dx,(yy-y1+2-dy)*1.25)
        for rr,h in((r,'b0d8f8'),(r-2,'d8f0f8'),(r-4,'f8f8f8')):
            z_=(d<rr);P.o[z_]=C(h);P.oa|=z_
    # four stone lamps, dark at first
    def lamp(on):
        a,m=B(675,672,686,706);a=a.copy();m=m.copy();h,w=m.shape
        if on:
            f=np.arange(h)[:,None]<17;hot=m&f;L_=a.astype(int).sum(2);a[hot]=np.where(L_[hot][:,None]>560,C('f8f8f8'),np.where(L_[hot][:,None]>400,C('a0f0f8'),C('38b0e8')))
        else:m[:14]=0;a[14:17][m[14:17]]=C('403830')
        g=a.astype(float)@[.3,.59,.11];st=m&(np.arange(h)[:,None]>=17);k=np.clip((g/255*5).astype(int),0,4);S_=np.array([C(c) for c in('303040','585870','8888a0','b8b8c8','e8e8f0')]);a[st]=S_[k][st];return a,m
    LP=[(11.5,18.5),(51.5,20),(11.5,40.5),(53.5,41)]
    for i,(x,y) in enumerate(LP):
        P2=(P.g.copy(),P.ga.copy(),P.o.copy(),P.oa.copy());P.put(lamp(1),x*16,y*16,over=30,foot=12);LAMPS[i]=(P.g.copy(),P.ga.copy(),P.o.copy(),P.oa.copy());P.g,P.ga,P.o,P.oa=P2;P.put(lamp(0),x*16,y*16,over=30,foot=12)
