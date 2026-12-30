import sys;sys.path.insert(0,'/home/claude/w/match')
from view import *
M='graphics/object_events/'
def row(g,s,fr,z=11):
    im=rgb(M+f'pics/people/multiverse_test/multiverse_{g}_{s}.png',M+f'palettes/multiverse_{g}_{s}.pal')
    o=Image.new('RGB',(len(fr)*(32*z//1),32*z))
    d=ImageDraw.Draw(o)
    for k,f in enumerate(fr):
        o.paste(im.crop((f*32,0,f*32+32,32)).resize((32*z,32*z),0),(k*32*z,0))
        for y in range(0,32,4):d.text((k*32*z,y*z),str(y),fill=(255,0,0))
        for x in range(0,32,4):d.text((k*32*z+x*z,0),str(x),fill=(0,0,255))
    return o
R=[row(g,s,f) for g in('male','female') for s,f in(('normal',(0,1,2,3)),('machbike',(0,1,2,3)))]
W=Image.new('RGB',(R[0].width,sum(r.height for r in R)));y=0
for r in R:W.paste(r,(0,y));y+=r.height
W.save('/tmp/fr/z.png')
T='graphics/trainers/';W=Image.new('RGB',(1600,1300));
for i,n in enumerate(('brendan','may')):
    b=rgb(T+f'back_pics/{n}.png',T+f'palettes/{n}.pal');f=rgb(T+f'front_pics/{n}.png',T+f'palettes/{n}.pal')
    L=[f.crop((0,0,64,44))]+[b.crop((0,64*k,64,64*k+44)) for k in range(4)]
    for k,l in enumerate(L[:3]):
        W.paste(l.resize((530,364),0),(k*533,i*650))
        d=ImageDraw.Draw(W)
        for q in range(0,64,8):d.text((k*533+q*8.28,i*650),str(q),fill=(0,0,255));d.text((k*533,i*650+min(q,43)*8.28),str(q),fill=(255,0,0))
    for k,l in enumerate(L[3:]):W.paste(l.resize((410,282),0),(k*420,i*650+366))
W.save('/tmp/fr/zb.png')
