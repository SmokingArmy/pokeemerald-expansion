from bot import *
import sys
V=0x4083;SHOTS=[]
def sheet(f,S=None,c=6):
    S=S or SHOTS;W=Image.new('RGB',(c*240,(len(S)+c-1)//c*160))
    for i,m in enumerate(S):W.paste(m,(i%c*240,i//c*160))
    W.save(f)
def room(female=False):
    b=Bot('bot.gba');b.step(400);n=os.path.getsize('room.st');b.h.retro_unserialize(open('room.st','rb').read(),C.c_size_t(n));b.step(5);return b
def snap(b):SHOTS.append(b.img())
def say(b,n=60,key='A'):
    for _ in range(n):
        for _ in range(12):
            b.step(4)
            if b.ow and not b.lock:
                b.step(16)
                if b.ow and not b.lock:return True
        snap(b);b.tap(key,4,6)
    return False
def clock(b):
    b.goto((3,4));b.tap('UP',4,20);b.tap('A',4,150);b.tap('A',4,120);b.tap('A',4,150)
    for _ in range(8):
        b.tap('A',4,70);b.tap('LEFT',4,20);b.tap('A',4,120)
        if b.flag(0x51):break
    b.talk();print('clock',b.flag(0x51),'intro',b.var(0x4092))
def down(b):
    b.goto((3,4));b.move('LEFT')
    for k in('LEFT','DOWN','UP'):
        if '2F' in b.map:b.step(24,(k,));b.step(120)
    print('downstairs',b.map,b.pos)
if __name__=='__main__':
    b=room();clock(b);down(b);snap(b);print(b.map,b.pos,b.lock,b.objs());sheet('o.png')
