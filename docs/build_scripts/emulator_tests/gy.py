exec(open('act2.py').read().split("S='Slate")[0])
import sys;sys.path.insert(0,'/home/claude/w/gx')
M='GalaxyRoute'
P={'B1':(13,22),'U1':(33,21),'C1':(43,21),'D1':(9,16),'E0':(22,8),'L0':(24,31),'C0':(53,39),'D0':(14,10),'H0':(52,52)}
# step onto each pad from an open neighbour
import numpy as np,json
d=np.fromfile('/home/claude/repo/data/layouts/GalaxyRoute/map.bin','<u2').reshape(57,60)
obj={(o['x'],o['y']) for o in json.load(open('/home/claude/repo/data/maps/GalaxyRoute/map.json'))['object_events']}
for i,(k,(x,y)) in enumerate(P.items()):
    for dx,dy,key in((0,1,'UP'),(0,-1,'DOWN'),(1,0,'LEFT'),(-1,0,'RIGHT')):
        if not(int(d[y+dy,x+dx])>>10)&3 and (x+dx,y+dy) not in obj:break
    go(M,x+dx,y+dy,0,0,["press %s 24 0"%key,"wait 300","shot e%d"%i],out=0);print(k,key)
go(M,50,32,0,0,["press RIGHT 16 10","wait 260","shot e9"]+["press A 6 120"]*3+["wait 400","shot e10"],out=0)
go(M,10,36,0,0,["press LEFT 14 4","press RIGHT 14 4"]*1+["press UP 16 0","press DOWN 16 0"]*0+["shot e11"],out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(12)])
