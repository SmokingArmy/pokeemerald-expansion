exec(open('fplib.py').read());load('fp2.st')
to(18,13);b.step(100);log('emerge')
for _ in range(60):
    if b.settle(60):break
    SHOTS.append(b.img()) if _%3==0 else 0;b.tap('A',4,30)
log('after');print(b.objs())
for t in range(4):
    if b.flag(0x860):break
    o=[q for q in b.objs() if q[0]!=255];x,y=o[0][1] if o else (17,11);x,y=(x-7,y-7) if x>25 else (x,y)
    print('try',x,y);to(x,y+1);b.tap('UP',4,20);b.tap('A',4,60)
    for _ in range(60):
        if b.settle(60):break
        SHOTS.append(b.img()) if _%3==0 else 0;b.tap('A',4,40);fight()
    log('chosen?')
save('fp3.st');sheet('/tmp/fr/fp3.png')
