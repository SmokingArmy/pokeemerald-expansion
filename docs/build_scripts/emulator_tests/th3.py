exec(open('trip.py').read().split("\nif __name__")[0]);TOUR=False
o.clear() if isinstance(o,list) else None
b.var(0x40DF,1)
b.warp('NebulaneBase_LaunchPad',12,13,200);b.step(40,('UP',));b.step(200);[b.tap('DOWN',4,12) for _ in range(3)];cap();b.tap('A',4,2)
marks={(0,3),(0,130),(1,60),(2,200),(3,60),(3,150),(3,200),(4,30),(4,70),(4,110),(5,30),(5,110),(5,170),(5,220)}
def c(s):
    if (s['scene'],s['t']) in marks:cap()
    return pilot(s)
print(flight(None,c)[0::2]);b.step(20);cap();b.step(200);cap();print('after',b.map,b.pos,b.var(0x40FD))
W=Image.new('RGB',(5*360,(len(o)+4)//5*244))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((360,240),0),(i%5*360,i//5*244))
W.save('/tmp/fr/z.png')
