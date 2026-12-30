import sys;sys.path.insert(0,'/home/claude/w/g');sys.path.insert(0,'/home/claude/w/h')
from inst import *
D=pickle.load(open('/home/claude/w/n/r.pkl','rb'))
def fixp(P):P=np.array(P).copy();P[1]=(16,12,24);P[2]=(40,30,56);P[3]=(68,54,86);P=np.minimum(np.round(P/8.)*8,248).astype(np.uint8);P[0]=(120,176,120);return P
def soles(a):
    a=a.copy();H=len(a)
    for _ in range(2):
        p=np.pad(a,1);t=(p[:-2,1:-1]==0)|(p[2:,1:-1]==0)|(p[1:-1,:-2]==0)|(p[1:-1,2:]==0);k=(a>0)&t&~np.isin(a,(1,2,3,13,14,15,6,7));k[:H-7]=False
        if not k.any():break
        a[k]=0
    l,n=label(a>0,np.ones((3,3)));z=np.bincount(l.ravel());a[np.isin(l,[j for j in range(1,n+1) if z[j]<5])]=0;ys=np.where((a>0).any(1))[0];return a[:ys.max()+1]
def sway(a,f):t=np.where((a>0).any(1))[0];c=t[0]+int((t[-1]-t[0])*f);o=a.copy();o[:c]=a[1:c+1];return o
def put(a,x,top):
    o=np.zeros((64,64),np.uint8);h,w=a.shape;x=max(0,min(x,64-w));top=min(top,63-h);o[top:top+h,x:x+w]=a;return o
def follow(ref,a,top,dy=0):      # line a step frame up with the head of its idle frame
    best=None;h,w=a.shape;H=int(h*.45)
    for x in range(8,64-w-4):
        o=put(a,x,top);e=((o[top:top+H]!=ref[top:top+H]).sum(),x)
        if best is None or e<best:best=e
    return put(a,best[1],top-dy)
def cx(a):l=np.where(a[-5:]>0)[1];return int(round((l.min()+l.max()+1)/2))
W=Image.new('RGB',(1560,1650),(120,176,120))
def pt(a,x,y,z,P):P=np.array(P).astype(np.uint8);W.paste(Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0),(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0))
I,IP=D['I'];IP=fixp(IP);IS=shiny(IP)
for s,(k,n) in enumerate((('n','nexspark'),('l','luminex'),('o','omnexion'))):
    d=G+n+'/';(F,Q),P=D[k+'B'];q,OP=D[k+'O'];P,OP=fixp(P),fixp(OP);q=[a if s==0 else soles(a) for a in q]
    if s:
        for i in(2,3):
            a=q[i];sm=binary_dilation((a>=9)&(a<=12));q[i]=np.where((a==8)&~sm,3,a).astype(np.uint8)
    f=on(64,F,(60,62,63)[s],(64-F.shape[1])//2);b=on(64,Q,(60,64,64)[s],(64-Q.shape[1])//2);f2=np.roll(f,-1,0) if s==0 else sway(f,.55)
    base=(59,62,62)[s];V=[]
    for i in(0,2,4,6):
        a,c=q[i],q[i+1];x=32-(a.shape[1]//2 if s==0 or i<4 else cx(a));t=base-a.shape[0];A=put(a,x,t);V.append((A,follow(A,c,t,2 if s==0 else 0)))
    if s<2:L=[z for v in V[:3] for z in v]
    else:
        L=[]
        for j,(A,C) in enumerate(V):L+=[A,C,follow(A,mi(q[j*2+1]),base-A[(A>0).any(1)].shape[0]) if j<2 else C]
        L+=[sway(V[j][0],.5) for j in range(4)]
    i0=on(32,I[s*2],31,(32-I[s*2].shape[1])//2);i1=np.roll(i0,-1,0) if not (i0[0]>0).any() else sway(i0,.6)
    S1,OS=shiny(P),shiny(OP);sv(d+'anim_front.png',np.concatenate([f,f2]),P);sv(d+'back.png',b,P);wp(d+'normal.pal',P);wp(d+'shiny.pal',S1);wp(d+'overworld_normal.pal',OP);wp(d+'overworld_shiny.pal',OS);sv(d+'overworld.png',np.concatenate(L,1),OP);sv(d+'icon.png',np.concatenate([i0,i1]),IP)
    for i,(a,p) in enumerate(((f,P),(f2,P),(b,P),(f,S1))):pt(a,i*250,s*262,4,p)
    for i,a in enumerate((i0,i1)):pt(a,1020+i*130,s*262+60,4,IP)
    pt(L[0],1290,s*262,4,OS)
    for i,a in enumerate(L):pt(a,(i%8)*194,800+s*195+(i//8)*200,3,OP)
wp(G+'icon_palettes/pal6.pal',IP);wp(G+'icon_palettes/omnexion_shiny.pal',IS);W.save('/tmp/fr/n4.png')
