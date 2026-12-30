from story import *
import numpy as np
exec(open('shoot2.py').read().split("NB=json")[0].replace("Film('bot.gba','u.sav')","Bot('bot.gba','u.sav')").replace('from film import *',''))
S=[]
b.warp('GalaxyRoute',62,41,200);b.settle()
for _ in range(6):
    if b.lock or not b.ow:break
    b.move('UP')
for i in range(150):
    b.step(20);
    if not b.ow:S.append(b.img())
    if i%5==4:b.tap('A',4,6)
import pickle
o=[]
for s in S:
    if not o or np.abs(np.array(o[-1]).astype(int)-np.array(s)).mean()>2:o.append(s)
sheet('o.png',o[:60]);print(len(o))
