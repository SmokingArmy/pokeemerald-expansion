import sys;args=sys.argv[1:];sys.argv=['x']
exec(open('/home/claude/w/tiles_used.py').read().split("for grp in args")[0].replace("args=sys.argv[1:];",""))
for n in args:
    d,b,el,seen,bl=solve(n);m=Map(J[n]['layout']);h,w=d.shape;c={}
    ids={}
    for x,y in seen:i=int(d[y,x])&1023;ids[i]=ids.get(i,0)+1
    G=[m.metat(i).astype(int) for i,k in sorted(ids.items(),key=lambda q:-q[1])[:14]]
    for x,y in seen:
        for a,e in D.values():
            X,Y=x+a,y+e
            if not(0<=X<w and 0<=Y<h) or (X,Y) in seen or not (d[Y,X]>>10)&3:continue
            i=int(d[Y,X])&1023;t=m.metat(i).astype(int);s=max((np.abs(t-g).sum(2)<50).mean() for g in G)
            if s>.62:c.setdefault((i,round(s,2)),[]).append((X,Y))
    print(n,{k:sorted(set(v))[:4] for k,v in c.items()})
