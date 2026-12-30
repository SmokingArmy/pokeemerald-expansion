import pickle
from launch import *
D=pickle.load(open('gpt.pkl','rb'));Q={k:v.copy() for k,v in D.items()}
im_=lambda a:Image.fromarray(a)
PARK=im_(Q['park']);c=Q['park'].copy();h=Q['hover'];c[56:95,109:]=h[56:95,109:];c[95:,109:]=0;SHUTP=im_(c)
c2=c.copy();c2[8:46,34:146]=h[8:46,34:146];LIT=im_(c2);HOV=im_(h);THR=im_(Q['thrust']);UP=im_(Q['up']);SPL=Q['splash']
SX,SY=34,22
def clean():                                               # a paving tile with no blue border in it
    best=None
    for ty in range(20,50):
        for tx in range(10,70):
            q=np.array(BASE.crop((tx*16,ty*16,tx*16+16,ty*16+16))).astype(int);m=q.reshape(-1,3).mean(0);k=q.reshape(-1,3).max(0)-q.reshape(-1,3).min(0)
            if 60<m[0]<100 and abs(m[2]-m[0]-22)<14 and k[1]<60 and k[2]<60 and q.std()>4:
                n=k.sum()
                if best is None or n<best[0]:best=(n,tx,ty)
    print('floor tile',best);_,tx,ty=best;return BASE.crop((tx*16,ty*16,tx*16+16,ty*16+16))
