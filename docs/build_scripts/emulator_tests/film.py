from bot import *
import subprocess,sys,random
class AV(C.Structure):_fields_=[('g',C.c_uint*4),('ar',C.c_float),('fps',C.c_double),('sr',C.c_double)]
class Film(Bot):
    def __init__(s,rom,sav=None):
        super().__init__(rom,sav);a=AV();s.h.retro_get_system_av_info(C.byref(a));s.sr=a.sr;s.fps=a.fps;s.on=False;s.n=0;s.marks=[]
        s.af=open('f.pcm','wb')
        s.cb[3]=AB(lambda d,n:(s.af.write(C.string_at(d,n*4)) if s.on else 0,n)[1]);s.h.retro_set_audio_sample_batch(s.cb[3])
        s.v=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','240x160','-r',str(s.fps/2),'-i','-','-c:v','libx264','-preset','ultrafast','-qp','0','f.mkv'],stdin=subprocess.PIPE)
    def step(s,n=1,keys=()):
        s.mask=sum(1<<KEYS[k] for k in keys)
        for _ in range(n):
            s.h.retro_run();s.frames+=1
            if s.on:
                s.n+=1
                if s.n%2==0:s.v.stdin.write(s.img().tobytes())
        s.mask=0
    def mark(s,t):s.marks.append((round(s.n/s.fps,1),t));print(s.marks[-1],s.map if s.frames>400 else '',flush=True)
    def cb2(s):return s.u32(SYM['gMain']+4)&~1
    def say(s,n=80,wait=105,key='A'):
        for _ in range(n):
            for _ in range(wait//5):
                s.step(5)
                if s.ow and not s.lock:
                    s.step(12)
                    if s.ow and not s.lock:return True
            s.tap(key,4,6)
        return False
    def close(s):s.v.stdin.close();s.v.wait();s.af.close()
