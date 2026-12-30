exec(open('trip.py').read().split("\nif __name__=='__main__'")[0])
def talk(x,y,d,n):
    b.warp('NeonCity',x,y,200);b.step(30);b.tap(d,3,14);b.tap('A',4,150);cap();print(n,b.pos,'open' if b.lock else 'NOTHING')
    for _ in range(12):
        if not b.lock:break
        b.tap('B',4,30)
    print('  closed',not b.lock)
talk(11,37,'UP','seller');talk(18,53,'UP','center');talk(32,14,'UP','gym');talk(42,28,'UP','arcade');talk(7,42,'UP','x') if 0 else None;talk(32,39,'UP','planet');talk(28,43,'UP','vend') if 0 else None
W=Image.new('RGB',(5*364,244))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((360,240)),(i*364,0))
W.save('/tmp/fr/ct.png')
