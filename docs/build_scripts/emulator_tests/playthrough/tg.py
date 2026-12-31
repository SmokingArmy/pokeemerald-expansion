import sys
exec(open('ch1.py').read().replace("'n0.st'","'room.st'").split("ships()\ndo(")[0])
b.var(V['VAR_CROWN_STATE'],0);b.warp('Crownreach',34,55,200);b.step(60);print(b.map,b.pos,b.var(V['VAR_CROWN_STATE']))
for k in['UP']*3+['RIGHT']*3+['UP']*3:
    r=b.move(k);b.step(20);print(k,b.pos,b.lock)
    if b.lock:break
b.step(60);scene(3);b.step(30);b.img().resize((720,480),0).save('/tmp/fr/c.png')
