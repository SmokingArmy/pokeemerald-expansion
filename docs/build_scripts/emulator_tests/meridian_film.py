exec(open('tn1.py').read())
import subprocess
Pp=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -vf scale=960:640:flags=neighbor -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p /tmp/fr/meridian.mp4',shell=True,stdin=subprocess.PIPE)
n=0;sh=[]
def f_(k,keys=()):
    global n
    for i in range(k):
        b.step(2,keys) if keys else b.step(2);im=b.img().convert('RGB');Pp.stdin.write(im.tobytes());n+=1
        if n%45==0:sh.append(im)
def w(d,c):f_(c*8,(d,));f_(1)
def press(mx=120):
    b.tap('A',4,2)
    for i in range(mx):
        f_(6)
        if not b.lock and i>4:break
        if i%5==4:b.tap('A',4,2)
b.var(0x40DC,6);b.wr(S['sLightingPreview'],bytes([13]));X,Y=8,6;MS=0x40DE;b.var(MS,4)
def adv(k):b.tap('A',4,2);f_(k)
def until(m=400,mash=0):
    for i in range(m):
        f_(2)
        if mash and i%28==27:b.tap('A',4,2)
        if i>30 and not b.lock:return
b.warp('Meridian',22+X,9+Y,300);f_(8);w('RIGHT',14);w('RIGHT',0);w('UP',0)
b.warp('Meridian',13+X,27+Y,300);f_(10);b.tap('UP',3,4)
p0=b.pos
for i in range(40):
    b.tap('A',4,20)
    if b.pos!=p0:break
f_(4);until(500);f_(25)
print(b.map,b.pos)
b.wr(S['sLightingPreview'],bytes([23]))
b.warp('Meridian',31+X,31+Y,300);f_(5);w('LEFT',0);w('LEFT',2);w('DOWN',8);f_(5);w('DOWN',4);w('LEFT',2);f_(20)
b.warp('Meridian_Museum',12,17,300);f_(3);w('UP',9);b.step(16);b.tap('LEFT',5,16);b.tap('A',4,2)
for i in range(3):f_(42);b.tap('A',4,2)
f_(150);b.tap('A',4,2);f_(80);b.tap('A',4,2);f_(80)
Pp.stdin.close();Pp.wait();print('sec',n/30)
W_=Image.new('RGB',(240*6,160*((len(sh)+5)//6)))
for i,s_ in enumerate(sh):W_.paste(s_,(i%6*240,i//6*160))
W_.save('/tmp/fr/film.png')
