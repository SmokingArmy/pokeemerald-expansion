exec(open('new.py').read())
from PIL import Image
b.flag(0x860,1)
import re
fl=open('/home/claude/repo/include/constants/flags.h').read()
F_=lambda n:int(re.search(r'#define '+n+r'\s+(0x\w+)',fl)[1],16)
def sheet(p,c=4,z=2):
    n=len(o);W=Image.new('RGB',(c*245,((n+c-1)//c)*165))
    for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((240,160)),((i%c)*245,(i//c)*165))
    W.resize((W.width*z,W.height*z),0).save(p)
def go(k,n):
    for _ in range(n):b.tap(k,16,4)
def snap(t):b.step(30);cap();print(t,b.map,b.pos)
if __name__=='__main__':
    b.flag(F_('FLAG_CHAPTER1_COMPLETE'),1)
    b.warp('EvermereLakeside',18,33,260);snap('lake')
    go('DOWN',4);snap('lake edge');go('DOWN',1);snap('on route');go('DOWN',3);snap('r')
    go('LEFT',0)
    b.warp('Route103Coast',23,56,260);snap('low');go('DOWN',5);snap('edge');go('DOWN',1);snap('town');go('DOWN',3);snap('t3')
    go('UP',5);snap('back up');go('UP',3);snap('b2')
    for x,y in((22,20),(30,31),(24,41),(40,10)):b.warp('Route103Coast',x,y,260);snap('r')
    sheet('/tmp/fr/s1.png')
