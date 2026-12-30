from nbt import *
import numpy as np
b=np.fromfile('/home/claude/repo/data/layouts/Route102/map.bin','<u2').reshape(45,77);m=json.load(open('/home/claude/repo/data/maps/Route102/map.json'));N={(e['x'],e['y']) for e in m['object_events']}
W_.clear();W_|={(x,y) for y in range(45) for x in range(77) if not(b[y,x]>>10)&3 and b[y,x]>>12!=1 and (x,y) not in N and (b[y,x]&1023)!=1};PS.clear()
S=(51,36);out=[]
for i,t in enumerate([(33,22),(51,20),(57,8),(9,33)]):
    try:k=walk(S,t)
    except KeyError:print('no path',t);continue
    r(base(3)+k+["wait 20","shot e%d"%i]);out.append('e%d'%i)
subprocess.run(['python3','m.py','o.png']+out)
