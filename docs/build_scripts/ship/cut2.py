import re
src=open('cut.py').read().split("if __name__=='__main__'")[0]
src=src.replace("(185,290),(240,215)","(178,290),(236,215)").replace("(215,445),(125,438),(150,390),(215,335)","(262,360),(262,430),(215,450),(120,442),(140,390),(192,342),(185,318)").replace("(75,180),(130,160)","(55,170),(130,150)")
exec(src)
from PIL import ImageDraw
poly=lambda p:(lambda i:(ImageDraw.Draw(i).polygon([tuple(v/3 for v in q) for q in p],fill=255),np.array(i)>0)[1])(Image.new('L',(240,240)))
FL=poly([(120,445),(150,385),(215,322),(292,305),(276,375),(285,400),(220,450)]);FE=poly([(65,175),(130,150),(255,235),(200,290),(170,290)])
def clean(a,m,F):
    m=nd.binary_fill_holes(nd.binary_closing(m,np.ones((3,3)),2));lum=a.max(2);green=(a[...,1]>a[...,0]+38)&(a[...,1]>120)
    for _ in range(9):
        edge=m&~nd.binary_erosion(m);m=m&~(edge&~F&(lum>78)&green)
    body=nd.binary_opening(m&~F,np.ones((3,3)));l,n=nd.label(body);k=np.bincount(l.ravel());k[0]=0;body=l==k.argmax()
    body|=nd.binary_dilation(body)&m&(a.sum(2)>420)
    fl=F&m&~body;l,n=nd.label(fl,np.ones((3,3)));k=np.bincount(l.ravel());fl&=(k[l]>25)
    return body,fl
bL,fL=clean(L,mL,FL);bE,fE=clean(E,mE,FE)
# side ship and planets from the galaxy panel
y2,x2=np.mgrid[0:256,0:256]
if __name__=='__main__':
    I=Image.new('RGB',(1450,1450));I.paste(show(Lb),(0,0));I.paste(show(Eb),(725,0))
    for k,(a,b,f) in enumerate(((L,bL,fL),(E,bE,fE))):
        q=np.where((b|f)[...,None],a,(200,200,60));I.paste(show(q),(725*k,725))
        for m in(b,f):w=np.argwhere(m);print(w.min(0),w.max(0))
    I.save('/tmp/fr/bd.png')
