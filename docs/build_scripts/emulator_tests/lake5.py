src=open('lake4.py').read();exec(src[:src.index("b.warp('LittlerootTown',29,50)")])
b.warp('LittlerootTown_BrendansHouse_1F',8,7);b.settle()
b.goto((8,6));face('UP')
a=SYM['gParties'] if 'gParties' in SYM else 0
b.tap('A',4,150);cap()
for i in range(30):
    if not b.lock:break
    b.tap('A',4,60)
    if i in(3,6):cap()
cap();print('mom',b.pos,b.lock)
b.warp('LittlerootTown',32,37);b.settle();b.goto((33,38));face('LEFT');b.tap('A',4,150);cap()
for _ in range(9):b.tap('B',4,24)
b.warp('LittlerootTown',24,24);b.settle();b.move('UP');b.tap('A',4,120);cap();[b.tap('B',4,24) for _ in range(9)];b.goto((18,33));face('UP');b.tap('A',4,120);cap();[b.tap('B',4,24) for _ in range(9)];b.goto((42,27));face('UP');b.tap('A',4,120);cap();[b.tap('B',4,24) for _ in range(9)];print(b.map,b.pos)
b.warp('LittlerootTown',27,24);b.settle();face('UP');b.tap('A',4,150);cap()
for _ in range(9):b.tap('B',4,24)
b.warp('LittlerootTown',39,27);b.settle();b.move('UP');b.step(200);b.settle();cap();print(b.map,b.pos,b.objs())
c=4;W=Image.new('RGB',(c*480,((len(o)+c-1)//c)*320))
for i,s in enumerate(o):W.paste(Image.fromarray(s).resize((480,320),0),(i%c*480,i//c*320))
W.save('/tmp/fr/lk5.png')
