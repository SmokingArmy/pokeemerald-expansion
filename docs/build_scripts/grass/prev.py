import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
import numpy as np
SRC=[(131,238,180),(164,230,139),(148,213,131),(148,197,131),(90,205,131),(74,180,123),(65,164,98),(32,172,98),(49,148,90),(41,123,90),(41,106,82),(41,82,74)]
ST=dict(E=(16,0,16,16,0),BEL=(5,12,15,11,0),COA=(14,1,16,16,3),R2=(11,0,15,11,0))
def tr(c,s,w=16):
    r,g,b=[int(v)//8 for v in c];a,q,gg,bb,bg=s;n=[(r*a+g*q)//16,g*gg//16,(b*bb+g*bg)//16];n=[min(31,(o*(16-w)+m*w)//16) for o,m in zip((r,g,b),n)];return tuple(v*8 for v in n)
def paint(l,f):
    m=Map(l);a=np.array(m.render().convert('RGB'));o=a.copy()
    for c in SRC:
        k=(np.abs(a.astype(int)-c).max(2)<=4)
        for y in range(m.h):
            q=k[y*16:y*16+16];s,w=f(y,m.h);o[y*16:y*16+16][q]=tr(c,ST[s],w)
    return Image.fromarray(o)
g=lambda s,a,b:(lambda y,h:(s,int(max(0,min(16,round((y-a)/(b-a)*16))))))
L=[('LAYOUT_ROUTE101',lambda y,h:('BEL',int(max(0,min(14,round((42-y)/34*14)))))),('LAYOUT_OLDALE_TOWN',lambda y,h:('BEL',14)),('LAYOUT_ROUTE102',lambda y,h:('BEL',int(max(0,min(14,(y-28))))) if y>=28 else ('R2',int(max(0,min(16,(28-y)*1.3))))),('LAYOUT_ROUTE103_COAST',g('COA',20,46)),('LAYOUT_TIDEHAVEN',lambda y,h:('COA',16))]
W=Image.new('RGB',(2000,1450),(20,24,32));x=y=mh=0
for l,f in L:
    i=paint(l,f);i=i.resize((i.width*7//10,i.height*7//10))
    if x+i.width>2000:x=0;y+=mh+10;mh=0
    W.paste(i,(x,y));x+=i.width+10;mh=max(mh,i.height)
W.save('/tmp/fr/all.png')
