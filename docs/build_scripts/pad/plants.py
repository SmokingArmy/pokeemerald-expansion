"""Whole versions of the props whose first cut-outs were clipped"""
from vcut import *
SR=res(P6,0,62,44,122)
def piece(pts):
    m=polym(SR.shape,pts,1);o=np.zeros((*m.shape,4),np.uint8);o[...,:3]=SR.clip(0,255);o[...,3]=m*255
    r,g,b=[SR[...,k] for k in range(3)];o[(g>140)&(r>90)&(b<110)&(g-b>55),3]=0;return Image.fromarray(o)
def pink():
    up=piece([(17,25),(21,20),(28,17),(35,18),(39,22),(33,24),(28,27),(20,28)]);low=piece([(14,28),(20,26),(27,27),(32,32),(35,38),(34,44),(31,41),(26,39),(21,35),(16,32)]);mid=piece([(8,31),(12,28),(17,31),(18,37),(17,46),(13,42),(9,37)])
    p2=piece([(17,24),(16,16),(20,11),(26,8),(32,7),(28,12),(25,18),(20,24)]);p1=piece([(6,13),(8,9),(12,6),(16,5),(15,10),(12,15),(9,18),(6,17)]);st=piece([(7,16),(10,16),(12,28),(7,28)]);core=piece([(8,25),(17,24),(20,29),(16,33),(9,32)])
    I=Image.new('RGBA',(60,52),(0,0,0,0));X=16                       # the plant's middle sits at x = 12 + X
    def right(o):I.alpha_composite(o,(X,0))
    def left(o,k):
        w,h=o.size;q=o.resize((round(w*k),round(h*k)),0).transpose(Image.FLIP_LEFT_RIGHT);cy=28;I.alpha_composite(q,(X+13-q.width+round(12*k),round(cy-cy*k)))
    left(up,.80);right(up);left(low,.88);right(low);right(st);right(core);right(mid);right(p1);right(p2)
    a=np.array(I);m=a[...,3]>127;l,n=nd.label(m,np.ones((3,3)));k=np.bincount(l.ravel());k[0]=0;m=l==k.argmax();
    for _ in range(4):                                  # lawn left between the leaves
        R_,G_,B_=[a[...,q].astype(int) for q in range(3)];ed=m&~nd.binary_erosion(m);m=m&~(ed&(G_-B_>28)&(R_>40)&(G_<170))
    l,n=nd.label(m,np.ones((3,3)));k=np.bincount(l.ravel());k[0]=0;m=l==k.argmax();a[~m]=0
    hole=nd.binary_fill_holes(m,np.ones((3,3)))&(a[...,3]<=127);a[hole,:3]=(16,72,80);m|=hole;e=nd.binary_dilation(m)&~m;lit=a[...,:3].max(2)>84;e&=nd.binary_dilation(m&lit);a[e,:3]=(12,48,64);m|=e
    t=Image.fromarray(rgba(*trim(a[...,:3].astype(float),m)));return t
PLANT=pink()
def glowbush():
    import mapr
    m=mapr.Map('LAYOUT_NEBULANE_BASE');i=np.concatenate([np.concatenate([np.array(m.metat(int(m.d[y,x]&1023))) for x in range(37,39)],1) for y in range(23,26)]).astype(int)
    Y,X=np.mgrid[0:48,0:32];k=~(i[...,0]>i[...,2]+12);foot=((X-18.7+4.0)/9.8)**2+((Y-27.3)/4.9)**2<1.02;k&=(Y<23);k[34:]=0;k=nd.binary_opening(k,np.ones((2,2)));l,n=nd.label(k,np.ones((3,3)));c=np.bincount(l.ravel());c[0]=0;k=l==c.argmax()
    a,m_=trim(i.astype(float),k);h=24;o=np.zeros((h+5,a.shape[1],4),np.uint8);n_=min(h,a.shape[0]);o[:n_]=rgba(a[:n_],m_[:n_]);o[21:,:,3]=0;c=a.shape[1]//2
    # its own foot: a dark stem that spreads into three roots
    for y,l,r_ in((19,-3,3),(20,-3,3),(21,-3,3),(22,-3,3),(23,-4,4),(24,-6,6),(25,-7,-3),(25,2,7)):
        for x in range(l,r_+1):o[y,c+x]=((36,32,52,255) if x in(l,r_) else (92,84,108,255) if x<0 else (64,58,80,255))
    o[o[...,3]==0]=0;return Image.fromarray(o[:26])
def fixflag(o):
    a=np.array(o);r,g,b=[a[...,k].astype(int) for k in range(3)];y=np.arange(a.shape[0])[:,None];bad=(g>b+6)&(r>40)&(y>10)&(np.arange(a.shape[1])<10)&(a[...,3]>0);a[bad,3]=0;a[a[...,3]==0]=0;return Image.fromarray(a)
if __name__=='__main__':
    I=Image.new('RGB',(1300,640),(146,212,128));x=0
    for o in(PLANT,glowbush(),fixflag(FLAG_) if 'FLAG_' in globals() else PLANT):q=o.resize((o.width*11,o.height*11),0);I.paste(q,(x,0),q);x+=q.width+8
    I.save('/tmp/fr/pk.png')
