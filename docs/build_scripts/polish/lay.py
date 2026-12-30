import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
from PIL import ImageDraw
def sheet(ns,p,w=1300):
    W=Image.new('RGB',(w,1500),(40,40,40));x=y=mh=0;d=ImageDraw.Draw(W)
    for n in ns:
        i=Map('LAYOUT_'+n).render()
        if x+i.width>w:x=0;y+=mh+18;mh=0
        W.paste(i,(x,y+12));d.text((x,y),n,fill='white');x+=i.width+10;mh=max(mh,i.height)
    W.crop((0,0,w,y+mh+16)).save(p)
if __name__=='__main__':sheet(sys.argv[2:],sys.argv[1])
