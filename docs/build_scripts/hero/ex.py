from PIL import Image
import numpy as np
from collections import Counter
a=np.array(Image.open('/home/claude/w/hero/unb.png'))
from scipy import ndimage as nd
S={'m_big':(17,586,67,682),'m_small':(78,586,126,682),'m_back':(139,612,397,682),'f_big':(17,254,65,345),'f_small':(78,254,126,345),'f_back':(139,271,397,345)}
for k,(x0,y0,x1,y1) in S.items():
    c=a[y0:y1,x0:x1]
    blk=(c[...,:3].sum(2)==0)&(c[...,3]>0)
    r=[y for y in range(c.shape[0]) if blk[y].sum()>0.9*c.shape[1]]
    if r:c=c[:r[0]]
    ys,xs=np.where(c[...,3]>0);c=c[:,:]
    Image.fromarray(c).save(k+'.png')
    cols=Counter(map(tuple,c[c[...,3]>0].tolist()));print(k,c.shape,(xs.min(),ys.min(),xs.max(),ys.max()),len(cols),[(q[:3],n) for q,n in cols.most_common(18)])
    if 'back' in k:
        col=(c[...,3]>0).any(0);l,n=nd.label(col);print([(np.where(l==i)[0].min(),np.where(l==i)[0].max()) for i in range(1,n+1)])
