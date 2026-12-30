exec(open('sea1.py').read().split("if __name__")[0])
o.clear();SEL=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sMvSelected'][0]
b.flag(F_('FLAG_ADVENTURE_STARTED'),1);b.flag(F_('FLAG_NEXUS_DEVICE'),1);b.flag(F_('FLAG_CHAPTER1_COMPLETE'),1)
def look(m,x,y,full=True,zoom=False):
    b.warp(m,x,y,420);b.tap('START',6,140)
    if zoom:snap(m+' menu')
    b.wr(SEL,bytes([4]));b.tap('A',6,90);snap(m)
    if zoom:
        b.tap('A',6,60);snap('zoom');b.tap('A',6,60);b.tap('R',6,60);snap('other page');b.tap('A',6,60);snap('zoom');b.tap('A',6,60)
    if full:
        b.tap('SELECT',6,150);b.tap('A',6,60);b.tap('A',6,150);snap('full');b.tap('B',6,240)
    else:b.tap('B',6,90);b.tap('B',6,150)
    b.settle()
look('NeonCity',32,40,False,True)
b.warp('Route102',36,7,420);go('UP',2);b.step(300);b.settle();b.tap('START',6,140);b.wr(SEL,bytes([4]));b.tap('A',6,90);snap('in the cave');b.tap('B',6,90);b.tap('B',6,150)
b.warp('LittlerootTown',12,20,420);b.tap('START',6,140);snap('on the water');b.tap('B',6,150)
b.warp('CorruptedWorld',20,20,420);b.tap('START',6,140);snap('cw');b.wr(SEL,bytes([4]));b.tap('A',6,90);snap('cw map');b.tap('B',6,90);b.tap('B',6,150)
for x,y in((38,9),(60,20),(34,23),(46,47)):b.warp('DrescoCity',x,y,420);snap('d')
sheet('/tmp/fr/mw.png',c=4)
