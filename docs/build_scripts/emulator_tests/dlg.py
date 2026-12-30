from story import *
exec(open('shoot2.py').read().split("NB=json")[0].replace("Film('bot.gba','u.sav')","Bot('bot.gba','u.sav')").replace('from film import *',''))
b.var(0x40F9,2);b.warp('DrescoCity_RedDoor_Lab',7,9,200);b.settle();b.goto((2,5));b.tap('UP',2,12);b.tap('A',4,200);b.img().convert('RGB').save('/tmp/fr/dg.png')
