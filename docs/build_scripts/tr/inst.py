import sys;sys.path.insert(0,'/home/claude/w/cos');sys.path.insert(1,'/home/claude/w/tr')
import importlib.util as iu
sp=iu.spec_from_file_location('clib','/home/claude/w/cos/lib.py');C=iu.module_from_spec(sp);sys.modules['lib']=C;sp.loader.exec_module(C)
sp=iu.spec_from_file_location('cb','/home/claude/w/cos/b.py');CB=iu.module_from_spec(sp);sp.loader.exec_module(CB)
import numpy as np,pickle,subprocess,os
from PIL import Image
from scipy.ndimage import label
C.SRC['n']=np.array(Image.open('/mnt/user-data/uploads/d8b50402-image.jpg').convert('RGB')).astype(float)
y=C.SRC['n'];r=y[205:235,425:455];m=(r[...,0]>150)&(r[...,2]<r[...,0]-45)&(r[...,1]>70);r[m]=np.stack([r[...,0],r[...,1]*.45,np.minimum(255,r[...,0]*.85)],2)[m]  # the one yellow eye
MP=np.array([0,1,2,3,4,5,6,7,11,11,12,13,14,15,8,10],np.uint8)
def fig(box,h,maxw=63):
    c,m=C.cut('n',box)
    if m.shape[1]*h/m.shape[0]>maxw:h=int(maxw*m.shape[0]/m.shape[1])
    return MP[C.outline(CB.clean(C.reduce(c,m,h)))]
G='/home/claude/repo/graphics/pokemon/';rp=lambda p:[tuple(map(int,l.split())) for l in open(p).read().replace('\r','').split('\n')[3:19]]
R=pickle.load(open('/home/claude/w/tr/s.pkl','rb'))
os.chdir('/home/claude/repo');[open(G+'omnexion/'+f,'wb').write(subprocess.run(['git','show','c2e0874e4:graphics/pokemon/omnexion/'+f],capture_output=True).stdout) for f in('anim_front.png','back.png','icon.png','normal.pal','shiny.pal','overworld_normal.pal','overworld_shiny.pal')]
for f in('icon_palettes/pal6.pal','icon_palettes/omnexion_shiny.pal'):open(G+f,'wb').write(subprocess.run(['git','show','c2e0874e4:graphics/pokemon/'+f],capture_output=True).stdout)
N=rp(G+'omnexion/overworld_normal.pal');SH=rp(G+'omnexion/overworld_shiny.pal')
def wp(p,P):open(p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in P))
def sv(p,o,P=N):
    im=Image.fromarray(o.astype(np.uint8));im.putpalette([v for c in P for v in c]);im.save(p,bits=4)
def seat(a,n,by,ref=None,cx=None):
    h,w=a.shape;x=n//2-(w//2 if cx is None else cx);x=max(0,min(x,n-w));return C.on(n,n,a,by,x)
def glow(a):
    o=a.copy();o[a==11]=12;return o
def sway(a):
    b=a.copy();ys,xs=np.where(a>0);t=ys.min();H=ys.max()-t+1;o=np.zeros_like(a);l,n=label(a>0,np.ones((3,3)));z=np.bincount(l.ravel());z[0]=0;b[l!=z.argmax()]=0
    for y in range(64):o[y]=np.roll(b[y],1 if (y-t)/H<.42 else 0)
    for j in range(1,n+1):
        if j!=z.argmax():q=np.roll(np.where(l==j,a,0),-2,0);o=np.where(q>0,q,o)
    return glow(o)
def put_(a,x,y,rows,wipe=2,to=3):
    h,w=len(rows),len(rows[0]);q=a[max(y-wipe,0):y+h+wipe,max(x-wipe,0):x+w+wipe];q[np.isin(q,(11,12))]=to
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if c!='.':a[y+j,x+i]=int(c,16)
BR=[".cbb.","c333b","c333b","c333b","b333b","b333b",".bbb."];SR=[".cbb.","c333b","c333b","b333b","b333b",".bbb."];EYE=["...11",".11b1","1b7b1",".cbb."];FAR=["1.","b1","cb"];GEM=["..1..",".1b1.","1c7b1","1b7b1",".1b1.","..1.."];R4=[".cb.","c33b","b33b",".bb."];IE=["11","7b"];DOT=[".b.","c3b","c3b",".b."]
def nebula(a):
    from scipy.ndimage import shift
    o=a.copy();m=np.isin(a,(8,9,10,13,14,15));l,n=label(m,np.ones((3,3)))
    for j in range(1,n+1):
        k=l==j
        if k.sum()<12:continue
        # the planet's ring stays blue
        lit=(np.roll(~k,1,0)|np.roll(~k,1,1))&k;lit2=(np.roll(~k,2,0)|np.roll(~k,2,1))&k;d=np.isin(a,(13,8))
        o[lit2&d]=9;o[lit&d]=10
    return o
