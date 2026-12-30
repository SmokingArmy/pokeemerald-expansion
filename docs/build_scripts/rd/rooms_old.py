from PIL import Image,ImageDraw
import numpy as np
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
def room(w,h):return Image.new('RGBA',(w*16,h*16),BLACK)
def P(im,s,x,y):im.alpha_composite(s,(int(x),int(y)))
def shade(im,box,f=.8):
    a=np.array(im);x0,y0,x1,y1=box;a[y0:y1,x0:x1,:3]=((a[y0:y1,x0:x1,:3]*f)//8*8).astype(np.uint8);im.paste(Image.fromarray(a),(0,0))
# furniture
shelfA=cut(ne,0,310,39,352);shelfB=cut(ne,0,352,39,392);cab=cut(ne,79,224,104,288);sofa=cut(ne,0,392,39,440) if 0 else None
crateA=cut(ne,54,498,78,524);crateB=cut(ne,80,498,104,524);crateC=cut(ne,54,524,78,550);table=cut(ne,3,236,38,274);table2=cut(ne,39,245,79,274)
papers=cut(ne,64,640,104,668);papers2=cut(ne,64,698,104,744);screen=cut(ne,92,170,104,182);bench=cut(ne,0,272,40,290);rug=cut(ne,40,282,77,334)
pipeV=cut(ne,14,694,26,734);pipeL=cut(ne,0,694,12,722);console=cut(ne,56,425,88,448);deskU=cut(ne,39,371,79,418)
pc=T(bed,5,4);
# ---------------- 1F hall (10x8) ----------------
hall=room(10,8)
for x in range(10):
    P(hall,WT,x*16,0);P(hall,WB,x*16,16)
    for y in range(2,7):P(hall,wood(x,y),x*16,y*16)

# red carpet beside the staircase, then the staircase itself
P(hall,T(h1,1,2),16,16);P(hall,T(h1,1,3),16,32);
wc=[tuple(v) for v in np.array(h1.crop((96,0,112,16)).convert('RGB')).reshape(-1,3)]+[tuple(v) for v in np.array(bed.crop((32,48,48,60)).convert('RGB')).reshape(-1,3)]
st=np.array(h1.crop((32,8,64,58)));kk={v for v in wc}
for y in range(st.shape[0]):
    for x in range(32):
        if tuple(st[y,x,:3]) in kk and y<34-x*.9+2:st[y,x,3]=0
P(hall,Image.fromarray(st),32,8)
P(hall,crateA,118,30);P(hall,crateB,136,44);P(hall,crateC,124,52);P(hall,shelfB,72,2);P(hall,papers,64,56);P(hall,table2,115,82)
P(hall,h1.crop((112,150,160,164)),64+0,104)
# ---------------- 2F study (12x8), closed and open ----------------
def study(open_):   # 0..4 = how far the bookcase has slid, in 8px steps
    s=room(12,8)
    for x in range(12):
        P(s,WT,x*16,0);P(s,WB,x*16,16)
        for y in range(2,8):P(s,wood(x,y),x*16,y*16)
    P(s,bed.crop((0,64,32,88)),0,24);P(s,T(bed,2,4),32,32) ;P(s,T(bed,2,5),32,48)
    P(s,rug,78,66);P(s,shelfB,160-12,6);P(s,papers,100,96);P(s,cab,56-2,-8+0)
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
def holo():
    s=Image.open('/home/claude/repo/graphics/object_events/pics/people/scientist_1.png');p=s.convert('RGBA');idx=np.array(s);fw=s.size[1]//2 if s.size[1]==32 else 32
    f0=idx[0:32,0:32];xs=np.where((idx[0:32,0:(16 if s.size[0]%32 else 32)]!=0).any(0))[0];x0=(xs.min()+xs.max()+1)//2-8;x0=max(0,x0)
    c=np.array(p.crop((x0,0,x0+16,32)));m=idx[0:32,x0:x0+16]!=0;l=(c[...,:3]@np.array([.3,.59,.11]))/255
    r=[(8,64,120),(24,120,184),(64,184,232),(144,232,248),(224,248,248)];o=np.zeros((32,16,4),np.uint8)
    for y in range(32):
        for x in range(16):
            if m[y,x]:
                v=r[min(4,int(l[y,x]*5))]
                if y%4==3:v=r[max(0,r.index(v)-1)]
                o[y,x]=(*v,255)
    return Image.fromarray(o)
def lab(state):   # 0 dark, 1 hologram on, 2 portal awake
    s=room(15,12)
    for x in range(15):
        P(s,cap,x*16,0);P(s,wall,x*16,16)
        for y in range(3,12):P(s,light if 5<=x<=9 else dark,x*16,y*16)
    # cyan edging of the centre walkway, as on the Nebulane paths
    D=ImageDraw.Draw(s);cy=(72,200,232,255)
    D.line((79,48,79,191),fill=cy);D.line((160,48,160,191),fill=cy);
    a=arch.copy()
    if state<2:
        q=np.array(a);sub=q[14:48,18:46];b=sub[...,2].astype(int);sub[...,:3]=np.where((sub[...,3:]>0),np.stack([b//10,b//8,b//5+16],-1)//8*8,sub[...,:3]);q[14:48,18:46]=sub;a=Image.fromarray(q)
    P(s,a,88,8)
    P(s,neb.crop((544,512,576,544)),104,96)
    P(s,lamp,64-2,20+0);P(s,lamp,162,20)
    P(s,shelfA,4,16);P(s,cab,194,2);P(s,cab,216,2)
    P(s,console,8,74);P(s,table,8,104);P(s,screen,16,106);P(s,sign,28,110)
    P(s,crateA,200,84);P(s,crateC,214,104);P(s,crateB,190,108);P(s,table2,184,140);P(s,papers,24,150);P(s,pipeV,52,24-2)
    if state==1:
        for k in range(10):
            pass
        P(s,holo(),112,80)
        for k,x in enumerate(range(106,134,3)):s.putpixel((x,125-(k%3)),(144,232,248,255))
    return s
R={'hall':hall,**{f'study{k}':study(k) for k in range(5)},'lab0':lab(0),'lab1':lab(1),'lab2':lab(2)}
if __name__=='__main__':
    W=Image.new('RGB',(240*3+40,8*16*2+24+192*2+30),(60,20,60));
    W.paste(R['hall'].convert('RGB'),(0,0));W.paste(R['study0'].convert('RGB'),(200,0));W.paste(R['study4'].convert('RGB'),(420,0))
    for i in range(3):W.paste(R[f'lab{i}'].convert('RGB'),(i*250,140))
    W=W.crop((0,0,750,340));W.resize((1500,680),0).save('rooms.png')
