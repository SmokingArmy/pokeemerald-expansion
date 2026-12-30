exec(open('sig.py').read())
b.flag(0x25,1);b.var(FS,5);b.var(0x40FB,1);b.var(VS,6)
for f in('FLAG_CALL_HARBOR','FLAG_CALL_FRIEND','FLAG_CHAPTER1_COMPLETE'):b.flag(F_(f),1)
[b.flag(0x861+0+i,1) for i in ()]
cmd(0xBEE3);cmd(0xBEE1,65,90)
B0=int(re.search(r'FLAG_BADGE01_GET\s+\(SYSTEM_FLAGS \+ (0x\w+)\)',fl2)[1],16)+0x860
for i in range(8):b.flag(B0+i,1)
b.flag(F_('FLAG_CALL_MOM_BADGE'),1)
for x,y,t in((22,13,'cora'),(31,33,'reef')):
    b.warp('SignalPlatform',x,y,360)
    for k in range(140):
        if k%8==0:cap()
        b.tap('A',4,30)
        if k>6 and b.ow and not b.lock:break
    st(t+' %d'%k);b.step(30);cap()
b.warp('SignalPlatform',23,25,300);
for k in range(6):b.step(28)
for x,y in((30,20),):
    b.warp('SignalPlatform',x,y,300)
    for k in range(8):b.step(14);cap()
sheet('/tmp/fr/g10.png',c=8,z=1)
