import sys;sys.path.insert(0,'/home/claude/w/q')
import bat,pickle
from bat import *
G='/home/claude/repo/graphics/pokemon/';PAL=PAL.copy();PAL[2]=(40,33,54);PAL[3]=(66,52,86);PAL[4]=(104,88,122);PAL=(PAL//8*8).astype(np.uint8)
SH=rp(G+'omnexion/overworld_shiny.pal');R=pickle.load(open('/home/claude/w/q/walk.pkl','rb'));mi=lambda a:a[:,::-1]
def wp(p,P):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in P))
def sv(p,o):
    im=Image.fromarray(o.astype(np.uint8));im.putpalette([int(v) for c in PAL for v in c]);im.save(p,bits=4)
def on(n,a,by,x):
    o=np.zeros((n,n),np.uint8);h,w=a.shape;assert h<=by and w<=n,(a.shape,n);x=max(0,min(x,n-w));o[by-h:by,x:x+w]=a;return o
glow=lambda a:np.where(a==11,12,a).astype(np.uint8)
def comps(a):l,n=label(a>0,np.ones((3,3)));z=np.bincount(l.ravel());z[0]=0;return l,n,z.argmax()
def breathe(a,cut):      # second battle frame: head and mane lift a pixel, loose pieces float, marks glow
    l,n,m=comps(a);b=np.where(l==m,a,0);o=b.copy();ys=np.where(b>0)[0];c=ys.min()+int((ys.max()-ys.min())*cut);o[:c]=b[1:c+1]
    for j in range(1,n+1):
        if j!=m:q=np.roll(np.where(l==j,a,0),-1,0);o=np.where(q>0,q,o)
    return glow(o)
def icon(k,h,maxw=32):
    b,_,g=bat.SPEC[k];a,mat,t=reduce(b,h,g)
    if a.shape[1]>maxw:a,mat,t=reduce(b,int(h*maxw/a.shape[1]),g)
    cy=np.isin(a,(15,14));nb=sum(np.roll(cy,d,ax).astype(int) for d in(1,-1) for ax in(0,1));a[(a==7)&(nb>=1)&(mat==4)]=15;return rim(tidy(a))
IC={}
for n,k,h in(('nexspark','nf',27),('luminex','lf',30)):IC[n]=icon(k,h)
def wipe(a,x0,y0,x1,y1,also=()):
    q=a[y0:y1,x0:x1];q[np.isin(q,(11,12)+also)]=3
if __name__=='__main__':
    a=IC['nexspark'];wipe(a,0,0,28,27);q=a[9:15,5:11];q[np.isin(q,(5,6,7))]=3;put(a,2,6,[".cb.","c33b","c33b","b33b",".bb."]);put(a,6,10,[".111","1b71","1bc1",".11."]);put(a,11,16,[".b.","c3b","c3b",".b."]);put(a,17,15,[".b.","c3b","c3b",".b."])
    a=IC['luminex'];wipe(a,0,0,9,12);q=a[8:12,4:7];q[np.isin(q,(5,6,7))]=3;put(a,1,5,[".cb","c3b","c3b","bb."]);put(a,4,9,[".11","1cb","111"]);wipe(a,9,14,24,24);put(a,10,17,[".b.","c3b","c3b",".b."]);put(a,17,16,[".b.","c3b","c3b",".b."])
    PR={}
    for s,n,fk,bk,by in((0,'nexspark','nf','nb',59),(1,'luminex','lf','lb',61)):
        d=G+n+'/';f=on(64,np.load(f'/home/claude/w/q/{fk}.npy'),by,(64-np.load(f'/home/claude/w/q/{fk}.npy').shape[1])//2);b0=mi(np.load(f'/home/claude/w/q/{bk}.npy'));b0=b0[:,:64] if b0.shape[1]>64 else b0;b=on(64,b0,64,(64-b0.shape[1])//2)
        f2=breathe(f,.52);sv(d+'anim_front.png',np.concatenate([f,f2]));sv(d+'back.png',b)
        for k,P in(('normal',PAL),('shiny',SH)):wp(d+k+'.pal',P);wp(d+f'overworld_{k}.pal',P)
        Z,by=(32,31) if s==0 else (64,62);F=[]
        for k in('di','ds','ui','us'):a=R[f'{s}{k}'];F.append(on(Z,a,by,Z//2-a.shape[1]//2))
        for k in('li','ls'):a=R[f'{s}{k}'];F.append(on(Z,a,by,Z//2-(16,17)[s]))
        sv(d+'overworld.png',np.concatenate(F,1))
        i=IC[n];I=on(32,i,31,(32-i.shape[1])//2);J=I.copy();t=31-i.shape[0];c=t+int(i.shape[0]*.55);J[max(t-1,0):c]=I[max(t-1,0)+1:c+1];sv(d+'icon.png',np.concatenate([I,J]));PR[n]=(f,f2,b,F,(I,J))
    g=lambda k,x=None:on(64,R['2'+k],62,32-(R['2'+k].shape[1]//2 if x is None else x))
    di,ds,ui,us=(g(k) for k in('di','ds','ui','us'));L=[g(k,22) for k in('li','ls','lt')]
    def hover(a):
        l,n,m=comps(a);o=np.where(l==m,a,0);q=np.roll(np.where((l>0)&(l!=m),a,0),-1,0);return glow(np.where(q>0,q,o))
    F=[di,ds,mi(ds),ui,us,mi(us)]+L+[mi(a) for a in L]+[hover(di),hover(ui),hover(L[0]),mi(hover(L[0]))]
    sv(G+'omnexion/overworld.png',np.concatenate(F,1));wp(G+'omnexion/overworld_normal.pal',PAL)
    W=Image.new('RGB',(1500,1010),(120,176,120))
    def pt(a,x,y,z,P=PAL):W.paste(Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0),(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0))
    for r,n in enumerate(PR):
        f,f2,b,FF,I=PR[n]
        for i,(a,P) in enumerate(((f,PAL),(f2,PAL),(b,PAL),(f,SH))):pt(a,i*250,r*250,4,P)
        for i,a in enumerate(I):pt(a,1020+i*230,r*250,6)
    for i,a in enumerate(F):pt(a,(i%8)*187,540+(i//8)*200,3)
    W.save('/tmp/fr/in2.png')
