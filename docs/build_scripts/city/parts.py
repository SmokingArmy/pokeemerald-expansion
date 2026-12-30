"""City pieces lifted off the finished Nebulane map (native size) and the user's cyberpunk sheets"""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/pad']
import numpy as np,mapr
from PIL import Image
from scipy import ndimage as nd
NB=mapr.Map('LAYOUT_NEBULANE_BASE');A=np.array(NB.render()).astype(int);SH='/home/claude/w/cy/source_originals/'
def cut(x0,y0,x1,y1,keepall=False,fill=True):
    a=A[y0:y1,x0:x1];k=~(a[...,0]>a[...,2]+8);k&=~((a[...,2]>a[...,0]+22)&(a.max(2)<70))
    l,n=nd.label(k,np.ones((3,3)));c=np.bincount(l.ravel());c[0]=0
    k=(l==c.argmax()) if not keepall else np.isin(l,np.nonzero(c>20)[0])
    if fill:k=nd.binary_fill_holes(k)
    o=np.dstack([a,np.where(k,255,0)]).astype(np.uint8);o[~k]=0;return trim(o)
def trim(o):
    y,x=np.nonzero(o[...,3]);return Image.fromarray(o[y.min():y.max()+1,x.min():x.max()+1])
def sheet(n,x0,y0,x1,y1,al=200):
    a=np.array(Image.open(SH+n+'.png').convert('RGBA'))[y0:y1,x0:x1].copy();a[...,3]=np.where(a[...,3]>al,255,0);a[a[...,3]==0]=0;return trim(a)
B=dict(b1=cut(206,158,290,256),lab=cut(608,182,705,320),side=cut(543,224,609,319),cen=cut(510,468,626,560),mart=cut(686,468,802,560),booth=cut(192,453,256,509),
 hall=cut(1026,450,1086,511),lamp=cut(288,238,304,287,fill=False),slamp=cut(608,334,624,366,fill=False),sign=cut(271,255,289,273),
 brH=Image.fromarray(np.dstack([A[272:320,384:432],np.full((48,48),255)]).astype(np.uint8)),brV=Image.fromarray(np.dstack([A[336:368,448:480],np.full((32,32),255)]).astype(np.uint8)),
 pave=Image.fromarray(np.dstack([A[384:416,448:480],np.full((32,32),255)]).astype(np.uint8)),lite=Image.fromarray(np.dstack([A[560:592,656:688],np.full((32,32),255)]).astype(np.uint8)),
 plant=cut(592,368,624,402,fill=False),
 gym=trim(np.array(Image.open('/home/claude/w/cy/review/multiverse_cyberpunk_gym/source_rgba.png').convert('RGBA'))[0:112]*1),
 gymfloor=sheet('01_yellow_city',24,995,104,1096),tower=sheet('06_cyan_city',0,38,80,170),tower2=sheet('06_cyan_city',0,284,78,406),
 stall=sheet('05_magenta_city',0,948,40,992),awnL=sheet('05_magenta_city',0,884,27,928),bins=sheet('06_cyan_city',0,456,76,500),cone=sheet('06_cyan_city',90,474,104,500),
 bench=sheet('06_cyan_city',0,502,40,524),hedge=sheet('06_cyan_city',64,505,104,530),tree1=sheet('06_cyan_city',0,540,32,592),tree2=sheet('06_cyan_city',44,540,76,592),
 arena=sheet('06_cyan_city',0,684,84,775))
if __name__=='__main__':
    W=Image.new('RGB',(1500,1500),(150,60,150));x=y=0;hm=0;from PIL import ImageDraw;d=ImageDraw.Draw(W)
    for n,i in B.items():
        q=i.resize((i.width*3,i.height*3),0)
        if x+q.width>1500:x=0;y+=hm+14;hm=0
        W.paste(q,(x,y+10),q);d.text((x,y),f'{n} {i.size}',fill=(255,255,0));x+=max(q.width,70)+8;hm=max(hm,q.height)
    W.save('/tmp/fr/parts.png')
