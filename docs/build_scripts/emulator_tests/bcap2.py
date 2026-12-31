import sys
import os;HID=int(os.environ.get('HID','1'))
NAME,MAP,X,Y,ME,FOE,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]);sys.argv=['x']
exec(open('ch1.py').read().replace("'n0.st'","'h1.st'").split("ships()\ndo(")[0])
cmd(0xBEE3);cmd(0xBEE1,ME,70);b.step(20);b.warp(MAP,X,Y,200);b.step(30);cmd(0xBEE2,FOE,68,0)
S=SYM['gSprites'];SZ=0x44
import os,glob
for f in glob.glob(f'/tmp/bt/{NAME}*'):os.remove(f)
def hide():
    for i in range(2):
        s=b.rd(SYM['gBattlerSpriteIds']+i,1)[0]
        if s<64:
            a=S+s*SZ+0x3E;v=b.rd(a,1)[0]
            if v&1:b.wr(a,bytes([v|4]))
last=None;k=0
for i in range(N):
    for j in range(4):b.step(1);HID and hide()
    if i%14==13 and i<230:b.tap('A',2,1)
    if i>110 and i%4==0:b.img().save(f'/tmp/bt/{NAME}_{i:03d}.png')
