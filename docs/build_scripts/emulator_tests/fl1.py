exec(open('new.py').read())
import math
S=lambda:b.u32(SYM['sFlight'])
def st():
    p=S();r=b.rd(p,56);d=dict(scene=r[4],leaving=r[5],landing=r[6],view=r[7],t=struct.unpack_from('<H',r,8)[0]);d['dist'],d['speed'],d['x'],d['y'],d['vx'],d['vy']=[v/256 for v in struct.unpack_from('<6i',r,12)];d['inv']=r[48];d['orbs']=r[52];return d
C=[(int(a),int(o),0 if 'ORB' in k else 1) for a,o,k in re.findall(r'\{(\d+), (-?\d+), (\w+)\}',open('/home/claude/repo/src/data/ship_flight_course.h').read())];LEN=5600
def centre(d):
    if d<300:return 120
    am=(d-300)/400 if d<700 else max(0,(LEN-d)/400) if d>LEN-400 else 1
    return 120+(24*math.sin((int(d)>>2)*math.pi/128)+12*math.sin((int(d)*3>>4)*math.pi/128))*am
def pilot(s):
    """steer like a person: aim for the next orb, keep off rocks and walls"""
    if s['scene']==1:
        sy=160-s['y'];me=s['dist']+sy;want=centre(me+40)
        nx=[c for c in C if c[2]==0 and me-5<c[0]<me+130]
        if nx:want=centre(nx[0][0])+nx[0][1]
        for c in C:
            if c[2] and me-20<c[0]<me+100:
                cx=centre(c[0])+c[1]
                if abs(want-cx)<46:want=cx+(50 if want>=cx else -50)
        want=max(centre(me)-50,min(centre(me)+50,want));k=()
        if want>s['x']+s['vx']*5+3:k=('RIGHT',)
        elif want<s['x']+s['vx']*5-3:k=('LEFT',)
        return k
    if s['scene']==2 and s['t']>26:
        dx,dy=430-s['x'],92-s['y'];k=()
        if abs(dx)>30:k+=('RIGHT',)if dx>0 else('LEFT',)
        if abs(dy)>14:k+=('DOWN',)if dy>0 else('UP',)
        return k or(('A',) if s['t']%20<4 else ())
    return ()
def flight(every=None,ctl=pilot,mx=6000):
    hits=0;last=0;n=0;log=[]
    while S()==0 and n<200:b.step(1);n+=1
    n=0
    while S() and n<mx:
        s=st()
        if s['inv']>last:hits+=1;log.append((s['t'],round(s['x']),round(centre(s['dist']+160-s['y']))))
        last=s['inv'];b.step(1,ctl(s));n+=1
        if every and n%every==0:cap()
    return n,s,hits,log
if __name__=='__main__':
    b.warp('LittlerootTown',19,34,150);cmd(0xBEE7)
    r=flight(55);print(r);b.step(120);cap();b.tap('A',4,60);b.tap('A',4,60);p0=b.pos;b.step(30,('DOWN',));print(b.map,p0,b.pos);cap()
    n=len(o);print(n);W=Image.new('RGB',(6*240,(n+5)//6*160))
    for i,q in enumerate(o):W.paste(Image.fromarray(q),(i%6*240,i//6*160))
    W.save('/tmp/fr/fl1.png')
