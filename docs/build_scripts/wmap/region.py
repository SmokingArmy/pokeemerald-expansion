"""The home world, drawn the way Game Freak draws a region: green relief, see-through roads that form a network,
crisp town icons, pale striped sea. The whole region is laid out now; places without a map yet have no name."""
from draw import C,OX,OY,noise,np,nd,Image,ImageDraw,fit,tiles
OY=24                       # one row lower than the frame, so the title box covers sea and not the snow town
# places that exist: x,y,w,h
HOME={'DRESCO_CITY':(4,5,2,1),'ROUTE_102':(6,5,3,1),'GLIMMER_CAVE':(7,4,1,1),'OLDALE_TOWN':(8,6,1,1),'ROUTE_101':(8,7,1,1),'LITTLEROOT_TOWN':(8,8,1,1),'ROUTE_103':(8,9,1,2),'TIDEHAVEN':(8,11,1,1),'SIGNAL_PLATFORM':(8,13,1,1),'ROUTE_104':(9,9,3,1),'WILLOWMERE':(12,9,1,1),'ROUTE_105':(13,9,2,1),'CRYSTAL_CAVERN':(14,8,1,1),'EMBERLINE':(14,7,1,1)}
# towns to come (r red with a Gym, b blue; w,h) and the roads between everything
HOME['MERIDIAN']=(18,7,2,1);HOME['ROUTE_106']=(20,7,2,1);HOME['AERIE_TOWN']=(23,5,1,1);HOME['ROUTE_107']=(23,2,1,3);HOME['NORTHVEIL']=(21,1,1,1);HOME['ROUTE_108']=(15,2,6,1);HOME['CROWNREACH']=(14,2,1,2)
SOON=[(9,2,1,1,'b'),(17,12,1,1,'b'),(24,10,1,1,'b')]
ROADS=[(13,6,13,6),(14,6,16,6),(16,7,17,7),(21,5,21,6),(22,5,22,5),(23,2,23,4),(22,1,23,1),(15,2,20,2),(21,2,21,2),(10,2,13,2),(9,3,9,4),(5,2,5,4),(6,2,8,2),(13,4,13,5),(14,4,14,4),(22,7,23,7),(24,7,24,9)]
SEAWAY=[(9,11,9,11),(9,12,16,12),(18,12,21,12),(21,10,21,11),(22,10,23,10)]
def land():
    P=[(1.2,1.6),(3.4,.6),(6,.9),(8.2,-.2),(10.6,.6),(13,.2),(16,1),(18.4,.1),(20.5,-.4),(23.4,-.2),(25.2,1.2),(24.9,3),(26,4.6),(25.4,6.8),(26,8.6),(25.6,11),(24.3,11.7),(22.9,10.9),(22.7,9),(21.2,8.6),(20.4,9.9),(20.9,11),(19.6,11.6),(18.3,10.4),(17.2,8.9),(15.4,9.2),(14.6,10.6),(12.9,11),(11.6,10.7),(10,10.8),(9.6,12.2),(8.4,12.6),(7.2,11.8),(7,10),(5.8,9.2),(6.2,7.8),(4.9,6.9),(3.2,6.9),(1.7,5.6),(2.3,4),(.8,3)]
    im=Image.new('L',(960,640));ImageDraw.Draw(im).polygon([((x*8+OX)*4,(y*8+OY)*4) for x,y in P],fill=255);f=np.array(im.resize((240,160),Image.BOX)).astype(float)/255
    yy,xx=np.mgrid[:160,:240]
    for x,y,a,b in((17.5,12.7,1.9,1),(2.6,10.6,1.5,.9),(4.6,12.6,.9,.6),(12.6,13.6,1.1,.6),(21.6,13.7,.8,.5),(26.3,13,.9,.8),(.3,8.4,.6,.7),(14.8,12.9,.0,.0)):
        if a:f=np.maximum(f,np.clip(1.55-np.hypot((xx-x*8-OX)/(a*8),(yy-y*8-OY)/(b*8)),0,1))
    f=nd.gaussian_filter(f,1.6)+noise(8,5)*.62+noise(9,3)*.42+noise(10,11)*.5;L=f>.5
    for d in(HOME,):
        for n,(x,y,w,h) in d.items():
            if n!='SIGNAL_PLATFORM':L[y*8+OY-1:(y+h)*8+OY+1,x*8+OX-1:(x+w)*8+OX+1]=1
    for x,y,w,h,_ in SOON:L[y*8+OY-1:(y+h)*8+OY+1,x*8+OX-1:(x+w)*8+OX+1]=1
    for a,b,c,d in ROADS:L[b*8+OY-1:d*8+OY+9,a*8+OX-1:c*8+OX+9]=1
    for a,b,c,d in SEAWAY:L[b*8+OY:d*8+OY+8,a*8+OX:c*8+OX+8]=0
    q=np.hypot((xx-17.5*8-OX)/17,(yy-12.6*8-OY)/9)+noise(12,4)*.5;L[(xx>15.4*8+OX)&(xx<19.6*8+OX)&(yy>11*8+OY)]=0;L[q<1]=1
    x,y=8,13;L[y*8+OY-3:y*8+OY+11,x*8+OX-4:x*8+OX+12]=0
    L&=~((((xx-OX-9.95*8)/7.5)**2+((yy-OY-8.35*8)/3.6)**2)<1)                     # Evermere's lake
    l,n=nd.label(L);s=np.bincount(l.ravel());L&=s[l]>=40;yy_=np.arange(160);L[:OY-4]&=False;L[146:]=False;l,n=nd.label(L);h_,n=nd.label(~L);s=np.bincount(h_.ravel());L|=s[h_]<40
    return L
