import sys,importlib.util as iu,math
sp=iu.spec_from_file_location('clib','/home/claude/w/cos/lib.py');C=iu.module_from_spec(sp);sys.modules['lib']=C;sp.loader.exec_module(C)
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import label,binary_dilation,distance_transform_edt as edt
S=np.array(Image.open('/mnt/user-data/uploads/d8b50402-image.jpg').convert('RGB')).astype(float);C.SRC['n']=S
rp=lambda p:np.array([list(map(int,l.split())) for l in open(p).read().replace('\r','').split('\n')[3:19]],np.uint8)
PAL=rp('/tmp/oo/overworld_normal.pal');LP=C.lab(PAL.astype(float))
# what the sheet's own colours should become in the game palette, per material
REF={'body':[((36,25,46),1),((52,41,65),2),((74,59,90),3),((93,76,112),4),((118,98,140),4)],
 'silver':[((44,34,56),1),((120,102,140),4),((165,148,182),5),((205,190,216),6),((236,228,242),7)],
 'gal':[((22,18,44),1),((34,28,82),13),((46,44,120),13),((50,84,170),14),((90,180,230),15),((210,235,250),7),((70,40,120),8),((104,64,160),9)],
 'pink':[((60,30,60),2),((150,30,110),11),((236,70,170),11),((250,150,215),12),((255,235,250),7)],
 'cyan':[((30,90,130),14),((70,200,225),15),((150,235,245),15),((225,252,252),7)]}
RL={k:(C.lab(np.array([c for c,_ in v],float)),np.array([i for _,i in v])) for k,v in REF.items()}
def mats(c,m,gal,):   # material of each source pixel
    r,g,b=c[...,0],c[...,1],c[...,2];mx=c.max(2);mn=c.min(2);M=np.zeros(m.shape,int)   # 0 body 1 silver 2 galaxy 3 pink 4 cyan
    M[(mn>112)&(mx-mn<60)]=1;M[(r>150)&(r-g>55)]=3;M[(g>125)&(b>140)&(r<150)&(b-r>50)]=4;
    l,n=label(M==1);z=np.bincount(l.ravel());big=np.isin(l,np.where(z>60)[0])&(M==1);M[gal&~big]=2;return M
def poly(shape,P,x0,y0):
    im=Image.new('L',(shape[1],shape[0]));ImageDraw.Draw(im).polygon([(x-x0,y-y0) for x,y in P],fill=1);return np.array(im)>0
def reduce(box,h,gals,flip=False):
    X0,Y0,X1,Y1=box;c0=S[Y0:Y1,X0:X1];c,m=C.cut('n',box)
    # offset of the crop
    w=(c0.min(2)>243);
    H,W=m.shape
    for oy in range(c0.shape[0]-H+1):
        for ox in range(c0.shape[1]-W+1):
            if (c0[oy,ox:ox+W:7]==c[0,::7]).all() and (c0[oy:oy+H:9,ox]==c[::9,0]).all():break
        else:continue
        break
    x0,y0=X0+ox,Y0+oy
    gm=np.zeros(m.shape,bool)
    for P in gals:gm|=poly(m.shape,P,x0,y0)
    M=mats(c,m,gm);s=h/H;w=int(round(W*s));sx=w/W;L=C.lab(c);r=np.zeros((h,w),np.uint8);KEY=('body','silver','gal','pink','cyan');mat=np.zeros((h,w),int)-1
    ln=(c.max(2)<62)&m
    for y in range(h):
        ya=np.arange(int(y/s),min(H,int(np.ceil((y+1)/s-1e-9))));wy=np.minimum(ya+1,(y+1)/s)-np.maximum(ya,y/s)
        for x in range(w):
            xa=np.arange(int(x/sx),min(W,int(np.ceil((x+1)/sx-1e-9))));wx=np.minimum(xa+1,(x+1)/sx)-np.maximum(xa,x/sx);k=np.outer(wy,wx);ix=np.ix_(ya,xa);f=m[ix]
            if (k*f).sum()<.5*k.sum():continue
            k=k*f;v=np.array([k[M[ix]==i].sum() for i in range(5)])*np.array([1,1.0,1.05,1.0,1.2]);q=v.argmax();mat[y,x]=q
            kk=k*(M[ix]==q);mean=(L[ix]*kk[...,None]).sum((0,1))/kk.sum();a,b=RL[KEY[q]];i=((a-mean)**2).sum(1).argmin();r[y,x]=b[i]
    # clean line around the outside, coloured lines inside
    p=np.pad(r,1);e=((p[:-2,1:-1]==0)|(p[2:,1:-1]==0)|(p[1:-1,:-2]==0)|(p[1:-1,2:]==0))&(r>0);r[e&(mat!=4)]=1
    return r,mat,(x0,y0,s,sx)
def ring(a,x,y,rx,ry,rot,light=True):
    n=360;c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot));pts=[]
    yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];u=(xx+.5-x)*c+(yy+.5-y)*s;v=-(xx+.5-x)*s+(yy+.5-y)*c;e=np.hypot(u/rx,v/ry);ins=e<=1
    a[(np.hypot(u/(rx+1),v/(ry+1))<=1)&np.isin(a,(11,12,7))]=3
    core=ins.copy();p=np.pad(ins,1);edge=ins&~(p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:])
    a[ins]=2;a[edge]=11;a[edge&((xx+.5-x)+(yy+.5-y)<0)]=12
