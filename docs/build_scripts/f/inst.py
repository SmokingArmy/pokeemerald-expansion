import sys;sys.path.insert(0,'/home/claude/w/f')
from battle import *
import pickle,colorsys
B=pickle.load(open('battle.pkl','rb'));R=pickle.load(open('ow.pkl','rb'));G='/home/claude/repo/graphics/pokemon/';mi=lambda a:a[:,::-1]
rp=lambda p:np.array([list(map(int,l.split())) for l in open(p).read().replace('\r','').split('\n')[3:19]],float)
def shiny(P):
    o=[tuple(int(v) for v in P[0])]
    for c in P[1:]:
        r,g,b=[v/255 for v in c];h,l,s=colorsys.rgb_to_hls(r,g,b)
        if s>.28 and (h>.82 or h<.02) and l>.3:h,s=.12,min(1,s*1.15)            # pink marks turn gold
        elif s>.30 and .42<h<.60:h,s,l=.14,.95,min(.86,l*1.15)                    # ice blue turns pale gold
        elif s>.30 and .60<=h<=.80 and l>.23:h,s=.09,min(1,s*1.2)                           # galaxy turns amber
        elif .08<h<.17 and s>.4:h,s,l=.90,.8,.6                                    # the odd eye swaps too
        elif l<.45:h,s,l=.72,s*.45,l*.82                                           # darker armour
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
def icon(b,h):
    c,m=cut(b);w=int(round(m.shape[1]*h/m.shape[0]))
    if w>32:w=32;h=int(round(m.shape[0]*32/m.shape[1]))
    rgb,al=area(c,m,h,w);rgb,mm,e=line(sharpen(rgb,al,1.0),al);P=rp(G+'icon_palettes/pal6.pal')[1:];o=np.zeros(mm.shape,np.uint8);v=rgb[mm];q=1+((lab(v)[:,None]-lab(P)[None])**2).sum(2).argmin(1)
    ye=(v[:,0]>170)&(v[:,2]<v[:,0]-45)&(v[:,1]>120);q[ye]=12;o[mm]=q;return o
PR={}
for s,n,by,box,ih in((0,'nexspark',59,(385,150,560,300),27),(1,'luminex',62,(370,308,595,503),30)):
    F,K,P=B[n];d=G+n+'/'
    if s==0:      # the cat eye: yellow all the way across, with the slit he drew
        F=F.copy();q=F[20:26,12:18];q[q==7]=15;F[21:25,15]=1;F[21,14]=7
    f=on(64,F,by,(64-F.shape[1])//2);b=on(64,mi(K),64,(64-K.shape[1])//2);f2=floaty(f,.5);S=shiny(P)
    sv(d+'anim_front.png',np.concatenate([f,f2]),P);sv(d+'back.png',b,P);wp(d+'normal.pal',P);wp(d+'shiny.pal',S)
    OP=R[f'P{s}'];wp(d+'overworld_normal.pal',OP);OS=shiny(OP);wp(d+'overworld_shiny.pal',OS);Z,y=(32,31) if s==0 else (64,62)
    L=[on(Z,R[f'{s}{k}'],y,Z//2-R[f'{s}{k}'].shape[1]//2) for k in('di','ds','ui','us')]+[on(Z,R[f'{s}{k}'],y,Z//2-(16,17)[s]) for k in('li','ls')]
    sv(d+'overworld.png',np.concatenate(L,1),OP);i=icon(box,ih);I=on(32,i,31,(32-i.shape[1])//2);J=I.copy();t=31-i.shape[0];c=t+int(i.shape[0]*.55);J[max(t-1,0):c]=I[max(t-1,0)+1:c+1];sv(d+'icon.png',np.concatenate([I,J]),rp(G+'icon_palettes/pal6.pal'));PR[n]=(f,f2,b,L,(I,J),P,S,OP,OS)
OP=R['P2'];a,b=R['2li'].copy(),R['2ls'];la,_,ma=comps(a);lb,_,mb=comps(b);ya,xa=np.where((la>0)&(la!=ma));yb,xb=np.where((lb>0)&(lb!=mb));print('halo',len(ya),len(yb))
if len(ya) and len(yb):
    a[(la>0)&(la!=ma)]=0;dy,dx=ya.min()-yb.min(),xa.min()-xb.min()
    for y,x in zip(yb,xb):
        if 0<=y+dy<a.shape[0] and 0<=x+dx<a.shape[1]:a[y+dy,x+dx]=b[y,x]
R['2li']=a;g=lambda k,x=None:on(64,R['2'+k],62,32-(R['2'+k].shape[1]//2 if x is None else x))
di,ds,ui,us=(g(k) for k in('di','ds','ui','us'));L=[g(k,24) for k in('li','ls','lt')]
F=[di,ds,mi(ds),ui,us,mi(us)]+L+[mi(q) for q in L]+[floaty(di,.45),floaty(ui,.45),floaty(L[0]),mi(floaty(L[0]))]
sv(G+'omnexion/overworld.png',np.concatenate(F,1),OP);wp(G+'omnexion/overworld_normal.pal',OP);OS=shiny(OP);wp(G+'omnexion/overworld_shiny.pal',OS)
W=Image.new('RGB',(1500,1010),(120,176,120))
def pt(a,x,y,z,P):P=np.array(P).astype(np.uint8);W.paste(Image.fromarray(P[a]).resize((a.shape[1]*z,a.shape[0]*z),0),(x,y),Image.fromarray(((a>0)*255).astype(np.uint8)).resize((a.shape[1]*z,a.shape[0]*z),0))
for r,n in enumerate(PR):
    f,f2,b,L,I,P,S,OPp,OSs=PR[n]
    for i,(a,q) in enumerate(((f,P),(f2,P),(b,P),(f,S))):pt(a,i*250,r*250,4,q)
    pt(I[0],1020,r*250,6,rp(G+'icon_palettes/pal6.pal'));pt(L[4],1230,r*250+40,4,OSs)
for i,a in enumerate(F):pt(a,(i%8)*187,540+(i//8)*200,3,OP if i<15 else OS)
W.save('/tmp/fr/in3.png')
