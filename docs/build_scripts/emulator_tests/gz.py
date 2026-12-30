exec(open('act2.py').read().split("S='Slate")[0])
M='GalaxyRoute'
import numpy as np
d=np.fromfile('/home/claude/repo/data/layouts/GalaxyRoute/map.bin','<u2').reshape(66,72)
go(M,56,37,0,0,["press RIGHT 16 10","wait 260"]+["press A 6 120"]*3+["wait 500","shot e0"]+["press A 6 150"]*3+["wait 200","shot e1"],out=0)
go(M,14,40,1,0,["press UP 16 0"]+["press UP 32 0","press DOWN 32 0"]*16+["wait 300","shot e2","press A 6 200","press A 6 200","shot e3"],out=1)
go(M,61,43,0,0,["press RIGHT 40 0","shot e4"],out=0)
go(M,8,16,0,0,["press LEFT 40 0","shot e5"],out=0)
go(M,59,57,0,0,["press DOWN 40 0","shot e6"],out=0)
go('EvermereLakeside',20,30,0,0,["shot e7"],out=0)
go(M,20,16,0,0,["shot e8"],out=0)
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(9)])
