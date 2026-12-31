exec(open('/home/claude/emu/qol/l3.py').read())
sp,seed,mw=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
random.seed(seed);enter([(sp,60)]);start();a=ar();I=[];lastw=0;f=0;T0=struct.unpack('<H',b.rd(a+20,2))[0];slow=[];hist={}
print({k:O[k] for k in('score',)})
while ar():
    n=info()
    if n['wave']!=lastw:
        lastw=n['wave'];mark=f+260;I2=None
        if lastw>mw:break
    if f==mark:I.append(b.img())
    if n['state'] in(1,):
        b.wr(ar()+O['fighters']+O['f_hp'],b.rd(ar()+O['fighters']+O['f_maxHp'],2))
        if f>mark:
            for i in range(1,5):
                q=ar()+O['fighters']+i*O['F'];h=struct.unpack('<h',b.rd(q+O['f_hp'],2))[0]
                if h>8:b.wr(q+O['f_hp'],struct.pack('<h',8))
    F=fighters();u=F[0];E=[e for e in F[1:] if e['used'] and e['state'] not in(0,4)];K=[]
    if E:
        e=min(E,key=lambda e:(e['x']-u['x'])**2+(e['y']-u['y'])**2);dx,dy=e['x']-u['x'],e['y']-u['y'];K=[('RIGHT' if dx>0 else 'LEFT') if abs(dx)>abs(dy) else ('DOWN' if dy>0 else 'UP')]
        if f%20==0:K.append(random.choice('ABLR'))
    t0=struct.unpack('<H',b.rd(ar()+20,2))[0];b.step(10,tuple(K));f+=10
    if ar():
        t1=struct.unpack('<H',b.rd(ar()+20,2))[0]
        if 0<=t1-t0<10 and n['state']==1:slow.append(10-(t1-t0));hist[(n['alive'],sum(1 for i in range(14) if b.rd(ar()+O['shots']+i*28,1)[0]))]=hist.get((n['alive'],sum(1 for i in range(14) if b.rd(ar()+O['shots']+i*28,1)[0])),0)+10-(t1-t0)
    if f>40000:break
print('wave',lastw,'frames',f,'ticks lost',sum(slow),'worst',max(slow or[0]),'alive',bool(ar()));print(sorted(hist.items(),key=lambda q:-q[1])[:8]);sheet(I)
