exec(open('bgw.py').read().split("def bt(")[0])
import subprocess,re,sys
open('/tmp/sp2.c','w').write('#include "constants/global.h"\n#include "constants/species.h"\nint a=SPECIES_SKITWREN;\nint c=ITEM_ULTRA_BALL;\n'.replace('\nint c=ITEM_ULTRA_BALL;',''))
r=subprocess.run('cd /home/claude/repo && arm-none-eabi-gcc -Iinclude -include include/config/general.h -S -o - /tmp/sp2.c | grep -A1 "^a:"',shell=True,capture_output=True,text=True).stdout;Q=int(re.search(r'\.word\s+(\d+)',r)[1]);print('first id',Q)
WH=[('Route101',9,12),('Route101',9,12),('EvermereLakeside',16,33),('GalaxyRoute',14,48),('VerdantExpanse',22,24),('VerdantExpanse',22,24),('Route102',34,12),('GalaxyRoute',14,48),('GalaxyRoute',14,48),('GalaxyRoute',14,48),('Route101',20,20),('GalaxyRoute',14,48)]
b.wr(S['sLightingPreview'],bytes([13]))
def save(p,n):
    W=Image.new('RGB',(n*240,-(-len(o)//n)*160))
    for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%n*240,i//n*160))
    W.save(p)
def leave():
    for _ in range(40):
        if b.ow:break
        if F(0) in ACT:b.wr(S['gActionSelectionCursor'],b'\3');b.step(4);b.tap('A',3,40)
        b.step(20);b.tap('B',2,2)
if 'b' in sys.argv:
    for k in range(12):
        m,x,y=WH[k];b.warp(m,x,y,200);cmd(0xBEE3);cmd(0xBEE1,Q+(k+1)%12,20);cmd(0xBEE2,Q+k,12,0);b.step(140)
        for i in range(300):
            if F(0) in ACT:break
            b.step(8);b.tap('B',1,1) if i%6==5 else 0
        b.step(30);cap();leave();print(k,b.ow)
    save('/tmp/fr/cb.png',4)
if 'w' in sys.argv:
    for k in range(12):
        b.warp('EvermereLakeside',22,30,120);cmd(0xBEE3);cmd(0xBEE1,Q+k,20);b.warp('EvermereLakeside',22,30,150)
        b.step(44,('DOWN',));cap();b.step(50,('LEFT',));cap();b.step(60,('UP',));cap()
    o=[q[30:130,60:180] for q in o]
    W=Image.new('RGB',(12*120,3*100))
    for i,q in enumerate(o):W.paste(Image.fromarray(q),(i//3*120,i%3*100))
    W.resize((2160,450),0).save('/tmp/fr/cw.png')
