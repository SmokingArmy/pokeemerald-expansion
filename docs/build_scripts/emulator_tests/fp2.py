exec(open('fplib.py').read());load('fp1.st')
def look(n):log(n);print('   objs',b.objs())
b.step(30,('DOWN',));to(29,14);log('home bridge');b.talk(80)
to(12,6);b.step(24,('LEFT',));b.step(120);log('portal?');b.talk(80);log('p');to(9,5);b.step(200);b.talk(80);log('grove?')
for i in range(3):
    b.step(20,('UP',));b.step(20)
look('grove');sheet('/tmp/fr/fp2.png');save('fp2.st')
