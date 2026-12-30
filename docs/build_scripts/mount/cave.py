from terrain import *
# ---- the brown cave set of sheet A
f=lambda x,y,w=16,h=16:A(x,y,x+w,y+h,trim=0,fill=0)[0]
import kit as K_
def find(x0,y0,x1,y1):return K_.cut(*A(x0,y0,x1,y1,trim=0))
MOUTH,_=find(2408,1098,2464,1140);OUT,OM=find(2464,1098,2514,1151);INN,_=find(2514,1098,2564,1151);DARK,_=find(2464,1152,2514,1202);DIN,_=find(2512,1152,2564,1202)
OUT=np.concatenate([OUT,np.full((48,1,3),255,np.uint8)],1)
W,H=50,38
c=lambda a,i,j:a[j*16:j*16+16,i*16:i*16+16]
def el(a,b,r,s):return lambda x,y:((x-a)/r)**2+((y-b)/s)**2+.10*np.sin(x*1.3+a)+.08*np.sin(y*1.7+b)<1
def tun(pts,w):return along(pts,w)
R_=[el(9.5,28,6.0,4.4),el(10.5,12.5,6.2,4.6),el(25.5,28.6,8.4,4.0),el(41,13,5.6,6.4),tun([(9.5,28),(9.4,20),(9.5,12)],1.7),tun([(10,28.5),(18,29.4),(26,29)],1.7),tun([(25.6,28),(25.4,22)],3.6),tun([(27,29.6),(36,29),(40.6,25),(41,13)],1.8),tun([(9.5,28),(9.5,36)],1.4),tun([(41.5,12),(41.5,3)],1.4)]
F=np.array([[any(r(x+.0,y+.0) for r in R_) or (18<=x<=33 and 9<=y<=19) or 9<=y<=13 and 12<=x<=40 for x in range(W)] for y in range(H)])
F=nd.binary_opening(np.pad(nd.binary_closing(np.pad(F,4),np.ones((3,3)))[4:-4,4:-4],4),np.ones((3,3)))[4:-4,4:-4]
F[17:20,:]&=~np.isin(np.arange(W),np.r_[14:18,34:37]);F[:4]=0;F[35:]=0;F[:,:2]=0;F[:,-2:]=0
for _ in range(4):
    for x in range(W):
        y=0
        while y<H:
            if F[y,x]:y+=1;continue
            e=y
            while e<H and not F[e,x]:e+=1
            if y>0 and e<H and e-y<3:F[y:e,x]=1
            y=e
    F=nd.binary_opening(np.pad(F,4),np.ones((3,3)))[4:-4,4:-4]
