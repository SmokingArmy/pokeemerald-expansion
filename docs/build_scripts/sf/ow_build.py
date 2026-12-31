# overworld sheets of the star line
import sys;sys.path.insert(0,'/home/claude/w/sf')
from ow_look import *
import numpy as np
def A(c,n):
    im=Image.open([x for x in glob.glob(D+'*') if '-'+c+'-' in x][0]).convert('RGBA');k=im.width//n
    a=np.array(im)[k//2::k,k//2::k].copy();a[a[...,3]<128]=0;a[a[...,3]>=128,3]=255;return a
def rp(p):
    L=open(p).read().split('\n')[3:19];return [tuple(map(int,l.split())) for l in L]
R='/home/claude/repo/graphics/pokemon/'
from skimage.color import rgb2lab
def lab(c):return rgb2lab(np.array(c,float).reshape(-1,1,3)/255).reshape(-1,3)
def snap(a,P,no=()):
    out=np.zeros(a.shape[:2],int);L=lab(P);m=a[...,3]>0
    l=lab(a[m][:,:3]);d=((l[:,None]-L[None])**2*np.array([1,1,1])).sum(2);d[:,0]=1e9
    for i in no:d[:,i]=1e9
    out[m]=d.argmin(1);return out
def legs(body,leg,cut):
    o=body.copy();o[cut:]=leg[cut:];return o
def spread(*a):return a
