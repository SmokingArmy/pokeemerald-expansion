from story import *
exec(open('shoot2.py').read().split("NB=json")[0].replace("Film('bot.gba','u.sav')","Bot('bot.gba','u.sav')").replace('from film import *',''))
b.flag(0x860,1);b.var(0x4083,5);o=[];lab=[]
def cap(t):o.append(b.img().convert('RGB'));lab.append(f'{t} {b.pos}')
def walk(m,x,y,keys,t):
    b.warp(m,x,y,200);b.settle();b.step(60)
    for i,k in enumerate(keys):
        b.move(k)
        if b.lock:b.settle()
        b.step(6);cap(t)
walk('LittlerootTown',14,7,['LEFT']*4+['RIGHT']*3,'town')
walk('LittlerootTown',29,8,['DOWN','DOWN','UP','LEFT','RIGHT'],'path')
walk('Route101',10,17,['UP']*5,'r101')
walk('GalaxyRoute',14,58,['UP','UP','LEFT','LEFT','RIGHT','UP'],'galaxy')
walk('DrescoCity',20,20,['DOWN','LEFT','LEFT','UP','UP','RIGHT','RIGHT','DOWN'],'dresco')
W=Image.new('RGB',(6*240,(len(o)+5)//6*172))
from PIL import ImageDraw
d=ImageDraw.Draw(W)
for i,s in enumerate(o):W.paste(s,(i%6*240,i//6*172));d.text((i%6*240+2,i//6*172+160),lab[i],fill=(255,255,0))
W.save('/tmp/fr/big.png');print(len(o))
