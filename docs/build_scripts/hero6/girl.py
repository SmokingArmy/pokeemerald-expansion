from boy import *
import boy
bz=lambda a,c,b,n=15:[((1-t)**2*a[0]+2*t*(1-t)*c[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*c[1]+t*t*b[1]) for t in np.linspace(0,1,n)]
cb=lambda a,b,c,d,n=25:[tuple((1-t)**3*a[i]+3*t*(1-t)**2*b[i]+3*t*t*(1-t)*c[i]+t**3*d[i] for i in(0,1)) for t in np.linspace(0,1,n)]
LS=.35;TP=2.6
def lockshape(p,c,t,w,sh,R):
    """a curl: a curved leaf; gives its mask, its lit side and how far along each pixel is"""
    m=cb(p,*c,t) if isinstance(c[0],tuple) else bz(p,c,t,25);L=[];Q=[];C_=[]
    for i,(x,y) in enumerate(m):
        x2,y2=m[min(24,i+1)];x1,y1=m[max(0,i-1)];dx,dy=x2-x1,y2-y1;n=max(1e-6,np.hypot(dx,dy));u=i/24;r=w/2*min(1,.55+u*1.6)*(1-u**TP)
        L.append((x-dy/n*r,y+dx/n*r));Q.append((x+dy/n*r,y-dx/n*r))
    big=8;f=lambda P:[((R(q)[0]+.5)*big,(R(q)[1]+.5)*big) for q in P]
    def area(P):
        i=Image.new('L',(sh[1]*big,sh[0]*big));ImageDraw.Draw(i).polygon(f(P),fill=255);return np.array(i.resize((sh[1],sh[0]),Image.BOX))>115
    g=area(L+Q[::-1]);lit=area([(m[i][0]*(1+LS)-Q[i][0]*LS,m[i][1]*(1+LS)-Q[i][1]*LS) for i,(a,c) in enumerate(L)]+Q[::-1])
    yy,xx=np.mgrid[:sh[0],:sh[1]];pts=np.array([R(q) for q in m]);u=((yy[...,None]-pts[:,1])**2+(xx[...,None]-pts[:,0])**2).argmin(-1)/24
    return g,lit,u
LOCKS=[((14,23),((7,5),(-5,7),),(-10,12),8,2),((12,23),((-1,9),(-9,17)),(-11,28),10,2),((14,27),((9,33),(9,43),),(0,43),8,.55),((12,24),((-3,16),(-3,37)),(-11,37),10,.62),((12,25),((3,24),(5,42)),(-6,42),9,.6)]
def girl(k):
    ax,ay=AN[k];R=lambda p:(p[0]-15+ax,p[1]-16+ay);a=S[k*64:k*64+64];SX=3 if k==2 else 0;ax+=SX;sv=boy.spikes;hs=boy.head
    boy.spikes=lambda o,k:None;boy.head=lambda o,a,k:None;o=boy.back(k);sf=lambda q:np.pad(q,((0,0),(SX,0)))[:,:64];o=sf(o);a=sf(a);boy.spikes=sv;boy.head=hs
    hair=np.isin(a,(7,8,10,11))|((a==1)&(o==11)&(np.arange(64)[:,None]<ay+26));yy,xx=np.mgrid[:64,:64];rx,ry=xx-ax+15,yy-ay+16
    near=(rx<10)&(rx>-3)&(ry<43)&((o==1)|hair)|(ry<21)&(o>0)&(rx>-3);cut=(hair&((rx<7)|(ry<21)))|(near&(ry<43)&(rx<9))|((ry<22)&(rx>-3));o[cut]=0
    # smooth skull
    cap=((rx-16.5)/10.5)**2+((ry-29.5)/9.8)**2<1;cap&=(o==0)&(ry<38);o[cap]=3;band=cap&(((rx-18)/9)**2+((ry-26)/6)**2<1);o[band]=4
    # the crown shines, the nape is dark
    inh=np.isin(o,(2,3,4))&(ry<40)&(rx>5);sh=inh&(((rx-19)/8.5)**2+((ry-25.5)/4.2)**2<1);o[sh&(o!=2)]=4
    streak=poly(o.shape,[R(q) for q in((22,20),(24,21),(20,28),(16,33),(15,32),(19,26))])&np.isin(o,(2,3,4));o[streak]=11
    fg=o.copy();skinhand=(np.isin(o,(12,13,14))|(np.isin(o,(1,))))&(rx<4);
    # outline of the skull
    H=np.isin(o,(2,3,4,11))
    for y,x in np.argwhere(H&(ry<43)):
        for d_,e_ in((1,0),(-1,0),(0,1),(0,-1)):
            if o[y+d_,x+e_]==0:o[y+d_,x+e_]=1
    # ponytail, back to front
    body=(o>0)&(ry>=43)|((o>0)&(rx<5))
    hand=(o>0)&(rx<5)
    pt=np.zeros_like(o)
    for p,c,t,w,pk in LOCKS:
        g,lit,u=lockshape(p,c,t,w,o.shape,R);ringd=g&~(np.roll(g,1,0)&np.roll(g,-1,0)&np.roll(g,1,1)&np.roll(g,-1,1))
        z=np.where(lit,4,3);z[g&(u>pk)&lit]=11;z[g&(u>pk)&~lit]=10
        ou=np.zeros_like(g)
        for d_,e_ in((1,0),(-1,0),(0,1),(0,-1)):ou|=np.roll(np.roll(g,d_,0),e_,1)
        ou&=~g;pt[ou&(pt>0)]=np.where(np.isin(pt[ou&(pt>0)],(10,11,9)),9,2);pt[ou&(pt==0)]=1;pt[g]=z[g]
    put=(pt>0)&((o==0)|((rx<11)&(ry<43)&~hand))
    o[put]=pt[put]
    # tie
    for x,y in((12,22),(12,23),(13,22),(13,23),(13,24)):X_,Y_=R((x,y));o[Y_,X_]=10 if x==12 else 11
    # a loose strand on top
    g,lit,u=lockshape((20,22),((20,16),(24,13)),(27,17),3,o.shape,R);
    for y,x in np.argwhere(g):
        for d_,e_ in((1,0),(-1,0),(0,1),(0,-1)):
            if not g[y+d_,x+e_] and o[y+d_,x+e_]==0:o[y+d_,x+e_]=1
    o[g]=4
    # glasses
    def px(y,x0,row):
        for i,c in enumerate(row):
            if c is not None:X_,Y_=R((x0+i,y));o[Y_,X_]=c
    px(35,19,(10,10,10,10,10,10));px(36,17,(9,9,10,15,1,15,10));px(37,19,(10,15,1,15,10));px(38,19,(10,15,9,15,10));px(39,19,(9,10,10,10,9))
    return o
if __name__=='__main__':show([girl(k) for k in(3,0,1,2)],'/tmp/fr/g1.png',PG,8,4)
