exec(open('fplib.py').read());load('fp4.st')
cmd=lambda c,*a:(b.wr(SYM['gTestBox'],struct.pack('<5H',c,*(list(a)+[0]*4)[:4])),b.step(20))
def scene(n=90):
    for k in range(n):
        if b.settle(70):break
        if k%4==0:SHOTS.append(b.img())
        b.tap('A',4,40)
leave(20,27,'DOWN');scene();log('home')
to(19,32);b.step(24,('UP',));b.step(200);scene();log('house')
if 'House' in b.map:to(8,6);b.tap('UP',4,20) ;log('near mom');b.tap('A',4,60);scene();print(b.objs());log('mom');leave(8,8,'DOWN')
cmd(0xBEE3);cmd(0xBEE1,65,60);[b.flag(0x867+q,1) for q in range(1,8)]
save('fp5a.st')
leave(29,2,'UP');leave(24,1,'UP');leave(23,1,'UP');log('102')
to(20,32);b.step(24,('UP',));b.step(200);scene();log('gate');save('fp5.st')
sheet('/tmp/fr/fp3.png')
