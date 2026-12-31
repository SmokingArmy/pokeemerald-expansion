exec(open('/home/claude/emu/qol/l3.py').read())
I=[]
for sp,dirs in((1573,'RIGHT UP LEFT DOWN'),(1582,'RIGHT UP LEFT DOWN')):
    enter([(sp,60)]);start();b.step(60);b.tap('A',2,40)
    for k in dirs.split():
        b.step(26,(k,));I.append(b.img())
random.seed(5)
for sp in(1579,1582,25,6,150,1615):
    enter([(sp,60)]);start();b.step(130);print(sp,info(),b.rd(ar()+O['slots'],48).hex())
    for k in'ABLR':
        for i in range(14):
            F=fighters();E=[e for e in F[1:] if e['used'] and e['state'] not in(0,4)];u=F[0]
            b.wr(ar()+O['fighters']+O['f_hp'],b.rd(ar()+O['fighters']+O['f_maxHp'],2))
            if not E:b.step(20);continue
            e=min(E,key=lambda e:(e['x']-u['x'])**2+(e['y']-u['y'])**2);dx,dy=e['x']-u['x'],e['y']-u['y']
            b.step(3,(('RIGHT' if dx>0 else 'LEFT') if abs(dx)>abs(dy) else ('DOWN' if dy>0 else 'UP'),));break
        b.step(2,(k,));b.step(10);I.append(b.img());b.step(30)
sheet(I)
