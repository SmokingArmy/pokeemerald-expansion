exec(open('trip.py').read().split("\nif __name__=='__main__'")[0])
import subprocess,ctypes,os
af=open('/tmp/ct.raw','wb');AON=[0];AB_=type(b.cb[3]);cbk=AB_(lambda d,n:(af.write(ctypes.string_at(d,n*4)) if AON[0] else 0,n)[1]);b.keep=cbk;b.h.retro_set_audio_sample_batch(cbk)
P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -vf scale=960:640:flags=neighbor -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p /tmp/ct.mp4'.split(),stdin=subprocess.PIPE)
_s=b.step;n_=[0];os.makedirs('/tmp/cs',exist_ok=True)
def step(n=1,keys=()):
    for _ in range(n):
        _s(1,keys)
        if AON[0]:
            n_[0]+=1
            if n_[0]%2==0:P.stdin.write(np.array(b.img().convert('RGB')).tobytes())
            if n_[0]%60==0:b.img().convert('RGB').save(f'/tmp/cs/{n_[0]//60:03d}.png')
b.warp('NeonCity',32,60,220);b.step=step;AON[0]=1;b.step(30)
def go(t,mx=36):
    for _ in range(mx):
        if b.pos==t or b.lock:return
        r=b.path(t);p=b.pos
        if not r:print('no path',p,t);return
        for _ in range(20):
            b.step(1,(r[0],))
            if b.pos!=p:break
        b.step(14,(r[0],) if len(r)>1 else ())
for t in((32,50),(32,41),(24,38),(13,38),(8,38)):go(t);print(t,b.pos)
b.step(20)
b.tap('UP',4,8);b.tap('A',4,130);[b.tap('B',4,24) for _ in range(6) if b.lock];print('lock',b.lock)
for t in((5,34),(6,31),(15,32),(23,32),(33,31),(42,31),(52,30)):go(t);print(t,b.pos)
for t in((44,31),(34,31),(32,22),(32,15)):go(t);print(t,b.pos)
b.step(100);AON[0]=0;P.stdin.close();P.wait();af.close();fr=n_[0];sz=os.path.getsize('/tmp/ct.raw')//4;print(fr/60)
subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/ct.mp4 -f s16le -ar {round(sz/fr*60)} -ac 2 -i /tmp/ct.raw -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart /mnt/user-data/outputs/neon_city_gameplay.mp4 && ffmpeg -loglevel error -y -i /tmp/ct.mp4 -vf 'fps=1,scale=240:-1,tile=8x10' -frames:v 1 /tmp/fr/cf.png",shell=True)
