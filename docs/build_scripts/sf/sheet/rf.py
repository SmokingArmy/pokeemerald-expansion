import sys;sys.path.insert(0,'/home/claude/w/sf/his')
import subprocess,os
from cut import *
R_=np.array(Image.open('/home/claude/w/sf/his/r.png').convert('RGB')).astype(int);print(R_.shape)
import io
def git(p,rev='HEAD'):return np.array(Image.open(io.BytesIO(subprocess.run(['git','-C','/home/claude/repo','show',f'{rev}:{p}'],capture_output=True).stdout)))
from skimage.color import rgb2lab
def samp(X0,Y0,h,w,p,ox,oy):
    """middle of every game pixel, median of its core"""
    o=np.zeros((h,w,3),int);
    for y in range(h):
        for x in range(w):
            cx=(X0+x+.5)*p+ox;cy=(Y0+y+.5)*p+oy;a=R_[int(round(cy-1)):int(round(cy+2)),int(round(cx-1)):int(round(cx+2))].reshape(-1,3)
            o[y,x]=np.median(a,axis=0) if len(a) else (208,232,204)
    return o
BGC=np.array([209,233,205])
def find(M,X0,Y0):
    """M: my own mask; look for the best offset and pitch"""
    h,w=M.shape;best=None
    P0=R_.shape[1]/400
    for p in (P0,):
        for ox in np.arange(-5,5.1,.5):
            for oy in np.arange(-5,5.1,.5):
                cx=np.clip(((X0+np.arange(w)+.5)*p+ox).round().astype(int),0,R_.shape[1]-1);cy=np.clip(((Y0+np.arange(h)+.5)*p+oy).round().astype(int),0,R_.shape[0]-1)
                fg=np.abs(R_[cy][:,cx]-BGC).sum(2)>70;s=(fg==M).mean()
                if best is None or s>best[0]:best=(s,p,ox,oy)
    return best
