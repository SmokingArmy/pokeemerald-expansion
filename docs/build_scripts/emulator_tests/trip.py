exec(open('fl1.py').read().split("if __name__")[0])
def st():
    p=S();r=b.rd(p,60);d=dict(scene=r[4],org=r[7],dst=r[8],leaving=r[11],landing=r[12],view=r[13],t=struct.unpack_from('<H',r,14)[0]);d['dist'],d['speed'],d['x'],d['y'],d['vx'],d['vy']=[v/256 for v in struct.unpack_from('<6i',r,16)];d['inv']=r[52];d['orbs']=r[56];return d
def pilot(s):
    f=-1 if s['dst']==0 else 1
    if s['scene']==2:
        sy=160-s['y'];me=s['dist']+sy;want=centre(me+40);nx=[c for c in C if c[2]==0 and me-5<c[0]<me+130]
        if nx:want=centre(nx[0][0])+nx[0][1]*f
        for c in C:
            if c[2] and me-20<c[0]<me+100:
                cx=centre(c[0])+c[1]*f
                if abs(want-cx)<46:want=cx+(50 if want>=cx else -50)
        want=max(centre(me)-50,min(centre(me)+50,want));k=()
        if want>s['x']+s['vx']*5+3:k=('RIGHT',)
        elif want<s['x']+s['vx']*5-3:k=('LEFT',)
        return k+(('B',) if BOOST else ())
    if s['scene']==3 and s['t']>26:
        if s['t']<26+8*40 and TOUR:return[('UP',),('UP','RIGHT'),('RIGHT',),('RIGHT','DOWN'),('DOWN',),('DOWN','LEFT'),('LEFT',),('LEFT','UP')][(s['t']-26)//40]
        dx,dy=430-s['x'],92-s['y'];k=()
        if abs(dx)>30:k+=('RIGHT',)if dx>0 else('LEFT',)
        if abs(dy)>14:k+=('DOWN',)if dy>0 else('UP',)
        return k or(('A',) if s['t']%20<4 else ())
    return ()
BOOST=True;TOUR=True
flight.__defaults__=(None,pilot,9000)
V=lambda v:b.var(v)
def shot(n=None):cap()
if __name__=='__main__':
    b.warp('NebulaneBase_LaunchPad',12,16,150);cap();print('pad',b.map,b.pos,V(0x40FD))
    b.step(16*4+10,('UP',));b.step(320);cap();b.tap('A',4,2)
    marks={(0,3),(0,40),(0,75),(0,130),(0,185),(0,215),(1,60),(2,200),(5,30),(5,70),(5,110),(5,170),(5,200),(5,220)}|{(3,26+40*i+35) for i in range(8)}
    def c(s):
        if (s['scene'],s['t']) in marks:cap()
        return pilot(s)
    print(flight(None,c)[0::2]);b.step(20);cap();b.step(160);cap();print('after',b.map,b.pos,'loc',V(0x40FD),V(0x40FE))
    TOUR=False
    b.step(60,('DOWN',));b.step(20);cap();print(b.pos)
    b.step(16*8,('UP',));b.step(320);cap();b.tap('A',4,2)
    print(flight(None,c)[0::2]);b.step(180);cap();print('home',b.map,b.pos,V(0x40FD),V(0x40FE));b.step(60,('LEFT',));print(b.pos)
    n=len(o);print(n);W=Image.new('RGB',(6*320,(n+5)//6*214))
    for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((320,213)),(i%6*320,i//6*214))
    W.save('/tmp/fr/trip.png')
    sel=[4,8,10,11,13,15,17,18,20,24,26,45];W=Image.new('RGB',(4*480,3*320))
    for j,i in enumerate(sel):W.paste(Image.fromarray(o[i]).resize((480,320),0),(j%4*480,j//4*320))
    W.save('/tmp/fr/trz.png')
