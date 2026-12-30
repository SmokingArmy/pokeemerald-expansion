import numpy as np
from PIL import Image
o=np.array(Image.open('/home/claude/repo/graphics/pokemon/omnexion/overworld.png'))&15
import sys
for i in (0,3,6):
    a=o[:,i*64:i*64+64];ys,xs=np.where(a>0);print(i,ys.min(),ys.max(),xs.min(),xs.max());print('     '+''.join(str(x%10) for x in range(xs.min(),xs.max()+1)))
    for y in range(ys.min(),ys.max()+1):print(y,'',''.join('.123456789abcdef'[v] for v in a[y,xs.min():xs.max()+1]))
