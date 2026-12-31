import sys,glob;sys.path.insert(0,'/home/claude/w/sf/his')
from hero import *
from skimage.color import rgb2lab,lab2rgb
D='/tmp/claude-tool-results/86efd593-85c6-5b64-97e5-d46f3c72b436/'
def G_(c,n):
    im=np.array(Image.open([x for x in glob.glob(D+'*') if '-'+c+'-' in x][0]).convert('RGBA'));k=im.shape[0]/n
    p=(np.arange(int(im.shape[1]/k))*k+k/2).astype(int);q=(np.arange(n)*k+k/2).astype(int);a=im[q][:,p];a[a[...,3]<128]=0;a[a[...,3]>127,3]=255
    q=np.argwhere(a[...,3]>0);return a[q.min(0)[0]:q.max(0)[0]+1,q.min(0)[1]:q.max(0)[1]+1]
def pal15(a,fix=(),it=30):
    m=a[...,3]>0;px=a[m][:,:3];u,c=np.unique(px,axis=0,return_counts=True);L=rgb2lab(u.reshape(-1,1,3)/255.).reshape(-1,3)
    F=rgb2lab(np.array(fix,float).reshape(-1,1,3)/255).reshape(-1,3) if len(fix) else np.zeros((0,3));C_=list(F);w=c**.5
    d=None
    while len(C_)<15:
        d=((L[:,None]-np.array(C_)[None])**2).sum(2).min(1) if C_ else w*0+1e3
        C_.append(L[(d*w).argmax()])
    C_=np.array(C_)
    for _ in range(it):
        l=((L[:,None]-C_[None])**2).sum(2).argmin(1)
        for k in range(len(F),15):
            if (l==k).any():C_[k]=np.average(L[l==k],axis=0,weights=c[l==k])
    P_=np.round(lab2rgb(C_.reshape(-1,1,3)).reshape(-1,3)*255/8).clip(0,31).astype(int)*8
    ix=np.zeros(a.shape[:2],int);LL=rgb2lab(px.reshape(-1,1,3)/255.).reshape(-1,3);ix[m]=((LL[:,None]-C_[None])**2).sum(2).argmin(1)+1
    return ix,[(0,0,0)]+[tuple(int(v) for v in q) for q in P_]
if __name__=='__main__':
    import cmp as C
    S={'boy':[('4me86m',65),('g9qotk',66),('wgpmhi',64),('y98zdu',66)],'girl':[('66ii4q',64),('d1yauf',64),('81qbqb',64),('st45yo',64)]}
    L=[]
    for k,v in S.items():
        r=[]
        for c,n in v:a=G_(c,n);print(c,a.shape);ix,P_=pal15(a);r.append(col(ix,P_))
        L.append(r)
    def lib(n):
        im=Image.open(f'/home/claude/repo/graphics/trainers/front_pics/{n}.png');a=np.array(im)[:64];p=im.getpalette();r=np.zeros(a.shape+(4,),np.uint8);r[...,:3]=np.array(p[:48],np.uint8).reshape(16,3)[a%16];r[...,3]=(a>0)*255;return r
    C.rows([L[0]+[lib('steven'),lib('red')],L[1]+[lib('cooltrainer_m'),game('brendan')]],7,'/tmp/c2.png',w=50)
