exec(open('sig.py').read())
b.flag(0x25,1);b.flag(badge,1);b.var(FS,5);b.var(VS,6);[b.flag(F_(f),1) for f in('FLAG_CALL_HARBOR','FLAG_CALL_FRIEND')];b.var(0x40FB,1)
b.warp('SignalPlatform',14,3,300);
for k in range(12):
    go('UP',1);b.step(30);cap()
st('n');b.step(200);cap()
IO=lambda a:struct.unpack('<H',b.rd(0x4000000+a,2))[0]
def regs(t):
    try:print(t,'DISPCNT %x BLDCNT %x ALPHA %x Y %x MOSAIC %x WININ %x WINOUT %x'%tuple(IO(a) for a in(0,0x50,0x52,0x54,0x4c,0x48,0x4a)))
    except Exception as e:print('io',e)
b.warp('NebulaneBase_HQ',13,7,240);regs('hq')
for m,x,y in(('OldaleTown',24,20),('LittlerootTown',26,20),('Route101',20,20)):
    b.warp(m,x,y,300);cap();regs(m)
sheet('/tmp/fr/g6.png',c=5,z=1)
