exec(open('fplib.py').read());load('fp3.st')
def scene(n=90):
    for k in range(n):
        if b.settle(70):break
        if k%4==0:SHOTS.append(b.img())
        if b.ow:b.tap('A',4,40)
        else:b.tap('A',4,30)
b.tap('RIGHT',4,20);b.tap('A',4,60);scene();log('chosen');scene();log('s2')
save('fp4.st');sheet('/tmp/fr/fp3.png')
