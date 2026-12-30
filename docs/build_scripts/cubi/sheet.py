from PIL import Image;import numpy as np
G='/home/claude/repo/graphics/pokemon/'
def pal(p):return [tuple(map(int,l.split())) for l in open(p).read().split('\n')[3:19]]
def rend(a,p):
    c=np.array([q+(255,) for q in p],np.uint8);c[0]=0;return Image.fromarray(c[a%16])
import sys;sys.argv+=["cubilume,cubivault,cubiverse"]
N=sys.argv[1].split(',');W=Image.new('RGBA',(1700,len(N)*560),(150,190,140,255))
for k,n in enumerate(N):
    d=G+n+'/'
    for v,(sfx,osf) in enumerate((('normal','overworld_normal'),('shiny','overworld_shiny'))):
        p=pal(d+sfx+'.pal');f=np.array(Image.open(d+'anim_front.png'));b=np.array(Image.open(d+'back.png'));o=np.array(Image.open(d+'overworld.png'));x=8;y=k*560+v*270+6
        for a in(f[:64],f[64:],b):W.alpha_composite(rend(a,p).resize((256,256),0),(x,y));x+=262
        i=rend(o,pal(d+osf+'.pal'));W.alpha_composite(i.resize((i.width*4,i.height*4),0),(x,y+60))
        if v==0:
            q=Image.open(d+'icon.png');W.alpha_composite(rend(np.array(q),np.array(q.getpalette()[:48]).reshape(16,3).tolist() and [tuple(c) for c in np.array(q.getpalette()[:48]).reshape(16,3).tolist()]).resize((128,256),0),(1570,y))
W.convert('RGB').save('/tmp/fr/sheet.png')
