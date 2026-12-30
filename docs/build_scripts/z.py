import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
from PIL import ImageDraw
out=[]
A=sys.argv[1:]
for a in A:
    n,x0,y0,x1,y1=a.split(',');x0,y0,x1,y1=map(int,(x0,y0,x1,y1));l=json.load(open(R+f'data/maps/{n}/map.json'))['layout'];m=Map(l)
    im=m.render(m.d[y0:y1+1,x0:x1+1]).resize(((x1-x0+1)*48,(y1-y0+1)*48),0);g=ImageDraw.Draw(im)
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):g.text(((x-x0)*48+1,(y-y0)*48),f'{int(m.d[y,x])&1023}{"#" if m.d[y,x]&3072 else ""}',fill=(255,255,0))
    out.append(im)
W=Image.new('RGB',(sum(i.size[0]+8 for i in out),max(i.size[1] for i in out)));x=0
for i in out:W.paste(i,(x,0));x+=i.size[0]+8
W.save('/tmp/fr/z.png');print(W.size)
