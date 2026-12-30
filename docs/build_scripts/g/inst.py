import re
src=open('/home/claude/w/f/inst.py').read();pre=src[:src.index("PR={}\nfor s,n")]
pre=pre.replace('s>.28 and (h>.82','s>.42 and (h>.82').replace('s>.30 and .60<=h<=.80','s>.42 and .60<=h<=.80').replace('elif l<.45:','elif l<.52:')
exec(pre.replace("B=pickle.load(open('battle.pkl','rb'));R=pickle.load(open('ow.pkl','rb'));","").replace("rp=lambda","rp=lambda",1))
import sys;sys.path.insert(0,'/home/claude/w/g')
from make import *
R,B=pickle.load(open('/home/claude/w/g/all.pkl','rb'))
BT.S=np.array(Image.open('/mnt/user-data/uploads/3f8af646-image.jpg').convert('RGB')).astype(float)
R['0ds']=lift(R['0di'],0,7,2)
def clean(a):
    a=a.copy();l,n=label(a>0,np.ones((3,3)));z=np.bincount(l.ravel())
    for j in range(1,n+1):
        if z[j]<4:a[l==j]=0
    for y in range(a.shape[0]):
        for x in range(a.shape[1]):
            if a[y,x] and (a[max(y-1,0):y+2,max(x-1,0):x+2]>0).sum()<=2:a[y,x]=0
    return a
for k in list(R):
    if k[0]!='P':R[k]=clean(R[k])
def loosen(a):l,n=label(a>0,np.ones((3,3)));z=np.bincount(l.ravel());z[0]=0;return (l>0)&(l!=z.argmax())
# one halo for both side frames
a,b=R['2li'].copy(),R['2ls'];mb=loosen(b);ma=loosen(a);yb,xb=np.where(mb);print('halo',ma.sum(),mb.sum())
x0=xb.min()-1;y1=yb.max()+1;box=np.zeros(a.shape,bool);box[:y1+1,x0:]=True;l,n=label((a>0)&box,np.ones((3,3)));a[ma]=0
a[(a>0)&box&(np.indices(a.shape)[0]<=y1-1)&(np.indices(a.shape)[1]>=x0)&(np.indices(a.shape)[1]<=xb.max())&(np.indices(a.shape)[0]<yb.max())]=0
for y,x in zip(yb,xb):
    if y<a.shape[0] and x<a.shape[1]:a[y,x]=b[y,x]
R['2li']=a
PR={};Z,y=64,62
for s,n,by,box_,ih in((0,'nexspark',60,(385,150,560,300),28),(1,'luminex',62,(370,308,595,503),30)):
    F,Q,P=B[n];d=G+n+'/'
    if s==0:F=F.copy();q=F[21:27,12:18];q[(q==8)|(q==5)|(q==7)]=15;F[22:26,15]=1;F[22,13]=8;F[21:26,18]=np.where(F[21:26,18]==5,1,F[21:26,18])
    f=on(64,F,by,(64-F.shape[1])//2);b=on(64,mi(Q),64,(64-Q.shape[1])//2);f2=floaty(f,.5);SP_=shiny(P)
    sv(d+'anim_front.png',np.concatenate([f,f2]),P);sv(d+'back.png',b,P);wp(d+'normal.pal',P);wp(d+'shiny.pal',SP_)
    OP=R[f'P{s}'];OS=shiny(OP);wp(d+'overworld_normal.pal',OP);wp(d+'overworld_shiny.pal',OS)
    def ft(a):xs=np.where(a[-3:]>0)[1];return int(round((xs.min()+xs.max())/2))
    L=[on(Z,R[f'{s}{k}'],y,Z//2-ft(R[f'{s}{"di" if k=="ds" else "ui" if k=="us" else k}'])) for k in('di','ds','ui','us','li','ls')]
    sv(d+'overworld.png',np.concatenate(L,1),OP)
    c,m=cut(box_);h=ih;w=int(round(m.shape[1]*h/m.shape[0]))
    if w>32:w=32;h=int(round(m.shape[0]*32/m.shape[1]))
    o,al=resize(c,m,h,w,.8);rgb,mm=fin(vivid(o,1.15,1.08),al);IP=rp(G+'icon_palettes/pal6.pal')[1:];i=np.zeros(mm.shape,np.uint8);v=rgb[mm];q=1+((lab(v)[:,None]-lab(IP)[None])**2).sum(2).argmin(1);rg=v[:,0]-v[:,1];w_=(rg>28)&(rg<118)&(v.mean(1)<150);q[w_]=3;q[(v[:,0]>170)&(v[:,2]<v[:,0]-45)&(v[:,1]>120)]=12;i[mm]=q
    I=on(32,i,31,(32-i.shape[1])//2);J=I.copy();t=31-i.shape[0];c=t+int(i.shape[0]*.55);J[max(t-1,0):c]=I[max(t-1,0)+1:c+1];sv(d+'icon.png',np.concatenate([I,J]),rp(G+'icon_palettes/pal6.pal'));PR[n]=(f,f2,b,L,(I,J),P,SP_,OP,OS)
OP=R['P2'];OS=shiny(OP);ft=lambda a:int(round((np.where(a[-3:]>0)[1].min()+np.where(a[-3:]>0)[1].max())/2))
g=lambda k,x:on(64,R['2'+k],62,32-x)
di,ds=g('di',ft(R['2di'])),g('ds',ft(R['2di']));ui,us=g('ui',ft(R['2ui'])),g('us',ft(R['2ui']));us2=g('ui',ft(R['2ui']));us2=on(64,clean(lift(R['2ui'],1)),62,32-ft(R['2ui']))
li,ls=g('li',20),g('ls',20);ds2=di.copy()
# second front step: the same feet, swapped
h=11;c=32;q=ds[62-h:62,c-14:c+14][:,::-1];ds2=di.copy();ds2[62-h:62]=0;ds2[62-h:62,c-14:c+14]=q
F=[di,ds,ds2,ui,us,us2,li,ls,ls,mi(li),mi(ls),mi(ls),floaty(di,.4),floaty(ui,.35),floaty(li),mi(floaty(li))]
sv(G+'omnexion/overworld.png',np.concatenate(F,1),OP);wp(G+'omnexion/overworld_normal.pal',OP);wp(G+'omnexion/overworld_shiny.pal',OS)
W=Image.new('RGB',(1560,1430),(120,176,120))
def pt(a,x,y,z,P):P=np.array(P).astype(np.uint8);W.paste(Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0),(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0))
for r,n in enumerate(PR):
    f,f2,b,L,I,P,S_,OPp,OSs=PR[n]
    for i,(a,q) in enumerate(((f,P),(f2,P),(b,P),(f,S_))):pt(a,i*260,r*260,4,q)
    pt(I[0],1050,r*260+30,6,rp(G+'icon_palettes/pal6.pal'));pt(L[4],1270,r*260,4,OSs)
    for i,a in enumerate(L):pt(a,i*250,540+r*220,4,OPp)
for i,a in enumerate(F):pt(a,(i%8)*194,990+(i//8)*200,3,OP if i<15 else OS)
W.save('/tmp/fr/in4.png')
