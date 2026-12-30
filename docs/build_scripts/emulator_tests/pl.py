exec(open('new.py').read())
import sys;g=int(sys.argv[1]);b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.var(0x40FB,1);b.flag(0x26,1)
def info():
    oe=b.rd(SYM['gObjectEvents'],0x24*16);ply=b.rd(SYM['gPlayerAvatar'],8);sid=b.rd(SYM['gObjectEvents']+ply[5]*0x24+4,1)[0]
    p=b.rd(SYM['gSprites']+sid*0x44+5,1)[0]>>4
    un=struct.unpack('<16H',b.rd(SYM['gPlttBufferUnfaded']+0x200+p*32,32));fa=struct.unpack('<16H',b.rd(SYM['gPlttBufferFaded']+0x200+p*32,32));print(b.map,'pal',p,[hex(v) for v in un[:8]],un==fa);cap()
for m,x,y in(('LittlerootTown',29,24),('NebulaneBase',40,22),('NebulaneBase_HQ',9,8),('LittlerootTown_BrendansHouse_1F',5,5),('GalaxyRoute',14,60),('DrescoCity_RedDoor_Lab',7,6)):
    b.warp(m,x,y,150);b.settle();b.step(60);info()
W=Image.new('RGB',(6*240,160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i*240,0))
W.save(f'/tmp/fr/pl{g}.png')
