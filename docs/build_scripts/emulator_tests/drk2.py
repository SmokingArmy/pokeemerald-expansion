src=open('five.py').read();exec(src[:src.index("b.warp('GalaxyRoute'")])
b.flag(0x860,1)
fr=[];A_=[]
for st in range(3):
    cmd(0xBEE3);cmd(0xBEE1,1588+st,[10,30,55][st]);b.warp('LittlerootTown',29,27,200);b.settle()
    row=[]
    b.step(60,('UP',));b.step(20)
    for d in('DOWN','RIGHT'):
        b.step(18,(d,))
        for k in range(6):b.step(8,(d,));row.append(np.array(b.img().convert('RGB')))
    fr.append(row)
rows=[]
cmd(0xBEE3)
for m in(1588,1589,1590):cmd(0xBEE1,m,30);b.step(16)
b.settle();b.step(40);b.tap('START',4,60);b.tap('A',4,170);rows.append(np.array(b.img().convert('RGB')))
W=Image.new('RGB',(3*480,2*320))
for i,r in enumerate(rows):W.paste(Image.fromarray(r).resize((480,320),0),(i%3*480,i//3*320))
W.save('/tmp/fr/db.png')
W=Image.new('RGB',(12*160,3*200))
for i,r in enumerate(fr):
    for j,s in enumerate(r):W.paste(Image.fromarray(s[40:90,100:140]).resize((160,200),0),(j*160,i*200))
W.save('/tmp/fr/dw.png')
