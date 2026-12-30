import zipfile,io,sys
from PIL import Image,ImageDraw
import numpy as np
Z="/mnt/user-data/uploads/Users/Al3ct/OneDrive/Desktop/Rom Hack Files/MugShots.zip"
z=zipfile.ZipFile(Z)
def get(n):
    i=[q for q in z.infolist() if q.filename.replace('\\','/').endswith(n)][0]
    return np.array(Image.open(io.BytesIO(z.read(i))).convert('RGB'))[:64,:64]
if __name__=='__main__':
    L=['ACSE10/28.png','Hoenn Mugs/Erico.png','Hoenn Mugs/Nivea.png'];W=Image.new('RGB',(1950,740))
    for k,n in enumerate(L):
        a=get(n);im=Image.fromarray(a).resize((640,640),0);d=ImageDraw.Draw(im)
        for q in range(0,64,8):d.text((q*10,0),str(q),fill=(0,0,255));d.text((0,q*10),str(q),fill=(0,0,255))
        W.paste(im,(k*650,0));C,c=np.unique(a.reshape(-1,3),axis=0,return_counts=True);d=ImageDraw.Draw(W);print(n)
        for i in np.argsort(-c):print('  ',tuple(int(v) for v in C[i]),int(c[i]))
        for j,i in enumerate(np.argsort(C.sum(1))):
            d.rectangle((k*650+j*40,650,k*650+j*40+38,690),fill=tuple(int(v) for v in C[i]));d.text((k*650+j*40,695),'%d\n%d\n%d'%tuple(C[i]),fill=(255,255,255))
    W.save('c.png')
