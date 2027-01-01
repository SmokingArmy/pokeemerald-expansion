exec(open('/home/claude/w/col/ov.py').read().split("if __name__")[0])
fr,RC=pickle.load(open('/tmp/fr.pkl','rb'))
OUT={}
for m in names:
    if 'Kanto' in m or 'Silph' in m:continue
    M=load(m);w,h=M['w'],M['h'];r=RC[m]
    c=collections.Counter(pic(m,x,y).tobytes() for x,y in r if M['b'][y*w+x] not in WAT)
    if not c:continue
    top=np.stack([np.frombuffer(k,np.uint8).reshape(16,16,3) for k,n in c.most_common(30) if n>=max(6,len(r)*.004)] or [np.zeros((16,16,3),np.uint8)]);cc={};P=set()
    for y in range(h):
        for x in range(w):
            if M['d'][y*w+x]>>10&3 and (x,y) not in M['warp'] and M['b'][y*w+x] not in WAT:
                p=pic(m,x,y);k=p.tobytes()
                if k not in cc:cc[k]=float((top==p).all(3).mean((1,2)).max())
                if cc[k]>=.97:P.add((x,y))
    done=set()
    for s in sorted(P):
        if s in done or not any((s[0]+a,s[1]+b) in r for a,b in DV.values()):continue
        st=[s];R={s}
        for p in st:
            for a,b in DV.values():
                n=(p[0]+a,p[1]+b)
                if n in P and n not in R:R.add(n);st.append(n)
        done|=R;t=sum(any((x+a,y+b) in r for a,b in DV.values()) for x,y in R)
        e=sum(x in(0,w-1) or y in(0,h-1) for x,y in R);xs=[p[0] for p in R];ys=[p[1] for p in R]
        OUT.setdefault(m,[]).append((len(R),t,e,(min(xs),min(ys),max(xs),max(ys)),R))
for m in OUT:
    b=[o[:4] for o in OUT[m] if o[0]>=3]
    if b:print(m,(load(m)['w'],load(m)['h']),sorted(b,reverse=True)[:9])
pickle.dump(OUT,open('/tmp/R.pkl','wb'))
