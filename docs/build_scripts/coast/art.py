import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import numpy as np,mapr,os,pickle
from PIL import Image,ImageDraw
from scipy import ndimage as nd
C=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
if not os.path.exists('lab.npz'):
    A=np.array(Image.open('/mnt/user-data/uploads/b4c0dd78-image.png').convert('RGB'));m=(A<250).any(2);l,n=nd.label(m,np.ones((3,3)));np.savez('lab.npz',A=A,l=l.astype(np.int32))
z=np.load('lab.npz');SH,LB=z['A'],z['l'];BX=nd.find_objects(LB)
def comp(x,y,join=0):
    q=LB[max(0,y-6):y+7,max(0,x-6):x+7];v=np.bincount(q.ravel());v[0]=0;k=int(v.argmax());s=BX[k-1]
    if join:s=(slice(s[0].start-join,s[0].stop+join),slice(s[1].start-join,s[1].stop+join));m=LB[s]>0
    else:m=LB[s]==k;m=nd.binary_fill_holes(m)&((SH[s]<250).any(2)|True)
    a=SH[s].copy();yy,xx=np.nonzero(m);return a[yy.min():yy.max()+1,xx.min():xx.max()+1],m[yy.min():yy.max()+1,xx.min():xx.max()+1]
def frommap(l,x0,y0,x1,y1):
    r=np.array(mapr.Map(l).render().convert('RGB'));q=r[y0*16:y1*16,x0*16:x1*16];b=np.tile(np.asarray(mapr.Map(l).metat(0)),(y1-y0,x1-x0,1));d=np.abs(q.astype(int)-b).sum(2)>12
    sand=(q[...,0]>q[...,2]+60)&(q[...,0]>200)&(q[...,1]>170)&(q[...,1]<215);d&=~sand;d=nd.binary_fill_holes(nd.binary_closing(np.pad(d,2)))[2:-2,2:-2];l_,n=nd.label(d);s=np.bincount(l_.ravel());s[0]=0;m=l_==s.argmax();yy,xx=np.nonzero(m);return q[yy.min():yy.max()+1,xx.min():xx.max()+1],m[yy.min():yy.max()+1,xx.min():xx.max()+1]
SEED=dict(harborA=(1341,3814),harborB=(1487,3818),light=(1300,3975),shop=(1580,3928),shopC=(1727,3928),crane=(1747,4035),craneL=(1620,4048),gym=(426,2830),h1=(776,3121),h5=(988,3121),big=(1085,3131),palm=(714,317),stY=(4524,345),stO=(4597,345),stB=(4669,345),crates=(4760,292),barrel=(4635,415),truck=(5080,352),pier=(4418,795),fount=(4320,523))
ART={k:comp(*v) for k,v in SEED.items()}
ART['pc']=frommap('LAYOUT_OLDALE_TOWN',28,23,35,30);ART['mart']=frommap('LAYOUT_OLDALE_TOWN',9,23,15,29)
_q=np.array(Image.open('/mnt/user-data/uploads/a034d183-image.png'));_l,_n=nd.label(_q[...,3]>200,np.ones((3,3)));_b=nd.find_objects(_l)
def sheet2(x,y):                                       # a building from the user's second sheet, by its top left corner
    j=next(i for i,s in enumerate(_b) if s[1].start==x and s[0].start==y);s=_b[j];m=nd.binary_fill_holes(_l[s]==j+1);return _q[s][...,:3].copy(),m
ART['pc']=sheet2(929,1112);ART['mart']=sheet2(660,1104)
for k,v in dict(straw=(861,1246),bluec=(1392,1245),pink=(1760,1393),teal=(992,1544)).items():ART[k]=sheet2(*v)
def box(a,m,x0,y0,dark,wood,light,flower):              # a plain window box with flowers
    a=a.copy();m=m.copy();W=17;m[y0:y0+10,x0:x0+W]=1;a[y0+3:y0+10,x0:x0+W]=dark;a[y0+4:y0+9,x0+1:x0+W-1]=wood;a[y0+4,x0+1:x0+W-1]=light
    a[y0:y0+3,x0+1:x0+W-1]=dark
    for k in range(4):
        x=x0+2+k*4;a[y0:y0+3,x-1:x+2]=flower;a[y0+1,x]=light
    return a,m
ART['pink']=box(*ART['pink'],36,70,(112,48,40),(152,120,96),(232,184,168),(200,96,88))
if __name__=='__main__':
    W=Image.new('RGB',(1500,1100),(150,205,130));d=ImageDraw.Draw(W);x=y=mh=0
    for k,(a,m) in ART.items():
        h,w=m.shape
        if x+w*2>1490:x=0;y+=mh+16;mh=0
        q=np.full((h,w,3),(150,205,130),np.uint8);q[m]=a[m];W.paste(Image.fromarray(q).resize((w*2,h*2),0),(x,y+12));d.text((x,y),f'{k} {w}x{h}',fill='black');x+=w*2+10;mh=max(mh,h*2)
    W.save('/tmp/fr/art.png');print(y+mh)