def bay():
    W,H=240,160;I=Image.fromarray(far2[70:230,20:260]).convert('RGB');d=ImageDraw.Draw(I);t=clean();t2=t
    x0,y0,x1,y1=4,64,300,146
    d.rectangle((x0,y1,x1,y1+13),fill=(18,20,44))                                  # skirt under the platform
    for x in range(x0,x1,16):d.rectangle((x+2,y1+3,x+12,y1+11),fill=(30,34,66),outline=(44,50,88));d.line((x+4,y1+9,x+10,y1+9),fill=(24,120,168))
    F_=Image.new('RGB',(x1-x0,y1-y0));[F_.paste(t if (a//16+b//16)%2 else t2,(a,b)) for a in range(0,x1-x0,16) for b in range(0,y1-y0,16)];I.paste(F_,(x0,y0))
    d.rectangle((x0,y0,x1,y1),outline=(24,32,72));d.line((x0+1,y0+1,x1,y0+1),fill=(72,184,216));d.line((x0+1,y0+1,x0+1,y1-1),fill=(72,184,216));d.line((x0+1,y1-1,x1,y1-1),fill=(72,184,216))
    for x in range(x0+4,x1,22):                                                    # railing along the back edge
        d.line((x,y0-9,x,y0),fill=(52,60,100));d.point((x,y0-10),(120,232,255))
    d.line((x0+2,y0-8,x1,y0-8),fill=(96,108,152));d.line((x0+2,y0-4,x1,y0-4),fill=(64,72,116))
    return I
BAY=bay()
def deck(I,t,go):
    d=ImageDraw.Draw(I);cx,cy=112,116
    d.ellipse((cx-88,cy-27,cx+88,cy+27),fill=(44,48,72),outline=(20,24,48));d.ellipse((cx-84,cy-25,cx+84,cy+25),outline=(40,160,208) if not(go and t//4%2) else (120,240,255));d.ellipse((cx-60,cy-17,cx+60,cy+17),outline=(56,64,96));d.line((cx-60,cy,cx+60,cy),fill=(56,64,96))
    for i in range(20):
        q=i*math.pi/10;on=(i-t//3)%10<2 if go else (t//20+i)%3==0;x,y=cx+86*math.cos(q),cy+26*math.sin(q);d.rectangle((x-1,y-1,x+1,y),fill=((255,128,216) if go else (112,240,255)) if on else (28,60,96))
def glow(I,t,k):
    a=np.array(I).astype(float);yy,xx=np.mgrid[0:160,0:240];
    for ex,ey in((SX+46,122),(SX+122,118)):a+=np.exp(-(((xx-ex)/34)**2+((yy-ey)/13)**2))[...,None]*np.array([30,150,190])*k*(.8+.2*math.sin(t*1.7))
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
RD=np.random.default_rng(3);ST=[(RD.random()*6.283,RD.random()*.8+.6,int(RD.integers(0,30))) for _ in range(54)]
def board(t):
    I=BAY.copy();d=ImageDraw.Draw(I)
    for sx,sy,ph,k in LAY[1][1]:
        if sy<54 and sx<240:star(d,sx,sy,ph,k,t)
    go=t>=112;deck(I,t,go);rise=ease((t-150)/46);wind=ease((t-198)/16);out=max(0,t-214)
    if go:I=glow(I,t,min(1,(t-112)/40)*(1-ease((t-216)/14)))
    sh=int(1.6*math.sin(t*2.4)) if 120<t<216 else int(5*math.sin(t*2.1)*max(0,1-(t-216)/22)) if t>=216 else 0
    y=SY-15*rise+(1.4*math.sin(t/6) if t>196 and t<214 else 0);x=SX+8*wind-out*out*.34;y+=out*out*.085;z=1+min(1.1,out*out*.0016)
    d=ImageDraw.Draw(I);k=1-.25*rise;cx=112+(x-SX)*.7
    if x>-220:
        lay=Image.new('L',I.size,0);ImageDraw.Draw(lay).ellipse((cx-70*k,116-15*k,cx+72*k,116+16*k),fill=int(150-60*rise));I.paste(Image.new('RGB',I.size,(8,10,26)),(0,0),lay)
    d=ImageDraw.Draw(I)
    if t>124:
        for an,v,s0 in ST:
            q=t-124-s0
            if q<0 or t>262:continue
            q%=40;r=22+q*v*2.0;xx,yk=112+math.cos(an)*r*1.25,119+math.sin(an)*r*.42-q*.12;w=1+q//9
            if q<36:d.ellipse((xx-w,yk-w*.7,xx+w,yk+w*.7),fill=dim((190,210,238),.85-q*.012))
    s=PARK if t<96 else SHUTP if t<112 else (LIT if (t//3)%3 or t>134 else SHUTP) if t<154 else HOV if t<212 else THR
    if t>=212:                                                                     # fire behind the right hand engine blocks
        n=int(min(120,14+out*7))
        for ex,ey in((150,16),(150,30)):
            for q in range(n):
                w=max(0,int(4*z*(1-q/n)));xx=x+ex*z+q;yy=y+ey*z-q*.12
                d.line((xx,yy-w,xx,yy+w),fill=(216,255,255) if q<n*.3 else (64,236,255) if q<n*.65 else (16,136,200) if q%2 else (24,60,140))
    if z>1:s=s.resize((int(s.width*z),int(s.height*z)),0)
    if x>-330:I.paste(s,(int(x),int(y)),s)
    d=ImageDraw.Draw(I)
    if t<92:
        if t<52:
            px,py=252-t*1.55,128;f=HERO[7] if t//6%4==0 else HERO[8] if t//6%4==2 else HERO[2]
        else:
            q=min(1,(t-52)/28);px,py=171-22*q,128-26*q;f=HERO[5] if t//6%4==0 else HERO[6] if t//6%4==2 else HERO[1]
        if t<54:lay=Image.new('L',I.size,0);ImageDraw.Draw(lay).ellipse((px-7,py-3,px+7,py+2),fill=110);I.paste(Image.new('RGB',I.size,(8,10,26)),(0,0),lay)
        if t>=78:                                                                  # steps into the light of the door
            k=(t-78)/14;a=np.array(f).astype(float);a[...,:3]=a[...,:3]*(1-k)+np.array([200,255,255])*k;m=(BY[np.arange(32)[:,None]%4,np.arange(32)[None]%4]>k);a[...,3]*=m;f=Image.fromarray(a.astype(np.uint8))
        I.paste(f,(int(px-16),int(py-30)),f)
    if 86<=t<98:d.rectangle((SX+112,SY+63,SX+119,SY+71),fill=(232,255,255))
    if 98<=t<104 and t%2==0:d.rectangle((SX+111,SY+62,SX+120,SY+72),outline=(255,255,255))
    if sh:I=ImageChops.offset(I,sh,abs(sh)//3)
    if out>8:                                                                      # speed lines
        d=ImageDraw.Draw(I)
        for i in range(int(min(40,(out-8)*3))):
            yy=(i*37+t*3)%160;xx=(i*83-t*26)%300-30;n=20+out;d.line((xx,yy,xx+n,yy-n*.12),fill=dim((190,248,255),.35+.4*((i*7)%5)/5))
    if out>30:I=Image.blend(I,Image.new('RGB',I.size,(232,252,255)),min(1,(out-30)/8))
    return I
from PIL import ImageChops
CY_=(SPL[...,1]>185)&(SPL[...,2]>185)&(SPL[...,0]<150);DK=SPL.sum(2)<110;HP=Image.new('L',(348,196),0);ImageDraw.Draw(HP).polygon([(12,122),(90,46),(130,30),(275,34),(332,96),(282,112),(280,150),(245,170),(140,158),(85,122),(36,136)],fill=1);HP=np.array(HP)>0;DK&=~HP
TW=[(int(x),int(y),int(RD.integers(0,97)),int(RD.integers(4,9))) for x,y in RD.integers((4,4),(344,192),(400,2)) if DK[y-3:y+4,x-3:x+4].all()][:46]
def cine(t):
    a=SPL.copy().astype(float);g=.5+.5*math.sin(t*.7);a[CY_]=np.clip(a[CY_]*(.86+.22*g)+np.array([40,24,16])*g,0,255);I=Image.fromarray(a.astype(np.uint8));d=ImageDraw.Draw(I)
    for x,y,ph,k in TW:star(d,x,y,ph,k,t*1.4//1)
    k=ease(t/118);x=int(4+100*k);y=int(16+4*math.sin(t/13)+6*k);I=I.crop((x,y,x+240,y+160));d=ImageDraw.Draw(I);b=int(16*ease(t/14));b and (d.rectangle((0,0,240,b-1),fill=(0,0,0)),d.rectangle((0,160-b,240,160),fill=(0,0,0)))
    if t<10:I=Image.blend(I,Image.new('RGB',(240,160),(232,252,255)),1-t/10)
    if t>112:I=Image.blend(I,Image.new('RGB',(240,160),(232,252,255)),min(1,(t-112)/9))
    return I
def flames(d,X,Y,n,t,pink=True):
    for s in(-20,20):
        for q in range(n):w=max(0,int(4.4*(1-q/n)));d.line((X+s-w,Y+33+q,X+s+w,Y+33+q),fill=(232,255,255) if q<n*.3 else (64,236,255) if q<n*.62 else ((236,56,176) if pink else (16,136,200)))
import launch as LA
def warp2(t):
    keep=LA.SP;LA.SP={k:Image.new('RGBA',(64,64)) for k in range(4)};I=LA.warp_raw(t);LA.SP=keep
    k=ease(t/46)*(1 if t<140 else max(.2,1-(t-140)/40));wob=3*math.sin(t*.19);X=120+int(wob+(10*math.sin(96/21+t*.13)+5*math.sin(96/9-t*.21))*k*.4);Y=int(200-104*ease(t/36))+int(1.5*math.sin(t*.9))-(int((t-150)**2*.16) if t>150 else 0)
    d=ImageDraw.Draw(I);flames(d,X,Y,int(16+30*k+3*math.sin(t*1.9)),t);s=UP.rotate(-wob*2,Image.NEAREST);I.paste(s,(X-47,Y-37),s)
    if t<12:I=Image.blend(I,Image.new('RGB',(240,160),(232,252,255)),1-t/12)
    if t>156:I=Image.blend(I,Image.new('RGB',(240,160),(255,255,255)),min(1,(t-156)/14))
    return I
src=open('launch.py').read();a_=src.index('def warp(t):');b_=src.index('def arrive(t):');w=src[a_:b_].replace('def warp','def warp_raw')
cut=w.index("    for s in(-10,11):");end=w.index("    if t<12:I=");w=w[:cut]+"    return I\n";exec(w,LA.__dict__)
def arrive2(t):
    k=ease(t/70);cx,cy=110,40;I=Image.fromarray(far2[cy:cy+160,cx:cx+240]).convert('RGB');d=ImageDraw.Draw(I)
    for f,L in LAY:
        for sx,sy,ph,kd in L:
            px,py=int(sx-90/f*1.5),int(sy-60/f+(1-k)*-40*(3-f))
            if -4<px<244 and -4<py<164:
                if t<26:d.line((px,py-int((26-t)*1.4),px,py),fill=(190,216,255))
                else:star(d,px,py,ph,kd,t)
    if t>40:aliens(I,d,t+40,60,120)
    P=LA.GREEN2;y=int(-64+k*92);I.paste(P,(84-P.width//2,y-P.height//2),P);Y=int(215-112*ease(t/60));X=176;d=ImageDraw.Draw(I)
    n=int(max(0,44-t*.55)) if t<64 else 8+t//3%3;flames(d,X,Y,max(6,n),t,False);I.paste(UP,(X-47,Y-37),UP);d=ImageDraw.Draw(I)
    if t>=74:
        near='VERDANT EXPANSE';w=len(near)*6+22;sl=int(max(0,(82-t))*16);d.rectangle((6-sl,130,6+w-sl,153),fill=(6,18,44),outline=(64,232,255));d.rectangle((8-sl,132,4+w-sl,151),outline=(8,72,120));d.text((14-sl,131),near,fill=(255,255,255),font=F);d.text((14-sl,141),'A: LAND',fill=(255,152,224),font=F)
    if t<12:I=Image.blend(I,Image.new('RGB',(240,160),(255,255,255)),1-t/12)
    return I
T=[(board,253),(cine,122),(warp2,171),(arrive2,170)]
if __name__=='__main__':
    P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -vf scale=1200:800:flags=neighbor -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart /tmp/launch2.mp4'.split(),stdin=subprocess.PIPE)
    K={board:(24,60,82,106,130,180,206,220,230,240),cine:(20,60,105),warp2:(30,70,120),arrive2:(20,60,100,150)};keep=[]
    for f,n in T:
        for t in range(n):
            I=f(t);P.stdin.write(I.tobytes())
            if t in K[f]:keep.append(I)
    P.stdin.close();print(P.wait(),sum(n for _,n in T)/30);W=Image.new('RGB',(4*480,5*320))
    for i,I in enumerate(keep):W.paste(I.resize((480,320),0),(i%4*480,i//4*320))
    W.save('/tmp/fr/launch2.png')
