import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import numpy as np,mapr,os
from PIL import Image,ImageDraw
from scipy import ndimage as nd
C=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
z=np.load('lab.npz');SH=z['A']                         # sheet A, white ground
_q=np.array(Image.open('/mnt/user-data/uploads/a034d183-image.png'))
def B(x0,y0,x1,y1,least=0,thr=200):                    # sheet B, a box; shadows are left out
    q=_q[y0:y1,x0:x1];m=q[...,3]>thr
    if least:l,n=nd.label(m,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;m&=s[l]>=least
    yy,xx=np.nonzero(m);s=(slice(yy.min(),yy.max()+1),slice(xx.min(),xx.max()+1));return q[s][...,:3].copy(),m[s]
def A(x0,y0,x1,y1,fill=True):                          # sheet A, a box
    q=SH[y0:y1,x0:x1];m=(q<250).any(2);m=nd.binary_fill_holes(m) if fill else m;yy,xx=np.nonzero(m);s=(slice(yy.min(),yy.max()+1),slice(xx.min(),xx.max()+1));return q[s].copy(),m[s]
ART={}
LB=z['l'];BX=nd.find_objects(LB)
def comp(x,y):
    q=LB[max(0,y-6):y+7,max(0,x-6):x+7];v=np.bincount(q.ravel());v[0]=0;k=int(v.argmax());s=BX[k-1];m=nd.binary_fill_holes(LB[s]==k);return SH[s].copy(),m
ART['palm']=comp(714,317);ART['pier']=comp(4418,795)
ART['bridge']=B(10,1030,280,1156)
def shaded(a,m,cx,cy,rx,ry,col='90ac54'):              # a soft patch of shade on the lawn under a tree
    h,w=m.shape;H=max(h,cy+ry+1);W=w;a2=np.zeros((H,W,3),np.uint8);m2=np.zeros((H,W),bool);a2[:h]=a;m2[:h]=m;yy,xx=np.mgrid[:H,:W];e=((xx-cx)/rx)**2+((yy-cy)/ry)**2<1;e&=~m2;a2[e]=C(col);return a2,m2|e
def willow(x0,x1,hue):
    a,m=B(x0,147,x1,263);a=a.astype(float);g=(a[...,1]>=a[...,0]-6)&m
    v=a[g];l=v.mean(1,keepdims=True);t=np.array(hue)*(l/110.);a[g]=(v*.35+t*.65);return np.clip(a,0,255).astype(np.uint8),m
ART['willow']=willow(1328,1416,(66,150,92));ART['willow2']=willow(1424,1508,(80,156,84))
for k in('willow','willow2'):
    a,m=ART[k];h,w=m.shape;f=np.nonzero(m[-6:].any(0))[0];ART[k]=shaded(a,m,int(f.mean()),h-5,24,8)
ART['tent']=B(463,2118,516,2192);ART['reeds']=B(256,320,274,352);ART['reeds2']=B(270,320,290,352) if 0 else B(382,320,432,352)
ART['lily']=B(1075,480,1108,498) if 0 else B(1050,478,1107,498)
ART['sun3']=B(1408,766,1456,820,20);ART['sun1']=B(1457,770,1474,820)
ART['blanket']=A(5215,788,5262,832);ART['fire']=A(5215,850,5240,890,0);ART['logs']=A(1390,245,1422,275,0);ART['stump']=A(1345,215,1382,250,0)
ART['logseat']=A(1343,303,1376,323,0);ART['pile']=A(1403,290,1445,320,0)
if __name__=='__main__':
    W=Image.new('RGB',(1500,900),(150,205,130));d=ImageDraw.Draw(W);x=y=mh=0
    for k,(a,m) in ART.items():
        h,w=m.shape
        if x+w*2>1490:x=0;y+=mh+16;mh=0
        q=np.full((h,w,3),(150,205,130),np.uint8);q[m]=a[m];W.paste(Image.fromarray(q).resize((w*2,h*2),0),(x,y+12));d.text((x,y),f'{k} {w}x{h}',fill='black');x+=w*2+10;mh=max(mh,h*2)
    W.save('/tmp/fr/art.png')
