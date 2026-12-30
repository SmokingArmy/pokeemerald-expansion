from story import *
b=Bot('bot.gba','u.sav');b.step(300);b.tap('START',6,90)
for _ in range(3):b.tap('A',6,200)
b.step(300);b.var(0x4083,5);b.var(0x40F9,2);S=[]
for m,x,y in [('GalaxyRoute',*p) for p in((44,60),(23,46),(20,28),(32,38),(41,27),(62,46),(61,27),(50,38),(55,60),(22,17),(21,11),(31,15),(13,60),(56,10),(56,12))]+[('NebulaneBase',*p) for p in((30,41),(40,25),(54,23),(65,15),(10,54),(10,56))]+[('DrescoCity_RedDoor_Lab',7,5),('DrescoCity_RedDoor_Lab',7,4)]:
    b.warp(m,x,y,200);b.settle();S.append(b.img())
sheet('o.png',S)
