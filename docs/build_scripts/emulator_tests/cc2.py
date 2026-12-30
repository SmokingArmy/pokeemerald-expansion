exec(open('cosm.py').read().split("if 'b' in")[0])
b.wr(S['sLightingPreview'],bytes([13]));SA=S
import ctypes as C
# real wild encounters: walk in the grass, count what shows up
NMS={Q+i:n for i,n in enumerate('SKITWREN NOVAWREN CAPCLAW NEBCLAW GECURL STARCURL THISTLOP VOIDLOP CAIRNLET RIFTCAIRN DRIFTRAY ASTRORAY'.split())}
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import collections
cmd(0xBEE3);cmd(0xBEE1,1574,30)
def wild(m,x,y,n=14):
    c=collections.Counter();b.warp(m,x,y,150);p0=(x,y);t=0
    while sum(c.values())<n and t<400:
        t+=1
        for k in('LEFT','RIGHT'):b.step(18,(k,))
        if not b.ow:
            for i in range(300):
                if F(0) in ACT:break
                b.step(8);b.tap('B',1,1) if i%6==5 else 0
            pm=struct.unpack('<I',b.rd(S['gEnemyParty'],4))[0] if 0 else 0
            sp=struct.unpack('<H',b.rd(S['gBattleMons']+BMS,2))[0];c[NMS.get(sp,sp)]+=1;leave();b.step(30)
            if sum(c.values())%5==0:b.warp(m,x,y,120)
    print(m,dict(c))
# size of a battle mon from the elf
r=subprocess.run("cd /home/claude/repo && arm-none-eabi-nm -S pokeemerald.elf | grep ' gBattleMons$'",shell=True,capture_output=True,text=True).stdout.split();BMS=int(r[1],16)//4
wild('GalaxyRoute',*GR) if 0 else None
import json
def grass(l):
    import mapr
    m=mapr.Map(l);import numpy as np
    g=np.array(m.d);L=[q for q in json.load(open('/home/claude/repo/data/layouts/layouts.json'))['layouts'] if q.get('id')==l][0];w=L['width'];g=g.reshape(-1,w);A=[np.fromfile('/home/claude/repo/'+t.dir+'metatile_attributes.bin','<u2')&0xFF for t in(m.P,m.S)]
    import collections as cl;
    e=lambda v:A[0][v] if v<len(A[0]) and v<512 else A[1][v-512]
    print(l,cl.Counter(int(e(int(q)&1023)) for q in g.ravel()).most_common(6),A[0].shape)
    for y in range(3,g.shape[0]-3):
        for x in range(3,w-3):
            if all(e(int(g[y,x+d])&1023)in GS and (int(g[y,x+d])>>10&3)==0 for d in(-1,0,1)):yield x,y
GS=(11,)
for m,l in(('GalaxyRoute','LAYOUT_GALAXY_ROUTE'),):
    P_=list(grass(l));print(len(P_));P_=P_ or [(20,20)];x,y=P_[len(P_)//2];wild(m,x,y,24)
b.var(v('VAR_NEBULANE_HQ_STATE'),1);cmd(0xBEE1,Q+1,20)
b.warp('NebulaneBase_HQ',9,8,150);b.step(18,('UP',));b.tap('UP',4,20)
for _ in range(40):
    b.tap('A',4,150)
    if not b.lock:break
print('balls flag',b.flag(0x47))
b.warp('VerdantExpanse',22,24,150);cmd(0xBEE3);cmd(0xBEE1,1574,30);cmd(0xBEE1,Q+4,9);cmd(0xBEE1,Q+6,9);o.clear()
cmd(0xBEE2,Q+5,3,0);b.step(140)
for i in range(300):
    if F(0) in ACT:break
    b.step(8);b.tap('B',1,1) if i%6==5 else 0
cap();b.tap('R',6,200);cap()
for i in range(90):
    b.step(30)
    if i%3==0:cap()
    if F(0) in ACT:b.tap('R',6,120)
    else:b.tap('A',3,30) if i<40 else b.tap('B',3,30)
    if b.ow:break
print('back',b.ow);b.step(60);b.tap('START',6,90);cap();b.tap('A',6,150);cap()
[b.tap('B',6,60) for _ in range(3)]
PC=lambda:[struct.unpack('<H',b.rd(S['gPlayerParty']+i*100+0,2))[0] for i in range(3)]
b.settle();b.warp('EvermereLakeside',22,30,150);b.tap('START',6,90)
save('/tmp/fr/cc.png',6)
