from PIL import Image
import numpy as np
from collections import Counter
R='/home/claude/w/cc/Images/'
def back(p):
    a=np.array(Image.open(R+p).convert('RGBA'));a[a[...,3]==0]=0
    return [a[::2,175*k+1:175*k+175:2] for k in range(5)]
def front(p):
    a=np.array(Image.open(R+p).convert('RGBA'));a[a[...,3]==0]=0;return a[::2,::2]
LAY={'mb':(back,['trainer back male/base/base light.png','trainer back male/clothing/hoodie/hoodie black.png','trainer back male/hair/hair 1/1 brown.png']),
 'fb':(back,['trainer back female/base/base light.png','trainer back female/clothing/hoodie/hoodie black.png','trainer back female/hair/hair 4/4 brown.png']),
 'mf':(front,['trainer front male/base/base light.png','trainer front male/bottoms/jeans/jeans black.png','trainer front male/tops/hoodie/hoodie black.png','trainer front male/hair/hair 1/1 brown.png']),
 'ff':(front,['trainer front female/base/base  light.png','trainer front female/bottoms/Jeans/jeans black.png','trainer front female/tops/hoodie/hoodie  black.png','trainer front female/hair/hair 4/4 brown.png'])}
if __name__=='__main__':
    for k,(fn,ls) in LAY.items():
        for l in ls:
            x=fn(l);x=np.concatenate(x,1) if isinstance(x,list) else x
            c=Counter(map(tuple,x[x[...,3]>0][:,:3].tolist()));ys=np.where((x[...,3]>0).any(1))[0]
            print(k,l.split('/')[-1],x.shape,ys[[0,-1]].tolist(),sorted(c.items(),key=lambda q:sum(q[0])))
