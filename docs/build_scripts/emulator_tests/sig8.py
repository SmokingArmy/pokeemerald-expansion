exec(open('sig.py').read())
b.flag(0x25,1);b.var(FS,5);b.var(0x40FB,1);b.var(VS,int(sys.argv[2]) if len(sys.argv)>2 else 6)
for f in('FLAG_CALL_HARBOR','FLAG_CALL_FRIEND'):b.flag(F_(f),1)
SEL=[int(l.split()[0],16) for l in open('bot.sym') if l.split()[-1]=='sMvSelected'][0]
m,x,y=[('SignalPlatform',19,27),('Tidehaven',34,22),('LittlerootTown',12,12),('SignalPlatform',34,22)][int(sys.argv[1])]
b.warp(m,x,y,300)
mis=len(sys.argv)>3
if mis:b.tap('START',6,140);b.wr(SEL,bytes([2]));b.tap('A',6,90);b.tap('B',6,60);b.tap('B',6,60);b.tap('B',6,90);st('missions closed')
b.tap('START',6,140);b.wr(SEL,bytes([4]));b.tap('A',6,90);b.tap('SELECT',6,150);b.tap('A',6,60);b.tap('A',6,150);b.tap('B',6,1)
last=None
for k in range(300):
    b.step(1);c=b.u32(SYM['gMain']+4)&~1
    if c!=last:last=c;print(k,hex(c),[n for n,v in SYM.items() if v==c or v==c+1][:2],b.map)
st('end')
