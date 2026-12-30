import sys;sys.path.insert(0,'/home/claude/w/h')
from make import *
import colorsys
R,B=pickle.load(open('/home/claude/w/h/all.pkl','rb'));G='/home/claude/repo/graphics/pokemon/';mi=lambda a:a[:,::-1]
def shiny(P):
    o=[tuple(int(v) for v in P[0])]
    for c in P[1:]:
        r,g,b=[v/255 for v in c];h,l,s=colorsys.rgb_to_hls(r,g,b)
        if s>.4 and .06<h<.20:h=.52;l=min(.9,l*1.08)                     # gold rings turn ice blue
        elif s>.38 and .68<h<.95 and l>.12 and max(c)>70:h=(h+.17)%1;s=min(1,s*1.05)   # violet galaxy turns crimson rose
        elif l<.5:s*=.5
        o.append(tuple(min(248,int(round(v*255/8))*8) for v in colorsys.hls_to_rgb(h,l,s)))
    return np.array(o,np.uint8)
def wp(p,P):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in P))
def sv(p,o,P):
    im=Image.fromarray(o.astype(np.uint8));im.putpalette([int(v) for c in P for v in c]);im.save(p,bits=4)
def on(n,a,by,x):
    o=np.zeros((n,n),np.uint8);h,w=a.shape;assert h<=by and w<=n,(a.shape,n);x=max(0,min(x,n-w));o[by-h:by,x:x+w]=a;return o
def comps(a):l,n=label(a>0,np.ones((3,3)));z=np.bincount(l.ravel());z[0]=0;return l,n,z.argmax()
def floaty(a,cut=0):
    l,n,m=comps(a);b=np.where(l==m,a,0);o=b.copy()
    if cut:ys=np.where(b>0)[0];c=ys.min()+int((ys.max()-ys.min())*cut);o[:c]=b[1:c+1]
    q=np.roll(np.where((l>0)&(l!=m),a,0),-1,0);return np.where(q>0,q,o).astype(np.uint8)
def feet(a):xs=np.where(a[-4:]>0)[1];return xs.min(),xs.max()
def lift(a,side,n=9,up=2):
    H,W=a.shape;x0,x1=feet(a);c=(x0+x1)//2;x0,x1=(max(x0-1,0),c+1) if side==0 else (c+1,min(x1+2,W));b=a.copy();q=a[H-n:,x0:x1].copy();t=np.zeros_like(q);t[:n-up]=q[up:];t[0]=np.where(q[0]>0,q[0],t[0]);b[H-n:,x0:x1]=t;return b
ANCH={};
def seat(s,k,a,x=None):return on(64,a,62 if s else 60,32-(sum(feet(R[f'{s}{k}']))//2 if x is None else x))
PR=[]
for s,n,bk in((0,'nexspark','n'),(1,'luminex','l'),(2,'omnexion','o')):
    d=G+n+'/';F,Q,P=B[bk];Q=mi(Q) if bk=='l' else Q;f=on(64,F,(60,62,63)[s],(64-F.shape[1])//2);b=on(64,Q,64 if s else 60,(64-Q.shape[1])//2);f2=floaty(f,(.45,.5,.45)[s])
    if s==0:f2=np.roll(f,-1,0)
    S1=shiny(P);sv(d+'anim_front.png',np.concatenate([f,f2]),P);sv(d+'back.png',b,P);wp(d+'normal.pal',P);wp(d+'shiny.pal',S1);OP=R[f'P{s}'];OS=shiny(OP);wp(d+'overworld_normal.pal',OP);wp(d+'overworld_shiny.pal',OS);g=lambda k:R[f'{s}{k}']
    if s==0:
        L=[]
        for k in('d','u','l'):a=seat(0,k+'i',g(k+'i'));L+=[a,np.roll(seat(0,k+'i',g(k+'s'),sum(feet(g(k+'s')))//2),-2,0)]
    elif s==1:L=[x for k in('d','u','l') for x in(seat(1,k+'i',g(k+'i')),seat(1,k+'i',lift(g(k+'i'),0,8,2)))]
    else:
        D=[seat(2,'di',g('di')),seat(2,'di',lift(g('di'),0)),seat(2,'di',lift(g('di'),1))];U=[seat(2,'ui',g('ui')),seat(2,'ui',lift(g('ui'),0)),seat(2,'ui',lift(g('ui'),1))]
        A=[seat(2,'li',g('li'),20),seat(2,'li',lift(g('li'),0),20),seat(2,'li',lift(g('li'),1),20)];L=D+U+A+[mi(a) for a in A]+[floaty(D[0],.45),floaty(U[0],.45),floaty(A[0],.45),mi(floaty(A[0],.45))]
    sv(d+'overworld.png',np.concatenate(L,1),OP);I,IP=B['icons'];i0,i1=[on(32,a,32 if s==2 else 31,(32-a.shape[1])//2) for a in I[s*2:s*2+2]];sv(d+'icon.png',np.concatenate([i0,i1]),IP);PR.append((f,f2,b,L,(i0,i1),P,S1,OP,OS))
wp(G+'icon_palettes/pal6.pal',IP);wp(G+'icon_palettes/omnexion_shiny.pal',shiny(IP))
if __name__=='__main__':
    W=Image.new('RGB',(1560,1500),(120,176,120))
    def pt(a,x,y,z,P):P=np.array(P).astype(np.uint8);W.paste(Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0),(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0))
    for r,(f,f2,b,L,I,P,S1,OP,OS) in enumerate(PR):
        for i,(a,q) in enumerate(((f,P),(f2,P),(b,P),(f,S1))):pt(a,i*250,r*245,4,q)
        for i in(0,1):pt(I[i],1020+i*130,r*245+30,4,IP)
        pt(L[0],1290,r*245,4,OS)
        if r<2:
            for i,a in enumerate(L):pt(a,i*195+(0),740+r*180,3,OP)
        else:
            for i,a in enumerate(L):pt(a,(i%8)*194,1105+(i//8)*195,3,OP)
    W.save('/tmp/fr/h2.png')
