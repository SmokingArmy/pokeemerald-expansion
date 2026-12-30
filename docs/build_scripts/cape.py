import sys;sys.path.insert(0,'/home/claude/w')
from view import lib,O
from PIL import Image,ImageDraw
import numpy as np
P='/home/claude/repo/graphics/object_events/pics/people/multiverse_test/multiverse_male_'
K=list(lib)[291]
H=lambda s:tuple(int(s[i:i+2],16) for i in(0,2,4))
M=['f800f8','100000','202830','384858','505860','687078','185870','108898','28d0e0','e8e8e0','90b0a8','a83030','103048']
F=['f800f8','100000','202830','384858','505860','687078','781858','d038a0','f858c8','e8e8e0','90b0a8','a83030','480838']
PAL={'male':[H(x) for x in M]+[(0,0,0)]*3,'female':[H(x) for x in F]+[(0,0,0)]*3}
cape=[np.array(Image.open(f'{O}{K}_slot_{s:03d}.png')) for s in range(9)]
def helmrows(s): return {0:18,1:17,2:18}[0 if s in(0,3,4) else 1 if s in(1,5,6) else 2]
def conv(a,s,var,off=0):
    o=np.zeros_like(a)
    m={4:12,5:9,6:10,7:5,8:4,9:3,10:3,11:2,12:2,13:1}
    top=np.where(a.any(1))[0][0]
    for y,x in zip(*np.nonzero(a)):
        v=a[y,x]
        if v in(1,2):
            hel=y<top+11
            if var=='cyan' or not hel: o[y,x]=7 if v==1 else 6
            else: o[y,x]=3 if v==1 else 2
        else: o[y,x]=m[v]
    if var=='char': # charcoal helmet: rim light + accent crest
        pass
    return o
def img(o,g='male'):
    p=np.array(PAL[g]+[],np.uint8);r=np.zeros(o.shape+(4,),np.uint8);r[...,:3]=p[o];r[...,3]=(o>0)*255
    return Image.fromarray(r)
if __name__=='__main__':
    W=Image.new('RGB',(9*130,4*130),(120,170,120))
    for r,(v,g) in enumerate((('cyan','male'),('char','male'),('cyan','female'),('char','female'))):
        for s in range(9):
            f=img(conv(cape[s],s,v),g).resize((128,128),0);W.paste(f,(s*130,r*130),f)
    W.save('cape.png')
    for s in(1,2):
        print(s)
        for r in cape[s]: print(''.join('%x'%v if v else '.' for v in r))
