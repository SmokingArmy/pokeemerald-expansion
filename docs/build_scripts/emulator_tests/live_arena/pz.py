exec(open('/home/claude/emu/qol/l3.py').read())
vs=open(R+'include/constants/vars.h').read()
import re
V={k:int(v,16) for k,v in re.findall(r'#define (VAR_LIVE_ARENA_\w+)\s+(0x\w+)',vs)};print(V)
enter([(6,60),(25,50)]);start();I=[]
b.step(200);b.wr(ar()+O['score'],struct.pack('<H',4200));b.wr(ar()+O['fighters']+O['f_hp'],struct.pack('<h',1))
for i in range(80):
    b.step(10)
    if info()['state']==3:break
b.step(60);I.append(b.img());b.step(60);b.tap('A',4,120);I.append(b.img());print('back',b.map,b.ow,b.lock,{k:b.var(v) for k,v in V.items()})
for i in range(26):
    b.tap('A',4,40)
    if i%2==0:I.append(b.img())
    if b.ow and not b.lock:break
print({k:b.var(v) for k,v in V.items()},b.lock);b.step(30);b.tap('A',4,120);I.append(b.img())
b.tap('A',4,60);b.tap('DOWN',4,10);b.tap('DOWN',4,10);b.tap('A',4,120);I.append(b.img());b.tap('A',4,60);print('free',not b.lock);sheet(I[:20])
