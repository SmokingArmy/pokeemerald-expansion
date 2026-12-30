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
look('LittlerootTown',12,12,zoom=True);look('DrescoCity',52,62);look('Tidehaven',34,22);look('Route102',22,34,False)
look('NebulaneBase',30,40,zoom=True);look('NeonCity',32,40);look('GalaxyRoute',30,30,False);look('GlimmerCave',10,10,False);look('DrescoCity_RedDoor_1F',4,4,False)
sheet('/tmp/fr/mw.png',c=5)
