import fly
from fly import *
BWd,BHt=364,262                                     # far layer: moves a third as fast as the ship
def spiral(w,h,cx,cy,R,tilt,rot,turn,seed):
    y,x=np.mgrid[0:h,0:w].astype(float);x-=cx;y-=cy;c,s=math.cos(rot),math.sin(rot);u=(x*c+y*s);v=(-x*s+y*c)/tilt;r=np.hypot(u,v)/R;th=np.arctan2(v,u)
    n=noise(w,h,26,seed);n2=noise(w,h,9,seed+1,3)
    arm=.5+.5*np.cos(2*(th-turn*np.log(r+.06))+(n-.5)*1.1);arm=arm**1.9
    fall=np.clip(1-r,0,1)**.8*np.clip((r-.05)*7,0,1);core=np.exp(-(r*7.5)**2);halo=np.exp(-(r*3.)**2)
    dust=np.clip((n2-.4)*2.6,0,1)*np.clip(1-core*1.4,0,1)
    return arm*fall*(1-.55*dust),core,halo,r
def background():
    w,h=BWd,BHt;o=np.zeros((h,w,3));y,x=np.mgrid[0:h,0:w].astype(float)
    o+=np.array([7,4,24]);n=noise(w,h,120,7);m=noise(w,h,70,21);k=noise(w,h,34,40)
    band=np.exp(-(((y-h*.62)+(x-w*.5)*.42)/46)**2)                   # river of gas from corner to corner
    o+=(band*np.clip(.35+1.2*(n-.35),0,1.2))[...,None]*np.array([96,34,128]);o+=(band**2*np.clip((m-.42)*2.6,0,1))[...,None]*np.array([190,50,150]);o+=(np.clip((k-.5)*2.4,0,1)*band)[...,None]*np.array([60,40,110])
    o+=(np.clip((m-.52)*2.6,0,1)*np.clip(1-band,0,1))[...,None]*np.array([10,72,130]);o*=(1-.55*np.clip((noise(w,h,22,55)-.52)*4,0,1)*band)[...,None]
    a,c,l,r=spiral(w,h,222,88,112,.55,-.42,3.1,3);hole=np.clip(1-np.clip(1.15-r,0,1)*1.5,.12,1);o*=hole[...,None]
    sp=(np.random.default_rng(8).random((h,w))>.965)*np.clip(a*2,0,1);o+=l[...,None]*np.array([120,56,110])+(a*np.clip(r*1.9,0,1))[...,None]*np.array([72,150,255])*1.15+(a*np.clip(1-r*1.7,0,1))[...,None]*np.array([255,120,190])*.9+c[...,None]*np.array([255,205,110])*1.35+sp[...,None]*np.array([150,150,120])
    a,c,l,r=spiral(w,h,52,40,26,.6,.7,2.2,9);o+=a[...,None]*np.array([230,110,190])*.9+c[...,None]*np.array([255,210,200])*.9
    o=np.clip(o,0,255);b=(BY[np.arange(h)[:,None]%4,np.arange(w)[None]%4]-.47)[...,None]
    # 44 colours out of the GBA's, ordered dither between them
    g=o[20:160,120:330].astype(np.uint8);base=Image.fromarray(np.concatenate([o.astype(np.uint8).reshape(-1,3)]+[g.reshape(-1,3)]*2)[:(o.size+2*g.size)//3//200*200].reshape(-1,200,3)).quantize(30,method=Image.Quantize.MEDIANCUT);p=np.array(base.getpalette()[:90]).reshape(-1,3)//8*8;p=np.concatenate([p,np.array([(255,252,224),(255,232,160),(248,192,120),(224,128,120),(176,72,136),(208,64,176),(240,120,208),(64,120,216),(104,176,248),(176,224,255),(32,72,160)])])
    q=np.clip(o+b*18,0,255);d=((q[:,:,None]-p)**2*np.array([2,4,3])).sum(3).argmin(2);print('colours',len(np.unique(p,axis=0)));return p[d].astype(np.uint8),r
far2,_=background()
if len(__import__('sys').argv)>1:Image.fromarray(far2).resize((BWd*4,BHt*4),0).save('/tmp/fr/bg2.png');raise SystemExit
R=np.random.default_rng(12)
LAY=[(3,[(R.integers(0,BWd),R.integers(0,BHt),R.integers(0,97),R.integers(0,6)) for _ in range(150)]),(1.7,[(R.integers(0,430),R.integers(0,320),R.integers(0,97),R.integers(0,9)) for _ in range(95)])]
TINT=[(255,255,255),(176,216,255),(255,216,240),(255,240,184)]
def dim(c,f):return tuple(int(v*f+b*(1-f)) for v,b in zip(c,(20,12,48)))
def star(d,x,y,ph,kind,t):
    c=TINT[(ph+kind)%4];s=(t+ph*5)%96
    if kind<4:d.point((x,y),dim(c,.45 if s<20 else .62 if s<60 else .9));return
    k=0 if s<30 else 1 if s<40 else 2 if s<48 else 3 if s<54 and kind==8 else 2 if s<62 else 1 if s<72 else 0
    d.point((x,y),c)
    if k>=1:d.point([(x-1,y),(x+1,y),(x,y-1),(x,y+1)],dim(c,.5 if k==1 else .85))
    if k>=2:d.point([(x-2,y),(x+2,y),(x,y-2),(x,y+2)],dim(c,.4 if k==2 else .8))
    if k>=3:d.point([(x-3,y),(x+3,y),(x,y-3),(x,y+3)],dim(c,.45));d.point([(x-1,y-1),(x+1,y-1),(x-1,y+1),(x+1,y+1)],dim(c,.4))
# ---- other people's ships: small, a bit hazy, always behind
AC={'#':(14,10,34),'d':(44,38,84),'m':(76,72,128),'l':(124,128,184),'h':(184,200,232),'g':(80,232,176),'G':(200,255,224),'p':(216,72,184),'P':(255,168,232),'y':(255,216,104),'o':(208,120,56)}
SAUC=["........######........","......##GGGgg##.......",".....#GGgggggg#.......","..####gggggggg####....",".##hhhhllllllllmmm##..","#hlllllllllllmmmmmmd#.","#mmA mmmBmmmmAmmmBdd#.".replace(' ','m')[:22],".##dddddddddddddd##...","...##############....."]
MANTA=["..............##........","............##mm#.......",".........###mmmd#.......","......###lmmmmd#........","...###hllmmmmmd####.....","###PPhlllmmmmmmmddp##...","#pPPPhllmmmmmmmmmddpp##.","###PPhlllmmmmmmmddp##...","...###hllmmmmmd####.....","......###lmmmmd#........",".........###mmmd#.......","............##mm#.......","..............##........"]
DART=["......##...",".####llo##.","#yhlllmmoo#",".####ddo##.","......##..."]
def art(L,t):
    w=max(map(len,L));z=np.zeros((len(L),w,4),np.uint8)
    for y,r in enumerate(L):
        for x,ch in enumerate(r):
            if ch=='.':continue
            if ch in'AB':c=((255,240,136) if (t//8%2)==(ch=='B') else (208,72,120))
            elif ch in'pP' and (t//6)%4==0:c=(255,200,240)
            else:c=AC[ch]
            z[y,x]=(*c,255)
    return Image.fromarray(z)
def haze(im,f):
    a=np.array(im).astype(float);a[...,:3]=a[...,:3]*f+np.array([52,34,96])*(1-f);return Image.fromarray(a.astype(np.uint8))
def aliens(I,d,t,cx,cy):
    def put(im,x,y):I.paste(im,(int(x),int(y)),im)
    ox,oy=cx/2.2,cy/2.2
    x=-60+t*.95-ox*.4;y=52+6*math.sin(t/26)-oy*.3;put(haze(art(SAUC,t),.86),x,y)                             # saucer bobbing to the right
    x=330-t*.62-ox;y=150+4*math.sin(t/40)-oy
    im=haze(art(MANTA,t),.8)
    for k in range(1,7):
        if (t//2+k)%3:d.point((int(x+24+k*3),int(y+6+math.sin((t+k*4)/6))),dim((255,120,216),.95-k*.12))
    put(im,x,y)
    for k,(a,b_) in enumerate(((0,0),(17,-8),(17,8))):                                                        # a wing of three crosses fast
        for t0,yy in((150,104),(330,22)):
            x=250-(t-t0)*2.3+a;y=yy+b_+(t-t0)*.16
            if -30<x<250 and t>=t0:
                for q in range(1,6):d.point((int(x+10+q*2),int(y+2)),dim((255,184,96),.9-q*.14))
                put(haze(art(DART,t),.84),x,y)
SHOOT=[(70,200,8,-3.4,1.5),(175,60,4,3.2,1.7),(262,226,30,-3.6,1.3),(352,40,12,3.4,1.2),(430,200,6,-3.3,1.8)]
def frame2(x,y,ang,t,thr,near):
    cx=float(np.clip(x-120,0,WW-240));cy=float(np.clip(y-80,0,WH-160));a,b=int(cx/3),int(cy/3);I=Image.fromarray(far2[b:b+160,a:a+240]).convert('RGB');d=ImageDraw.Draw(I)
    for f,L in LAY:
        for sx,sy,ph,k in L:
            px,py=int(sx-cx/f),int(sy-cy/f)
            if -4<px<244 and -4<py<164:star(d,px,py,ph,k,t)
    for t0,sx,sy,vx,vy in SHOOT:
        k=t-t0
        if 0<=k<26:
            hx,hy=sx+vx*k,sy+vy*k
            for q in range(14):
                f=(1-q/14)*(1 if k<18 else (26-k)/8)
                d.point((int(hx-vx*q*.45),int(hy-vy*q*.45)),dim((216,240,255),max(0,f)))
            d.point([(int(hx)+1,int(hy)),(int(hx),int(hy))],(255,255,255))
    aliens(I,d,t,cx,cy)
    for im,p,q,nm in PL:I.paste(im,(int(p-cx)-im.width//2,int(q-cy)-im.height//2),im)
    s=SP[(1+t//3%3) if thr else 0].rotate(-ang,Image.NEAREST);I.paste(s,(int(x-cx-32),int(y-cy-32)),s)
    d=ImageDraw.Draw(I)
    if near:
        w=max(92,len(near)*6+22);d.rectangle((6,130,6+w,153),fill=(6,18,44),outline=(64,232,255));d.rectangle((8,132,4+w,151),outline=(8,72,120));d.text((14,131),near,fill=(255,255,255),font=F);d.text((14,141),'A: LAND',fill=(255,152,224),font=F)
    return I
if __name__=='__main__':
    way=[(150,262),(225,215),(300,235),(375,190),(425,128)]
    P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -vf scale=1200:800:flags=neighbor -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart /tmp/ship2.mp4'.split(),stdin=subprocess.PIPE)
    x,y,a,v=118.,268.,45.,0.;k=0;keep=[];arr=False
    for t in range(480):
        gx,gy=way[k];dist=math.hypot(gx-x,gy-y)
        if dist<26 and k<len(way)-1:k+=1;gx,gy=way[k];dist=math.hypot(gx-x,gy-y)
        arr=arr or (k==len(way)-1 and dist<44);want=math.degrees(math.atan2(gx-x,-(gy-y)));da=(want-a+180)%360-180;thr=t>75 and not arr
        if t>75 and not arr:a+=max(-3.2,min(3.2,da*.12))
        v+=((1.35 if thr else 0)-v)*(.045 if thr else .03);x+=math.sin(math.radians(a))*v;y-=math.cos(math.radians(a))*v
        near=next((nm for im,p,q,nm in PL if nm and math.hypot(p-x,q-y)<im.width*.62),None)
        I=frame2(x,y,a,t,thr,near);P.stdin.write(I.tobytes())
        if t in(30,80,120,172,215,262,300,350,400):keep.append(I)
    P.stdin.close();print(P.wait(),x,y)
    W=Image.new('RGB',(3*600,3*400))
    for i,I in enumerate(keep):W.paste(I.resize((600,400),0),(i%3*600,i//3*400))
    W.save('/tmp/fr/fly2.png')
