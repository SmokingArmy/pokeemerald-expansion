import sys;sys.path[:0]=['/home/claude/w/gx','/home/claude/w/rd','/home/claude/w']
import numpy as np
from PIL import Image
from collections import deque,Counter
N=np.array(Image.open('/home/claude/w/cy/neb.png').convert('RGB'));HH,WW=N.shape[:2];H,W=HH//16,WW//16
q5=(N>>3).astype(int);key=q5[...,0]*1024+q5[...,1]*32+q5[...,2]
r,g,b=[N[...,i].astype(int) for i in range(3)]
blue=(b>r+16)&(r<=48)|((r<=8)&(g<=24)&(b<=40))
cb=blue.reshape(H,16,W,16).all((1,3))           # cells with nothing but blues: sky, or rock hanging in it
seed=np.zeros((HH,WW),bool)
bright=(b>=200)&(r<40)                              # rim outline / icicle tips stop the flood
S=np.zeros((HH,WW),bool);Q=deque()
for y in range(H):
    for x in range(W):
        if cb[y,x] and not bright[y*16:y*16+16,x*16:x*16+16].any():
            S[y*16:y*16+16,x*16:x*16+16]=True
            for j in range(16):
                for i in(0,15):Q.append((y*16+j,x*16+i));Q.append((y*16+i,x*16+j))
if __name__=='__main__':
    print(Counter(map(tuple,N[S])).most_common(14))
    v=N.copy();v[S]=(255,0,255);cc=np.repeat(np.repeat(cb,16,0),16,1);v[cc&~S]=(0,255,0);Image.fromarray(v).resize((WW*3//2,HH*3//2),0).save('/tmp/v.png')
