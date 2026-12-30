exec(open('new.py').read())
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]))
for i in range(0x200,0x208):pass
C=[('NebulaneBase',40,44,'LEFT'),('NebulaneBase',31,48,'RIGHT'),('NebulaneBase',54,25,'LEFT'),('NebulaneBase',55,26,'RIGHT'),('NebulaneBase',28,46,'DOWN'),('NebulaneBase',57,32,'DOWN'),('NebulaneBase',30,34,'DOWN'),('NebulaneBase',55,50,'DOWN'),('NebulaneBase',56,48,'DOWN'),('LittlerootTown',28,14,'LEFT'),('Route101',30,24,'RIGHT'),('OldaleTown',24,34,'RIGHT'),('OldaleTown',22,35,'LEFT')]
OPP=dict(LEFT='RIGHT',RIGHT='LEFT',UP='DOWN',DOWN='UP');bad=0
for m,x,y,k in C:
    a,c=DV[k]
    for (sx,sy),q in(((x,y),k),((x+a,y+c),OPP[k])):
        b.warp(m,sx,sy,90);b.step(30)
        p=b.pos;b.step(30,(q,));b.step(20);r=b.pos==p and p==(sx,sy);bad+=not r
        print(m,(sx,sy),q,'blocked' if r else f'!! {p}->{b.pos}')
        if (m,x,y)==('NebulaneBase',40,44):cap()
print('bad',bad)
for m,x,y in(('NebulaneBase',38,21),('NebulaneBase',12,16),('NebulaneBase',35,36),('LittlerootTown',28,17),('LittlerootTown',28,16),('OldaleTown',14,19),('Route102',35,30),('DrescoCity',9,18),('DrescoCity',18,9)):
    b.warp(m,x,y,90);b.step(80);print(m,b.pos);cap()
W=Image.new('RGB',(4*240,(len(o)+3)//4*160))
for i,s in enumerate(o):W.paste(Image.fromarray(s),(i%4*240,i//4*160))
W.save('/tmp/fr/rt.png')
