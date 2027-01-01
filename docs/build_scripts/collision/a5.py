exec(open('/home/claude/w/col/ov.py').read().split("if __name__")[0])
fr,RC=pickle.load(open('/tmp/fr.pkl','rb'));Q=pickle.load(open('/tmp/Q.pkl','rb'))
U=pickle.load(open('/tmp/U.pkl','rb'))
IDX=list(range(80,85))+[105,106,107,108,109,125,126,127,128,136,149,230,231,232,272,98,139,140,142,148,205]+[184,234,236,266,267,286,299,326,328,329]
X=collections.defaultdict(set)
for i in IDX:
    for m,x,y,_ in U[i][1]:X[m].add((x,y))
WT=WAT
def near(m,a,b,lim=10):
    M=load(m);w,h=M['w'],M['h'];r=RC[m];st=[a];d={a:0}
    for p in st:
        if p==b:return True
        if d[p]>=lim:continue
        for dx,dy in DV.values():
            n=(p[0]+dx,p[1]+dy)
            if n in r and n not in d:
                e1,e2=M['d'][p[1]*w+p[0]]>>12,M['d'][n[1]*w+n[0]]>>12
                if e1!=e2 and 0 not in(e1,e2) and 15 not in(e1,e2):continue
                d[n]=d[p]+1;st.append(n)
    return False
FREE={};LEFT={}
for m in names:
    if 'Kanto' in m or m not in Q:continue
    M=load(m);w,h=M['w'],M['h'];r=RC[m]
    C=collections.Counter(M['d'][y*w+x]>>12 for x,y in r)
    f=[];l=[]
    for (x,y) in sorted(set((s[0],s[1]) for s in Q[m])|X.get(m,set())):
        N=[(x+a,y+b) for a,b in DV.values() if (x+a,y+b) in r]
        E={M['d'][q[1]*w+q[0]]>>12 for q in N}-{0,15}
        b=M['b'][y*w+x];wt=b in WT or any(M['b'][q[1]*w+q[0]] in WT for q in N)
        ok=len(N)>=2 and len(E)==1 and not wt and all(near(m,N[0],q) for q in N) and not any((x+a,y+b) in M['warp'] for a,b in DV.values()) 
        if ok:f.append((x,y,E.pop()))
        else:l.append((x,y))
    if f:FREE[m]=f
    if l:LEFT[m]=l
pickle.dump((FREE,LEFT),open('/tmp/F.pkl','wb'))
print('free',sum(map(len,FREE.values())),{m:len(v) for m,v in FREE.items()})
n=10;T=[(m,x,y) for m in FREE for x,y,_ in FREE[m]];T=T[::max(1,len(T)//70)]
S=Image.new('RGB',(n*116,(len(T)//n+1)*126));D=ImageDraw.Draw(S)
for i,(m,x,y) in enumerate(T):
    I=over(m,[(x,y)],(x-3,y-3,x+4,y+4),1);S.paste(I,(i%n*116,i//n*126));D.text((i%n*116,i//n*126+113),f'{m[:10]} {x},{y}',fill=(255,255,255))
S.save('/tmp/m.png');print(S.size)
