exec(open('tide2.py').read().split("b.warp('Tidehaven_Gym',8,20,240)")[0])
sb=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='gSaveBlock2Ptr'][0]
def scene(tag):
    for k in range(80):
        if not b.ow:break
        b.tap('A',4,30)
    b.step(420);cap();n=0
    for k in range(900):
        if b.ow and not b.lock:break
        b.tap('A',4,14)
        if k%6==5:b.tap(['DOWN','RIGHT','UP','LEFT'][k//6%4],3,4)
        if k%18==0 and not b.ow and n<14:cap();n+=1
    snap(tag);print(tag,'state',b.var(0x40A1),k)
g,lv,sp=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
b.wr(b.u32(sb)+8,bytes([g]));cmd(0xBEE3);cmd(0xBEE1,sp,lv);b.warp('Route103Coast',31,19,240);go('DOWN',2);b.step(60);scene('first')
b.flag(0x869,1);b.var(0x40A1,2);b.warp('Tidehaven',45,17,240);go('DOWN',1);b.step(60);scene('second')
sheet('/tmp/fr/ha%d.png'%g)
