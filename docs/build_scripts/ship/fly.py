from ship import *
from PIL import ImageFont
import math,subprocess
rng=np.random.default_rng(4);BY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
def noise(w,h,s,seed,oct=4):
    r=np.random.default_rng(seed);o=np.zeros((h,w));a=1;t=0
    for k in range(oct):
        g=r.random((h//s+3,w//s+3));y,x=np.mgrid[0:h,0:w]/s;i,j=y.astype(int),x.astype(int);f,e=y-i,x-j;f=f*f*(3-2*f);e=e*e*(3-2*e)
        o+=a*((g[i,j]*(1-e)+g[i,j+1]*e)*(1-f)+(g[i+1,j]*(1-e)+g[i+1,j+1]*e)*f);t+=a;a*=.5;s=max(2,s//2)
    return o/t
def quant(v,P,wx=0):
    h,w=v.shape;b=BY[np.arange(h)[:,None]%4,np.arange(w)[None]%4];k=np.clip(np.floor(v*(len(P)-1)+b),0,len(P)-1).astype(int);return np.array(P,np.uint8)[k]
WW,WH=560,420
sky=np.clip((noise(WW,WH,110,7)-.42)*2.6,0,1);far=quant(sky*.9,[(4,2,20),(8,6,36),(20,10,56),(40,16,80),(72,24,104)])
sky2=np.clip((noise(WW,WH,90,21)-.55)*3,0,1);q=quant(sky2,[(0,0,0),(0,16,48),(0,40,84)]);far=np.minimum(255,far.astype(int)+q).astype(np.uint8)
def planet(R,seed,land,sea,atm,ring=None,cut=.5,ice=False):
    S=2*R+12;y,x=np.mgrid[0:S,0:S]-S/2+.5;r=np.hypot(x,y);zz=np.sqrt(np.clip(R*R-r*r,0,None))/R
    n=noise(S*2,S*2,max(8,R//2),seed)[:S,:S];l=np.clip((-x*.55-y*.6)/R*.62+zz*.62+.02,0,1)
    A=quant(l*1.05,sea);B=quant(l*1.05,land);c=noise(S,S,max(6,R//3),seed+9)>.62
    o=np.where((n>cut)[...,None],B,A)
    if ice:o=np.where((c&(l>.35))[...,None],np.array([232,244,255],np.uint8),o)
    im=np.zeros((S,S,4),np.uint8);m=r<R;im[m,:3]=o[m];im[m,3]=255
    e=(r>=R)&(r<R+2.2)&((-x-y)>-R*.5);im[e]=(*atm,255);e=(r>=R-1.2)&(r<R)&((-x-y)>0);im[e,:3]=np.minimum(255,im[e,:3].astype(int)+60)
    return Image.fromarray(im)
HOME=planet(46,3,[(4,24,40),(16,72,64),(40,136,88),(120,200,120)],[(4,8,48),(8,40,120),(32,104,208),(120,192,248)],(120,216,255),cut=.52,ice=True)
GREEN=planet(34,14,[(16,24,24),(40,88,32),(104,168,48),(208,232,112)],[(16,16,40),(24,72,80),(48,152,136),(144,232,184)],(200,255,160),cut=.42)
DARK=planet(28,33,[(24,0,32),(88,16,96),(176,40,144),(248,128,208)],[(12,0,24),(40,8,64),(88,24,120),(144,64,176)],(232,72,200),cut=.5)
MOON=planet(11,5,[(40,40,64),(104,108,140),(176,184,208),(240,244,255)],[(32,32,56),(88,92,124),(152,160,188),(216,224,240)],(80,84,120),cut=.45)
PL=[(HOME,95,300,'HOME'),(MOON,178,232,None),(GREEN,440,110,'VERDANT EXPANSE'),(DARK,470,340,'???')]
st=[(rng.integers(0,WW),rng.integers(0,WH),rng.integers(0,9)) for _ in range(230)]
F=ImageFont.load_default_imagefont()
SP={k:rgba(ship(k)) for k in(0,1,2,3)}
def frame(x,y,ang,t,thr,near):
    cx=int(np.clip(x-120,0,WW-240));cy=int(np.clip(y-80,0,WH-160));I=Image.fromarray(far[cy//2:cy//2+160,cx//2:cx//2+240]).convert('RGB');d=ImageDraw.Draw(I)
    for sx,sy,k in st:
        px,py=sx-cx*3//4,sy-cy*3//4
        if not(0<=px<240 and 0<=py<160):continue
        c=[(120,136,200),(168,184,232),(255,255,255)][k%3];d.point((px,py),c)
        if k==8 and (t//12+sx)%5:d.point([(px-1,py),(px+1,py),(px,py-1),(px,py+1)],(136,184,255))
    for im,a,b,nm in PL:I.paste(im,(a-cx-im.width//2,b-cy-im.height//2),im)
    s=SP[(1+t//3%3) if thr else 0].rotate(-ang,Image.NEAREST);X,Y=int(x-cx-32),int(y-cy-32)
    I.paste(s,(X,Y),s)
    d=ImageDraw.Draw(I)
    if near:
        w=max(92,len(near)*6+22);d.rectangle((6,130,6+w,153),fill=(6,18,44),outline=(64,232,255));d.rectangle((8,132,4+w,151),outline=(8,72,120));d.text((14,131),near,fill=(255,255,255),font=F);d.text((14,141),'A: LAND',fill=(255,152,224),font=F)
    return I
if __name__=='__main__':
    way=[(150,262),(225,215),(300,235),(375,190),(425,128)]
    P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -vf scale=1200:800:flags=neighbor -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart /mnt/user-data/outputs/ship_flight_mockup.mp4'.split(),stdin=subprocess.PIPE)
    x,y,a,v=118.,268.,45.,0.;k=0;keep=[]
    for t in range(400):
        gx,gy=way[k];dist=math.hypot(gx-x,gy-y)
        if dist<26 and k<len(way)-1:k+=1;gx,gy=way[k];dist=math.hypot(gx-x,gy-y)
        last=k==len(way)-1;arr=globals().get('arr',False) or (last and dist<44);want=math.degrees(math.atan2(gx-x,-(gy-y)));da=(want-a+180)%360-180
        thr=t>45 and not arr
        if t>45 and not arr:a+=max(-3.2,min(3.2,da*.12))
        v+=((1.55 if thr else 0)-v)*(.045 if thr else .034);x+=math.sin(math.radians(a))*v;y-=math.cos(math.radians(a))*v
        near=next((nm for im,p,q,nm in PL if nm and math.hypot(p-x,q-y)<im.width*.62),None)
        I=frame(x,y,a,t,thr,near);P.stdin.write(I.tobytes())
        if t in(20,110,190,255,310,390):keep.append(I)
    P.stdin.close();print(P.wait(),x,y)
    W=Image.new('RGB',(3*600,2*400))
    for i,I in enumerate(keep):W.paste(I.resize((600,400),0),(i%3*600,i//3*400))
    W.save('/tmp/fr/fly.png')
    S=Image.new('RGB',(1080,1080),(10,8,28));b=Image.fromarray(far[100:235,100:235]).resize((1080,1080),0);S.paste(b,(0,0));q=rgba(ship(2)).resize((896,896),0);S.paste(q,(92,92),q);S.save('/mnt/user-data/outputs/ship_design.png')
