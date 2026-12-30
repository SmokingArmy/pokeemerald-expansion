src=open('mer_film.py').read();exec(src[:src.index("b.var(0x40DC,6)")].replace('tram.mp4','obs.mp4'))
b.var(0x40DC,6);b.var(0x40DE,5);b.flag(badge+3,0);b.wr(S['sLightingPreview'],bytes([23]));X,Y=8,6
for t in(233,244,235):b.flag(0x500+t,1)
def go2(x,y):
    for _ in range(80):
        if b.pos==(x,y):return
        r=b.path((x,y));w(r[0],1)
def turn(d):
    f_(4);b.step(3,(d,));f_(5);b.tap('A',4,2);f_(12)
    for i in range(6):
        if not b.lock:break
        f_(20);b.tap('A',4,2)
    f_(8)
b.warp('Meridian',64+X,49+Y,300);f_(8);w('UP',2);b.step(80,('UP',));b.step(200);P('in');f_(8)
for g,d in(((6,27),'UP'),((7,24),'LEFT'),((13,25),'UP')):go2(*g);turn(d);P(d)
go2(9,20);f_(10)
b.flag(badge+3,1);b.warp('Meridian_Gym',9,11,300);b.flag(badge+3,0);f_(5);w('UP',5);f_(40)
Pp.stdin.close();Pp.wait();print('sec',n/30)
W_=Image.new('RGB',(240*6,160*((len(sh)+5)//6)))
for i,s_ in enumerate(sh):W_.paste(s_,(i%6*240,i//6*160))
W_.save('/tmp/fr/film.png')
b.warp('Meridian_Gym',9,27,200);b.step(20,('DOWN',));b.step(30,('DOWN',));b.step(200);P('exit')
