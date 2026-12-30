exec(open('trip.py').read().split("\nif __name__=='__main__'")[0])
o=[];S2={l.split()[2]:int(l.split()[0],16) for l in open('bot.sym') if len(l.split())==3}
b.flag(0x860,1);b.var(0x405B,0);b.warp('NebulaneBase_LaunchPad',12,16,150);b.step(16*4+10,('UP',));b.step(320);b.tap('A',4,2)
H=[0];pv=[0]
def c(s):
    if s['scene']==2:
        if s['inv']>pv[0]:H[0]+=1
        pv[0]=s['inv']
        if s['t'] in(200,420):cap()
        return ()           # hands off
    return pilot(s)
TOUR=False;r=flight(None,c);print('hands-off flight hits',H,'landed',b.map,b.pos)
b.step(200)
# whiteout -> Mom
for g,h in((0,'LittlerootTown_BrendansHouse_1F'),(1,'LittlerootTown_MaysHouse_1F')):
    b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.warp('Route101',20,20,150);b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([g]));b.warp('Route101',20,21,150);cap()
    b.var(0x405B,0x1452 if g else 0x0413);b.warp('Route101',20,20,150);cap()
    cmd(0xBEE3);cmd(0xBEE1,SP['CINDRITE'],5);cmd(0xBEE2,SP['DEWLUNE'],70,0);b.step(200);
    for i in range(40):
        b.step(14);
        if i%4==0 and i<24:cap()
    for i in range(140):
        if b.ow:break
        b.tap('A',4,30)
    b.step(200);print(b.map,b.pos,b.lock)
    for i in range(9):b.step(60);cap();b.tap('A',4,60)
    print(b.lock)
n=len(o);W=Image.new('RGB',(6*240,-(-n//6)*160))
for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%6*240,i//6*160))
W.save('/tmp/fr/pol2.png')
