import sys;sys.path.insert(0,'/home/claude/w/g');sys.path.insert(0,'/home/claude/w/h')
from inst import *
import inst
D=pickle.load(open('/home/claude/w/k/r.pkl','rb'));_s=inst.shiny
def shiny(P):
    o=_s(P);
    for i,c in enumerate(P):
        h,l,s=colorsys.rgb_to_hls(*[int(v)/255 for v in c])
        if i and s>.4 and .5<h<.68 and l>.38:o[i]=(248,144,112) if l<.62 else (255,208,168)
    return o
def rng(a,x0,x1,n=9,up=2):
    H=a.shape[0];b=a.copy();q=a[H-n:,x0:x1].copy();t=np.zeros_like(q);t[:n-up]=q[up:];t[0]=np.where(q[0]>0,q[0],t[0]);b[H-n:,x0:x1]=t;return b
def eye(a,pts):
    a=a.copy()
    for y,x,v in pts:a[y,x]=v
    return a
def sway(a,c):o=a.copy();o[:c]=a[1:c+1];return o
import json;EY=json.load(open('/home/claude/w/k/eyes.json'))
PR=[]
def put(d,F,Q,P,by,bb,cutf,L,OP,ic):
    f=on(64,F,by,(64-F.shape[1])//2);b=on(64,Q,bb,(64-Q.shape[1])//2);t=np.where((f>0).any(1))[0][0];f2=sway(f,t+int((64-t)*cutf));d=G+d+'/'
    sv(d+'anim_front.png',np.concatenate([f,f2]),P);sv(d+'back.png',b,P);wp(d+'normal.pal',P);wp(d+'shiny.pal',shiny(P));wp(d+'overworld_normal.pal',OP);wp(d+'overworld_shiny.pal',shiny(OP))
    sv(d+'overworld.png',np.concatenate(L,1),OP);i0,i1=ic;sv(d+'icon.png',np.concatenate([i0,i1]),IP2);PR.append((f,f2,b,L,ic,P,shiny(P),OP,shiny(OP)))
I,IP2=D['I'];i32=lambda a,b:on(32,a,b,(32-a.shape[1])//2)
def seatx(a,c,by=62):return on(64,a,by,32-c)
# Luminex
(F,Q),P=D['lB'];q,OP=D['lO'];L=[]
for a in q:
    c=sum(feet(a))//2;L+=[seatx(a,c),seatx(lift(a,0,8,2),c)]
li=i32(I[2],31);put('luminex',F,mi(Q),P,62,64,.5,L,OP,(li,sway(li,18)))
# Omnexion
(F,Q),P=D['oB'];(d,u,l),OP=D['oO'];P=np.array(P).copy();OP=np.array(OP).copy()
F,Q,d,u,l=[np.where(a==5,15,a).astype(np.uint8) for a in(F,Q,d,u,l)];P[5]=OP[5]=(248,240,248)

def rim(a):
    p=np.pad(a>0,1);e=(a>0)&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]);b=a.copy();b[e&np.isin(a,(1,2,3))]=8;return b
F,Q=rim(F),rim(Q);P[2]=(48,40,72);P[3]=(80,64,112);P[4]=(144,112,152);P[8]=(104,56,168)
F=eye(F,EY['F']);d=eye(d,EY['d']);l=eye(l,EY['l'])
A=[seatx(d,EY['dc']),seatx(rng(d,12,20),EY['dc']),seatx(rng(d,31,39),EY['dc'])];U=[seatx(u,EY['uc']),seatx(rng(u,11,19),EY['uc']),seatx(rng(u,26,34),EY['uc'])]
S=[seatx(l,EY['lc']),seatx(rng(l,0,9),EY['lc']),seatx(rng(l,9,19),EY['lc'])]
L=A+U+S+[mi(a) for a in S]+[sway(A[0],38),sway(U[0],38),sway(S[0],38),mi(sway(S[0],38))]
oi=i32(I[3],31);put('omnexion',F,Q,P,63,64,.6,L,OP,(oi,np.roll(oi,-1,0)))
for i in(0,1):sv(G+'nexspark/icon.png',np.concatenate([i32(I[0],31),i32(I[1],31)]),IP2)
wp(G+'icon_palettes/pal6.pal',IP2);wp(G+'icon_palettes/omnexion_shiny.pal',shiny(IP2))
W=Image.new('RGB',(1560,1200),(120,176,120))
def pt(a,x,y,z,P):P=np.array(P).astype(np.uint8);W.paste(Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0),(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0))
for r,(f,f2,b,L,ic,P,S1,OP,OS) in enumerate(PR):
    for i,(a,q) in enumerate(((f,P),(f2,P),(b,P),(f,S1))):pt(a,i*260,r*265,4,q)
    for i in(0,1):pt(ic[i],1050+i*130,r*265+30,4,IP2)
    pt(L[0],1300,r*265,4,OS)
    for i,a in enumerate(L):pt(a,(i%8)*194,540+r*200+(i//8)*200,3,OP)
W.save('/tmp/fr/k4.png')
