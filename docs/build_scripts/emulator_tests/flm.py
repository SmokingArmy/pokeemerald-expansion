exec(open('fl1.py').read().split("if __name__")[0])
import subprocess,wave
rate=32768
import ctypes
af=open('/tmp/fl.raw','wb');AON=[0]
AB_=type(b.cb[3]);cbk=AB_(lambda d,n:(af.write(ctypes.string_at(d,n*4)) if AON[0] else 0,n)[1]);b.keep=cbk;b.h.retro_set_audio_sample_batch(cbk)
P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -vf scale=1200:800:flags=neighbor -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p /tmp/fl.mp4'.split(),stdin=subprocess.PIPE)
_s=b.step;n_=[0]
def step(n=1,keys=()):
    for _ in range(n):
        _s(1,keys)
        if AON[0]:
            n_[0]+=1
            if n_[0]%2==0:P.stdin.write(np.array(b.img().convert('RGB')).tobytes())
def ctl(s):
    k=pilot(s)
    if s['scene']==1 and (420<s['t']<760 or s['t']>1050):k+=('B',)
    if s['scene']==2 and s['t']<250:k=[('UP',),('RIGHT',),('RIGHT','DOWN'),('DOWN',),('RIGHT',)][s['t']//50]
    return k
b.warp('LittlerootTown',19,34,150);cmd(0xBEE7)
while S()==0:b.step(1)
b.step=step;AON[0]=1;r=flight(None,ctl);print(r);b.step(150);AON[0]=0
P.stdin.close();P.wait();af.close();import os
fr=n_[0];sz=os.path.getsize('/tmp/fl.raw')//4;print(fr,sz,sz/fr*59.7275)
subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/fl.mp4 -f s16le -ar {round(sz/fr*60)} -ac 2 -i /tmp/fl.raw -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart /mnt/user-data/outputs/ship_flight_gameplay.mp4 && ffmpeg -loglevel error -y -i /tmp/fl.mp4 -vf 'fps=2,scale=240:-1,tile=8x12' -frames:v 1 /tmp/fr/flm.png && ffmpeg -i /mnt/user-data/outputs/ship_flight_gameplay.mp4 -af volumedetect -f null - 2>&1 | grep -E 'Duration|_volume'",shell=True)