GREEN=['047404','2c9808','48b810','6cd820','98f048','ccfc90'];ORANGE=['d89008','e49c10','eca820','f4b838','f8c858','fcdc88']
SNOW=['3c8450','70a888','98c4b0','c0dcd8','e0f0f4','ffffff']
def relief(L):
    d=nd.distance_transform_edt(L);yy,xx=np.mgrid[:160,:240];cx,cy=(xx-OX)/8,(yy-OY)/8
    R=lambda x,y,a,b,h:h*np.exp(-(((cx-x)/a)**2+((cy-y)/b)**2))
    h=np.minimum(d/7,1)*1.5+R(17.5,12.7,1.6,.8,.9)+R(2.6,10.6,1.2,.7,1.2)+R(26.3,13,.8,.6,1)+R(12.6,13.6,.9,.5,.9)+R(17.2,4.2,3.4,2.2,3.0)+R(11,4.6,2,1.5,1.7)+R(3.6,3.4,1.8,1.6,1.6)+R(20,3.6,2,1.6,1.8)+R(24.6,8,1.2,2.2,1.3)+R(15.2,8,1.8,1,1.0)+R(11,0.9,3,.8,.9)+noise(31,14)*2.3+noise(32,8)*1.1
    k=np.clip(np.floor(h),0,5).astype(int);k[d<1.6+noise(34,6)*1.2]=0;k[(d<3.4)&(k>1)]=1
    for v in range(1,6):                                  # no crumbs
        l,n=nd.label(k>=v);s=np.bincount(l.ravel());bad=(k>=v)&(s[l]<14);k[bad]=v-1
    snow=(np.hypot((cx-21.8)/4.4,(cy-.2)/2.6)+noise(33,9)*.35<1)&(cy<3)
    return k,snow
