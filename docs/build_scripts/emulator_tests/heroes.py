exec(open('new.py').read())
o=[];b.flag(0x860,1)
for g in(0,1):
    for m,x,y in(('DrescoCity',30,30),('NebulaneBase',20,20)):
        b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.warp(m,x,y,150);b.step(120)
        for k in('DOWN','LEFT','UP'):
            b.step(22,(k,));cap()
b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]));n=len(o)
W=Image.new('RGB',(6*240,-(-n//6)*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%6*240,i//6*160))
W.save('/tmp/fr/heroes.png')
