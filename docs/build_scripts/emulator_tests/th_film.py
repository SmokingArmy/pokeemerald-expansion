src=open('mer_film.py').read();exec(src[:src.index("b.var(0x40DC,6)")].replace('tram.mp4','thal.mp4'))
b.var(0x40DF,2);cmd(0xBEE3);cmd(0xBEE1,1579,100);b.var(REP,250)
def g(*p,run=1):
    for x,y in p:
        for _ in range(60):
            if b.pos==(x,y):break
            r=b.path((x,y))
            if not r:print('stuck',b.pos,(x,y));break
            w(r[0],1)
b.warp('ThalassaDeck',19,14,300);f_(20);g((26,15),(28,16));b.step(20,('UP',));b.step(220);f_(24)
b.warp('Thalassa',31,54,250);f_(36);b.warp('Thalassa',32,49,250);g((32,45),(35,43),(36,40),(34,37),(38,34),(39,31),(40,32));f_(4)
g((41,32));w('UP',1)
for i in range(60):
    f_(3)
    if b.pos[1]<=23:break
f_(10);g((38,22),(34,21),(34,20));f_(90)
b.warp('Thalassa',57,55,250)
for i in range(70):
    f_(4)
    if b.rd(S['sPrimaryTilesetAnimCounter'],2) and 250<int.from_bytes(b.rd(S['sPrimaryTilesetAnimCounter'],2),'little')<300:break
b.tap('UP',4,4);b.tap('A',4,2);f_(60);b.tap('A',4,2);f_(25)
b.var(0x40DF,3);b.warp('Thalassa_Hall',9,15,250);f_(6);g((9,7));f_(60)
Pp.stdin.close();Pp.wait();print('sec',n/30)
W_=Image.new('RGB',(240*6,160*((len(sh)+5)//6)))
for i,s_ in enumerate(sh):W_.paste(s_,(i%6*240,i//6*160))
W_.save('/tmp/fr/film.png')