BALL=['.wwwwww.','wwKKKKww','wKcbbcKw','wKbWacKw' if 0 else 'wKcWbcKw','wKcbccKw','wKccddKw','wwKKKKww','.wwwwww.']
def icon(a,x,y,w,h,col):
    c=dict(r=('fcb8a0','f85830','d82818','981008'),b=('c0e0fc','60a4f0','3070d0','183c88'))[col];X,Y,W_,H_=x*8+OX,y*8+OY,w*8,h*8
    q=np.zeros((H_,W_,3),np.uint8);q[:]=C(c[2]);q[0]=q[-1]=C('383840');q[:,0]=q[:,-1]=C('383840')
    q[H_-2,1:-1]=C(c[3]);q[1:-1,W_-2]=C(c[3]);q[1:3,1:-2]=C(c[1]);q[1:-2,1:3]=C(c[1]);q[2,2]=q[1,2]=q[2,1]=C(c[0]);q[1:3,1:3]=C('fcfcfc');q[2,2]=C(c[0])
    for a_,b_ in((0,0),(0,-1),(-1,0),(-1,-1)):q[a_,b_]=C('fcfcfc')
    for a_,b_ in((1,0),(0,1),(0,-2),(1,-1),(-2,0),(-1,1),(-1,-2),(-2,-1)):q[a_,b_]=C('fcfcfc') if (a_ in(0,-1)) else C('fcfcfc')
    for a_,b_ in((1,1),(1,-2),(-2,1),(-2,-2)):q[a_,b_]=C('383840')
    a[Y:Y+H_,X:X+W_]=q
def home():
    L=land();k,snow=relief(L);a=np.zeros((160,240,3),np.uint8);a[:]=C('98b8f8');a[::2]=C('a0c8f8')
    for v in range(6):a[L&(k==v)]=C(GREEN[v]);a[L&(k==v)&snow]=C(SNOW[v])
    road=np.zeros((160,240),bool)
    for x0,y0,x1,y1 in ROADS+[(x,y,x+w-1,y+h-1) for n,(x,y,w,h) in HOME.items() if n!='SIGNAL_PLATFORM']+[(x,y,x+w-1,y+h-1) for x,y,w,h,_ in SOON]:road[y0*8+OY:y1*8+OY+8,x0*8+OX:x1*8+OX+8]=1
    for v in range(6):a[road&(k==v)]=C(ORANGE[v])
    a[road&~L]=C(ORANGE[0]);sw=np.zeros((160,240),bool)
    for x0,y0,x1,y1 in SEAWAY+[(8,12,8,12)]:sw[y0*8+OY:y1*8+OY+8,x0*8+OX:x1*8+OX+8]=1
    sw&=~L;a[sw]=C('4888e0');yy=np.arange(160)[:,None];a[sw&(yy%2==0)]=C('5090e8')
    for x,y,w,h,c in SOON:icon(a,x,y,w,h,c)
    for n,c in(('DRESCO_CITY','r'),('OLDALE_TOWN','b'),('LITTLEROOT_TOWN','b'),('TIDEHAVEN','r'),('WILLOWMERE','r'),('EMBERLINE','r'),('MERIDIAN','r'),('AERIE_TOWN','r'),('NORTHVEIL','b'),('CROWNREACH','r')):icon(a,*HOME[n],c)
    X,Y=HOME['GLIMMER_CAVE'][0]*8+OX,HOME['GLIMMER_CAVE'][1]*8+OY;y0=a[Y:Y+8,X:X+8]                       # a cave mouth and a station: small square landmarks
    for (n,c1,c2) in(('GLIMMER_CAVE','f8d860','806820'),('CRYSTAL_CAVERN','f8d860','806820'),('SIGNAL_PLATFORM','f8d860','806820')):
        x,y=HOME[n][:2];b=a[y*8+OY+1:y*8+OY+7,x*8+OX+1:x*8+OX+7];b[:]=C('303030');b[1:5,1:5]=C(c1);b[4,1:5]=C(c2);b[1:5,4]=C(c2);b[2:4,2:4]=C('fcfcfc')
    return a,L,k,road,sw
PLACES={k:(x,y+1,w,h) for k,(x,y,w,h) in HOME.items()};NEXT=[(x,y+1,w,h,c) for x,y,w,h,c in SOON]
if __name__=='__main__':
    a,L,k,road,sw=home();f=fit(a);print('colours',len(np.unique(f.reshape(-1,3),axis=0)))
    Image.fromarray(f).resize((1440,960),0).save('/tmp/fr/reg.png')
