from story import *
import numpy as np
from PIL import Image
exec(open('shoot2.py').read().split("NB=json")[0].replace("Film('bot.gba','u.sav')","Bot('bot.gba','u.sav')").replace('from film import *',''))
o=[]
def cap():o.append(np.array(b.img().convert('RGB')))
b.warp('DrescoCity_RedDoor_1F',5,5,200);b.settle();cap()
b.warp('DrescoCity_RedDoor_2F',5,4,200);b.settle();cap()
b.var(0x40F9,2);b.warp('DrescoCity_RedDoor_Lab',7,9,200);b.settle();cap()
def sign(p,k):
    b.goto(p);b.tap(k,2,12);b.tap('A',4,90);cap();print(p,b.pos)
    for _ in range(5):
        if not b.lock:break
        b.tap('A',4,40)
sign((2,5),'UP');sign((12,5),'UP');sign((2,11),'UP');sign((13,11),'UP')
b.goto((7,4));cap();b.move('UP');b.step(60);cap()
for _ in range(6):b.tap('A',4,60)
b.step(250);cap();print(b.map,b.pos)
W=Image.new('RGB',(5*288,2*192))
for i,a in enumerate(o[:10]):W.paste(Image.fromarray(a).resize((288,192),0),(i%5*288,i//5*192))
W.save('/tmp/fr/lab.png');Image.fromarray(o[7]).resize((960,640),0).save('/mnt/user-data/outputs/hidden_lab.png')
