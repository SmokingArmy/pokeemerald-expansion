import sys;args=sys.argv[1:];sys.argv=['x']
exec(open('/home/claude/w/walk.py').read().split("if __name__=='__main__'")[0])
for n in args:
    d,b,el,seen,bl=solve(n);h,w=d.shape;col=(d>>10)&3;m=Map(J[n]['layout'])
    ids={}
    for x,y in seen:ids[int(d[y,x])&1023]=ids.get(int(d[y,x])&1023,0)+1
    npc={(o['x'],o['y']) for o in J[n]['object_events']}
    O=set();q=[(x+a,y+c) for x,y in seen for a,c in D.values()]
    while q:
        p=q.pop();x,y=p
        if not(0<=x<w and 0<=y<h) or p in seen or p in O:continue
        if int(d[y,x])&1023 in ids and ids[int(d[y,x])&1023]>=2 and col[y,x]:O.add(p);q+=[(x+a,y+c) for a,c in D.values()]
        elif not col[y,x]:O.add(p) if 0 else None
    edge=[p for p in O if p[0] in(0,w-1) or p[1] in(0,h-1)]
    unre=[(x,y) for y in range(h) for x in range(w) if not col[y,x] and (x,y) not in seen]
    print(n,'blocked by nothing',len(O),'touch map edge',len(edge),'open but unreachable',len(unre),'els',sorted({int(el[y,x]) for x,y in seen}),unre[:6])
    im=np.array(pic(n));t=32
    for x,y in O:
        c=im[y*t:y*t+t,x*t:x*t+t];c[...,1]=np.minimum(255,c[...,1].astype(int)+110)
    for x,y in unre:
        c=im[y*t:y*t+t,x*t:x*t+t];c[...,2]=np.minimum(255,c[...,2].astype(int)+130)
    Image.fromarray(im).save(f'/tmp/fr/walk_{n}.png')
