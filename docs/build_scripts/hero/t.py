from pal import *
from PIL import Image
W_=Image.new('RGB',(1880,1500),(120,150,170))
def put(g,x,y,z,pal):
    q=np.array([(120,150,170)]+pal[1:],np.uint8);W_.paste(Image.fromarray(q[g]).resize((g.shape[1]*z,g.shape[0]*z),0),(x,y))
for r,(k,p) in enumerate((('mb',BOY),('fb',GIRL))):
    o,_=build(k)
    for i,g in enumerate(o):put(g[26:],i*370-20,r*310,4,p)
put(build('mf')[0][0],0,640,10,BOY);put(build('ff')[0][0],900,640,10,GIRL)
W_.save('/tmp/fr/t.png')
for k in('mb','fb','mf','ff'):
    for g in build(k)[0]:
        ys,xs=np.where(g>0);print(k,g.shape,xs.min(),xs.max(),ys.min(),ys.max())
