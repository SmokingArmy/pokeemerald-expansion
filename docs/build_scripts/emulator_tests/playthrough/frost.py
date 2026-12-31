import sys
IN,OUT=sys.argv[1:3]
exec(open('ch1.py').read().replace("'n0.st'","'"+IN+"'").split("ships()\ndo(")[0])
ships();P(b.map,b.pos,{k:b.var(V[k]) for k in('VAR_WIND_STATE','VAR_FROST_STATE','VAR_KANTO_STATE')})
def ballpos(s):
    r=obj_pos('FrostlinePass',*[(o['x'],o['y']) for o in world.load('FrostlinePass')['j']['object_events'] if o['script']==s][0],s);return r
D4={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)};CR={57:0,43:1,25:2}
OBJ={(o['x'],o['y']) for o in world.load('FrostlinePass')['j']['object_events'] if 'Ball' not in o['script']}
def solve(ball,man):
    M=world.load('FrostlinePass');W=M['w'];free=lambda x,y:not M['d'][y*W+x]>>10&3 and (x,y) not in OBJ
    def region(p,ball):
        S={p};Q=[p]
        while Q:
            x,y=Q.pop()
            for a,c in D4.values():
                n=(x+a,y+c)
                if n not in S and 0<=n[0]<W and 0<=n[1]<M['h'] and free(*n) and n!=ball:S.add(n);Q.append(n)
        return S
    Q=[(ball,man,())];seen=set()
    while Q:
        bl,p,path=Q.pop(0);R=region(p,bl);k=(bl,min(R))
        if k in seen:continue
        seen.add(k)
        for d,(a,c) in D4.items():
            st=(bl[0]-a,bl[1]-c)
            if st not in R:continue
            x,y=bl;n=0;fall=False
            while n<24:
                x2,y2=x+a,y+c
                if c and y2 in CR and not b.flag(FL['FLAG_FROST_CRACK_%d'%(CR[y2]+1)]):fall=True;break
                if not free(x2,y2) or M['d'][y2*W+x2]>>12!=3:break
                x,y=x2,y2;n+=1
            if fall:return path+((st,d),)
            if n:Q.append(((x,y),st,path+((st,d),)))
for i,(x,y) in enumerate(((30,61),(22,50),(40,34))):
    if b.flag(FL['FLAG_FROST_CRACK_%d'%(i+1)]):continue
    if b.map!='FrostlinePass':P(walk(lambda m,a,c:m=='FrostlinePass'))
    P('to the part',walk(lambda m,a,c:m=='FrostlinePass' and abs(a-x)+abs(c-y)<4))
    ball=[p for p in live() if p[0]=='FrostlinePass' and p[1:] not in OBJ];sol=solve((x,y),b.pos);P('ball',i+1,'solution',sol)
    if not sol:break
    for st,d in sol:
        P(walk(lambda m,a,c:(m,a,c)==('FrostlinePass',)+st),b.pos);b.tap(d,2,10);b.tap('A',3,30);b.step(170);scene();MEM.clear()
    P('crack',i+1,b.flag(FL['FLAG_FROST_CRACK_%d'%(i+1)]));b.img().save(f'/tmp/fr/crack{i}.png')
P(walk(lambda m,a,c:m=='Northveil'),b.map,b.pos);b.img().save('/tmp/fr/d.png');save(OUT)
