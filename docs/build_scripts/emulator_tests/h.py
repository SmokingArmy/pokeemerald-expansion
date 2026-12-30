from nbt import *
import numpy as np
b=np.fromfile('/home/claude/repo/data/layouts/Route102/map.bin','<u2').reshape(45,77);m=json.load(open('/home/claude/repo/data/maps/Route102/map.json'));N={(e['x'],e['y']) for e in m['object_events']}
W_.clear();W_|={(x,y) for y in range(45) for x in range(77) if not(b[y,x]>>10)&3 and b[y,x]>>12!=1 and (x,y) not in N and (b[y,x]&1023)!=1};PS.clear()
k=base(3)+walk((51,36),(57,7));o=json.load(open('/home/claude/repo/data/maps/Route102_OldMansHouse/map.json'))['object_events'][0];print(o['x'],o['y'])
IN=k+["wait 20","shot e0","press UP 24 0","wait 200","shot e1"]
import sys
dx=o['x']-3;st=["press UP %d 4"%(16*(6-o['y'])+8)]+(["press %s %d 4"%('RIGHT' if dx>0 else 'LEFT',16*abs(dx)+8)] if dx else [])
K=IN+st+["press A 6 200"]
K+=["press A 6 170"]*4+["shot e2","press A 6 200","shot e3","press A 6 420","shot e4","press A 6 260","shot e5","press B 6 260","shot e6","press A 6 240","shot e7","press A 6 200","press A 6 200","press A 6 200","shot e10","press B 6 100","press B 6 100","press START 6 80","press A 6 200","shot e11"]
r(K)
r(IN+["press DOWN 30 0","wait 200","shot e8"]);r(base(1)+["shot e9"])
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(12)])
