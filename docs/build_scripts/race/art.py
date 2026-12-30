import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/pad','/home/claude/w/ship','/home/claude/w/city']
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
R='/home/claude/repo/';OUT=R+'graphics/hover_race/'
src=open('/home/claude/w/city/skyart.py').read().split("S=sky()")[0];exec(src)
g5=lambda c:tuple(int(v)//8*8 for v in c)
def savepal(P,n):
    P=[g5(c) for c in P]+[(0,0,0)]*(-len(P)%16);open(OUT+n+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n%d\r\n'%len(P)+''.join('%d %d %d\r\n'%c for c in P))
def savepng(idx,P,n):
    i=Image.fromarray(idx.astype(np.uint8),'P');i.putpalette([v for c in [g5(c) for c in P]+[(0,0,0)]*(16-len(P)) for v in c]);i.save(OUT+n+'.png',bits=4)
HOR=72
# ---------------- sky: wraps every 256 pixels
def sky2():
    r=np.random.default_rng(3);sp=pic('space')[:160,:240].astype(float);w=np.concatenate([sp,sp[:,:16]],1);k=np.linspace(0,1,32)[None,:,None]
    w=np.concatenate([sp,sp[:,:16]],1);w[:,224:]=w[:,224:]*(1-k)+np.concatenate([sp[:,-32:]*0+sp[:,:32]],1)*k if 0 else w[:,224:]
    # soften the seam: fade both sides to the plain night colour
    base=np.array([10,8,32.]);d=np.minimum(np.arange(256),255-np.arange(256));m=np.clip(d/26,0,1)[None,:,None];w=w*m+base*(1-m)
    w*=.85;a=np.zeros((160,256,3));a[:HOR+8]=w[:HOR+8]
    g=np.clip((np.arange(HOR+8)-20)/(HOR-20),0,1)[:,None,None]**2;a[:HOR+8]+=g*np.array([70,24,96])
    # below the track: the lower city, far down
    for y in range(HOR,160):t=(y-HOR)/88;a[y]=np.array([44,18,72])*(1-t)**1.5+np.array([10,8,30])
    I=Image.fromarray(a.clip(0,255).astype(np.uint8));d=ImageDraw.Draw(I)
    for y in range(HOR+6,160,8):                                  # tiled, so it stays cheap
        t=(y-HOR)//8
        for x in range(0,64,1):
            if r.random()<.05+.006*t:
                c=NEO[r.integers(4)];q=.35+.05*t
                for X in range(x,256,64):d.point((X,y+(x*7)%6),fill=tuple(int(v*min(q,.8)) for v in c))
    # three rows of towers around the horizon
    def tower(x,w,h,c_,body,y0,big):
        for X in(x,x-256):
            s=np.random.default_rng(x*7+h);t=y0-h;n=NEO[c_];d.rectangle((X-1,t-1,X+w,y0),fill=INKC);d.rectangle((X,t,X+w-1,y0),fill=body);d.line((X,t,X,y0),fill=tuple(v+20 for v in body));d.rectangle((X+w-max(1,w//4),t,X+w-1,y0),fill=tuple(int(v*.7) for v in body));d.line((X,t,X+w-1,t),fill=n)
            if big:
                for yy in range(t+3,y0-1,4):
                    for xx in range(X+2,X+w-max(1,w//4)-1,3):
                        q=s.random()
                        if q<.6:d.rectangle((xx,yy,xx+1,yy+1),fill=(255,224,136) if q<.28 else (104,216,240) if q<.45 else (84,80,148))
                if h>30:d.line((X+w//2,t-7,X+w//2,t-1),fill=(120,116,176));d.point((X+w//2,t-8),fill=(255,80,120))
            else:
                for yy in range(t+2,y0-1,3):
                    if s.random()<.7:d.point((X+1+s.integers(max(1,w-2)),yy),fill=n if s.random()<.5 else (200,180,150))
    for lo,hi,wa,wb,body,y0,big,st in((12,30,5,9,(40,30,84),HOR+3,False,1),(14,46,9,16,(40,36,86),HOR+7,True,3)):
        x=0
        while x<256:
            w=int(r.integers(wa,wb));f=.55+.45*np.sin(x/256*2*np.pi*2+1);h=int(lo+(hi-lo)*f*r.uniform(.6,1));
            if x+w>255:w=255-x
            if w>4 and (not big or r.random()<.72):tower(x,w,h,int(r.integers(5)),body,y0,big)
            x+=w+int(r.integers(1,st+1))
    return np.array(I)
def bg8(a,name,cols):
    im=Image.fromarray(a);W,H=im.size;q=im.quantize(cols,method=Image.Quantize.MEDIANCUT,kmeans=3,dither=0);P=[tuple(q.getpalette()[i*3:i*3+3]) for i in range(cols)];a=np.array(q).astype(int)+16;U={};T=[];M=np.zeros((32,32),np.uint16)
    for y in range(H//8):
        for x in range(W//8):
            t=a[y*8:y*8+8,x*8:x*8+8].astype(np.uint8)
            for f,v in((0,t),(1024,t[:,::-1]),(2048,t[::-1]),(3072,t[::-1,::-1])):
                if v.tobytes() in U:M[y,x]=U[v.tobytes()]|f;break
            else:U[t.tobytes()]=len(T);M[y,x]=len(T);T.append(t)
    np.array(T).tofile(OUT+name+'_tiles.bin');M.tofile(OUT+name+'_map.bin');savepal(P,name);print(name,'tiles',len(T))
# ---------------- track: phase A rows 0-87, phase B rows 88-175, nothing below
RP=[(255,0,255),(28,24,60),(38,34,78),(33,29,69),(56,52,110),(24,216,248),(255,64,176),(255,255,255),(16,96,160),(152,24,120),(120,112,200),(20,16,44),(80,240,255),(72,64,140),(255,208,64),(48,44,96)]
SL=1.45
def track():
    o=np.zeros((256,512),int);X=np.arange(512)-255.5
    for ph in(0,1):
        for d in range(88):
            y=ph*88+d;h=(d+.5)*SL;t=np.abs(X)/h;far=d<7;row=np.zeros(512,int)
            row[t<=1.13]=11                                                            # skirt under the rail
            row[t<=1]=3 if far else (1,2)[ph]
            if d>=7:
                e=(t>.86)&(t<=1);row[e&((np.arange(512)+d)%2==0)]=15
                row[(t>.80)&(t<=.86)&((np.arange(512)+d*2)%4==0)]=15
            if d>=9 and ph==0:
                w=max(.6/h*1.2,.016);row[np.abs(t-1/3)<w]=10
                if d>30:row[np.abs(np.abs(t-1/3)-w*1.6)<.5/h]=4
            rt=max(.055,1.1/h);rail=(t>1-rt)&(t<=1+rt*.6)
            row[rail]=(5,6)[ph] if d>=5 else 10
            if d>18:row[(t>1-rt)&(t<=1-rt+1.1/h)]=(8,9)[ph];k=(t>1-.1*rt)&(t<=1-.1*rt+1.2/h);row[k]=7 if ph==0 else 7
            o[y]=row
    U={bytes(64):0};T=[np.zeros((8,8),int)];M=np.zeros((32,64),np.uint16)
    for y in range(32):
        for x in range(64):
            t=o[y*8:y*8+8,x*8:x*8+8].astype(np.uint8)
            for f,v in((0,t),(1024,t[:,::-1]),(2048,t[::-1]),(3072,t[::-1,::-1])):
                if v.tobytes() in U:M[y,x]=U[v.tobytes()]|f;break
            else:U[t.tobytes()]=len(T);M[y,x]=len(T);T.append(t)
    T=np.array(T).reshape(-1,64);(T[:,0::2]|(T[:,1::2]<<4)).astype(np.uint8).tofile(OUT+'track_tiles.bin')
    np.concatenate([M[:,:32],M[:,32:]]).tofile(OUT+'track_map.bin');savepal(RP,'track');print('track tiles',len(T));return o
# ---------------- riders
def load(p):
    i=Image.open(p if p[0]=='/' else R+'graphics/object_events/pics/people/'+p);a=np.array(i);P=i.getpalette();return a,[tuple(P[k*3:k*3+3]) for k in range(16)]
def riders():
    fr=[]
    for name,hue in(('multiverse_test/multiverse_male_normal',(40,208,224)),('multiverse_test/multiverse_female_normal',(248,88,200)),('/home/claude/w/race/racer_amber',(248,176,40)),('/home/claude/w/race/racer_green',(88,240,120)),('/home/claude/w/race/racer_violet',(208,104,255))):
        B=Image.new('RGBA',(32,64),(0,0,0,0));d=ImageDraw.Draw(B);dk=tuple(int(v*.45) for v in hue);O=(16,14,32,255)
        # the board from behind: a rounded deck, its bright rim and the glow under it
        for x in range(5,27):
            for y in range(49,53):
                if (x+y)%2==0 and not(y>50 and not 8<x<23):B.putpixel((x,y),hue+(255,) if y<51 else dk+(255,))
        d.rounded_rectangle((4,40,27,49),4,fill=O);d.rounded_rectangle((5,41,26,48),3,fill=(56,54,92));d.line((8,41,23,41),fill=(104,100,152));d.line((6,47,25,47),fill=hue);d.line((7,48,24,48),fill=dk);d.rectangle((14,42,17,46),fill=hue)
        n,NP_=load(name+'.png');n=n[:,32:64];nr=np.zeros((32,32,4),np.uint8);nr[...,:3]=np.array(NP_)[n];nr[...,3]=(n>0)*255;yy=np.nonzero(nr[...,3])[0]
        body=Image.fromarray(nr).crop((0,yy.min(),32,yy.max()+1));B.alpha_composite(body,(0,45-body.height));c=np.array(B)
        px=c[c[...,3]>0][:,:3];q=Image.fromarray(px.reshape(1,-1,3)).quantize(15,kmeans=3);pp=[(255,0,255)]+[tuple((q.getpalette()+[0]*48)[i*3:i*3+3]) for i in range(15)];d=((c[:,:,None,:3].astype(int)-np.array(pp[1:]))**2).sum(3).argmin(2)+1;d[c[...,3]==0]=0
        nn=name.split('_')[-2] if 'multi' in name else {'amber':'ninja_boy','green':'boy_1','violet':'girl_3'}[name.split('_')[-1]];savepng(d,pp,'rider_'+nn);savepal(pp,'rider_'+nn);fr.append((d,pp))
    return fr
# ---------------- props, one palette
PP=[(255,0,255),(12,10,30),(40,36,86),(72,68,132),(120,116,184),(24,216,248),(16,112,176),(255,255,255),(255,64,176),(152,24,112),(255,216,64),(216,136,24),(72,240,152),(24,136,104),(232,48,64),(176,232,255)]
def props():
    out={}
    n=lambda w,h:(lambda i:(i,ImageDraw.Draw(i)))(Image.new('P',(w,h),0))
    i,d=n(16,128)                                                    # pylon, cyan and pink
    for k,(a,b) in enumerate(((5,6),(8,9))):
        y=k*64;d.rectangle((4,y+6,11,y+63),fill=1);d.rectangle((5,y+7,10,y+63),fill=2);d.line((5,y+7,5,y+63),fill=4);d.line((10,y+7,10,y+63),fill=1)
        d.rectangle((6,y+12,9,y+50),fill=b);d.rectangle((7,y+13,8,y+49),fill=a);d.line((7,y+14,7,y+30),fill=7)
        d.rectangle((2,y+1,13,y+8),fill=1);d.rectangle((3,y+2,12,y+7),fill=a);d.line((4,y+3,10,y+3),fill=7);d.rectangle((3,y+58,12,y+63),fill=1);d.rectangle((4,y+59,11,y+62),fill=3)
    out['pylon']=i
    i,d=n(64,64)                                                     # boost pad, two blinks
    for k in(0,1):
        y0=k*32;d.polygon([(14,y0+3),(49,y0+3),(62,y0+28),(1,y0+28)],fill=1);d.polygon([(15,y0+4),(48,y0+4),(60,y0+27),(3,y0+27)],fill=6);d.polygon([(17,y0+6),(46,y0+6),(56,y0+25),(7,y0+25)],fill=2)
        for j in range(3):
            y=y0+7+j*6;w=11+j*3;c_=10 if (j+k)%2 else 11
            for q in range(4):d.line((32-w,y+5+q-1,31,y+q-1),fill=c_);d.line((32,y+q-1,31+w,y+5+q-1),fill=c_)
    out['pad']=i
    i,d=n(32,32)                                                     # barrier
    d.rectangle((1,8,30,23),fill=1);d.rectangle((2,9,29,22),fill=14)
    for x in range(-14,30,10):d.polygon([(x+8,9),(x+13,9),(x+5,22),(x,22)],fill=7)
    d.rectangle((0,8,1,23),fill=1);d.rectangle((30,8,31,23),fill=1);d.line((2,9,29,9),fill=10);d.line((2,22,29,22),fill=11)
    for x in(4,24):d.rectangle((x-1,23,x+4,31),fill=1);d.rectangle((x,24,x+3,30),fill=3);d.rectangle((x-1,3,x+4,8),fill=1);d.rectangle((x,4,x+3,7),fill=10)
    out['barrier']=i
    i,d=n(16,64)                                                     # energy cell, turning
    for k,w in enumerate((6,4,1,4)):
        y=k*16;d.polygon([(7-w,y+8),(7,y),(8,y),(8+w,y+8),(8,y+15),(7,y+15)],fill=1)
        if w>1:d.polygon([(8-w,y+8),(7,y+2),(8,y+2),(7+w,y+8),(8,y+13),(7,y+13)],fill=12);d.line((8-w+1,y+8,7,y+3),fill=7);d.polygon([(8,y+8),(7+w-1,y+8),(8,y+12)],fill=13)
        else:d.line((7,y+2,7,y+13),fill=12);d.line((8,y+2,8,y+13),fill=13)
    out['cell']=i
    F={'S':'01111 10000 10000 01110 00001 00001 11110','T':'11111 00100 00100 00100 00100 00100 00100','A':'01110 10001 10001 11111 10001 10001 10001','R':'11110 10001 10001 11110 10100 10010 10001','F':'11111 10000 10000 11110 10000 10000 10000','I':'111 010 010 010 010 010 111','N':'10001 11001 10101 10011 10001 10001 10001','H':'10001 10001 10001 11111 10001 10001 10001','L':'10000 10000 10000 10000 10000 10000 11111','P':'11110 10001 10001 11110 10000 10000 10000','G':'01110 10001 10000 10111 10001 10001 01110','O':'01110 10001 10001 10001 10001 10001 01110','!':'1 1 1 1 1 0 1','1':'00100 01100 00100 00100 00100 00100 01110','2':'01110 10001 00001 00110 01000 10000 11111','3':'11110 00001 00001 01110 00001 00001 11110',' ':'00 00 00 00 00 00 00'}
    def word(d,s,x,y,k,c_,sh=1):
        for ch in s:
            rows=F[ch].split()
            for pas in(0,1):
                for a,r_ in enumerate(rows):
                    for b,v in enumerate(r_):
                        if v=='1':
                            X,Y=x+b*k,y+a*k
                            if pas==0:d.rectangle((X-1,Y-1,X+k,Y+k),fill=sh)
                            else:d.rectangle((X,Y,X+k-1,Y+k-1),fill=c_ if a<4 or not isinstance(c_,tuple) else c_)
            x+=(len(rows[0])+1)*k
    wl=lambda s,k:sum((len(F[c].split()[0])+1)*k for c in s)-k
    b=Image.new('P',(128,96),0);d=ImageDraw.Draw(b)
    for k,(s,a_,c_) in enumerate((('START',5,7),('LAP 2',10,7),('FINISH',8,7))):
        y=k*32;d.rectangle((0,y+2,127,y+27),fill=1);d.rectangle((1,y+3,126,y+26),fill=2);d.rectangle((1,y+3,126,y+4),fill=a_);d.rectangle((1,y+25,126,y+26),fill=a_)
        for x in range(4,124,8):
            for yy,o_ in((6,0),(21,4)):d.rectangle((x+o_-(4 if x+o_>122 else 0),yy+y,x+o_+3-(4 if x+o_>122 else 0),yy+y+2),fill=3)
        word(d,s,64-wl(s,2)//2,y+8,2,c_)
    a=np.array(b);out['banner']=Image.fromarray(np.concatenate([np.concatenate([a[k*32:k*32+32,:64],a[k*32:k*32+32,64:]]) for k in range(3)]),'P')
    i,d=n(64,128)
    for k,(s,c_) in enumerate((('3',14),('2',10),('1',12),('GO!',5))):word(d,s,32-wl(s,4)//2,k*32+2,4,c_)
    out['count']=i
    for k,v in out.items():savepng(np.array(v),PP,k)
    savepal(PP,'props');return out
if __name__=='__main__':
    s=sky2();bg8(s,'sky',176);o=track();f=riders();p=props()
    # mock of the finished screen
    fin=np.array(Image.fromarray(s[:, :240]));P=np.array([g5(c) for c in RP]);cx=0;dx=0;acc=0.
    for y in range(159,HOR-1,-1):
        d=y-HOR;z=88*64/(d+.5);ph=int(z)//64&1;acc+=.028 if z>500 else 0.;cx+=acc;row=o[ph*88+d];x0=int(256-120-cx)
        for x in range(240):
            v=row[(x+x0)%512]
            if v:fin[y,x]=P[v]
    M=Image.fromarray(fin).convert('RGBA')
    def put(idx,pal,x,y,sc=1.):
        a=np.zeros(idx.shape+(4,),np.uint8);a[...,:3]=np.array(pal)[idx];a[...,3]=(idx>0)*255;i=Image.fromarray(a);i=i.resize((max(1,int(i.width*sc)),max(1,int(i.height*sc))),0);M.alpha_composite(i,(int(x-i.width/2),int(y-i.height)))
    put(np.concatenate([np.array(p['banner'])[:32],np.array(p['banner'])[32:64]],1),PP,150,84,.4);put(np.array(p['pylon'])[:64],PP,40,135,.8);put(np.array(p['pylon'])[64:],PP,205,135,.8)
    put(np.array(p['pad'])[:32],PP,150,128,.7);put(np.array(p['barrier']),PP,100,115,.6);put(np.array(p['cell'])[:16],PP,120,120,.8)
    put(f[2][0],f[2][1],160,125,.75);put(f[3][0],f[3][1],85,140,.95);put(f[4][0],f[4][1],135,110,.55);put(f[0][0][:64],f[0][1],120,157)
    W=Image.new('RGB',(960+400,640),(60,50,90));W.paste(M.convert('RGB').resize((960,640),0),(0,0));x=970;y=0
    for k,v in p.items():
        a=np.array([g5(c) for c in PP],np.uint8)[np.array(v)];i=Image.fromarray(a);W.paste(i.resize((i.width*2,i.height*2),0),(x,y));x+=i.width*2+6
        if x>1290:x=970;y+=262
    W.save('/tmp/fr/race.png');Image.fromarray(s).save('/tmp/fr/racesky.png')
