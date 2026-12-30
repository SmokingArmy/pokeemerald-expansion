exec(open('sig.py').read())
b.flag(0x25,1);b.flag(badge,1);b.var(FS,5);b.var(VS,6);b.var(0x40FB,1)
for f in('FLAG_CALL_HARBOR','FLAG_CALL_FRIEND','FLAG_SIGNAL_BUOY_1','FLAG_SIGNAL_BUOY_2','FLAG_SIGNAL_BUOY_3','FLAG_MISSION_PLATFORM_ACTIVE','FLAG_MISSION_PLATFORM_DONE','FLAG_MISSION_RECORDING_ACTIVE'):b.flag(F_(f),1)
cmd(0xBEE3);cmd(0xBEE1,65,60)
b.warp('SignalPlatform',24,25,300)
for k in range(8):b.step(14);cap()
A=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sLightingPreview'][0];b.wr(A,bytes([23]));b.warp('SignalPlatform',19,27,300);b.step(330);cap();b.warp('SignalPlatform',34,22,300);b.step(330);cap();b.wr(A,bytes([12]))
SEL=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sMvSelected'][0]
b.warp('SignalPlatform',19,27,300);b.tap('START',6,140);b.wr(SEL,bytes([2]));b.tap('A',6,90);cap();b.tap('A',6,60);cap();b.tap('B',6,60);b.tap('B',6,60);b.tap('B',6,90)
b.tap('START',6,140);b.wr(SEL,bytes([4]));b.tap('A',6,90);cap();b.tap('SELECT',6,150);b.tap('A',6,60);b.tap('A',6,150);cap();b.tap('B',6,240);b.settle()
b.warp('SignalPlatform',22,13,300);b.step(60);cap()
for k in range(70):
    if k%7==0:cap()
    b.tap('A',4,36)
    if k>20 and b.ow and not b.lock:break
st('cora');cap();b.warp('SignalPlatform',33,41,300);b.tap('UP',6,20);b.tap('A',6,120);cap()
sheet('/tmp/fr/g7.png',c=6,z=1)
