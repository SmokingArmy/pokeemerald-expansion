exec(open('story1.py').read().split("for g in(0,1):")[0])
o=[];b.flag(0x860,1);b.flag(0x500+858,1);b.flag(0x500+859,1);b.flag(fl('FLAG_NEXUS_DEVICE'),1);b.var(v('VAR_EVERMERE_RIFT_STATE'),1)
def bt(m,x,y,h,sp,me):
    b.wr(S['sLightingPreview'],bytes([h]));b.warp(m,x,y,200);cmd(0xBEE3);cmd(0xBEE1,me,5);cmd(0xBEE2,sp,4,0);b.step(140);cap()
    for i in range(300):
        if F(0) in ACT:break
        b.step(8);b.tap('B',1,1) if i%6==5 else 0
    b.step(20);cap()
    for _ in range(30):
        if b.ow:break
        if F(0) in ACT:b.wr(S['gActionSelectionCursor'],b'\3');b.step(4);b.tap('A',3,40)
        b.step(20);b.tap('B',2,2)
bt('Route101',14,33,21,261,1574)
W=Image.new('RGB',(4*480,3*320))
for i,q in enumerate(o[:12]):W.paste(Image.fromarray(q).resize((480,320),0),(i%4*480,i//4*320))
W.save('/tmp/fr/bgt.png')
