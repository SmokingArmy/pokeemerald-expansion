exec(open('new.py').read())
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')}
for i in range(8):b.flag(0x867+i,1)
import sys
q=int(sys.argv[1])
for me,foe,l,sh in[((1573,1573,60,0),(1583,1584,20,0),(1584,1583,40,0),(1573,1573,60,1),(1584,1584,30,1))[q]]:
    b.warp('GalaxyRoute',62,45,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,me,l);b.step(30);cmd(0xBEE2,foe,l,sh);b.step(60)
    for i in range(500):
        if f(0) in ACT:break
        b.step(5)
        if i in(40,90,130):cap()
        if i%20==19:b.tap('B',2,3)
    b.step(20);cap();b.step(17);cap()
W=Image.new('RGB',(5*360,(len(o)+4)//5*240))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((360,240),0),(i%5*360,i//5*240))
W.save('/tmp/fr/cosb%d.png'%q)
