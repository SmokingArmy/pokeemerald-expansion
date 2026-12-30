import json,struct,subprocess
from go import *
R='/home/claude/repo/';g=json.load(open(R+'data/maps/map_groups.json'));idx={m:(a,b) for a,n in enumerate(g['group_order']) for b,m in enumerate(g[n])}
rom=open('/home/claude/w/test.gba','rb').read();o=0x0882e14c-0x8000000
def go(m,x,y,gen,item,keys,out=1,save='t.gba'):
    b=bytearray(rom);b[o:o+14]=struct.pack('<7H',*idx[m],x,y,gen,out,item);open(save,'wb').write(b)
    open('g.txt','w').write('\n'.join(BOOT[:4]+["press A 6 200","wait 300"]+keys)+'\n');subprocess.run(['env','LD_PRELOAD=./ft.so','./fe',save,'u.sav','g.txt'],stdout=subprocess.DEVNULL)
S='SlateportCity'
go(S,29,16,0,707,["press LEFT 40 1","shot e0","press B+DOWN 34 0","shot e1","wait 30","press SELECT 6 60","shot e2","press LEFT 30 0","shot e3"])
go(S,29,16,1,707,["press LEFT 40 1","shot e4","press B+DOWN 34 0","shot e5","wait 30","press SELECT 6 60","shot e6","press LEFT 30 0","shot e7"])
go('Route109',20,24,0,711,["press DOWN 8 30","shot e8","press SELECT 6 50","shot e9","wait 60","shot e10"])
go('Route124',20,20,1,711,["press LEFT 30 10","shot e11"])
subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(12)])
