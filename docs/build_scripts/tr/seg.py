import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import label,binary_closing,binary_dilation
S=np.array(Image.open('/mnt/user-data/uploads/591cfe3f-image.png').convert('L')).astype(float)
Y=[((156,257),(262,362)),((446,549),(556,661)),((740,857),(863,985))]
X=dict(d1=(628,722),d2=(738,838),u1=(898,994),u2=(1028,1120),l1=(1164,1336),l2=(1340,1518))
FR={}
for s in range(3):
    for n,(r,c) in dict(di=(0,'d1'),ds=(1,'d1'),ui=(0,'u1'),us=(1,'u1'),li=(0,'l1'),ls=(1,'l1'),lt=(1,'l2')).items():
        (y0,y1),(x0,x1)=Y[s][r],X[c];FR[f'{s}{n}']=(x0,y0,x1,y1)
def seg(k,th=120):
    x0,y0,x1,y1=FR[k];g=S[y0:y1,x0:x1];ln=g<th
    l,n=label(ln,np.ones((3,3)));z=np.bincount(l.ravel());z[0]=0;ln=np.isin(l,np.where(z>30)[0])
    l,n=label(~ln);out=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);bg=np.isin(l,[v for v in out if v]);l[bg]=0
    z=np.bincount(l.ravel());o=np.zeros_like(l);j=0
    for v in np.argsort(-z):
        if v and z[v]>=12:j+=1;o[l==v]=j
    return g,ln,o,bg
if __name__=='__main__':
    import colorsys
    Z=5
    for s in range(3):
        W=Image.new('RGB',(2700,1240),(90,90,90));x=y=0
        for n in('di','ds','ui','us','li','ls','lt'):
            g,ln,o,bg=seg(f'{s}{n}');C=np.stack([g]*3,2)
            for j in range(1,o.max()+1):C[o==j]=np.array(colorsys.hsv_to_rgb(j*.381%1,.45,1))*255
            C[ln]=0;C[bg]=(90,90,90);im=Image.fromarray(C.astype(np.uint8)).resize((g.shape[1]*Z,g.shape[0]*Z),0);d=ImageDraw.Draw(im)
            for j in range(1,o.max()+1):
                ys,xs=np.where(o==j);i=np.argmin((ys-ys.mean())**2+(xs-xs.mean())**2);d.text((xs[i]*Z-4,ys[i]*Z-4),str(j),fill=(0,0,0))
            if n=='li':x,y=0,620
            W.paste(im,(x,y));x+=im.width-(200 if n[0]=='l' and 0 else 0)+4
            if n=='li':pass
        W=W.crop((0,0,2700,1240));W.save(f'/tmp/fr/sg{s}.png')