def put(a,x,y,rows):
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if c!='.':a[y+j,x+i]=int(c,16)
def img(a,z,P=PAL,bg=(150,170,190)):
    P=P.copy();P[0]=bg;return Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0)
SPEC={'nf':((340,150,620,300),46,[[(490,232),(497,195),(515,180),(518,160),(560,155),(550,195),(545,240),(500,245)]]),
 'nb':((805,150,1080,300),46,[[(958,242),(960,205),(985,190),(990,165),(1040,165),(1030,200),(1025,245)]]),
 'lf':((340,305,620,503),56,[[(438,360),(470,338),(500,318),(535,325),(525,350),(505,385),(480,395),(440,385)],[(515,340),(575,340),(575,378),(518,392)]]),
 'lb':((805,305,1080,503),56,[[(875,345),(900,328),(985,322),(1025,335),(1005,378),(960,388),(890,382)],[(990,345),(1050,345),(1050,378),(995,392)]])}
def tidy(a):
    a=a.copy();H,W=a.shape
    for y in range(1,H-1):       # lone light specks on the dark body
        for x in range(1,W-1):
            q=a[y-1:y+2,x-1:x+2]
            if a[y,x] in(5,6,7) and np.isin(q,(5,6,7)).sum()<=2 and np.isin(q,(2,3,4)).sum()>=3:a[y,x]=3
            if a[y,x] and (q>0).sum()<=2:a[y,x]=0
    l,n=label(a>0,np.ones((3,3)))
    for j in range(1,n+1):
        m=l==j
        if m.sum()<14 and (a[m]==1).mean()>.8:a[m]=0
    return a
def rim(a,gx=0):              # the galaxy glows at its upper edge, like Omnexion's
    o=a.copy();g=np.isin(a,(13,8));l,n=label(np.isin(a,(8,9,13,14,15,7))&True,np.ones((3,3)))
    up=np.roll(a,1,0);lf=np.roll(a,1,1);m=g&((up==1)|(lf==1));o[m]=9;m2=np.isin(a,(13,8,9))&(up==1);o[m2]=10
    return o
def toes(a):
    o=a.copy();H,W=a.shape
    for y in range(int(H*.75),H-1):
        x=0
        while x<W:
            if a[y,x] in(5,6,7) and a[y+1,x]==1 and a[y,x-1]==1:
                e=x
                while e<W and a[y,e] in(5,6,7):e+=1
                w=e-x
                if w>=4:
                    for t in((x+w//3,x+(2*w)//3) if w>=5 else (x+w//2,)):o[y,t]=4;o[y-1,t]=5 if o[y-1,t] in(5,6,7) else o[y-1,t]
                x=e
            x+=1
    return o
TL=["...cc.","..c33b",".c333b",".c333b","c333b.","c333b.","b33b..",".bb..."]
UP=["..cc..",".c33b.","c3333b","c3333b","c3333b",".b33b.","..bb.."]
UPL=["..cc..",".c33b.","c3333b","c3333b","c3333b","c3333b",".b33b.","..bb.."]
TR=["..cc..",".c33b.",".c333b","c3333b","c3333b",".c333b",".b33b.","..bb.."]
NAR=["..cc.",".c33b","c333b","c333b","c333b","b333b","b33b.",".bb.."]
def ringp(a,x,y,P):
    h,w=len(P),len(P[0]);q=a[max(y-2,0):y+h+2,max(x-2,0):x+w+2];q[np.isin(q,(11,12))]=3;put(a,x,y,P)
def final(k):
    a,mat,t=reduce(*SPEC[k]);cy=np.isin(a,(15,14));nb=sum(np.roll(cy,d,ax).astype(int) for d in(1,-1) for ax in(0,1));w=(a==7)&(nb>=1)&(mat==4);a[w]=15
    a=toes(rim(tidy(a)))
    if k=='nf':
        ringp(a,4,11,TL);ringp(a,19,28,UP);ringp(a,29,26,TR);a[25:31,34:37][np.isin(a[25:31,34:37],(8,9,13))]=3
        q=a[17:25,10:18];q[np.isin(q,(5,6,7,9,10,11,12))]=3
        put(a,11,18,["..1111.",".1bbb11","1bb1c1.","1b71c1.","1cc1c1.",".1ccc1.","..111.."]);put(a,1,19,["11","b1","c1","c1","b."]);put(a,5,25,["1..1",".11."])
    if k=='lf':
        ringp(a,2,11,TL);ringp(a,20,32,UPL);ringp(a,34,31,TR)
        q=a[17:23,7:13];q[np.isin(q,(5,6,7,11,12))]=3
        put(a,8,17,["...11","..1b1",".1c71","1cbb1",".111."])
    if k=='lb':ringp(a,9,32,NAR);ringp(a,26,32,UPL)
    a[a==0]=0;return a
if __name__=='__main__':
    W=Image.new('RGB',(1900,1300),(150,170,190))
    for i,k in enumerate(SPEC):
        r=final(k);W.paste(img(r,14),((i%2)*950,(i//2)*650));np.save(k+'.npy',r)
        d=ImageDraw.Draw(W);ox,oy=(i%2)*950,(i//2)*650
        for j in range(0,r.shape[1],5):d.text((ox+j*14,oy+r.shape[0]*14),str(j),fill=(255,255,0))
        for j in range(0,r.shape[0],5):d.text((ox+r.shape[1]*14,oy+j*14),str(j),fill=(255,255,0))
    W.save('/tmp/fr/b1.png')
