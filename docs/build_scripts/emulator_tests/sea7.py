src=open('sea5.py').read().split("# grass")[0]
src=src.replace("range(500)","range(150)")
exec(src)
print('beaten',{n:b.flag(0x500+i) for n,i in dict(DALE=616,WREN=36,BRAM=491,OLLIE=336,FINN=319).items()})
o.clear()
b.flag(F_('FLAG_CHAPTER1_COMPLETE'),0);b.warp('EvermereLakeside',18,34,260);go('DOWN',3);b.step(60);snap('closed');mash(20);print(b.pos)
b.flag(F_('FLAG_CHAPTER1_COMPLETE'),1);b.warp('EvermereLakeside',18,33,260);go('DOWN',5);snap('over');go('UP',2);snap('back')
A=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sLightingPreview'][0]
b.wr(A,bytes([23]));b.var(0x4091,3)
for m,x,y in(('Tidehaven',53,36),('Tidehaven',44,33),('Tidehaven',20,28),('Route103Coast',34,30)):b.warp(m,x,y,260);b.step(320);snap('n')
b.wr(A,bytes([19]));b.warp('Tidehaven',32,33,260);b.step(320);snap('dusk')
b.tap('START',4,60);snap('menu')
sheet('/tmp/fr/s7.png')
