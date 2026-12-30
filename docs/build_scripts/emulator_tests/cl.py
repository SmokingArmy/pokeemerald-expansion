src=open('lake4.py').read();exec(src[:src.index("b.warp('LittlerootTown',29,50)")])
b.var(0x40FC,0)
for x,y in((22,4),(23,8),(26,9),(22,12)):
    b.warp('EvermereLakeside',x,y);b.settle();b.step(150);cap()
W=Image.new('RGB',(960,640))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((480,320),0),(i%2*480,i//2*320))
W.save('/tmp/fr/cl2.png')
b.warp('EvermereLakeside',23,8);b.settle();p=b.pos;b.move('RIGHT');print('cliff blocks:',p==b.pos)
