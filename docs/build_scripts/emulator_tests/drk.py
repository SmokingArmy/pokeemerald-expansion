src=open('five.py').read();exec(src[:src.index("b.warp('GalaxyRoute'")])
b.flag(0x860,1)
fr=[];A_=[]
for st in range(3):
    cmd(0xBEE3);cmd(0xBEE1,1588+st,[10,30,55][st]);b.warp('LittlerootTown',10,10,200);b.settle()
    row=[]
    for d in('DOWN','UP','LEFT','RIGHT'):
        b.step(34,(d,))
        for k in range(4):b.step(8,(d,));row.append(np.array(b.img().convert('RGB')))
    fr.append(row)
rows=[]
for me,foe,l in((1588,1588,10),(1589,1589,30),(1590,1590,55),(1590,1602,55)):
    for sh in((0,) if foe!=1590 else (0,1)):
        cmd(0xBEE3);cmd(0xBEE1,me,l);b.warp('GalaxyRoute',62,45,200);b.settle();b.step(30);cmd(0xBEE2,foe,l,sh);b.step(170);until(ACT);b.step(40);rows.append(np.array(b.img().convert('RGB')))
        until(ACT);b.tap('DOWN',3,10);b.tap('RIGHT',3,10);b.tap('A',3,60)
        for _ in range(60):
            b.step(20);b.tap('A',3,10)
            if b.ow:break
        b.settle()
cmd(0xBEE3)
for m in(1588,1589,1590):cmd(0xBEE1,m,30);b.step(16)
b.settle();b.step(40);b.tap('START',4,60);b.tap('A',4,170);rows.append(np.array(b.img().convert('RGB')))
W=Image.new('RGB',(3*480,2*320))
for i,r in enumerate(rows):W.paste(Image.fromarray(r).resize((480,320),0),(i%3*480,i//3*320))
W.save('/tmp/fr/db.png')
W=Image.new('RGB',(16*120,3*120*1))
for i,r in enumerate(fr):
    for j,s in enumerate(r):W.paste(Image.fromarray(s[40:120,80:160]).resize((120,120),0),(j*120,i*120))
W.resize((1920,360)).save('/tmp/fr/dw.png')
