"""World map: the home world and the star chart. 240x160 pictures; cell (0,0) of the 28x15 grid sits at pixel (8,16)."""
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
C=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],np.uint8)
OX,OY=8,16
# section: x,y,w,h  (region_map_sections.json gets the same numbers)
HOME={'DRESCO_CITY':(9,5,2,1),'ROUTE_102':(11,5,2,1),'GLIMMER_CAVE':(12,4,1,1),'OLDALE_TOWN':(12,6,1,1),'ROUTE_101':(12,7,1,2),'LITTLEROOT_TOWN':(12,9,1,1),'ROUTE_103':(12,10,1,2),'TIDEHAVEN':(12,12,1,1),'SIGNAL_PLATFORM':(12,14,1,1)}
STAR={'ROUTE_1':(3,10,2,2),'GALAXY_ROUTE':(6,8,4,2),'NEBULANE_BASE':(12,5,2,2),'NEON_CITY':(20,3,2,2)}
def noise(seed,s,shape=(160,240)):
    r=np.random.RandomState(seed).rand(shape[0]//s+3,shape[1]//s+3);z=nd.zoom(r,s,order=3)[:shape[0],:shape[1]];return z-z.mean()
def poly(P):
    im=Image.new('L',(960,640));ImageDraw.Draw(im).polygon([((x*8+OX)*4,(y*8+OY)*4) for x,y in P],fill=255);return np.array(im.resize((240,160),Image.BOX)).astype(float)/255
def home():
    f=poly([(5,1.6),(8,.7),(12,.5),(16,.9),(19,.3),(22,1.4),(24.2,3),(24.8,5.5),(23.5,7.4),(24.2,9.4),(22.6,11.6),(19.5,12.4),(17.2,11.4),(15.4,12),(14,13.2),(12.1,13.4),(11.3,12.4),(11,10),(11.1,8),(11,7),(9.6,6.5),(8,6.6),(6,6.4),(4.3,5.2),(3.9,3)])
    for x,y,r in((3,10.6,1.1),(5.6,12.6,.8),(25.8,12.8,1),(8.3,9.6,.6),(26,2.2,.7),(1.5,5,.6),(18.5,14,.7)):
        yy,xx=np.mgrid[:160,:240];f=np.maximum(f,np.clip(1.6-np.hypot(xx-x*8-OX-4,(yy-y*8-OY-4)*1.25)/(r*8),0,1))
    f=nd.gaussian_filter(f,3)+noise(3,7)*.42+noise(5,16)*.25
    L=f>.45;L=nd.binary_opening(L,iterations=1);l,n=nd.label(L)
    for k in range(1,n+1):
        if (l==k).sum()<26:L[l==k]=False
    for (x,y,w,h) in list(HOME.values())[:-1]:L[y*8+OY-1:(y+h)*8+OY+1,x*8+OX-1:(x+w)*8+OX+1]=True
    hol,n=nd.label(~L)
    for k in range(1,n+1):
        if (hol==k).sum()<60:L[hol==k]=True
    yy,xx=np.mgrid[:160,:240];cx,cy=(xx-OX)/8,(yy-OY)/8
    L&=~((((cx-14.1)/1.0)**2+((cy-9.6)/.62)**2)<1)                  # the lake of Evermere
    x,y=HOME['SIGNAL_PLATFORM'][:2];L[y*8+OY-3:y*8+OY+11,x*8+OX-4:x*8+OX+12]=False
    d=nd.distance_transform_edt(L);w=nd.distance_transform_edt(~L)
    a=np.zeros((160,240,3),np.uint8);a[:]=C('5a9ee0');a[::4]=C('66aae8')
    a[(w>0)&(w<=5)]=C('78bcf0');a[(w>0)&(w<=2)]=C('a4dcf8')
    a[L]=C('58b050');hi=noise(11,14)+noise(12,7)*.4
    a[L&(d>4)&(hi>.1)]=C('74c85c');a[L&(d>6)&(hi>.24)]=C('90d870')
    z=noise(21,18)*.8+noise(22,9)*.9
    snow=L&(np.hypot((cx-18.6)*.62,(cy-.4)*1.15)+z<2.9);desert=L&(np.hypot(cx-20.9,(cy-10.2)*1.2)+z*1.7<2.7);aut=L&(np.hypot((cx-14.2)*.95,(cy-6.6)*1.25)+z*1.3<1.7)
    a[snow]=C('e4eef8');a[snow&(hi<-.05)]=C('c8daee');a[desert]=C('e8cc84');a[desert&(hi>.1)]=C('f4e0a4')
    a[aut]=C('d88c3c');a[aut&(hi>.05)]=C('eca850')
    def stamp(pic,x,y,cols):
        for j,r in enumerate(pic):
            for i,c in enumerate(r):
                if c!='.' and 0<=y+j<160 and 0<=x+i<240:a[y+j,x+i]=cols[c]
    TREE=['.aa.','abba','abca','.ca.'];MT=['....a.....','...aba....','..abbca...','..abbcca..','.abbbccca.','.abbcccca.','abbbcbccca','abbccbccca','.aaaaaaaa.']
    G=dict(a=C('2c6c3c'),b=C('4c9c4c'),c=C('38803f'));GA=dict(a=C('8c4c24'),b=C('f4bc64'),c=C('c47030'));GS=dict(a=C('4c7890'),b=C('b8dce8'),c=C('88b4cc'))
    M=dict(a=C('5c4838'),b=C('c8a880'),c=C('94745c'));MS=dict(a=C('5c6c8c'),b=C('ffffff'),c=C('a4b4d0'))
    taken=np.zeros((160,240),bool)
    for (x,y,w_,h) in HOME.values():taken[y*8+OY-1:(y+h)*8+OY+1,x*8+OX-1:(x+w_)*8+OX+1]=True
    road=taken.copy()
    ridge=[(17,1.5),(18,2),(19,1.5),(17,3),(18,3.5),(19,3),(20,3.5),(18,4.5),(19,4.5),(21,3),(18,5.5),(19,5.5),(20,4.5),(17,6.5),(18,6.5),(17,7.5),(16,8.5),(17,8.5),(22,2),(20,2)]
    for x,y in sorted(ridge,key=lambda p:p[1]):
        px,py=int(x)*8+OX,int(round(y*2))*4+OY
        for q in(0,1):
            X,Y=px+q*4,py+q*4
            if L[Y:Y+9,X:X+10].all() and not taken[Y+3:Y+9,X+1:X+9].all() and not road[Y:Y+9,X:X+10].any():stamp(MT,X,Y,MS if snow[Y+4,X+4] else M);taken[Y:Y+9,X:X+10]=True
    wood=noise(31,12)
    for j in range(4,36):
        for i in range(2,58):
            X,Y=i*4+(j%2)*2,j*4
            if Y+4>160 or X+4>240 or not L[Y:Y+4,X:X+4].all() or taken[Y:Y+4,X:X+4].any() or d[Y+2,X+2]<4:continue
            if desert[Y+2,X+2]:continue
            if aut[Y+2,X+2]:
                if (i+j)%3:stamp(TREE,X,Y,GA)
            elif wood[Y,X]>.06 and (i*7+j*3)%5:stamp(TREE,X,Y,GS if snow[Y+2,X+2] else G)
    e=L&(w==0)&(d<1.5);a[e]=np.where(snow[e][:,None],C('7c98b8'),np.where(desert[e][:,None],C('a88444'),C('246038')))
    # roads and places
    for n,(x,y,w_,h) in HOME.items():
        if n.startswith('ROUTE'):
            r=a[y*8+OY:(y+h)*8+OY,x*8+OX:(x+w_)*8+OX];r[:]=C('f0b040');
            if w_>h:r[0]=r[-1]=C('b87420');r[3:5]=C('fcd880')
            else:r[:,0]=r[:,-1]=C('b87420');r[:,3:5]=C('fcd880')
    return a,L,snow,desert,aut,d
TOWN=['..aaaa..','.abbcca.','abWbccca','abbbccca','abbccdda','acccddda','.accdda.','..aaaa..']
def dot(a,x,y,w,c):
    k=dict(a=C('302028'),W=C('ffffff'),b=C(c[0]),c=C(c[1]),d=C(c[2]));X,Y=x*8+OX,y*8+OY
    for j,r in enumerate(TOWN):
        s=r if w==1 else r[:4]+r[3]*0+''.join((TOWN[j][3] if j not in(0,7) else 'a') for _ in range(8))+r[4:]
        for i,ch in enumerate(s):
            if ch!='.':a[Y+j,X+i]=k[ch]
RED=('ff8c78','e8402c','a81c1c');BLU=('a8d8ff','4c90e8','2858a8')
def places_home(a):
    for n,c in(('OLDALE_TOWN',BLU),('LITTLEROOT_TOWN',BLU),('TIDEHAVEN',RED)):dot(a,*HOME[n][:2],1,c)
    dot(a,*HOME['DRESCO_CITY'][:2],2,RED)
    pf=['..aaaa..','.accccb.','..abba..','...aa...','aaaaaaaa','abbbbbba','aaaaaaaa','.a....a.'];k=dict(a=C('302028'),b=C('a8b8b8'),c=C('ffffff'))
    x,y=HOME['SIGNAL_PLATFORM'][:2]
    for j,r in enumerate(pf):
        for i,ch in enumerate(r):
            if ch!='.':a[y*8+OY+j,x*8+OX+i]=k[ch]
    cr=['...a....','..aba.a.','..abaaba','.aabcaba','abacbabc','abacbacc','acacbacc','.aaaaaa.'];k=dict(a=C('302028'),b=C('b8f8ff'),c=C('48b8d8'))
    x,y=HOME['GLIMMER_CAVE'][:2]
    for j,r in enumerate(cr):
        for i,ch in enumerate(r[:8]):
            if ch!='.':a[y*8+OY+j,x*8+OX+i]=k[ch]
def ball(a,cx,cy,r,cols,band=None,seed=0):
    n=noise(seed,6)
    yy,xx=np.mgrid[:160,:240];d=np.hypot(xx-cx,yy-cy);nx,ny=(xx-cx)/r,(yy-cy)/r;l=-(nx*.6+ny*.6)+np.sqrt(np.clip(1-nx**2-ny**2,0,1))*.75
    k=np.digitize(l,[.05,.45,.85]);m=d<=r
    for q,c in enumerate(cols):a[m&(k==q)]=C(c)
    if band:
        v=m&(n>.12);g=v&(k>=1);a[g]=C(band[0]);a[v&(k==0)]=C(band[1])
def star():
    a=np.zeros((160,240,3),np.uint8);a[:]=C('0c0c24');n=noise(41,32)+noise(42,13)*.45
    yy,xx=np.mgrid[:160,:240];cx,cy=(xx-OX)/8,(yy-OY)/8
    arm=np.exp(-((cy-(12.5-cx*.42))**2)/9)+n*.75
    for t,c in((.42,'141438'),(.66,'20184c'),(.9,'342060'),(1.12,'502c78')):a[arm>t]=C(c)
    r=np.random.RandomState(7)
    for i in range(150):
        x,y=r.randint(240),r.randint(160);a[y,x]=C(('6c78a8','b8c4e8','ffffff')[r.randint(3)])
        if i%17==0:
            for q in(-1,1):a[min(159,max(0,y+q)),x]=a[y,min(239,max(0,x+q))]=C('8088c0')
            a[y,x]=C('ffffff')
    x,y=STAR['ROUTE_1'][:2];ball(a,x*8+OX+8,y*8+OY+8,8.4,('184880','2c78c0','4ca4e4','90d4f8'),('58b050','246038'),3)
    ball(a,17*8+OX,12*8+OY,13.3,('582848','8c3c50','c4685c','f0a878'),('d88868','702c48'),9)     # a ringed giant nobody has a name for yet
    for t in np.linspace(0,6.283,240):
        X,Y=17*8+OX+22*np.cos(t),12*8+OY+5*np.sin(t)-9*np.cos(t)*.35
        if not(np.sin(t)<0 and abs(np.cos(t))<.62) and 0<=Y<159:a[int(round(Y)),int(round(X))]=C('f4d8a0');a[int(round(Y))+1,int(round(X))]=C('a87c6c')
    ball(a,25*8+OX,10*8+OY,5.2,('284858','447c84','74b8ac','b8f0d8'),None);ball(a,8*8+OX,3*8+OY,4.4,('40306c','6850a4','9880d4','d0c0f8'),None)
    x,y,w,h=STAR['GALAXY_ROUTE']                                        # a little spiral galaxy, tilted
    X0,Y0=x*8+OX+16,y*8+OY+8;u=(xx-X0)/16.;v=((yy-Y0)+(xx-X0)*.22)/6.6;R=np.hypot(u,v);T=np.arctan2(v,u)
    b=(1.15-R)+.34*np.cos(2*T-7*R)
    for t,c in((.18,'3c50a8'),(.4,'6c98f0'),(.68,'b8f0ff'),(.98,'ffffff')):a[(b>t)&(R<1.05)]=C(c)
    x,y=STAR['NEBULANE_BASE'][:2]
    B=['.......a........','......aca.......','......aba.......','..aaaaabaaaaa...','.adddadbdaddda..','.adddadbdaddda..','..aaaabbbaaaa...','....abcccba.....','...abcfffcba....','...abcfffcba....','....abcccba.....','.....abbba......','..aaaaabaaaaa...','.aeeeaabaaeeea..','..aaaa.a.aaaa...','.......a........']
    k=dict(a=C('302028'),b=C('90a4c0'),c=C('ffffff'),d=C('4c90e8'),e=C('2858a8'),f=C('48e8f8'))
    for j,r_ in enumerate(B):
        for i,ch in enumerate(r_):
            if ch!='.':a[y*8+OY+j,x*8+OX+i]=k[ch]
    x,y=STAR['NEON_CITY'][:2]
    N=['.......a........','......aba.......','..a...aba..a....','.aca..aba.aba...','.aea.aabaaaba.a.','.acaaebabeabaaca','.aeaaeeaeeacaaea','aacacebabecacaca','aeeaeeeaeeaeaeea','acbcbcbcbcbcbcba','.addddddddddddda','.aeeeeeeeeeeeea.','..aeceeeceeecea.','...aeeeeeeeeea..','....aaeeeeeaa...','......aaaaa.....']
    k=dict(a=C('302028'),b=C('ff5cb0'),c=C('48e8f8'),d=C('90a4c0'),e=C('5c6c8c'))
    for j,r_ in enumerate(N):
        for i,ch in enumerate(r_):
            if ch!='.':a[y*8+OY+j,x*8+OX+i]=k[ch]
    # dotted flight line between the known stops
    P=[(5.1,10.2),(6.4,9.5)],[(10,8),(11.9,6.7)],[(14.1,5.7),(19.8,4.3)]
    for (x0,y0),(x1,y1) in P:
        n=int(np.hypot(x1-x0,y1-y0)*8/4)
        for t in range(1,n):
            X=int((x0+(x1-x0)*t/n)*8+OX);Y=int((y0+(y1-y0)*t/n)*8+OY);a[Y,X:X+2]=C('fcd880')
    return a
def fit(a,limit=250):
    """the map screen holds 256 tiles: tiles that are nearly the same become the same"""
    T=[a[y:y+8,x:x+8].copy() for y in range(0,160,8) for x in range(0,240,8)];U={};ix=[]
    for t in T:ix.append(U.setdefault(t.tobytes(),len(U)))
    P=[np.frombuffer(k,np.uint8).reshape(8,8,3).astype(int) for k in U];use=np.bincount(ix,minlength=len(P)).astype(float);n=len(P)
    D=np.array([[np.abs(p-q_).sum() for q_ in P] for p in P],float);np.fill_diagonal(D,1e12);par=list(range(n));cnt=n;worst=0
    while cnt>limit:
        k=int(np.argmin(D));i,j=k//n,k%n
        if use[i]<use[j]:i,j=j,i
        worst=max(worst,D[i,j]);par=[i if p==j else p for p in par];use[i]+=use[j];D[j,:]=D[:,j]=1e12;cnt-=1
    out=a.copy()
    for m,(y,x) in enumerate((y,x) for y in range(0,160,8) for x in range(0,240,8)):out[y:y+8,x:x+8]=P[par[ix[m]]]
    print('tiles',n,'->',cnt,'biggest change',worst);return out
def tiles(a):
    s={};[s.setdefault(a[y:y+8,x:x+8].tobytes(),0) for y in range(0,160,8) for x in range(0,240,8)];return len(s)
if __name__=='__main__':
    h,*_=home();places_home(h);h=fit(h);s=fit(star())
    for n,p in(('home',h),('star',s)):print(n,'tiles',tiles(p),'colours',len(np.unique(p.reshape(-1,3),axis=0)))
    W=np.concatenate([h,s],1);Image.fromarray(W).resize((1920,640),0).save('/tmp/fr/wm.png')
