import sys;sys.argv=['x'];exec(open('/home/claude/emu/warps.py').read().split("sel=sys")[0])
b.var(0x40F9,0);b.warp('DrescoCity_RedDoor_2F',6,4);b.settle();b.goto((6,3));b.tap('UP',4,20)
for _ in range(30):
    b.tap('A',4,60)
    if b.var(0x40F9)==1 and b.ow and not b.lock:break
b.settle();print('bookcase',b.var(0x40F9),b.pos);S.append(b.img());b.goto((5,2));b.move('UP');b.step(170);b.settle();print(b.map,b.pos)
for _ in range(6):
    if not b.move('UP') or b.lock:break
for _ in range(80):
    b.step(40)
    if b.ow and not b.lock:
        b.step(60)
        if b.ow and not b.lock:break
    if _ in(8,):S.append(b.img())
    b.tap('A',4,10)
S.append(b.img());print('hologram done',b.var(0x40F9),b.pos,b.lock);b.goto((7,10));b.move('DOWN');b.move('DOWN');b.step(170);print('can leave ->',b.map,b.pos)
W=Image.new('RGB',(3*240,160))
for i,q in enumerate(S[:3]):W.paste(q,(i*240,0))
W.save('w.png')
