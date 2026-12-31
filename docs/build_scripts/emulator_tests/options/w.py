exec(open('/home/claude/emu/qol/look.py').read())
I=[]
for ks in('UP','DOWN'):
    b=load('room.st');b.step(100);b.tap(ks,4,30);I.append(b.img());b.tap('A',4,260);I.append(b.img());b.tap('A',4,260);I.append(b.img());b.tap('A',4,60);[b.move('DOWN') for _ in range(2)];I.append(b.img());print(b.pos,b.lock)
sheet(I)
