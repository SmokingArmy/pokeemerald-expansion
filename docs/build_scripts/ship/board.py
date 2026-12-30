import numpy as np
from PIL import Image
from scipy import ndimage as nd
B=np.array(Image.open('/mnt/user-data/uploads/6d710549-image.png').convert('RGB')).astype(float)
def pan(x0,y0,w=240):
    return np.array(Image.fromarray(B[y0:y0+504,x0:x0+504].astype(np.uint8)).resize((w,w),Image.BOX)).astype(float)
L=pan(1028,4);E=pan(516,516);S=pan(4,516,256)
yy,xx=np.mgrid[0:240,0:240].astype(float)
def show(a,k=3):return Image.fromarray(np.clip(a,0,255).astype(np.uint8)).resize((a.shape[1]*k,a.shape[0]*k),0)
if __name__=='__main__':
    I=Image.new('RGB',(2230,770));I.paste(show(L),(0,0));I.paste(show(E),(725,0));I.paste(show(S),(1450,0));I.save('/tmp/fr/bd.png')
