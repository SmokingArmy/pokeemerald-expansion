import sys,os,ctypes,subprocess;sys.path.insert(0,'/home/claude/emu');os.chdir('/home/claude/emu')
from bot import *
import numpy as np
b=Bot('/tmp/release.gba');af=open('/tmp/op.raw','wb');on=[0];T=type(b.cb[3]);cbk=T(lambda d,n:(af.write(ctypes.string_at(d,n*4)) if on[0] else 0,n)[1]);b.keep=cbk;b.h.retro_set_audio_sample_batch(cbk)
P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 60 -i - -vf scale=960:640:flags=neighbor -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p /tmp/op.mp4'.split(),stdin=subprocess.PIPE)
b.step(780);on[0]=1;N=1760
for i in range(N):b.step(1);P.stdin.write(np.array(b.img()).tobytes())
P.stdin.close();P.wait();af.close();r=round(os.path.getsize('/tmp/op.raw')/4/N*60)
subprocess.run(f"ffmpeg -loglevel error -y -i /tmp/op.mp4 -f s16le -ar {r} -ac 2 -i /tmp/op.raw -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart /mnt/user-data/outputs/multiverse_opening.mp4",shell=True)
