from story import *
b=Bot('bot.gba','u.sav');b.step(300);b.tap('START',6,90)
for _ in range(3):b.tap('A',6,200)
b.step(300);b.var(0x4083,5);b.var(0x40F9,2);S=[]
for m,p in(('DrescoCity_RedDoor_1F',(4,4)),('DrescoCity_RedDoor_2F',(5,4))):
    b.warp(m,*p,200);b.settle();S.append(b.img());w,h,g=b.grid();print(m,b.pos,sorted(b.open_())[:60])
    for t in((2,1),(2,2),(1,2),(3,2),(1,1),(2,3)):
        if t not in b.open_():continue
        for d in('LEFT','RIGHT','UP','DOWN'):
            b.warp(m,*t,150);b.settle();b.step(30,(d,));b.step(170);b.settle();print(t,d,'->',b.map,b.pos)
sheet('o.png',S)
