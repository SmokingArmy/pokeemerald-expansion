from PIL import Image,ImageDraw
import numpy as np,sys
C='/home/claude/w/cy/'
neb=Image.open(C+'neb.png').convert('RGBA');bed=Image.open(C+'bed.png').convert('RGBA');h1=Image.open(C+'h1.png').convert('RGBA')
ne=Image.open(C+'source_originals/02_neutral_city.png').convert('RGBA');ia=Image.open(C+'source_originals/03_industrial_accents.png').convert('RGBA')
def hard(im):
    a=np.array(im);a[...,3]=np.where(a[...,3]>140,255,0);return Image.fromarray(a)
def cut(im,x0,y0,x1,y1):return hard(im.crop((x0,y0,x1,y1)))
def keyed(im,box,colors):
    c=np.array(im.crop(box));from collections import deque
    h,w=c.shape[:2];k={tuple(v) for v in colors};q=deque([(y,x) for y in range(h) for x in(0,w-1)]+[(y,x) for y in(0,h-1) for x in range(w)]);s=set()
    while q:
        y,x=q.popleft()
        if (y,x) in s or not(0<=y<h and 0<=x<w) or tuple(c[y,x,:3]) not in k:continue
        s.add((y,x));q+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    for y,x in s:c[y,x,3]=0
    return Image.fromarray(c)
