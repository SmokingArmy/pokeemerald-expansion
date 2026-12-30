import numpy as np,sys
from PIL import Image,ImageDraw
exec(open('try.py').read().split("C=[]")[0])
def big(a,z,P=OP):
    im=P.astype(np.uint8)[a];im[a==0]=(120,176,120);I=Image.fromarray(im).resize((a.shape[1]*z,a.shape[0]*z),0);d=ImageDraw.Draw(I)
    for k in range(0,a.shape[1],5):d.line((k*z,0,k*z,a.shape[0]*z),fill=(90,140,90));d.text((k*z+1,0),str(k),fill=(255,255,0)) if k%10==0 else 0
    for k in range(0,a.shape[0],5):d.line((0,k*z,a.shape[1]*z,k*z),fill=(90,140,90));d.text((0,k*z+1),str(k),fill=(255,255,0)) if k%10==0 else 0
    return I
if __name__=='__main__':
    r=outline(shr(g,.68,.68,{0:.9,1:.5,11:1.6,12:1.3,15:1.3}));ys,xs=np.where(r>0);r=r[ys.min():ys.max()+1,xs.min():xs.max()+1];np.save('s68.npy',r);print(r.shape)
    big(r,24).save('/tmp/fr/s1.png')
    A=np.hstack([o[20:64,0:64],o[20:64,192:256]]);big(A,12).save('/tmp/fr/s2.png')
    for y in r:print(''.join('.123456789abcdef'[v] for v in y))
