"""Cuts pieces from the Fire Red style sheet by a point inside them."""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
A=np.array(Image.open('/mnt/user-data/uploads/fbc52102-image.png').convert('RGBA'));OP=A[...,3]>128;LB,_=nd.label(OP,np.ones((3,3)));BX=nd.find_objects(LB)
def pick(x,y):
    k=LB[y,x]
    if not k:q=LB[y-5:y+6,x-5:x+6];k=np.bincount(q.ravel()[q.ravel()>0]).argmax()
    s=BX[k-1];return A[s][...,:3].copy(),LB[s]==k,(s[1].start,s[0].start)
def cut(x0,y0,x1,y1):
    a=A[y0:y1,x0:x1];return a[...,:3].copy(),a[...,3]>128
