import sys
exec(open('story1.py').read().split("for g in(0,1):")[0])
o=[];WHO=int(sys.argv[1]) if len(sys.argv)>1 else 858
b.flag(fl('FLAG_NEXUS_DEVICE'),1);b.flag(0x860,1);b.var(v('VAR_EVERMERE_RIFT_STATE'),1);cmd(0xBEE3);cmd(0xBEE1,1575,100);[b.flag(0x868+q,1) for q in range(7)]
x,y,k={858:(4,10,'LEFT'),859:(12,10,'RIGHT'),860:(8,7,'UP')}[WHO]
b.warp('DrescoCity_RedDoor_1F',5,5,150);b.settle();b.warp('DrescoCity_Gym',x,y,150);b.step(8,(k,));b.step(12);b.tap('A',4,40);last=None
for i in range(700):
    m=(b.ow,b.lock,b.cb2 if 0 else hex(b.u32(S['gMain']+4)),hex(F(0)) if not b.ow else 0,b.map)
    if m!=last:
        nm=[l.split()[2] for l in open('bot.sym') if len(l.split())==3 and int(l.split()[0],16)&~1==int(m[2],16)&~1][:1];print(i,m,nm);last=m
    if b.ow and not b.lock:break
    if b.ow:b.tap('A',4,16)
    elif F(0) in ACT:b.wr(S['gActionSelectionCursor'],b'\0');b.step(4);b.tap('A',3,20)
    elif F(0) in MV:b.wr(S['gMoveSelectionCursor'],b'\1');b.step(4);b.tap('A',3,30)
    else:b.step(16);b.tap('B',2,2)
    if i%12==0:cap()
print('beaten',b.flag(0x500+WHO))
W=Image.new('RGB',(8*240,-(-len(o)//8)*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%8*240,i//8*160))
W.save('/tmp/fr/gymt.png')
