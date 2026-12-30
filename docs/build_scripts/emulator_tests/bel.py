exec(open('sea1.py').read().split("if __name__")[0])
A=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sLightingPreview'][0];b.wr(A,bytes([12]))
b.flag(F_('FLAG_ADVENTURE_STARTED'),1)
for x,y in((24,8),(24,20),(26,26),(12,19),(33,19),(16,30),(30,36),(39,35),(5,33)):b.warp('OldaleTown',x,y,300);b.step(90);snap('d')
b.wr(A,bytes([23]))
for x,y in((12,20),(33,29),(24,24)):b.warp('OldaleTown',x,y,300);b.step(330);snap('n')
sheet('/tmp/fr/be1.png');o.clear();b.wr(A,bytes([12]))
for i,(x,y) in enumerate([(15,17),(7,32),(38,22),(17,38),(28,39)]):
    b.warp('OldaleTown',x,y,260);b.tap('UP',4,20);b.tap('A',4,50);
    for _ in range(4):b.step(60);b.tap('A',4,30)
    b.step(60);snap('pile%d flag %d lock %d'%(i,b.flag([0x4F,0x54,0x55,0x68,0x1AA][i]),b.lock))
b.warp('OldaleTown',25,26,260);b.tap('UP',4,20);b.tap('A',4,60);cap()
for _ in range(12):b.tap('A',4,40)
snap('prize %d'%b.flag(0x1AB))
for k,(x,y) in dict(h1=(11,15),h2=(11,35),pc=(31,28),mart=(11,27)).items():
    b.warp('OldaleTown',x,y+1,260);b.tap('UP',10,2);b.step(14);cap();b.step(200);m=b.map;b.tap('DOWN',16,8);b.tap('DOWN',16,8);b.step(220);print(k,m,'->',b.map,b.pos)
b.warp('Route102',51,41,260);snap('r102');go('DOWN',4);snap('in');go('UP',2);snap('back')
b.warp('OldaleTown',23,45,260);go('DOWN',5);snap('r101');go('UP',3);snap('back')
sheet('/tmp/fr/be2.png')
