from board import *
src=open('cut.py').read().split("# --- ship pixels")[0]
src=src.replace("# meteors","RL=nd.binary_dilation(RL,iterations=4);RE=nd.binary_dilation(RE,iterations=4)\n# meteors")
exec(src)
from PIL import ImageDraw
poly=lambda p:(lambda i:(ImageDraw.Draw(i).polygon([tuple(v/3 for v in q) for q in p],fill=255),np.array(i)>0)[1])(Image.new('L',(240,240)))
FL=poly([(120,450),(150,380),(215,322),(292,305),(276,375),(285,400),(220,455)]);FE=poly([(55,165),(130,146),(247,232),(212,233),(182,246),(175,286),(163,286)])
big=lambda m:(lambda l:(lambda k:l==k.argmax())(np.r_[0,np.bincount(l.ravel())[1:]]))(nd.label(m)[0])
def clean(a,bg,R,F,peel):
    raw=R&(np.abs(a-bg).sum(2)>46);m=nd.binary_fill_holes(nd.binary_closing(raw,np.ones((3,3)),2));lum=a.max(2);green=(a[...,1]>a[...,0]+38)&(a[...,1]>120)&peel
    for _ in range(9):m=m&~(m&~nd.binary_erosion(m)&~F&(lum>78)&green)
    body=big(nd.binary_opening(m&~F,np.ones((3,3))));fl=F&R&(np.abs(a-bg).sum(2)>84)&~body;fl&=nd.binary_dilation(nd.binary_erosion(fl,np.ones((2,2))),np.ones((3,3)));l,n=nd.label(fl,np.ones((3,3)));k=np.bincount(l.ravel());return body,fl&(k[l]>25)
bL,fL=clean(L,Lb,RL,FL,xx<0);bL&=xx<193;bL&=~((xx>188)&(yy>71));bL&=~((yy>90)&(xx>180))
bE,fE=clean(E,Eb,RE,FE,((xx>113)|((xx>66)&(yy>112))));bE&=~((xx>116)&(yy<96));bE=big(bE)
for b_,a_ in((bL,L),(bE,E)):
    for _ in range(3):b_&=~(b_&~nd.binary_erosion(b_)&(yy>(126 if a_ is L else 118))&(a_[...,2]>a_[...,0]+75))
G='/home/claude/repo/graphics/ship_flight/'
import game_lib as g
def sprite(a,m,x0,y0,w,h,P):
    z=np.zeros((h,w),int);y,x=np.nonzero(m);k=(x>=x0)&(x<x0+w)&(y>=y0)&(y<y0+h);y,x=y[k],x[k];d=((a[y,x][:,None]-np.array(P[1:]))**2*np.array([2,4,3])).sum(2).argmin(1)+1;z[y-y0,x-x0]=d;return z
def pal(px):
    q=Image.fromarray(px.astype(np.uint8).reshape(1,-1,3)).quantize(15,kmeans=3);return [(255,0,255)]+[tuple(q.getpalette()[i*3:i*3+3]) for i in range(15)]
pieces=lambda z:np.concatenate([z[y:y+64,x:x+64] for y in range(0,z.shape[0],64) for x in range(0,z.shape[1],64)])
prev=[]
for nm,a,b,f,bo,fo,bs_ in(('leave',L,bL,fL,(65,52),(37,92),(128,128)),('enter',E,bE,fE,(35,67),(23,50),(128,64))):
    P=pal(np.concatenate([a[b],a[f],a[b&(a[...,0]>200)&(a[...,1]<120)].repeat(12,0)]));z=sprite(a,b,*bo,*bs_,P)
    e=b&~nd.binary_erosion(b);F=sprite(a,f,*fo,64,64,P)
    u,v=(-.8,.6) if nm=='leave' else(-.8,-.6)           # second fire frame: shorter tail
    t=(np.mgrid[0:64,0:64][1]*u+np.mgrid[0:64,0:64][0]*v);k=F>0;lim=np.quantile(t[k],.72);F2=np.where(t<lim+(np.mgrid[0:64,0:64].sum(0)%3)*2,F,0)
    g.png(pieces(z),P,nm+'_ship');g.savepal(P,nm+'_ship');g.png(np.concatenate([F,F2]),P,nm+'_fire');print(nm,'lost',(b.sum()-(z>0).sum()),(f.sum()-(F>0).sum()));prev+=[(z,P),(np.concatenate([F,F2],1),P)]
# ---- galaxy without the ship and planets
y2,x2=np.mgrid[0:256,0:256].astype(float);h=np.zeros((256,256),bool)
h|=np.hypot(x2-30.7,y2-119)<23;h[96:140,52:157]=1;h[84:146,190:246]=1
low=lambda a:np.dstack([nd.gaussian_filter(a[...,c],5) for c in range(3)])
o=S.copy();o[h]=np.nan;w=(~h).astype(float);lw=np.dstack([nd.gaussian_filter(np.nan_to_num(o[...,c]),5)/np.maximum(nd.gaussian_filter(w,5),1e-3) for c in range(3)]);base=np.where(h[...,None],lw,lw)
f=np.where(h[...,None],lw,lw).copy()
for _ in range(1500):
    s_=(np.roll(f,1,0)+np.roll(f,-1,0)+np.roll(f,1,1)+np.roll(f,-1,1))/4;f[h]=s_[h]
hi=np.clip(S-low(S),-6,200);sy=(y2.astype(int)*1)%56+40;sx=(x2.astype(int))%118+8;hh=hi[sy,sx]
gal=np.where(h[...,None],f+hh,S)[:176]
def cutplanet(cx,cy,r,D):
    c=B[516:1020,4:508];k=int(r);q=Image.fromarray(c[cy-k:cy+k+1,cx-k:cx+k+1].astype(np.uint8)).resize((D,D),Image.BOX);a=np.array(q).astype(float);yy_,xx_=np.mgrid[0:D,0:D]-(D-1)/2;m=np.hypot(xx_,yy_)<D/2;return a,m
for nm,(cx,cy,r,D) in dict(planet_verdant=(430,230,48,62),planet_home=(61,235,37,46)).items():
    a,m=cutplanet(cx,cy,r,D);P=pal(a[m]);z=np.zeros((64,64),int);t=sprite(a,m,0,0,D,D,P);o_=(64-D)//2;z[o_:o_+D,o_:o_+D]=t;g.png(z,P,nm);g.savepal(P,nm);prev.append((z,P))
if __name__=='__main__':
    im=lambda a:Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    g.bg8(im(gal),'space',160);g.bg8(im(Lb[:216]),'leave',160);g.bg8(im(Eb[:216]),'enter',160)
    I=Image.new('RGB',(1500,1300),(200,200,60));x=y=0
    for z,P in prev:
        q=np.array(P)[z].astype(np.uint8);q[z==0]=(120,120,60);q=im(q).resize((z.shape[1]*3,z.shape[0]*3),0)
        if x+q.width>1500:x=0;y+=390
        I.paste(q,(x,y));x+=q.width+6
    I.paste(show(gal),(0,770));I.paste(show(Lb,2),(780,770));I.save('/tmp/fr/bd.png')
