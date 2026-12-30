import sys,subprocess
from go import *
def depth(rom,pre,n=70,end=0x75A8):
    L=pre+[]
    for i in range(n): L+=["wait 1","state st%d"%i]
    open('g.txt','w').write('\n'.join(L)+'\n');subprocess.run(['./fe',rom,'u.sav','g.txt'],stdout=subprocess.DEVNULL)
    lo=0x8000;prev=None
    for i in range(n):
        d=open('st%d'%i,'rb').read();iw=d[0x19000:0x21000]
        if prev is not None:
            ch=[k for k in range(end-0x200,0x7F00) if iw[k]!=prev[k]]
            if ch and i<n: lo=min(lo,min([c for c in ch if c>=end] or [0x8000]))
        prev=iw
    return hex(lo)
if __name__=='__main__':
    B=BOOT[:4]+["press A 6 200","wait 500"]
    print('idle',depth(sys.argv[1],B,20))
    print('open bag->key',depth(sys.argv[1],B+["press START 6 60","press A 6 90","press L 1 0"],25))
