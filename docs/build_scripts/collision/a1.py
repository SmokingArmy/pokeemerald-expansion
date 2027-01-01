exec(open('/home/claude/w/col/an.py').read())
fr=collections.defaultdict(lambda:[[],[]]);RC={}
bad=[]
for m in names:
    try:M=load(m);RC[m]=reach(m);pic(m,0,0)
    except Exception as e:bad.append((m,repr(e)[:80]));continue
    w=M['w']
    for y in range(M['h']):
        for x in range(w):
            c=M['d'][y*w+x]>>10&3
            fr[pic(m,x,y).tobytes()][1 if c else 0].append((m,x,y))
print('bad',bad[:5],len(bad));pickle.dump((dict(fr),RC),open('/tmp/fr.pkl','wb'))
# same picture: walkable somewhere, wall here, next to ground the player can stand on
tot=collections.Counter();D=collections.defaultdict(list)
for k,(f,c) in fr.items():
    fre=[(m,x,y) for m,x,y in f if (x,y) in RC[m]]
    if len(fre)<1 or not c:continue
    for m,x,y in c:
        if any((x+a,y+b) in RC[m] for a,b in DV.values()):D[m].append((x,y,len(fre),len(c)))
for m in sorted(D,key=lambda m:-len(D[m])):print(m,len(D[m]),D[m][:5])
print(sum(map(len,D.values())));pickle.dump(dict(D),open('/tmp/D.pkl','wb'))
