"""Clean the faces by hand and give each throw the same head, so nothing flickers"""
import pickle,numpy as np,conv
from PIL import Image
from scipy import ndimage as nd
O=pickle.load(open('raw.pkl','rb'));ch='.#abcRjklxyz123W'
def main_(g):
    l,n=nd.label(g>0,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;g=np.where(l==s.argmax(),g,0);yy,xx=np.nonzero(g);return g[yy.min():yy.max()+1,xx.min():xx.max()+1]
O=[main_(g) for g in O]
def put(g,y,x,s):
    for i,c in enumerate(s):
        if c!=' ':g[y,x+i]=ch.index(c)
b=O[0]
put(b,18,16,'###b33###');put(b,19,15,'#W##W333W##W#');put(b,20,15,'#Wx#W333W#xW#');put(b,21,15,'233333333332');put(b,23,20,'22');b[18,25]=1;b[44,17]=1
g=O[5];Y=0
# the glasses sit in the row that has the most frame colour
fr=[int(((g[y,17:31]>=9)&(g[y,17:31]<=11)).sum()) for y in range(18,30)];print('frames rows',fr,g.shape)
r=18
put(g,r,18,'#xxxxx2xxxxx');put(g,r+1,18,'#xW#WxxxW#Wx');put(g,r+2,18,'#yW#Wy3yW#Wy');put(g,r+3,18,'#yyyyy3yyyyy');put(g,r+4,18,'##33333333##')
g[16,29]=1
def dump(g,y0,y1,x0,x1):
    for y in range(y0,y1):print('%3d  '%y+''.join(ch[v] for v in g[y,x0:x1]))
f=O[1];put(f,22,24,'#2WW#3###');put(f,23,24,'#2WW#3###');put(f,24,24,'#2WWx3#')
f=O[6];put(f,22,14+8,'########xxxxx##');put(f,23,14+14,'xxWW#Wx#');put(f,24,14+14,'#2xWW#Wx');put(f,25,14+14,'#2xWW#Wx');put(f,26,14+15,'33xxxxx3#')
HEAD={1:(0,30),6:(0,31)}
def match(a,b,rows):                                   # where head a sits in picture b
    best=None;A=a[rows[0]:rows[1]-4]
    for dy in range(-3,4):
        for dx in range(-3,16):
            n=0;t=0
            y,x=np.nonzero(A);Y,X=y+rows[0]+dy,x+dx;ok=(Y>=0)&(Y<b.shape[0])&(X>=0)&(X<b.shape[1]);n=((b[Y[ok],X[ok]]>0)&(np.abs(np.where(b[Y[ok],X[ok]]==1,-9,b[Y[ok],X[ok]])-np.where(A[y[ok],x[ok]]==1,-9,A[y[ok],x[ok]]))<=1)).mean()*ok.mean()
            if best is None or n>best[0]:best=(n,dy,dx)
    return best
for src,ds in((1,(2,3,4)),(6,(7,8,9))):
    a=O[src]
    # the face and fringe: from the ear forward
    x0=15 if src==1 else 20;y0=11 if src==1 else 9;y1=28 if src==1 else 30
    for d in ds:
        n,dy,dx=match(a,O[d],HEAD[src]);print(src,d,n,dy,dx);g=O[d]
        need=x0+0
        w=max(g.shape[1],a.shape[1]+dx);G=np.zeros((g.shape[0],w),int);G[:,:g.shape[1]]=g;top=max(0,-dy)
        S=a[:y1];M=np.zeros_like(S,bool);M[:]=True
        if src==1:M=np.ones_like(S,bool)
        else:M=np.ones_like(S,bool)
        # old head away, new head in; arms (skin or jacket left of the hair) stay
        old=np.zeros_like(G,bool);cut=(y1 if d not in(4,9) else 25 if d==4 else 27)+dy;S=S.copy();S[cut-dy:]=0;lx=20 if src==6 else 0;S[:,:lx]=0;old[:max(0,cut),max(0,dx-1 if src==1 else dx+lx):dx+a.shape[1]-8 if d!=4 and d!=9 else None]=True
        arm=np.zeros_like(old);lb,_=nd.label((G>=12)&(G<=14)|(G==5)|(G==15)|(G>=6)&(G<=8))
        face=np.zeros_like(old);
        keep=np.zeros_like(old)
        for k in range(1,lb.max()+1):
            q=lb==k;xx=np.nonzero(q)[1]
            if q.sum()>6 and (xx.max()<dx+2 or xx.min()>dx+a.shape[1]-6):keep|=q
        keep=nd.binary_dilation(keep,np.ones((3,3)))&((G==1)|keep);G[old&~keep]=0
        ys,xs=np.nonzero(S);Yy,Xx=ys+dy,xs+dx;ok=(Yy>=0)&(Yy<G.shape[0])&(Xx>=0)&(Xx<w)
        for y,x,v in zip(Yy[ok],Xx[ok],S[ys[ok],xs[ok]]):
            if not keep[y,x]:G[y,x]=v
        O[d]=main_(G)
pickle.dump(O,open('fin.pkl','wb'));print([o.shape for o in O])
def show(O,path,s=6):
    W=Image.new('RGB',(5*66*s,2*66*s),tuple(int(v) for v in conv.BG))
    for i,g in enumerate(O):
        pal=np.array(conv.BOY if i<5 else conv.GIRL,np.uint8).copy();pal[0]=conv.BG;im=Image.fromarray(pal[g]).resize((g.shape[1]*s,g.shape[0]*s),0);W.paste(im,(i%5*66*s+6,(i//5+1)*66*s-6-im.height))
    W.save(path)
show(O,'/tmp/fr/h5.png')

R='/home/claude/repo/graphics/trainers/';import sys
AX={1:0,2:0,3:0,4:0}
for k,n,pal in((0,'brendan',conv.BOY),(5,'may',conv.GIRL)):
    f=np.zeros((64,64),np.uint8);g=O[k];h,w=g.shape;y=64-h;x=(64-w)//2+ (2 if k==0 else 0);f[y:y+h,x:x+w]=g
    b=np.zeros((256,64),np.uint8)
    # the body stays on one spot: line the belt up, then keep the arms inside the picture
    c=[]
    for j in range(1,5):
        g=O[k+j];h,w=g.shape;z=np.nonzero(np.isin(g[:14],(2,3,4)))[1];c.append(z.min()+(z.max()-z.min())/2)
    for j in range(1,5):
        g=O[k+j];h,w=g.shape;x=int(round(27-c[j-1]));x=max(0,min(64-w,x));b[(j-1)*64+64-h:(j-1)*64+64,x:x+w]=g;print(n,j,x,w)
    for a,p in((f,'front_pics/'),(b,'back_pics/')):
        i=Image.fromarray(a,'P');i.putpalette([int(v) for q in pal for v in q]);i.save(R+p+n+'.png',bits=4)
    open(R+'palettes/'+n+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in pal))
