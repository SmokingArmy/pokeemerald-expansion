import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/harvest'];import mapr,numpy as np,glob,re
from scipy import ndimage as nd
from PIL import Image,ImageDraw
import art2
P=mapr.TS('gTileset_EvermereOutdoors');S=mapr.TS('gTileset_EvermereTown');SM=np.asarray(S.meta).reshape(-1,12);PM=np.asarray(P.meta).reshape(-1,12);T=np.asarray(S.tiles)
use=set()
for v in np.r_[SM.ravel(),PM.ravel()]:
    if int(v)&1023>511:use.add(int(v)&1023)
use|=set(range(745,761));print('free tiles',512-len(use),'free blocks',sum(not r.any() for r in SM),'free prim',sum(not r.any() for r in PM))
pal={k:np.array((P if k<6 else S).pals[k],float) for k in range(13)}
W3=np.array([1.4,2,1.4])
def cost(a,m,ks=range(13)):
    e={k:((a[:,:,None].astype(float)-pal[k][None,None,1:])**2*W3).sum(3).min(2)*m for k in ks};h,w=m.shape
    best={k:e[k].sum()/m.sum() for k in ks};H,W=-(-h//8),-(-w//8);t=0
    for y in range(H):
        for x in range(W):
            s=(slice(y*8,y*8+8),slice(x*8,x*8+8));t+=min(e[k][s].sum() for k in ks)
    k=min(best,key=best.get);return (t/m.sum())**.5,k,best[k]**.5
i=np.array(Image.open('/mnt/user-data/uploads/a034d183-image.png'));l,n=nd.label(i[...,3]>200,np.ones((3,3)));R=[]
for j,s in enumerate(nd.find_objects(l)):
    h=s[0].stop-s[0].start;w=s[1].stop-s[1].start
    if 1200<s[0].start<1600 and 55<w<96 and 55<h<120:m=nd.binary_fill_holes(l[s]==j+1);R.append((cost(i[s][...,:3],m),'B',s[1].start,s[0].start,i[s][...,:3],m))
for j,s in enumerate(art2.BX):
    h=s[0].stop-s[0].start;w=s[1].stop-s[1].start
    if 940<s[0].start and s[1].start<620 and 50<w<140 and 45<h<130:m=nd.binary_fill_holes(art2.LB[s]==j+1);R.append((cost(art2.A[s][...,:3],m),'A',s[1].start,s[0].start,art2.A[s][...,:3],m))
R.sort(key=lambda r:r[0][0])
if __name__=='__main__':
    W=Image.new('RGB',(1500,1500),(150,205,130));D=ImageDraw.Draw(W);x=y=mh=0
    for c,sh,X,Y,a,m in R[:44]:
        h,w=m.shape
        if x+w*2>1490:x=0;y+=mh+14;mh=0
        q=np.full((h,w,3),(150,205,130),np.uint8)
        for yy in range(0,h,8):
            for xx in range(0,w,8):
                s=(slice(yy,yy+8),slice(xx,xx+8));z=min(((((a[s][:,:,None].astype(float)-pal[k][None,None,1:])**2*W3).sum(3).min(2)*m[s]).sum(),k) for k in range(13))[1];o=pal[z][((a[s][:,:,None].astype(float)-pal[z][None,None,1:])**2*W3).sum(3).argmin(2)+1];q[s][m[s]]=o[m[s]]
        W.paste(Image.fromarray(q).resize((w*2,h*2),0),(x,y+12));D.text((x,y),f'{sh}{X},{Y} {c[0]:.0f}',fill='black');x+=w*2+8;mh=max(mh,h*2)
    W.save('/tmp/fr/sc.png')
