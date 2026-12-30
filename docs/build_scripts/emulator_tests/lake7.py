src=open('lake4.py').read();exec(src[:src.index("b.warp('LittlerootTown',29,50)")])
b.warp('EvermereLakeside',22,3);b.settle()
for i in range(3):b.step(47);cap()
b.move('UP');b.move('DOWN');b.move('DOWN');b.step(30);cap()
W=Image.new('RGB',(4*480,320))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((480,320),0),(i*480,0))
W.save('/tmp/fr/lk7.png')
n=0
for i in range(128):
    a=b.rd(SYM['gMain']+0x38+i*8,8) if 0 else b.rd(0x07000000+i*8,8);y,x,t=struct.unpack('<HHH',a[:6])
    if (y>>8)&3!=2:n+=1;(x>>14==3 and y>>14==0) and print(i,'y',y&255,'x',x&511,'mode',(y>>10)&3)
print(n)
