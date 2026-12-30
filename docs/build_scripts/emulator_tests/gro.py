exec(open('new.py').read())
cmd(0xBEE3);b.var(V,3);b.flag(0x860,0);b.wr(b.u32(SYM['gSaveBlock2Ptr'])+8,bytes([0]))
b.warp('EvermereStarterGrove',18,22,150);b.settle();print(b.pos,b.var(V))
last=None
def watch(n):
    global last
    for _ in range(n//10):
        b.step(10);im=np.array(b.img().convert('RGB'))
for i in range(14):
    if b.lock:break
    b.step(18,('UP',))
print('lock',b.lock,b.pos)
for i in range(34):
    b.step(70);cap()
    if not b.lock and i>3:break
    b.tap('A',4,20)
print(b.pos,b.objs())
