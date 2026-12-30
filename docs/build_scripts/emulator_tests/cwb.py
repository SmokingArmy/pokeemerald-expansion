exec(open('new.py').read())
J=json.load(open('/home/claude/w/vr/cw.json'))
f=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
ACT={int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' HandleInputChooseAction')}
for i in range(8):b.flag(0x867+i,1)
b.warp('CorruptedWorld',*J['A'],200);b.settle();cmd(0xBEE3);cmd(0xBEE1,1584,45);b.step(30);cap();cmd(0xBEE2,93,40,0);b.step(60)
for i in range(400):
    if f(0) in ACT:break
    b.step(5)
    if i%20==19:b.tap('B',2,3)
b.step(20);cap()
W=Image.new('RGB',(960,320))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((480,320),0),(i*480,0))
W.save('/tmp/fr/cwb.png')
