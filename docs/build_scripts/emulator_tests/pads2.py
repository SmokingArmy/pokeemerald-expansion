from story import *
b=Bot('bot.gba','u.sav');b.step(300);b.tap('START',6,90)
for _ in range(3):b.tap('A',6,200)
b.step(300);b.var(0x4083,5);b.var(0x40F9,2);S=[]
for m,s,d,want in(('GalaxyRoute',(43,60),'RIGHT',(23,46)),('NebulaneBase',(30,42),'UP',(40,25)),('NebulaneBase',(54,24),'UP',(65,15))):
    b.warp(m,*s,200);b.settle();S.append(b.img());b.step(8,(d,));b.step(12);b.step(8,(d,));b.step(6)
    for i in range(28):b.step(8);S.append(b.img())
    b.step(150);b.settle();print(m,b.pos,want,b.lock);S.append(b.img());
    while len(S)%6:S.append(b.img())
sheet('o.png',S)
