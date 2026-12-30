src=open('tide.py').read();exec(src.split("def wheel")[0]);from nav import *
ok,obs=grid('Tidehaven_Gym');import re
def state(low):
    s=open('/home/claude/repo/data/maps/Tidehaven_Gym/scripts.inc').read();s=s[s.index('TideGym_LowWater:' if low else 'TideGym_HighWater:'):].split('return')[0]
    for x,y,_,f in re.findall(r'setmetatile (\d+), (\d+), (\d+), (\w+)',s):ok[int(y),int(x)]=f=='FALSE'
def W_(x,y):
    r=walk(b,ok,obs,x,y);
    if r is not True:dofight('at %s'%(b.pos,));r=walk(b,ok,obs,x,y)
    print((x,y),r,b.pos)
def wheel(d,low):
    b.tap(d,4,20);b.tap('A',4,90)
    for _ in range(8):
        b.tap('A',4,60);b.step(40)
        if not b.lock:break
    state(low);b.step(60);snap('wheel')
def dofight(n):
    b.step(40)
    if not b.ow or b.lock:
        for k in range(60):
            b.step(20)
            if not b.ow:break
            b.tap('A',4,16)
        b.step(420);cap()
        for k in range(200):
            if b.ow and not b.lock:break
            b.tap('A',4,24)
    print(n,b.pos)
b.warp('Tidehaven_Gym',8,20,240);W_(3,17);W_(2,14);wheel('LEFT',1);W_(11,14);W_(14,17)
for _ in range(5):b.tap('A',4,50)
snap('islet');print('item',b.flag(0xE9));W_(14,13);wheel('RIGHT',0);sheet('/tmp/fr/t1.png');o.clear()
W_(12,9);W_(3,9);wheel('LEFT',1);W_(5,6);W_(8,6);b.tap('UP',4,20);b.tap('A',4,60);cap();dofight('delmar');snap('after');print('friend var',b.var(0x40A1),'tm',b.flag(0x1E0),'badge',b.flag(0x869))
W_(5,9);wheel('LEFT',0) if 0 else None
b.warp('Tidehaven_Gym',8,20,200);go('DOWN',4);b.step(220);snap('out');go('DOWN',1);b.step(80);snap('friend')
for k in range(12):b.tap('A',4,70);cap()
sheet('/tmp/fr/t2.png')