def faces(s,f,b,i):
    f=nebula(f);b=nebula(b);i=i.copy();u=(i==13)&((np.roll(i,1,0)<2)|(np.roll(i,1,1)<2));i[u]=9
    if s==0:
        put_(f,13,26,BR);put_(f,10,34,FAR,1);put_(f,18,33,EYE,1);put_(f,27,42,SR);put_(f,37,40,SR);put_(i,4,12,R4,1);put_(i,8,16,IE,1);put_(i,13,21,DOT,1);put_(i,19,20,DOT,1)
    else:
        put_(f,5,20,BR);put_(f,9,25,EYE,1);put_(f,20,39,BR);put_(f,35,38,BR);put_(f,10,37,GEM,2,6);put_(b,33,42,BR);put_(b,49,42,BR);put_(i,1,9,R4,1);put_(i,5,12,IE,1);put_(i,12,17,DOT,1);put_(i,18,17,DOT,1)
    return f,b,i
mi=lambda a:a[:,::-1];PR={}
for s,n in((0,'nexspark'),(1,'luminex')):
    d=G+n+'/';os.makedirs(d,exist_ok=True)
    f=C.on(64,64,fig([(340,150,620,300),(340,305,620,503)][s],(42,52)[s]),(58,61)[s]);b=C.on(64,64,mi(fig([(805,150,1080,300),(805,305,1080,503)][s],(42,53)[s])),64)
    i0=fig([(340,150,620,300),(340,305,620,503)][s],(24,29)[s],32);I0=C.on(32,32,i0,31);f,b,I0=faces(s,f,b,I0)
    sv(d+'anim_front.png',np.concatenate([f,sway(f)]));sv(d+'back.png',b)
    for k,P in(('normal',N),('shiny',SH)):wp(d+k+'.pal',P);wp(d+f'overworld_{k}.pal',P)
    Z=32 if s==0 else 64;by=31 if s==0 else 48+0
    by=31 if s==0 else 62;F=[]
    for k in('di','ds','ui','us'):a=R[f'{s}{k}'];F.append(seat(a,Z,by))
    for k in('li','ls'):a=R[f'{s}{k}'];F.append(seat(a,Z,by,cx=(16,17)[s]))
    sv(d+'overworld.png',np.concatenate(F,1))
    I=[I0];w=I[0].copy();yy=31-i0.shape[0]+int(i0.shape[0]*.62);w[1:yy+1]=I[0][0:yy];I.append(w);sv(d+'icon.png',np.concatenate(I))
    subprocess.run(['cp',G+'nexling/footprint.png' if os.path.exists(G+'nexling/footprint.png') else G+'omnexion/footprint.png',d+'footprint.png']);PR[n]=(f,sway(f),b,F,I)
g=lambda k:R['2'+k];cl=20
di,ds,ui,us=(seat(g(k),64,62) for k in('di','ds','ui','us'));L=[seat(g(k),64,62,cx=22) for k in('li','ls','lt')]
def hover(a):    # idle: the crystal and its ring float, his marks light up
    o=glow(a);l,n=label(a>0,np.ones((3,3)));z=np.bincount(l.ravel());z[0]=0
    for j in range(1,n+1):
        if j!=z.argmax():m=l==j;o[m]=0
    for j in range(1,n+1):
        if j!=z.argmax():q=np.roll(np.where(l==j,a,0),-1,0);o=np.where(q>0,q,o)
    return o
F=[di,ds,mi(ds),ui,us,mi(us)]+L+[mi(a) for a in L]+[hover(di),hover(ui),hover(L[0]),mi(hover(L[0]))]
sv(G+'omnexion/overworld.png',np.concatenate(F,1));PR['omnexion']=F
W=Image.new('RGB',(1700,1150),(120,176,120))
def put(a,P,x,y,z):P=np.array(P,np.uint8);W.paste(Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0),(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0))
for r,n in enumerate(('nexspark','luminex')):
    f,h,b,FF,I=PR[n]
    for i,(a,P) in enumerate(((f,N),(h,N),(b,N),(f,SH))):put(a,P,i*260,r*270,4)
    for i,a in enumerate(I):put(a,N,1060+i*140,r*270,4)
    for i,a in enumerate(FF):put(a,N,1060+i*(100 if r==0 else 105),r*270+(150 if r==0 else 120),3 if r==0 else 2)
for i,a in enumerate(F):put(a,N,(i%8)*200,560+(i//8)*200,3)
o=np.array(Image.open(G+'omnexion/anim_front.png'))[:64]&15;put(o,rp(G+'omnexion/normal.pal'),0,950,3);o=np.array(Image.open(G+'omnexion/back.png'))&15;put(o,rp(G+'omnexion/normal.pal'),200,950,3)
W.save('/tmp/fr/in.png')
for n in('nexspark','luminex'):f,_,b=PR[n][:3];ys=np.where(f>0)[0];print(n,ys.min(),ys.max(),np.where(b>0)[0].min())
