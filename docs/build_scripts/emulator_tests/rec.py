import sys
TAKE=sys.argv[1];sys.argv=['x']
exec(open('trip.py').read().split("\nif __name__=='__main__'")[0])
import subprocess,ctypes,os,json
D='/home/claude/short2/';os.makedirs(D,exist_ok=True)
QUIET=TAKE!='bgm'
af=open(D+TAKE+'.raw','wb');AON=[0];AB_=type(b.cb[3]);cbk=AB_(lambda d,n:(af.write(ctypes.string_at(d,n*4)) if AON[0] else 0,n)[1]);b.keep=cbk;b.h.retro_set_audio_sample_batch(cbk)
P=subprocess.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 240x160 -r 30 -i - -c:v libx264 -qp 0 -preset ultrafast -pix_fmt yuv444p {D}{TAKE}.mkv'.split(),stdin=subprocess.PIPE)
_s=b.step;n_=[0];marks=[]
def step(n=1,keys=()):
    for _ in range(n):
        if QUIET and AON[0]:
            a=SYM['gMPlayInfo_BGM']+4;b.wr(a,struct.pack('<I',b.u32(a)|0x80000000))
        _s(1,keys)
        if AON[0]:
            n_[0]+=1
            if n_[0]%2==0:P.stdin.write(np.array(b.img().convert('RGB')).tobytes())
b.step=step
def mark(t):marks.append((round(n_[0]/60,2),t))
def end():
    AON[0]=0;P.stdin.close();P.wait();af.close();json.dump(marks,open(D+TAKE+'.json','w'));print(marks,n_[0]/60)
b.flag(0x860,1)
if TAKE=='ship':
    b.flag(0x26,1);b.var(0x40FD,0);cmd(0xBEE3);cmd(0xBEE1,1584,50);b.warp('NebulaneBase_LaunchPad',12,16,150);b.step(40);AON[0]=1;b.step(20);b.step(16*6,('UP',));b.step(200)
    b.tap('DOWN',4,16);b.tap('DOWN',4,24);b.tap('A',4,2);TOUR=False;seen=[-1]
    def c(s):
        if s['scene']!=seen[0]:seen[0]=s['scene'];mark('scene%d'%s['scene'])
        return pilot(s)
    print(flight(None,c)[0::2]);b.step(160);mark('landed');b.step(60)
elif TAKE in('race','bgm'):
    S_={l.split()[2]:int(l.split()[0],16) for l in open('bot.sym') if len(l.split())==3};ptr=lambda:struct.unpack('<I',b.rd(S_['sRace'],4))[0]
    for q in(0x39,0x3A,0x3B):b.flag(q,1)
    b.warp('NeonCity',58,17,150);b.step(10,('RIGHT',));b.step(20);b.tap('A',4,60);b.tap('A',4,60);b.tap('DOWN',6,24);b.tap('DOWN',6,24);b.tap('A',4,60);n=0
    while not ptr() and n<30:b.tap('A',4,20);n+=1
    b.step(24);AON[0]=1
    src=open('/home/claude/repo/src/hover_race.c').read();OBJ=[(int(m[1]),int(m[2]),m[3]) for m in re.finditer(r"\{\s*(\d+),\s*(-?\d+), KIND_(\w+)\}",src)];CUR=[int(v) for v in re.search(r"sCurves\[CURVE_COUNT\] =\n\{(.*?)\};",src,re.S)[1].replace('\n','').split(',') if v.strip()]
    f=0;ls=lp=None
    if TAKE=='bgm':b.step(200);mark('go');b.step(60*50)
    while TAKE!='bgm' and ptr() and f<5000:
        h=b.rd(ptr(),32);st_,cl,place,cells,boost=h[4:9];tm,rt,dist,spd,x=struct.unpack('<HHiii',h[16:32]);x/=256;d=dist>>8;k=[]
        if st_!=ls:mark('state%d'%st_);ls=st_
        if place!=lp and st_==1:mark('place%d'%place);lp=place
        if st_==1:
            k=['A'];p=d%32768;nx=[q for q in OBJ if 0<(q[0]-p)<800];tx=0;bars=[q for q in nx if q[2]=='BARRIER'][:2];good=[q for q in nx if q[2] in('PAD','CELL')]
            if bars:
                c=[t for t in(-64,-32,0,32,64) if all(abs(t-q[1])>30 for q in bars)] or [0];tx=min(c,key=lambda t:abs(t-x))
            if good and (not bars or good[0][0]<bars[0][0]-60) and (d<14000 or d>40000 or good[0][2]=='CELL'):tx=good[0][1]
            tx+=CUR[(d+300)//512%64]*2
            if x<tx-6:k.append('RIGHT')
            elif x>tx+6:k.append('LEFT')
            if 14000<d<40000 and spd>0x1290:k.remove('A')        # leave the others a chance, so there is something to overtake
            if cells and not boost and (d>42000 or d<3000) and f%7==0 and not bars:k.append('B')
        if st_==2 and tm>470:break
        b.step(1,tuple(k));f+=1
elif TAKE=='mon':
    F=lambda k:b.u32(SYM['gBattlerControllerFuncs']+4*k)&~1
    G=lambda n:{int(l.split()[0],16)&~1 for l in open('bot.sym') if l.strip().endswith(' '+n)}
    ACT=G('HandleInputChooseAction');MV=G('HandleInputChooseMove')
    def until(S,n=900):
        for i in range(n):
            if F(0) in S:return True
            b.step(5)
            if i%24==23 and S is ACT:b.tap('B',2,3)
        print('timeout')
    for i in range(8):b.flag(0x867+i,1)
    cmd(0xBEE3);cmd(0xBEE1,1590,60);b.warp('EvermereRiftPocket',10,18,200);b.settle();b.step(30);AON[0]=1;mark('pocket')
    for t in((8,16),(9,13),(12,10),(11,7)):
        for _ in range(12):
            r=b.path(t);p=b.pos
            if not r or b.lock:break
            for _ in range(20):
                b.step(1,(r[0],))
                if b.pos!=p:break
            b.step(10,(r[0],))
    b.step(40)
    for me,foe,mv in((1590,1593,551),(1602,1596,85),(1587,1599,859)):
        AON[0]=0;b.warp('GalaxyRoute',62,45,200);b.settle();cmd(0xBEE3);cmd(0xBEE1,me,60);b.step(30);cmd(0xBEE2,foe,62,0);b.step(100);AON[0]=1;mark('battle%d'%me);until(ACT);b.step(20)
        a=SYM['gBattleMons'];b.wr(a+12,struct.pack('<H',mv));b.wr(a+140+12,struct.pack('<4H',*[150]*4));b.wr(SYM['gActionSelectionCursor'],b'\0');b.tap('A',3,10);until(MV);b.wr(SYM['gMoveSelectionCursor'],b'\0');b.step(20);b.tap('A',3,4);mark('move%d'%me);until(ACT);AON[0]=0
        for _ in range(60):
            if b.ow:break
            if F(0) in ACT:b.wr(SYM['gActionSelectionCursor'],b'\3');b.tap('A',3,60)
            b.step(20);b.tap('A',2,3)
end()
