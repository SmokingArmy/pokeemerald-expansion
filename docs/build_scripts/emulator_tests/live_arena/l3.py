exec(open('/home/claude/emu/qol/la.py').read())
# struct offsets, from the compiler
import subprocess
O=json.load(open('qol/off.json'))
def fighters():
    a=ar();r=[]
    for i in range(5):
        d=b.rd(a+O['fighters']+i*O['F'],O['F'])
        g=lambda k,f:struct.unpack_from('<'+f,d,O['f_'+k])[0]
        r.append(dict(used=d[0],state=d[O['f_state']],hp=g('hp','h'),max=g('maxHp','h'),x=g('x','i')>>8,y=g('y','i')>>8,sp=g('species','H'),hurt=d[O['f_hurt']]))
    return r
def play(frames,skill=1.0,shots=(),stop=None):
    I=[];wave=0;f=0;log=[]
    while f<frames and ar():
        n=info();F=fighters();u=F[0]
        if n['wave']!=wave:wave=n['wave'];log.append((wave,f,u['hp'],[x['sp'] for x in F[1:] if x['used']]))
        if n['state']==3:break
        E=[e for e in F[1:] if e['used'] and e['state'] not in(0,4)]
        K=[]
        if E:
            e=min(E,key=lambda e:(e['x']-u['x'])**2+(e['y']-u['y'])**2);dx,dy=e['x']-u['x'],e['y']-u['y']
            if random.random()<skill:
                K.append(('RIGHT' if dx>0 else 'LEFT') if abs(dx)>abs(dy) else ('DOWN' if dy>0 else 'UP'))
            danger=[e for e in E if e['state']==2]
            if f%16==0:K.append(random.choice('ABLR') if random.random()<skill else 'A')
            if u['hp']<u['max']*.4 and random.random()<skill*.6:K=[k for k in K if k in'ABLR']+[('LEFT' if dx>0 else 'RIGHT'),('UP' if dy>0 else 'DOWN')]
        b.step(8,tuple(K));f+=8
        if any(f-8<s<=f for s in shots):I.append(b.img())
    return I,log,info() if ar() else None,struct.unpack('<H',b.rd(ar()+O['score'],2))[0] if ar() else None
def start():
    for i in range(24):
        b.tap('A',4,50)
        if ar():break
    b.step(60)
