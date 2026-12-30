s=open('trip.py').read().split("\nif __name__=='__main__'")[0];exec(s)
import subprocess,ctypes,os
af=open('/tmp/fl.raw','wb');AON=[0];AB_=type(b.cb[3]);cbk=AB_(lambda d,n:(af.write(ctypes.string_at(d,n*4)) if AON[0] else 0,n)[1]);b.keep=cbk;b.h.retro_set_audio_sample_batch(cbk)
P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -vf scale=960:640:flags=neighbor -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p /tmp/fl.mp4'.split(),stdin=subprocess.PIPE)
_s=b.step;n_=[0]
def step(n=1,keys=()):
    for _ in range(n):
        _s(1,keys)
        if AON[0]:
            n_[0]+=1
            if n_[0]%2==0:P.stdin.write(np.array(b.img().convert('RGB')).tobytes())
def tour(s):
    if s['scene']==2:
        k=pilot(s);return k if s['t']>260 else tuple(q for q in k if q!='B')
    if s['scene']==3 and 26<s['t']<26+5*36:return[('UP','RIGHT'),('RIGHT',),('RIGHT','DOWN'),('DOWN',),('RIGHT','UP')][(s['t']-27)//36]
    return pilot(s)
TOUR=False
b.warp('NebulaneBase',58,16,220);b.step=step;AON[0]=1;b.step(60,('UP',));b.step(130);b.settle();b.step(16*8+14,('UP',));b.step(330);b.tap('A',4,2)
r=flight(None,tour);print(r[0],r[2]);b.step(200)
def go(t):
    for _ in range(60):
        if b.pos==t or b.lock:return
        r=b.path(t);p=b.pos
        if not r:return
        for _ in range(20):
            b.step(1,(r[0],))
            if b.pos!=p:break
        b.step(14,(r[0],) if len(r)>1 else ())
go((20,24));go((14,25));go((10,18));b.step(50);go((19,30));go((13,41));go((11,38));b.step(4,('UP',));b.step(8);b.step(4,('A',));b.step(260);AON[0]=0;print(b.map,b.pos)
P.stdin.close();P.wait();af.close();fr=n_[0];sz=os.path.getsize('/tmp/fl.raw')//4;print(fr)
subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/fl.mp4 -f s16le -ar {round(sz/fr*60)} -ac 2 -i /tmp/fl.raw -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart /mnt/user-data/outputs/planet_trip_gameplay.mp4 && ffmpeg -loglevel error -y -i /tmp/fl.mp4 -vf 'fps=1,scale=240:-1,tile=8x12' -frames:v 1 /tmp/fr/flm.png",shell=True)
