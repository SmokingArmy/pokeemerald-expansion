exec(open('fplib.py').read());load('fp6.st')
def scene(n=140,e=7):
    for k in range(n):
        if b.settle(80):break
        if k%e==0:SHOTS.append(b.img())
        b.tap('A',4,40)
for k in('RIGHT','LEFT','UP'):
    if '1F' in b.map:b.step(24,(k,));b.step(150)
log('2F');to(5,2);b.tap('UP',4,20);b.tap('A',4,60);scene();log('wall');b.step(24,('UP',));b.step(200);scene();log('lab')
to(7,8);b.step(60);scene();log('scene');to(7,4);b.step(24,('UP',));b.step(300);scene();log('galaxy');save('fp7.st')
sheet('/tmp/fr/fp3.png')
