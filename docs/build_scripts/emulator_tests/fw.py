exec(open('trip.py').read().split("\nif __name__=='__main__'")[0])
b.var(0x40FD,1)
for p in((11,38),(12,22),(28,22),(33,37),(15,25),(26,18),(12,44),(20,46)):
    b.warp('VerdantExpanse',*p,170);b.step(30);cap()
b.tap('DOWN',3,8);b.tap('A',4,330);cap()
def go(t):
    for _ in range(80):
        if b.pos==t or b.lock:return
        r=b.path(t);p=b.pos
        if not r:return print('no',p,t)
        for _ in range(20):
            b.step(1,(r[0],))
            if b.pos!=p:break
        b.step(14)
for a,q,k,f in(((36,31),(36,30),'UP',0x2E),((28,40),(28,44),'UP',0x2D)):
    b.warp('VerdantExpanse',*a,170)
    if a!=(36,31):go((28,45))
    print(b.pos);b.tap(k,3,10);b.tap('A',4,300);cap();b.tap('A',4,60);b.tap('A',4,60);print('picked',b.flag(f))
n=len(o);W=Image.new('RGB',(4*480,(n+3)//4*320))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((480,320),0),(i%4*480,i//4*320))
W.save('/tmp/fr/fw.png')
