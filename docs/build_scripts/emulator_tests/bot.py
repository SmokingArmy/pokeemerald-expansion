import ctypes as C,struct,json,os
from PIL import Image
from collections import deque
R='/home/claude/repo/'
SYM={l.split()[2]:int(l.split()[0],16) for l in open('/home/claude/emu/bot.sym') if len(l.split())==3}
G=json.load(open(R+'data/maps/map_groups.json'));MAPS={(a,b):m for a,n in enumerate(G['group_order']) for b,m in enumerate(G[n])};IDX={m:k for k,m in MAPS.items()}
KEYS=dict(B=0,SELECT=2,START=3,UP=4,DOWN=5,LEFT=6,RIGHT=7,A=8,L=10,R=11);DV=dict(UP=(0,-1),DOWN=(0,1),LEFT=(-1,0),RIGHT=(1,0))
ENV=C.CFUNCTYPE(C.c_bool,C.c_uint,C.c_void_p);VID=C.CFUNCTYPE(None,C.c_void_p,C.c_uint,C.c_uint,C.c_size_t);AS=C.CFUNCTYPE(None,C.c_int16,C.c_int16);AB=C.CFUNCTYPE(C.c_size_t,C.c_void_p,C.c_size_t);IP=C.CFUNCTYPE(None);IS=C.CFUNCTYPE(C.c_int16,C.c_uint,C.c_uint,C.c_uint,C.c_uint)
class GI(C.Structure):_fields_=[('path',C.c_char_p),('data',C.c_void_p),('size',C.c_size_t),('meta',C.c_char_p)]
class MD(C.Structure):_fields_=[('flags',C.c_uint64),('ptr',C.c_void_p),('offset',C.c_size_t),('start',C.c_size_t),('select',C.c_size_t),('disconnect',C.c_size_t),('len',C.c_size_t),('space',C.c_char_p)]
class MM(C.Structure):_fields_=[('d',C.POINTER(MD)),('n',C.c_uint)]
class Bot:
    def __init__(s,rom,sav=None):
        C.CDLL('/home/claude/emu/ft.so',C.RTLD_GLOBAL) if 0 else None
        s.h=C.CDLL('/usr/lib/x86_64-linux-gnu/libretro/mgba_libretro.so');s.mask=0;s.fmt=0;s.fb=None;s.mm={};s.frames=0;s.rec=None
        dirp=C.c_char_p(b'/tmp')
        LG=C.CFUNCTYPE(None,C.c_int,C.c_char_p);s.lg=LG(lambda a,b:None)
        def env(c,d):
            c&=0xffff
            if c==10:s.fmt=C.cast(d,C.POINTER(C.c_int))[0];return True
            if c==27:C.cast(d,C.POINTER(C.c_void_p))[0]=C.cast(s.lg,C.c_void_p).value;return True
            if c in(9,31):C.cast(d,C.POINTER(C.c_char_p))[0]=dirp.value;return True
            if c==17:C.cast(d,C.POINTER(C.c_bool))[0]=False;return True
            if c==3:C.cast(d,C.POINTER(C.c_bool))[0]=True;return True
            if c==36:
                m=C.cast(d,C.POINTER(MM))[0]
                for i in range(m.n):
                    q=m.d[i]
                    if q.ptr:s.mm[q.start]=(q.ptr+q.offset,q.len)
                return True
            return False
        def vid(d,w,h,p):
            if d:s.fb=(d,w,h,p);s.raw=C.string_at(d,p*h)
        s.cb=[ENV(env),VID(vid),AS(lambda a,b:None),AB(lambda d,n:n),IP(lambda:None),IS(lambda p,dv,i,id:0 if p else (s.mask if id==256 else (s.mask>>id)&1 if id<16 else 0))]
        h=s.h;h.retro_set_environment(s.cb[0]);h.retro_init();h.retro_set_video_refresh(s.cb[1]);h.retro_set_audio_sample(s.cb[2]);h.retro_set_audio_sample_batch(s.cb[3]);h.retro_set_input_poll(s.cb[4]);h.retro_set_input_state(s.cb[5])
        s.rom=open(rom,'rb').read();s.g=GI(rom.encode(),C.cast(C.c_char_p(s.rom),C.c_void_p),len(s.rom),None);assert h.retro_load_game(C.byref(s.g))
        if sav:
            h.retro_get_memory_data.restype=C.c_void_p;h.retro_get_memory_size.restype=C.c_size_t;m=h.retro_get_memory_data(0);d=open(sav,'rb').read();C.memmove(m,d,min(len(d),h.retro_get_memory_size(0)))
    def step(s,n=1,keys=()):
        s.mask=sum(1<<KEYS[k] for k in keys)
        for _ in range(n):
            s.h.retro_run();s.frames+=1
            if s.rec is not None and s.frames%4==0:s.rec.append(s.img())
        s.mask=0
    def tap(s,k,hold=4,gap=12):s.step(hold,k.split('+'));s.step(gap)
    def img(s):
        d,w,h,p=s.fb
        return Image.frombuffer('RGB',(w,h),s.raw,'raw','BGRX',p,1).copy() if s.fmt==1 else Image.frombuffer('RGB',(w,h),s.raw,'raw','BGR;16',p,1).copy()
    def _p(s,a):
        for st,(q,l) in s.mm.items():
            if st<=a<st+l:return q+a-st
        raise KeyError(hex(a))
    def rd(s,a,n):return C.string_at(s._p(a),n)
    def wr(s,a,b):C.memmove(s._p(a),b,len(b))
    def u16(s,a):return struct.unpack('<H',s.rd(a,2))[0]
    def u32(s,a):return struct.unpack('<I',s.rd(a,4))[0]
    sb=property(lambda s:s.u32(SYM['gSaveBlock1Ptr']))
    def var(s,v,x=None):
        a=s.sb+0x139C+2*(v-0x4000)
        if x is None:return s.u16(a)
        s.wr(a,struct.pack('<H',x))
    def flag(s,f,x=None):
        a=s.sb+0x1270+f//8;b=s.rd(a,1)[0]
        if x is None:return b>>(f%8)&1
        s.wr(a,bytes([b|1<<f%8 if x else b&~(1<<f%8)]))
    pos=property(lambda s:struct.unpack('<hh',s.rd(s.sb,4)))
    map=property(lambda s:MAPS.get(tuple(s.rd(s.sb+4,2)),'?'))
    lock=property(lambda s:s.rd(SYM['sLockFieldControls'],1)[0])
    ow=property(lambda s:(s.u32(SYM['gMain']+4)&~1)==SYM['CB2_Overworld'] and not s.rd(SYM['gPaletteFade']+7,1)[0]&0x80)
    party=property(lambda s:s.rd(SYM['gPartiesCount'],1)[0])
    def warp(s,m,x,y,wait=150):
        a,b=IDX[m];s.wr(SYM['gTestBox'],struct.pack('<5H',0xBEEF,a,b,x,y));s.step(wait);s.settle()
    def grid(s):
        w,h,p=struct.unpack('<iiI',s.rd(SYM['gBackupMapLayout'],12));d=s.rd(p,w*h*2);return w,h,struct.unpack('<%dH'%(w*h),d)
    def objs(s):
        o=[]
        for i in range(16):
            r=s.rd(SYM['gObjectEvents']+i*0x24,0x24)
            if r[0]&1:o.append((r[8],struct.unpack('<hh',r[0x10:0x14]),r[2]&1,struct.unpack('<H',r[4:6])[0]))
        return o
    def open_(s,extra=()):
        w,h,d=s.grid();bl={(x-7,y-7) for l,(x,y),p,g in s.objs() if not p and l!=254}
        me=s.pos;return {(x-7,y-7) for y in range(h) for x in range(w) if not(d[y*w+x]>>10)&3 and (d[y*w+x]&0x3ff)!=0x3ff}-bl|{me}
    def settle(s,n=600):      # let scenes run: press A only when a script holds the player
        q=0
        while n>0 and q<14:
            if s.ow and not s.lock:q+=1;s.step(1);n-=1
            else:q=0;s.step(2);n-=2
        return q>=14
    def talk(s,n=60,key='A'):   # mash through whatever is open
        for _ in range(n):
            if s.settle(40):return True
            s.tap(key,4,14)
        return False
    def move(s,k):
        a,m=s.pos,s.map
        for _ in range(40):
            s.step(1,(k,))
            if s.pos!=a or s.map!=m:break
        for _ in range(30):
            s.step(1)
            if s.ow and not s.lock:pass
        return s.pos!=a or s.map!=m
    def path(s,b,avoid=()):
        o=s.open_();a=s.pos;q=deque([a]);p={a:None}
        while q:
            c=q.popleft()
            if c==b:break
            for n,v in DV.items():
                d=(c[0]+v[0],c[1]+v[1])
                if d not in p and (d in o or d==b) and (d==b or d not in avoid):p[d]=(c,n);q.append(d)
        if b not in p:return None
        r=[]
        while p[b]:r.append(p[b][1]);b=p[b][0]
        return r[::-1]
    def goto(s,b,avoid=(),tries=400):
        m=s.map
        for _ in range(tries):
            if s.pos==b or s.map!=m:return True
            if s.lock or not s.ow:return False
            r=s.path(b,avoid)
            if not r:return False
            s.move(r[0])
        return False
