import subprocess,struct,sys
E=0x6f48
from go import BOOT
def go(L,rom): open('g.txt','w').write('\n'.join(L)+'\n');subprocess.run(['./fe',rom,'u.sav','g.txt'],stdout=subprocess.DEVNULL)
def wm(rom,pre,act):
    go(pre+["state pre"],rom);d=bytearray(open('pre','rb').read());sp=struct.unpack('<I',d[84:88])[0]&0x7fff
    for k in range(E,sp-300): d[0x19000+k]=0xA5
    open('pre','wb').write(d);go(["load pre"]+act+["state q"],rom);q=open('q','rb').read()[0x19000:0x21000]
    return next(k for k in range(E,0x8000) if q[k]!=0xA5)-E
B=BOOT[:4]+["press A 6 200","wait 300","press START 6 90","press A 6 90"]
for r in sys.argv[1:]:
    print(r[-11:],'free bytes left: idle page',wm(r,B,["wait 30"]),'| draw item page',wm(r,B,["press L 6 60"]),'| native bag',wm(r,B+["press L 6 60","press A 6 60","press A 6 60"],["press A 6 60"]))
