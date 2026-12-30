from story import *
b=Bot('bot.gba','u.sav');b.step(300);b.tap('START',6,90)
for _ in range(3):b.tap('A',6,200)
b.step(300);S=[]
b.warp('LittlerootTown',26,33,200);b.settle()
for k in('DOWN','LEFT','UP','RIGHT','DOWN'):
    b.tap(k,3,20);S.append(b.img().crop((88,40,152,104)))
b.warp('LittlerootTown',29,22,200);b.settle()
for i in range(7):b.step(5,('DOWN',));S.append(b.img().crop((88,40,152,104)))
W=Image.new('RGB',(6*260,520))
for i,s in enumerate(S):W.paste(s.resize((256,256),0),(i%6*260,i//6*260))
W.save('c1.png')
