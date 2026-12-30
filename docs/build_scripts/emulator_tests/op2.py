exec(open('new.py').read())
import ctypes
CB=lambda:b.u32(SYM['gMain']+4)&~1
def start():
    b.h.retro_reset();n=0
    while n<1500 and CB()!=(SYM['CB2_RunShot']&~1):b.step(1);n+=1
af=open('/tmp/op.raw','wb');on=[0];AB_=type(b.cb[3]);cbk=AB_(lambda d,n:(af.write(ctypes.string_at(d,n*4)) if on[0] else 0,n)[1]);b.keep=cbk;b.h.retro_set_audio_sample_batch(cbk)
import subprocess
P=subprocess.Popen('ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -vf scale=960:640:flags=neighbor -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p /tmp/op.mp4'.split(),stdin=subprocess.PIPE)
b.h.retro_reset();
for _ in range(4):b.step(30)
start();on[0]=1;want=(20,300,400,520,680,735,790,850,930,1010,1140,1230,1400,1460,1520,1600)
N=1740
for i in range(N):
    b.step(1)
    if i%2:P.stdin.write(np.array(b.img().convert('RGB')).tobytes())
    if i in want:cap()
on[0]=0;P.stdin.close();P.wait();af.close()
W=Image.new('RGB',(4*480,4*320))
for i,q in enumerate(o):W.paste(Image.fromarray(q).resize((480,320),0),(i%4*480,i//4*320))
W.save('/tmp/fr/op.png')
T=SYM['CB2_InitTitleScreen']&~1;res=[]
for t in list(range(236,250,3))+list(range(1088,1125,5))+[3,500,735,985,1400]:
    start();b.step(t);b.step(4,('A',));k=0
    while k<300 and b.cb and 'x':
        b.step(1);k+=1
        nm=[n for n,a in SYM.items() if a&~1==CB() and 'CB2' in n]
        if any(n in('CB2_InitTitleScreen','MainCB2') for n in nm):break
    res.append((t,k,nm[:1]))
print(res)
import os
sz=os.path.getsize('/tmp/op.raw')//4;print('sz',sz,N);open('/tmp/op.n','w').write(str(round(sz/N*60)))
