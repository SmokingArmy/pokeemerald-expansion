exec(open('/home/claude/emu/qol/look.py').read())
b=load('qol/h1.st');b.step(60);I=[];keys(b,'START A A A RIGHT RIGHT',I,60);I=I[-1:]
b=load('qol/h1.st');b.step(60);K=[];keys(b,'START RIGHT A R R',K,60);I+=K[-1:];K=[]
keys(b,'A A',K,110);b.step(100);I+=K+[b.img()]
for k in sys.argv[1:]:
    b.tap(k,4,130);I.append(b.img())
sheet(I)
sheet(I[-8:])
