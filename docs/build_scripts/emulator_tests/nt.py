exec(open('new.py').read())
from PIL import Image
b.flag(0x860,1);A=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sLightingPreview'][0]
S=[('LittlerootTown',22,33),('LittlerootTown',27,28),('OldaleTown',33,20),('OldaleTown',12,19),('OldaleTown',30,31),('Route102',57,9),('EvermereLakeside',12,14)]
for h in(23,12):
    b.wr(A,bytes([h]))
    for m,x,y in S:
        try:b.warp(m,x,y,260);b.step(320);cap();print(m,b.pos)
        except Exception as e:print(m,repr(e))
n=len(o);W=Image.new('RGB',(4*245,((n+3)//4)*165))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((240,160)),((i%4)*245,(i//4)*165))
W.resize((W.width*2,W.height*2),0).save('/tmp/fr/nt.png')
