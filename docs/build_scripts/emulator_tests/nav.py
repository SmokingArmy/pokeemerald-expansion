import json,numpy as np
_L={l['id']:l for l in json.load(open('/home/claude/repo/data/layouts/layouts.json'))['layouts'] if l.get('id')}
def grid(mapname):
    m=json.load(open(f'/home/claude/repo/data/maps/{mapname}/map.json'));l=_L[m['layout']];d=np.fromfile('/home/claude/repo/'+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']);return ((d>>10&3)==0),{(o['x'],o['y']) for o in m['object_events'] if not o['graphics_id'].endswith('X')}
def walk(b,ok,obs,tx,ty,maxn=120):
    bad=set(obs);last=None
    for _ in range(maxn):
        p=tuple(b.pos)
        if p==(tx,ty) or b.lock or not b.ow:break
        P={p:None};q=[p]
        while q:
            c=q.pop(0)
            if c==(tx,ty):break
            for D,(a,e) in dict(UP=(0,-1),DOWN=(0,1),LEFT=(-1,0),RIGHT=(1,0)).items():
                n=(c[0]+a,c[1]+e)
                if n not in P and 0<=n[0]<ok.shape[1] and 0<=n[1]<ok.shape[0] and ((ok[n[1],n[0]] and n not in bad) or n==(tx,ty)):P[n]=(c,D);q.append(n)
        if (tx,ty) not in P:return 'nopath'
        c=(tx,ty)
        while P[c][0]!=p:c=P[c][0]
        D=P[c][1]
        for t in range(3):
            b.tap(D,10,10)
            if tuple(b.pos)!=p or b.lock or not b.ow:break
        else:bad.add(c)
    return tuple(b.pos)==(tx,ty)
