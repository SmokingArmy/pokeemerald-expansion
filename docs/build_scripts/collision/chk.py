exec(open('/home/claude/w/col/a5.py').read().split("FREE={};LEFT")[0])
CH=pickle.load(open('/tmp/CH.pkl','rb'));bad={}
for m,C in CH.items():
    M=load(m);w=M['w'];F={p for p,v in C.items() if not v>>10&3 and p not in RC[m]};done=set()
    for s in F:
        if s in done:continue
        st=[s];G={s}
        for p in st:
            for a,b in DV.values():
                n=(p[0]+a,p[1]+b)
                if n in F and n not in G and C[n]>>12==C[p]>>12:G.add(n);st.append(n)
        done|=G;N=sorted({(x+a,y+b) for x,y in G for a,b in DV.values() if (x+a,y+b) in RC[m] and (M['d'][(y+b)*w+x+a]>>12 in(0,15,C[x,y]>>12))})
        if not N:continue
        f=[n for n in N if not near(m,N[0],n,14+2*len(G))]
        if f:print(m,sorted(G)[:8],len(G),'from',N[0],'to',f[:4]);bad.setdefault(m,[]).extend(map(list,G))
json.dump(bad,open('/tmp/bad0.json','w'))
