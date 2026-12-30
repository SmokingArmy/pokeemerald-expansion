from go import *
import struct
# replay 'load key' path but snapshot r8 each frame from the start
for rom in ('/home/claude/w/outfit.gba',):
    L=["load bag"];n=0
    for k,w in (("START",90),("A",90),("L",60),("A",60),("A",150),("A",60)):
        L.append(f"press {k} 6 0")
        for i in range(w//2): L+=["wait 2",f"state st{n}"];n+=1
    open('g.txt','w').write('\n'.join(L)+'\n');subprocess.run(['./fe',rom,'u.sav','g.txt'],stdout=subprocess.DEVNULL)
    last=None
    for i in range(n):
        r=struct.unpack('<17I',open('st%d'%i,'rb').read()[0x20:0x20+68])
        if r[8]!=last and r[13]&0x7fff in(0x7ddc,0x7df0): print(i,hex(r[8]),hex(r[9]),hex(r[10]),hex(r[13]));last=r[8]
