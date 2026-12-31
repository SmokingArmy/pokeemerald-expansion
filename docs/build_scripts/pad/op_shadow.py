"""The shape in the dark at the end of the opening: only the outline, an eye and the stones"""
from PIL import Image;import numpy as np
from scipy import ndimage as nd
R='/home/claude/repo/';a=np.array(Image.open(R+'graphics/pokemon/omnexion/anim_front.png'))[:64]
m=nd.binary_fill_holes(a>0);z=np.where(m,1,0);z[m&~nd.binary_erosion(m,np.ones((3,3)))]=2
Y,X=np.mgrid[0:64,0:64];gem=np.isin(a,(8,12,6,7))&(((X>=12)&(X<=16)&(Y>=10)&(Y<=16)))|np.isin(a,(8,6,7))&((X>=12)&(X<=16)&(Y>=28)&(Y<=38));z[gem]=4
z[19,15:20]=3;z[18,17:20]=3;z[20,16:18]=3
P=[(120,176,120),(0,0,16),(96,48,168),(255,232,255),(232,88,224)]+[(0,0,0)]*11
i=Image.fromarray(z.astype(np.uint8),'P');i.putpalette([v for c in P for v in c]);i.save(R+'graphics/multiverse_opening/shadow.png',bits=4)
Image.fromarray(np.array(P,np.uint8)[z]).resize((640,640),0).save('/tmp/fr/d.png')