brown={tuple(v) for v in np.array(neb.crop((560,240,640,256)).convert('RGB')).reshape(-1,3)}|{tuple(v) for v in np.array(neb.crop((64,736,112,752)).convert('RGB')).reshape(-1,3)}
arch=keyed(neb,(48,752,112,800),brown)
lamp=keyed(neb,(528,432,544,480),brown|{(107,90,82)})
sign=keyed(neb,(176,176,192,192),brown)
# most common clean floor tiles of the Nebulane map
from collections import Counter
A=np.array(neb.convert('RGB'));cnt=Counter(A[y:y+16,x:x+16].tobytes() for y in range(0,864,16) for x in range(0,1056,16))
fl=[np.frombuffer(k,np.uint8).reshape(16,16,3) for k,_ in cnt.most_common(40)]
grey=[t for t in fl if abs(int(t[...,0].mean())-int(t[...,1].mean()))<12 and t.mean()>50]
dark=min([t for t in grey if (t.astype(int).max(2)-t.astype(int).min(2)).max()<40],key=lambda t:t.mean());light=max(grey,key=lambda t:t.mean())
dark=Image.fromarray(dark).convert('RGBA');light=Image.fromarray(light).convert('RGBA')
T=lambda im,x,y:im.crop((x*16,y*16,x*16+16,y*16+16))
def worn(im,ramp=((92,70,60),(236,220,186))):
    a=np.array(im).astype(float);l=(a[...,:3]@[.3,.59,.11])/255;l=np.clip((l-.25)/.7,0,1)[...,None];cool=(a[...,2]>a[...,0]-6)
    n=np.array(ramp[0])*(1-l)+np.array(ramp[1])*l;n=(n//8)*8
    a[...,:3]=np.where(cool[...,None],n,a[...,:3]);return Image.fromarray(a.astype(np.uint8))
WT=worn(T(h1,6,0));WB=worn(T(bed,2,3));WF=T(bed,3,5)
wood=lambda x,y:T(bed,7+(x%2),5+(y%2))
BLACK=(0,0,0,255)
def room(w,h):return Rm(Image.new('RGBA',(w*16,h*16),BLACK))
def P(im,s,x,y):im.alpha_composite(s,(int(x),int(y)))
def shade(im,box,f=.8):
    a=np.array(im);x0,y0,x1,y1=box;a[y0:y1,x0:x1,:3]=((a[y0:y1,x0:x1,:3]*f)//8*8).astype(np.uint8);im.paste(Image.fromarray(a),(0,0))
# furniture
shelfA=cut(ne,0,310,39,353);shelfB=cut(ne,0,354,39,393);cab=cut(ne,79,224,104,288);sofa=cut(ne,0,392,39,440) if 0 else None
crateA=cut(ne,54,498,78,524);crateB=cut(ne,80,498,104,524);crateC=cut(ne,54,524,78,550);table=cut(ne,3,236,38,274);table2=cut(ne,39,245,79,274)
papers=cut(ne,64,640,104,668);papers2=cut(ne,64,698,104,744);screen=cut(ne,92,170,104,182);bench=cut(ne,0,272,40,290);rug=cut(ne,40,282,77,334)
pipeV=cut(ne,14,694,26,734);pipeL=cut(ne,0,694,12,722);console=cut(ne,56,425,88,448);deskU=cut(ne,39,371,79,418)
pc=T(bed,5,4);
def whole(im,x0,y0,x1,y1):      # keep only complete sheets of paper, no crumbs, nothing sliced by the crop
    a=np.array(cut(im,x0,y0,x1,y1));h,w=a.shape[:2];seen=np.zeros((h,w),bool)
    for y in range(h):
        for x in range(w):
            if a[y,x,3] and not seen[y,x]:
                q=[(y,x)];seen[y,x]=True;c=[]
                while q:
                    j,i=q.pop();c.append((j,i))
                    for d in((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)):
                        v,u=j+d[0],i+d[1]
                        if 0<=v<h and 0<=u<w and a[v,u,3] and not seen[v,u]:seen[v,u]=True;q.append((v,u))
                if len(c)<9 or any(j in(0,h-1) or i in(0,w-1) for j,i in c):
                    for j,i in c:a[j,i,3]=0
    return Image.fromarray(a)
papers=whole(ne,64,640,104,668)
_c=np.array(cab);_m=(_c[...,0].astype(int)>_c[...,2].astype(int)+20)&(np.arange(_c.shape[0])[:,None]>_c.shape[0]-6);_c[_m,:3]=(24,16,32);cab=Image.fromarray(_c)
_l=np.array(lamp);_m=(_l[...,:3].astype(int).min(2)>=72)&(np.arange(_l.shape[0])[:,None]>30);_l[_m,3]=0;lamp=Image.fromarray(_l)
class Rm:                       # floor and furniture kept apart, so neither has to share colours with the other
    def __init__(s,b):s.b=b;s.o=Image.new('RGBA',b.size,(0,0,0,0));s.top=False
    def alpha_composite(s,im,p):(s.o if s.top else s.b).alpha_composite(im,p) if p[0]>=0 and p[1]>=0 else (s.o if s.top else s.b).paste(im,p,im)
    def putpixel(s,p,c):s.o.putpixel(p,c)
    def convert(s,m):o=s.b.copy();o.alpha_composite(s.o);return o.convert(m)
# ---------------- 1F hall (10x8) ----------------
hall=room(10,8)
for x in range(10):
    P(hall,WT,x*16,0);P(hall,WB,x*16,16)
    for y in range(2,7):P(hall,wood(x,y),x*16,y*16)

# red carpet beside the staircase, then the staircase itself
hall.top=True
P(hall,T(h1,1,2),16,16);P(hall,T(h1,1,3),16,32);
wc=[tuple(v) for v in np.array(h1.crop((96,0,112,16)).convert('RGB')).reshape(-1,3)]+[tuple(v) for v in np.array(bed.crop((32,48,48,60)).convert('RGB')).reshape(-1,3)]
st=np.array(h1.crop((32,8,64,58)));kk={v for v in wc}
for y in range(st.shape[0]):
    for x in range(32):
        if tuple(st[y,x,:3]) in kk and y<34-x*.9+2:st[y,x,3]=0
P(hall,Image.fromarray(st),32,8)
P(hall,crateA,118,30);P(hall,crateB,136,44);P(hall,crateC,124,52);P(hall,shelfB,72,2);P(hall,papers,64,56);P(hall,table2,115,82)
_r=np.array(h1.crop((112,150,160,164)));_m=(_r[...,0].astype(int)>_r[...,1].astype(int)*1.9);_xs=np.where(_m.any(0))[0];_ys=np.where(_m.any(1))[0];P(hall,Image.fromarray(_r[_ys.min():_ys.max()+1,_xs.min():_xs.max()+1]),64+int(_xs.min()),100+int(_ys.min()))
# ---------------- 2F study (12x8), closed and open ----------------
def study(open_):   # 0..4 = how far the bookcase has slid, in 8px steps
    s=room(12,8)
    for x in range(12):
        P(s,WT,x*16,0);P(s,WB,x*16,16)
        for y in range(2,8):P(s,wood(x,y),x*16,y*16)
    s.top=True
    P(s,bed.crop((0,64,32,88)),0,24);P(s,T(bed,2,4),32,32) ;P(s,T(bed,2,5),32,48)
    P(s,rug,78,66);P(s,shelfB,160-12,6);P(s,papers,118,92);P(s,cab,56-2,-8+0)
    if open_:
        d=Image.new('RGBA',(32,34),(8,8,24,255));D=ImageDraw.Draw(d);D.rectangle((0,0,31,33),outline=(72,72,96,255));D.rectangle((1,1,30,33),outline=(104,104,128,255))
        D.rectangle((4,4,27,33),fill=(0,16,40,255));D.line((4,4,27,4),fill=(72,216,248,255));D.line((4,4,4,33),fill=(72,216,248,255));D.line((27,4,27,33),fill=(72,216,248,255))
        for k in range(4):D.line((5,14+k*5,26,14+k*5),fill=(16,48,88+k*16,255))
        P(s,d,80,-2+0);P(s,shelfA,77+open_*8+(2 if open_==4 else 0),5)
        for x in range(80,80+open_*8,2):P(s,Image.new('RGBA',(1,1),(120,96,72,255)),x,44)
    else:P(s,shelfA,77,5)
    return s
# ---------------- hidden lab (15x12) ----------------
wall=neb.crop((608,432,624,464));cap=Image.new('RGBA',(16,16),(40,40,56,255));ImageDraw.Draw(cap).rectangle((0,10,15,15),fill=(72,72,96,255));ImageDraw.Draw(cap).line((0,9,15,9),fill=(16,16,24,255))
_mk=Image.open('/mnt/user-data/uploads/02211246-image.png').convert('RGBA')
def mach(x0,y0,x1,y1):
    """the user's lab machines, brought down to this room's dark steel; lamps go cyan and magenta"""
    a=np.array(_mk.crop((x0,y0,x1,y1)));f=a[...,:3].astype(float);mx=f.max(2);mn=f.min(2);sat=(mx-mn)/np.maximum(mx,1);l=(f@np.array([.3,.59,.11]))/255
    R_,G_,B_=f[...,0],f[...,1],f[...,2]
    steel=[(16,16,24),(32,36,52),(52,56,76),(72,78,102),(96,104,130),(126,136,162),(160,172,196)]
    k=np.clip((l*7.2).astype(int),0,6);o=np.array(steel)[k]
    blue=(B_>R_+28)&(B_>=G_)&(sat>.25);o[blue]=np.array([(20,24,48),(28,40,80),(36,56,112),(48,80,144)])[np.clip((l[blue]*4.4).astype(int),0,3)]
    green=(G_>R_+30)&(G_>B_-8)&(sat>.35);o[green]=np.array([(16,72,104),(24,136,168),(72,216,248)])[np.clip((l[green]*3.6).astype(int),0,2)]
    red=(R_>G_+50)&(sat>.4);o[red]=(208,48,120)
    yel=(R_>150)&(G_>130)&(B_<110);o[yel]=(232,192,88)
    a[...,:3]=np.where(a[...,3:]>0,o,a[...,:3]);return Image.fromarray(a.astype(np.uint8))
conL=mach(128,260,192,350);conR=mach(192,260,256,350);gen=mach(14,206,82,286);turb=mach(14,308,82,382);srvA=mach(22,50,72,126);srvB=mach(120,50,170,126);srvC=mach(22,402,72,478)
BIG=mach(96,358,234,512)
PIPE=mach(98,144,258,256)
UNIT=mach(190,0,240,64)
SOFA=cut(ne,0,392,40,420)
ROBOT=cut(ne,78,303,92,329)
PLANT=cut(ne,92,106,104,131)
TREE=cut(ne,4,190,34,234)
def holo():
    sys.path.insert(0,'/home/claude/w/prof');import prof2 as prof
    c=np.array(prof.PAL,float)[prof.F[0]];m=prof.F[0]>0;l=(c@np.array([.3,.59,.11]))/255
    r=[(8,64,120),(24,120,184),(64,184,232),(144,232,248),(224,248,248)];o=np.zeros((32,32,4),np.uint8)
    for y in range(32):
        for x in range(32):
            if m[y,x]:
                i=min(4,int(l[y,x]*5.2))
                if y%4==3:i=max(0,i-1)
                o[y,x]=(*r[i],255)
    return Image.fromarray(o)
def lab(state):   # 0 dark, 1 hologram on, 2 portal awake
    s=room(15,12)
    for x in range(15):
        P(s,cap,x*16,0);P(s,wall,x*16,16)
        for y in range(3,12):P(s,light if 5<=x<=9 else dark,x*16,y*16)
    # cyan edging of the centre walkway, as on the Nebulane paths
    D=ImageDraw.Draw(s.b);s.top=True;cy=(72,200,232,255)
    D.line((79,48,79,191),fill=cy);D.line((160,48,160,191),fill=cy);
    a=arch.copy()
    if state<2:
        q=np.array(a);sub=q[14:48,18:46];b=sub[...,2].astype(int);sub[...,:3]=np.where((sub[...,3:]>0),np.stack([b//10,b//8,b//5+16],-1)//8*8,sub[...,:3]);q[14:48,18:46]=sub;a=Image.fromarray(q)
    P(s,a,88,8)
    P(s,neb.crop((544,512,576,544)),104,96)
    P(s,conL,1,-8);P(s,conR,175,-8)
    P(s,gen,4,98);P(s,srvC,188,94);P(s,crateB,166,146);P(s,crateA,164,166-40);P(s,papers,26,-300) if 0 else None
    P(s,papers,84,150)
    if state==1:
        for k in range(10):
            pass
        P(s,holo(),104,80)
        for k,x in enumerate(range(106,134,3)):s.putpixel((x,125-(k%3)),(144,232,248,255))
    return s
R={'hall':hall,**{f'study{k}':study(k) for k in range(5)},'lab0':lab(0),'lab1':lab(1),'lab2':lab(2)}
if __name__=='__main__':
    W=Image.new('RGB',(240*3+40,8*16*2+24+192*2+30),(60,20,60));
    W.paste(R['hall'].convert('RGB'),(0,0));W.paste(R['study0'].convert('RGB'),(200,0));W.paste(R['study4'].convert('RGB'),(420,0))
    for i in range(3):W.paste(R[f'lab{i}'].convert('RGB'),(i*250,140))
    W=W.crop((0,0,750,340));W.resize((1500,680),0).save('rooms.png')
