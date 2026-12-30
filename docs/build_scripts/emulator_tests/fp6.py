exec(open('fplib.py').read());load('fp5a.st')
cmd=lambda c,*a:(b.wr(SYM['gTestBox'],struct.pack('<5H',c,*(list(a)+[0]*4)[:4])),b.step(20))
def scene(n=90):
    for k in range(n):
        if b.settle(70):break
        if k%6==0:SHOTS.append(b.img())
        b.tap('A',4,40)
cmd(0xBEE3);cmd(0xBEE1,68,60)
leave(29,2,'UP');leave(24,1,'UP');leave(23,1,'UP')
to(20,32,12);b.step(24,('UP',));b.step(200);scene();log('gate')
if b.map.endswith('Gate'):leave(3,9 if 0 else 8,'DOWN')
to(52,39);log('red door');b.step(24,('UP',));b.step(200);scene();log('in');save('fp6.st')
to(1,3);b.step(30,('UP',));b.step(200);scene();log('2F')
sheet('/tmp/fr/fp3.png');save('fp6.st')
