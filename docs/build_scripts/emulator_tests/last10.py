exec(open('tide2.py').read().split("b.warp('Tidehaven_Gym',8,20,240)")[0])
b.flag(0x869,1);b.flag(F_('FLAG_NEXUS_DEVICE'),1);cmd(0xBEE3);cmd(0xBEE1,150,40)
b.warp('Tidehaven_Gym',8,6,240);b.tap('UP',4,20)
for _ in range(9):b.tap('A',4,60)
print('tm',b.flag(0x1E0));cap()
for _ in range(6):b.tap('B',4,60)
b.warp('GlimmerCave',13,4,240);b.tap('UP',4,20);b.tap('A',4,60)
for k in range(40):
    b.step(20)
    if not b.ow:break
    b.tap('A',4,16)
b.step(500)
for k in range(40):
    if b.ow and not b.lock:break
    b.tap('B',4,30);b.tap('DOWN',3,5);b.tap('RIGHT',3,5);b.tap('A',4,40)
b.step(60);snap('ran');print('flag',b.flag(0x1DA),len(b.objs()))
import struct
b.warp('Tidehaven',30,20,200);b.tap('START',4,90);cap()
CB=lambda:b.u32(SYM['gMain']+4)&~1
st=CB()
for row in range(9):
    b.tap('A',4,170);cap()
    if CB()!=st:
        b.step(100);cap()
    for _ in range(3):b.tap('B',4,60)
    if b.ow and not b.lock:b.step(30);b.tap('START',4,90)
    for _ in range(row+1):b.tap('DOWN',4,10)
sheet('/tmp/fr/l10.png')
