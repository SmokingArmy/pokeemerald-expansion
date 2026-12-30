import sys
from go import *
from PIL import Image
import numpy as np
def rate(rom,keys,n=48):
    r=[]
    L=BOOT[:4]+["press A 6 200","wait 300"]
    open('g.txt','w').write('\n'.join(L+["state base"])+'\n');subprocess.run(['./fe',rom,'u.sav','g.txt'],stdout=subprocess.DEVNULL)
    for k in range(n):
        open('g.txt','w').write('\n'.join(["load base","wait %d"%(k*7+1)]+keys+["shot z"])+'\n');subprocess.run(['./fe',rom,'u.sav','g.txt'],stdout=subprocess.DEVNULL)
        a=np.array(Image.open('z.ppm')).astype(int);r.append('ok' if ((a[8:20,40:200,1]>150)&(a[8:20,40:200,0]<120)).sum()>60 else 'X')
    return ' '.join(r)
if __name__=='__main__':
    K=["press START 6 90","press A 6 90","press L 6 90"]
    print(rate(sys.argv[1],K));print('no L',rate(sys.argv[1],K[:2]))