F[33:36,8:12]=0;F[33:35,8:12]=1;F[3:6,40:44]=0;F[5:9,40:44]=1
ROCK=c(INN,1,2);FL=c(OUT,1,1)                            # floor
lk=lambda x,y:((x-25.8)/7.2)**6+((y-14.4)/5.2)**4+.10*np.sin(x*1.1)+.08*np.sin(y*1.9+1)<1
k=Kit('WillowmereFields','WillowmereVillage',())
P_R,P_CR,P_CP,P_CA,P_W,P_WD,P_D=0,1,2,3,4,6,7
VOID=C('181418')
RV=dict(violet=[C(h) for h in('302050','6840a8','9868d8','c8a0f8','f8f0f8')],pink=[C(h) for h in('501838','b03878','e068a8','f8a8d0','f8f0f8')],amber=[C(h) for h in('502808','b06018','e89830','f8d068','f8f8e0')],teal=[C(h) for h in('083840','187888','30b0b8','88e8e0','f0f8f8')])
def cluster(col,shards,w,h):                              # crystals: long six sided stones, light from the left. shard: foot x, foot y, length, half width, lean
    r=RV[col];S=4;i=Image.new('RGBA',(w*S,h*S),(0,0,0,0));d=ImageDraw.Draw(i)
    for fx,fy,l,hw,ln in shards:
        u=np.array([np.sin(ln),-np.cos(ln)]);v=np.array([np.cos(ln),np.sin(ln)]);P=lambda a,b:tuple(((np.array([fx,fy])+u*a+v*b)*S).tolist())
        d.polygon([P(-1,-hw-1),P(l*.72,-hw-1),P(l+1.3,0),P(l*.72,hw+1),P(-1,hw+1),P(-2,0)],fill=r[0]);d.polygon([P(0,-hw),P(l*.72,-hw),P(l,0),P(l*.6,0),P(0,0)],fill=r[3]);d.polygon([P(0,-hw*.45),P(l*.66,-hw*.45),P(l,0),P(l*.6,hw*.3),P(0,hw*.3)],fill=r[2]);d.polygon([P(0,hw*.3),P(l*.62,hw*.3),P(l,0),P(l*.72,hw),P(0,hw)],fill=r[1]);d.line([P(1,-hw*.8),P(l*.7,-hw*.8)],fill=r[4],width=S)
    a=np.array(i)[S//2::S,S//2::S];return a[...,:3],a[...,3]>0
def base(art,dark=(40,32,36)):                            # a little shade where it leaves the ground
    a,m=art;return a,m
SM_=[(11,29,13,3,-.35),(20,29,14,3,.35),(15.5,30,24,4,0)]
BIG=[(14,58,26,5,-.55),(50,58,27,5,.55),(22,60,40,6.5,-.22),(43,60,38,6.5,.25),(32,62,58,8.5,0),(26,62,18,4,-.1),(40,62,16,4,.15)]
TI=[(8,13,8,2.4,-.3),(4,14,5,1.8,-.5),(12,14,6,1.8,.4)]
ART={}
for n in('violet','pink','amber'):ART[n]=cluster(n,SM_,32,32);ART[n+'t']=cluster(n,TI,16,16);ART[n+'2']=cluster(n,[(9,29,17,3.4,-.2),(19,30,11,3,.5),(24,30,7,2,.7)],32,32)
ART['great']=cluster('violet',BIG,64,64)
ART['bold']=cut(*A(2566,1098,2602,1132,trim=0));ART['railH']=B(1108,894,1229,926)
bw=Image.new('RGBA',(48,32),(0,0,0,0));D_=ImageDraw.Draw(bw)
k.colors(P_R,[(MOUTH[:32,:48],np.ones((32,48),bool)),(OUT,OUT.min(2)<250),(INN,INN.min(2)<250),(DARK,np.ones(DARK.shape[:2],bool)),ART['bold']],fix=[VOID])
for p,n in((P_CR,'violet'),(P_CP,'pink'),(P_CA,'amber')):q_=[(np.array(RV[n]*2,np.uint8)[None],np.ones((1,10),bool))];k.colors(p,q_)
LK=[C(h) for h in('184060','205878','287090','3890a8','60c0c8','a8e8e0','102838','403840')];k.colors(P_W,[(np.array(LK*2,np.uint8)[None],np.ones((1,16),bool))])
def trestle():                                            # one cell of the bridge that carries the rails, two and a half cells high
    i=Image.new('RGBA',(16,48),(0,0,0,0));d=ImageDraw.Draw(i);w=[C('c89860'),C('986838'),C('684020'),C('382010')]
    d.rectangle((0,1,15,31),fill=w[3])
    for x in(0,8):d.rectangle((x,1,x+6,30),fill=w[1]);d.line((x,1,x,30),fill=w[0]);d.line((x+6,1,x+6,30),fill=w[2])
    d.rectangle((0,31,15,35),fill=w[3]);d.rectangle((0,32,15,34),fill=w[2]);d.rectangle((5,35,10,46),fill=w[3]);d.rectangle((6,35,9,45),fill=w[2]);d.line((6,35,6,45),fill=w[1]);return rgba(i)
k.colors(P_WD,[ART['railH'],trestle()])
def crate():
    i=Image.new('RGBA',(16,18),(0,0,0,0));d=ImageDraw.Draw(i);w=[C('c89860'),C('986838'),C('684020'),C('382010')];d.rectangle((0,0,15,17),fill=w[3]);d.rectangle((1,1,14,6),fill=w[0]);d.rectangle((1,7,14,16),fill=w[1]);d.line((1,7,14,7),fill=w[2]);d.line((2,16,13,8),fill=w[0]);d.line((2,15,13,7),fill=w[2]);return rgba(i)
k.colors(P_D,[(np.array([VOID,(8,8,8)]*3,np.uint8)[None],np.ones((1,6),bool))])
fl=lambda col:[k.tile(z,P_R) for z in [k.enc(np.broadcast_to(np.array(col,np.uint8),(8,8,3)),np.ones((8,8),bool),P_R)]*4]
k.map(W,H,fl(VOID));g=lambda x,y:0<=x<W and 0<=y<H and bool(F[y,x]);one8=np.ones((16,16),bool)
def cell(x,y,a,solid=1,bg=None):
    m=a.min(2)<250;a=a.copy();a[~m]=VOID if bg is None else bg[~m];k.draw(0,x*16,y*16,(a,one8),P_R);k.col[y,x]=solid;k.busy[y,x]=solid
hw_=lambda j,o:np.concatenate([MOUTH[j*16:j*16+16,o:o+8],MOUTH[j*16:j*16+16,o:o+8][:,::-1]],1);WF=[[hw_(0,0),hw_(1,0)],[hw_(0,4),hw_(1,4)]]
for y in range(H):
    for x in range(W):
        k.col[y,x]=1
        if g(x,y):cell(x,y,FL,0);continue
        S_,N,E_,W__=g(x,y+1),g(x,y-1),g(x+1,y),g(x-1,y)
        if S_:cell(x,y,WF[x%2][1])
        elif g(x,y+2):cell(x,y,WF[x%2][0])
        elif N and E_:cell(x,y,c(OUT,2,0),1,FL)
        elif N and W__:cell(x,y,c(OUT,0,0),1,FL)
        elif N:cell(x,y,c(INN,1,2))
        elif E_:cell(x,y,c(INN,0,1))
        elif W__:cell(x,y,c(INN,2,1))
        elif g(x+1,y+1):cell(x,y,c(INN,0,1))
        elif g(x-1,y+1):cell(x,y,c(INN,2,1))
        elif g(x+1,y+2):cell(x,y,c(INN,0,0))
        elif g(x-1,y+2):cell(x,y,c(INN,2,0))
        elif g(x+1,y-1):cell(x,y,c(INN,0,2))
        elif g(x-1,y-1):cell(x,y,c(INN,2,2))
def put(n,x,y,p,dx=0,dy=0,over=0,solid=40):return k.draw(1,x*16+dx,y*16+dy,ART[n],p,over=over,solid=solid,name=n)
exec(open('cthings.py').read())
exec(open('glow.py').read())
for y in range(H):
    for x in range(W):
        if F[y,x] and not k.att[y,x] and not k.col[y,x]:k.att[y,x]=EN['MB_CAVE']
k.finish();k.show('/tmp/fr/cc.png',walk=int(os.environ.get('WALK','0')))
import pickle;pickle.dump(dict(k=k,FR=TW,T0=TW0),open('cave.pkl','wb')) if __name__=='__main__' else 0
