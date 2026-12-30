exec(open('cosm.py').read().split("if 'b' in")[0])
b.var(v('VAR_NEBULANE_HQ_STATE'),1);b.flag(fl('FLAG_NEXUS_DEVICE'),1)
CR=v('VAR_EVER_GRANDE_CITY_STATE')
def talk(n=14,every=1):
    for i in range(n):
        b.tap('A',4,150);cap() if 1 else 0
        if not b.lock:break
def tech():
    b.warp('NebulaneBase_HQ',9,8,150);b.step(18,('UP',));b.tap('UP',4,20);b.tap('A',4,120);cap();talk(40);b.settle();print('research',b.var(CR),'flags',[b.flag(q) for q in(0x45,0x46,0x47,0x48)],'lock',b.lock)
b.wr(S['sLightingPreview'],bytes([13]))
tech();n1=len(o)
cmd(0xBEE3);cmd(0xBEE1,Q+1,20);tech()
for k in(3,5):cmd(0xBEE1,Q+k,20)
tech()
for k in(7,9,11):
    cmd(0xBEE3) if k==9 else 0
    cmd(0xBEE1,Q+k,20)
tech();print(len(o));save('/tmp/fr/cq.png',7)
o.clear();b.warp('NebulaneBase_HQ',7,9 if 0 else 8,120);cap()
# battles on Verdant at three hours
for h in(13,20,23):
    b.wr(S['sLightingPreview'],bytes([h]));b.warp('VerdantExpanse',22,24,200);cmd(0xBEE3);cmd(0xBEE1,Q+7,20);cmd(0xBEE2,Q+5,12,0);b.step(140)
    for i in range(300):
        if F(0) in ACT:break
        b.step(8);b.tap('B',1,1) if i%6==5 else 0
    b.step(30);cap();leave()
save('/tmp/fr/cv.png',4)
