import sys
from PIL import Image,ImageDraw
import numpy as np,glob,os
G='/home/claude/repo/graphics/pokemon/'
def load(n):
    f=G+n+'/overworld.png';im=Image.open(f);a=np.array(im);L=open(G+n+'/overworld_normal.pal').read().split('\n')[3:19];p=np.array([list(map(int,l.split()[:3])) for l in L],np.uint8);return a,p
def row(names,out,z=6):
    R=[]
    for n in names:
        a,p=load(n);c=np.dstack([p[a%16],np.where(a%16,255,0).astype(np.uint8)]);R.append(Image.fromarray(c.astype(np.uint8)))
    W=Image.new('RGB',(max(r.width for r in R)*z,sum(r.height for r in R)*z),(150,190,140));y=0
    for r in R:q=r.resize((r.width*z,r.height*z),0);W.paste(q,(0,y),q);y+=q.height
    W.save(out);print([(n,r.size) for n,r in zip(names,R)])
if __name__=='__main__':
    row(['kindrake','pyremane','dracinder','charmander','charmeleon','charizard'],'/tmp/fr/o1.png')
