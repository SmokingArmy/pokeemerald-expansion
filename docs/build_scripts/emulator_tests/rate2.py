import sys,struct
from go import *
def go(rom,sc): open('g.txt','w').write('\n'.join(sc)+'\n');subprocess.run(['./fe',rom,'u.sav','g.txt'],stdout=subprocess.DEVNULL)
# reset detector: marker in the intro/title is that the overworld-loaded player name window is gone; use EWRAM heap+vblank counter restart
def rate(rom,n=32,step=7,wait=90):
    go(rom,BOOT[:4]+["press A 6 200","wait 300","press START 6 90","press A 6 90","press L 6 90","press A 6 60","press A 6 60","state kk"])
    r=''
    for k in range(n):
        go(rom,["load kk","wait %d"%(k*step+1),"press A 6 %d"%wait,"shot z"])
        from PIL import Image;import numpy as np
        a=np.array(Image.open('z.ppm')).astype(int)
        # native bag: solid navy text box lower-left with a bright border
        r+= 'k' if a[60:150,130:230].std()<60 and a[60:150,130:230,2].mean()>40 and a[60:150,130:230,0].mean()<40 else 'X'
    return r
if __name__=='__main__':
    for x in sys.argv[1:]: print(x[-12:],rate(x))
