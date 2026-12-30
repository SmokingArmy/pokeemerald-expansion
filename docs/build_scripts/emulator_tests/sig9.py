exec(open('sig.py').read())
b.flag(0x25,1);b.var(FS,5);b.var(0x40FB,1);b.var(VS,6)
for f in('FLAG_CALL_HARBOR','FLAG_CALL_FRIEND'):b.flag(F_(f),1)
cmd(0xBEE3);cmd(0xBEE1,65,60)
b.warp('SignalPlatform',*map(int,sys.argv[1:3]),1)
last=None;S=sorted((v&~1,n) for n,v in SYM.items() if 0x8000000<=v<0xA000000)
import bisect
def nm(a):i=bisect.bisect(S,(a&~1,'~'))-1;return S[i][1]
for k in range(700):
    b.step(1);c=b.u32(SYM['gMain']+4)&~1
    if c!=last:last=c;print(k,nm(c),b.map,b.pos,'lock',b.lock)
    if k in(100,200,300,400,500,650):cap()
st('end');sheet('/tmp/fr/g9.png',c=6,z=1)
