import sys;sys.path.insert(0,'/home/claude/w/g');sys.path.insert(0,'/home/claude/w/h')
import make as M
from make import *
S2=np.array(Image.open('/mnt/user-data/uploads/30a85496-image.png').convert('RGB')).astype(float);S1=M.S
V=dict(front=(12,378,220,575),q34=(240,378,460,575),side=(472,374,674,566),b34=(688,378,910,575),back=(944,378,1138,575),bf=(1164,388,1334,570),bb=(1344,390,1514,570),lum=(674,164,866,302),
 ico=(1066,872,1160,966),c0=(1196,868,1250,946),c2=(1326,868,1390,944),c3=(1396,868,1454,944),big=(0,0,442,345))
def cut2(k,pock=60):
    b=V[k] if isinstance(k,str) else k;c=S2[b[1]:b[3],b[0]:b[2]];mn,mx=c.min(2),c.max(2);w=(mn>222)&(mx-mn<26)
    if k in('c0','c2','c3'):w|=(np.arange(c.shape[0])[:,None]>c.shape[0]*.8)&(mn>95)&(mx-mn<60)
    l,n=label(w);e=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);bg=np.isin(l,[v for v in e if v])
    for j in range(1,n+1):
        m=l==j
        if not bg[m].any() and m.sum()>=pock and mn[m].mean()>236:bg|=m
    m=~bg
    for _ in range(2):m&=~((mn>200)&binary_dilation(~m)&(mx-mn<40))
    l,n=label(m,np.ones((3,3)));z=np.bincount(l.ravel());m=np.isin(l,[j for j in range(1,n+1) if z[j]>25])
    ys,xs=np.where(m);s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1];return c[s].copy(),m[s]
def shr(c,m,hh,lam=.8,mw=64,v=1.08):
    f=hh/m.shape[0];w=int(round(m.shape[1]*f))
    if w>mw:f=mw/m.shape[1];w=mw
    h=int(round(m.shape[0]*f));o,al=resize(c,m,h,w,lam);return fin(vivid(o,v,1.04),al)
SO=[(16,12,24),(36,32,46),(58,52,72),(88,78,108),(150,120,190),(222,170,250),(250,244,254),(48,24,100),(92,40,160),(140,60,214),(196,96,246),(70,96,220),(250,190,40),(196,120,24),(110,190,250)]
