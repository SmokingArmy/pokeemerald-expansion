import numpy as np,pickle
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
im=np.array(Image.open('/mnt/user-data/uploads/9621af30-image.png').convert('RGB')).astype(float)
BG=np.median(im[480:560].reshape(-1,3),0);N=['bird','shroom','gecko','hare','rock','ray']
BOX={}
for r,(y0,y1) in enumerate(((200,490),(620,965))):
    for c,(a,b,d) in enumerate(((18,224,500),(496,745,1010),(1030,1268,1536)) if r==0 else ((10,228,470),(500,735,990),(1005,1262,1536))):BOX[N[r*3+c],'n']=(a,y0,b,y1);BOX[N[r*3+c],'c']=(b,y0,d,y1)
def fg(q):
    d=np.sqrt(((q-BG)**2).sum(2));return d>34
# grid pitch: strongest period of the edges, over the whole picture
e=np.abs(np.diff(im.sum(2),axis=1)).sum(0);ey=np.abs(np.diff(im.sum(2),axis=0)).sum(1)
def pitch(s,lo=3.5,hi=7.5):
    b=(0,0)
    for p in np.arange(lo,hi,.005):
        for ph in (0,):
            v=abs((s*np.exp(-2j*np.pi*np.arange(len(s))/p)).sum())
            if v>b[0]:b=(v,p)
    return b[1]
if __name__=='__main__':
    print('pitch',pitch(e-e.mean()),pitch(ey-ey.mean()));out={}
    for k,(x0,y0,x1,y1) in BOX.items():
        q=im[y0:y1,x0:x1];m=fg(q);l,n=nd.label(nd.binary_dilation(m,iterations=9));s=np.bincount(l.ravel());s[0]=0;keep=l==s.argmax();m&=keep
        yy,xx=np.nonzero(m);print(k,'size',xx.max()-xx.min()+1,yy.max()-yy.min()+1,end=' ')
        ex=np.abs(np.diff(q.sum(2),axis=1)).sum(0);eY=np.abs(np.diff(q.sum(2),axis=0)).sum(1);px,py=pitch(ex-ex.mean()),pitch(eY-eY.mean());print('pitch',round(px,2),round(py,2))
