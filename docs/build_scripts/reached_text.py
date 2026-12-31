import re,json,glob,os
R='/home/claude/repo/'
B={};cur=None
for f in glob.glob(R+'data/**/*.inc',recursive=True)+glob.glob(R+'data/*.s'):
    for l in open(f,errors='ignore'):
        m=re.match(r'^(\w+)::?',l)
        if m:cur=m[1];B[cur]=[f[len(R):],[]];
        elif cur:B[cur][1].append(l.rstrip())
order={}
# fall through: label without end -> next label in the same file
seq={}
for f in glob.glob(R+'data/**/*.inc',recursive=True)+glob.glob(R+'data/*.s'):
    L=[m[1] for m in (re.match(r'^(\w+)::?',l) for l in open(f,errors='ignore')) if m]
    for a,b in zip(L,L[1:]):seq[a]=b
END=re.compile(r'^\s*(end|return|goto |release_end|\.byte 0$|step_end)')
maps=[l.strip() for l in open('/tmp/reach.txt') if l.strip()]
Q=[];why={}
def add(l,w):
    if l in B and l not in why:why[l]=w;Q.append(l)
for m in maps:
    j=json.load(open(R+f'data/maps/{m}/map.json'))
    for k in('object_events','bg_events','coord_events'):
        for o in j.get(k,[]) or []:
            if o.get('script'):add(o['script'],(m,k,o.get('x'),o.get('y')))
    add(m+'_MapScripts',(m,'map',0,0))
    if j.get('shared_scripts_map'):add(j['shared_scripts_map']+'_MapScripts',(m,'map',0,0))
while Q:
    l=Q.pop();f,b=B[l]
    for t in b:
        for w in re.findall(r'\b[A-Z]\w+',t.split('"')[0]):add(w,l)
    last=[t for t in b if t.strip() and not t.strip().startswith('@')]
    if last and not END.match(last[-1]) and '.string' not in last[-1] and l in seq and 'movement' not in f:add(seq[l],l)
def root(l):
    p=[]
    while isinstance(why.get(l),str):p.append(l);l=why[l]
    return why.get(l),p[::-1][:3]
P=re.compile(r'HOENN|LITTLEROOT|OLDALE|PETALBURG|RUSTBORO|DEWFORD|SLATEPORT|MAUVILLE|VERDANTURF|FALLARBOR|LAVARIDGE|FORTREE|LILYCOVE|MOSSDEEP|SOOTOPOLIS|EVER GRANDE|DEVON|AQUA\b|MAGMA|BIRCH|NORMAN|WALLACE|STEVEN|WALLY|KANTO|JOHTO|BRINEY|SCOTT\b|BRENDAN|\bMAY\b|PROF\. OAK',re.I)
if __name__=='__main__':
    print(len(why),'labels reached')
    for l in sorted(why,key=lambda q:B[q][0]):
        t=[x.strip()[9:-1] for x in B[l][1] if x.strip().startswith('.string')]
        h=[x for x in t if P.search(x)]
        if h:print(B[l][0].replace('data/',''),l,'|',h[0][:70],'|',root(l))
