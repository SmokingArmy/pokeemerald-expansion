import sys;sys.path[:0]=['/home/claude/w','/tmp/hk/build_scripts'];sys.argv=sys.argv[:1]
import fly2
from fly2 import *
from fly2 import far2
from mapr import Map
m=Map('LAYOUT_NEBULANE_BASE');BASE=Image.fromarray(np.array(m.render())).convert('RGB');G='/home/claude/repo/graphics/object_events/'
pp=[tuple(map(int,l.split()[:3])) for l in open(G+'palettes/nexus_cape_male.pal').read().split('\n')[3:19]]
a=np.array(Image.open(G+'pics/people/costumes/nexus_cape_normal.png'))%16;c=np.array([q+(255,) for q in pp],np.uint8);c[0]=0;HERO=[Image.fromarray(c[a[:,i*32:i*32+32]]) for i in range(18)]
HR=lambda i:HERO[i].transpose(Image.FLIP_LEFT_RIGHT)
CX,CY=936,488                                            # middle of the pad in map pixels
def pad(I,t,go):
    """landing pad drawn into the field: dark plates, ring, lights that chase before take-off"""
    d=ImageDraw.Draw(I);R=lambda q,k:[(CX-q,CY-q+k),(CX-q+k,CY-q),(CX+q-k,CY-q),(CX+q,CY-q+k),(CX+q,CY+q-k),(CX+q-k,CY+q),(CX-q+k,CY+q),(CX-q,CY+q-k)]
    d.polygon([(x,y+3) for x,y in R(39,13)],fill=(10,12,28));d.polygon(R(39,13),fill=(66,70,96),outline=(24,26,48));d.polygon(R(36,12),fill=(50,54,78),outline=(98,104,136))
    for k in range(-24,33,16):d.line([(CX+k,CY-35),(CX+k,CY+35)],fill=(42,46,68));d.line([(CX-35,CY+k),(CX+35,CY+k)],fill=(42,46,68))
    d.ellipse((CX-28,CY-28,CX+27,CY+27),outline=(24,104,152));d.ellipse((CX-27,CY-27,CX+26,CY+26),outline=(64,200,240) if go and t//4%2 else (32,136,192))
    for i in range(16):
        q=i*math.pi/8;x,y=CX+33*math.cos(q),CY+33*math.sin(q);on=(i-t//3)%8<2 if go else (t//24+i)%2==0
        d.rectangle((x-1,y-1,x,y),fill=((255,120,216) if go else (96,240,255)) if on else (24,64,96))
    for s in(-1,1):
        for k in range(3):d.line([(CX+s*(33-k*3),CY-4),(CX+s*(30-k*3),CY),(CX+s*(33-k*3),CY+4)],fill=(232,184,72) if (not go or (t//4+k)%3==0) else (120,96,56))
def openship(o):                                          # canopy slid back: dark seat, lit edge
    im=rgba(ship(0));d=ImageDraw.Draw(im)
    if o:
        for x,y,w in[(29,15,5),(28,17,7),(27,20,9),(27,24,9)]:d.rectangle((x,y,x+w,y+3),fill=(14,16,34,255))
        d.rectangle((29,22,34,26),fill=(120,40,60,255));d.line((29,21,34,21),fill=(64,232,255,255));d.rectangle((28,28,35,30),fill=(0,152,216,255));d.line((28,28,35,28),fill=(216,255,255,255))
    return im
SHUT,OPEN=openship(0),openship(1)
def shade(im,f=.45):
    a=np.array(im);o=np.zeros_like(a);o[...,2]=20;o[...,3]=(a[...,3]>0)*int(255*f);return Image.fromarray(o)
def scale(im,z):w=max(1,int(im.width*z));return im.resize((w,w),0)
def ease(q):q=max(0,min(1,q));return q*q*(3-2*q)
R2=np.random.default_rng(5);DUST=[(R2.random()*6.283,R2.random()*.7+.5,R2.integers(0,14)) for _ in range(46)]
def ground(t):
    """0-359: board, ignite, lift, gone"""
    I=BASE.copy() if 0 else None;x0,y0=CX-120,CY-80
    boarded=t>=104;ign=t>=150;lift=ease((t-196)/60);up=max(0,t-252);dy=up*up*.10;cam=int(min(520,max(0,t-268)**2*.09))
    sh=0
    if ign:sh=int((1.2+min(1,(t-150)/60)*1.6)*math.sin(t*2.3)) if t<262 else int(2*math.sin(t*2.3)*max(0,1-(t-262)/30))
    base=BASE.crop((x0-8,y0-460,x0+248,y0+168)).copy();L=Image.new('RGB',(BASE.width,BASE.height)) if 0 else None
    # draw the pad in map space on a small canvas
    tile=BASE.crop((CX-48,CY-48,CX+48,CY+48)).copy();big=Image.new('RGB',(CX+60,CY+60));big.paste(tile,(CX-48,CY-48));pad(big,t,ign);tile=big.crop((CX-48,CY-48,CX+48,CY+48));base.paste(tile,(CX-48-(x0-8),CY-48-(y0-460)))
    oy=460-cam;I=base.crop((8+sh,oy,248+sh,oy+160));d=ImageDraw.Draw(I);px,py=120,80+cam
    # light the engines throw on the pad
    if ign and t<300:
        k=min(1,(t-150)/40)*(1-lift*.5)
        for s in(-11,10):
            for r,cc in((13,(24,72,120)),(9,(48,152,208)),(5,(160,240,255))):
                if (t+r)%3:q=int(r*k);d.ellipse((px+s-q,py+27-q//2,px+s+q,py+27+q),fill=None,outline=cc)
    z=1+.34*lift+min(.5,up*.012)*0;yy=py-30*lift-dy
    s0=OPEN if 40<=t<118 else SHUT
    fl=0 if not ign else (1 if t<170 and t%5<2 else 0) if t<170 else 1+t//3%3 if t<240 else 2
    body=s0 if not fl else SP[fl]
    sd=scale(shade(body,.42),1-.12*lift);off=int(2+20*lift);I.paste(sd,(px-sd.width//2-off//2,int(py-sd.height//2+off)),sd) if t<300 else None
    if ign and t<300:                                       # steam rolls outwards
        for an,v,st in DUST:
            q=(t-150-st*3)
            if q<0:continue
            q%=44;r=16+q*v*1.35;xx,yk=px+math.cos(an)*r,py+18+math.sin(an)*r*.62;w=1+q//11
            if q<40:cc=dim((200,216,240),.75-q*.015);d.ellipse((xx-w,yk-w,xx+w,yk+w),fill=cc)
    im=scale(body,z)
    if yy>-70:
        if up>4:                                            # long tail of fire
            for s in(-10.5,10.5):
                n=int(min(60,up*2.2));xx=px+s*z
                for q in range(n):
                    w=max(0,int(3*(1-q/n)));d.line((xx-w,yy+24*z+q,xx+w,yy+24*z+q),fill=((216,255,255) if q<n*.25 else (64,232,255) if q<n*.55 else (0,152,216) if q%2 else (24,72,150)))
        I.paste(im,(int(px-im.width/2),int(yy-im.height/2)),im)
    # the hero
    if t<104:
        sx,sy=CX-120-14,CY-46;ex=CX-31
        def put(im,wx,wy):I.paste(im,(int(wx-x0-16),int(wy-y0-26)),im)
        if t<76:
            x=min(ex,sx+t*1.45);wk=x<ex;f=(HR(7) if t//6%4==0 else HR(8) if t//6%4==2 else HR(2)) if wk else HR(2)
            q=I.crop((0,0,1,1));d.ellipse((x-x0-6,sy-y0+3,x-x0+6,sy-y0+7),fill=(34,34,52));put(f,x,sy)
        elif t<96:
            q=(t-76)/20;x=ex+(CX-ex)*q;y=sy+(CY-12-sy)*q-26*math.sin(math.pi*q);im2=HR(2) if q<.7 else HERO[1];put(im2,x,y)
        else:
            im2=HERO[1].crop((0,0,32,max(1,24-(t-96)*3)));I.paste(im2,(CX-x0-16,CY-y0-32+(t-96)*2),im2)
    if 118<=t<126:                                          # canopy shuts, cockpit lights up
        d.rectangle((px-4,py-17,px+3,py-6),fill=(216,255,255))
    fade=max(0,(t-300)/24)
    if fade:I=Image.blend(I,Image.new('RGB',(240,160),(224,248,255)),min(1,fade))
    return I
WS=[(R2.integers(2,238),R2.random(),R2.random()*.8+.6,R2.integers(0,5)) for _ in range(120)]
def warp(t):
    """0-170: the tunnel. Rows can be bent one by one on the GBA, so the walls wave."""
    k=ease(t/46)*(1 if t<140 else max(.2,1-(t-140)/40));a=np.zeros((160,240,3));y=np.arange(160)[:,None];x=np.arange(240)[None]
    sc=t*7.5*max(.15,k)
    bend=10*np.sin(y/21+t*.13)+5*np.sin(y/9-t*.21);w=96-34*k+6*np.sin(y/15+t*.17);dd=np.abs(x-120-bend*k)
    wall=np.clip((dd-w)/52,0,1.3);v=(np.sin((y-sc)/11+x*.05)+np.sin((y-sc*1.4)/7-x*.09)+np.sin((y-sc*.7)/23+dd*.12))/3
    e=wall*(.62+.38*v)*k;hue=(np.sin((y-sc*.5)/37+(x>120)*2.2)+1)/2
    A,B_=np.array([40,196,255]),np.array([236,56,196]);col=A*(1-hue[...,None])+B_*hue[...,None];a+=np.array([6,4,26])+col*e[...,None]*1.05+(np.clip(e-.72,0,1)*2.2)[...,None]*np.array([190,200,170])
    b=(BY[np.arange(160)[:,None]%4,np.arange(240)[None]%4]-.47)[...,None];a=np.clip(np.round((a+b*34)/34)*34,0,255).astype(np.uint8);I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for sx,ph,sp,kd in WS:
        yy=(ph*220+sp*sc*1.5)%230-40;n=1+int(34*k*sp);cc=[(255,255,255),(168,232,255),(255,184,240),(200,200,255),(255,255,255)][kd];bx=sx+bend[min(159,max(0,int(yy))),0]*k*.7
        for q in range(0,n,1):
            if 0<=yy-q<160:d.point((int(bx),int(yy-q)),dim(cc,1-.8*q/n))
    # rings of light rush past
    for r in range(3):
        q=((t*1.0+r*22)%66)/66
        if 20<t<150:
            ry=int(-20+q*q*230);W_=int(30+q*70);d.arc((120-W_,ry-8-int(10*q),120+W_,ry+8+int(10*q)),200,340,fill=dim((160,248,255),.3+.7*q))
    wob=3*math.sin(t*.19);X=120+int(wob+bend[96,0]*k*.4);Y=int(150-56*ease(t/40))+int(1.5*math.sin(t*.9))-(int((t-150)**2*.12) if t>150 else 0)
    for s in(-10,11):
        n=int(12+26*k)
        for q in range(n):w=max(0,int(2.6*(1-q/n)));d.line((X+s-w,Y+24+q,X+s+w,Y+24+q),fill=(232,255,255) if q<n*.3 else (64,232,255) if q<n*.6 else (232,56,184))
    s=SP[2];ang=-wob*2;s=s.rotate(ang,Image.NEAREST);I.paste(s,(X-32,Y-32),s)
    if t<12:I=Image.blend(I,Image.new('RGB',(240,160),(224,248,255)),1-t/12)
    if t>156:I=Image.blend(I,Image.new('RGB',(240,160),(255,255,255)),min(1,(t-156)/14))
    return I
def arrive(t):
    """drops out of the tunnel in front of the planet"""
    k=ease(t/70);cx,cy=110,40;I=Image.fromarray(far2[cy:cy+160,cx-0:cx+240]).convert('RGB');d=ImageDraw.Draw(I)
    for f,L in LAY:
        for sx,sy,ph,kd in L:
            px,py=int(sx-90/f*1.5),int(sy-60/f+(1-k)*-40*(3-f))
            if -4<px<244 and -4<py<164:
                if t<26:d.line((px,py-int((26-t)*1.4),px,py),fill=(190,216,255))
                else:star(d,px,py,ph,kd,t)
    P=GREEN2;y=int(-60+k*92);I.paste(P,(120-P.width//2,y-P.height//2),P)
    Y=int(190-78*ease(t/60));X=120
    for q in range(int(max(0,60-t*1.1))):
        for s in(-10,11):d.point((X+s,Y+30+q),dim((96,240,255),1-q/60))
    s=SP[1+t//3%3 if t<60 else 0];I.paste(s,(X-32,Y-32),s);d=ImageDraw.Draw(I)
    if t>=74:
        near='VERDANT EXPANSE';w=len(near)*6+22;sl=int(max(0,(82-t))*16);d.rectangle((6-sl,130,6+w-sl,153),fill=(6,18,44),outline=(64,232,255));d.rectangle((8-sl,132,4+w-sl,151),outline=(8,72,120));d.text((14-sl,131),near,fill=(255,255,255),font=F);d.text((14-sl,141),'A: LAND',fill=(255,152,224),font=F)
    if t<12:I=Image.blend(I,Image.new('RGB',(240,160),(255,255,255)),1-t/12)
    return I
GREEN2=planet(56,14,[(16,24,24),(40,88,32),(104,168,48),(208,232,112)],[(16,16,40),(24,72,80),(48,152,136),(144,232,184)],(200,255,160),cut=.42)
T=[(ground,326),(warp,171),(arrive,150)]
if __name__=='__main__':
    P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -vf scale=1200:800:flags=neighbor -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart /tmp/launch.mp4'.split(),stdin=subprocess.PIPE)
    K={ground:(20,60,86,99,122,165,215,250,270,288),warp:(6,30,70,120,160),arrive:(14,45,85)};keep=[]
    for f,n in T:
        for t in range(n):
            I=f(t);P.stdin.write(I.tobytes())
            if t in K[f]:keep.append(I)
    P.stdin.close();print(P.wait());W=Image.new('RGB',(5*400,4*267))
    for i,I in enumerate(keep):W.paste(I.resize((400,267),0),(i%5*400,i//5*267))
    W.save('/tmp/fr/launch.png')
