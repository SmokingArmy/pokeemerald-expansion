"""Writes the MULTIVERSE Pokedex order: starters, then every family in the order a player meets it, Omnexion last.
usage: make_dex.py <file with the reachable maps> [write]"""
import re,json,glob,sys
R=__file__.split('docs/')[0] if 'docs/' in __file__ else './'
R=R or './'
H=R+'include/constants/pokedex.h';T=open(H).read()
nat={};evo={}
for f in glob.glob(R+'src/data/pokemon/species_info/*.h')+[R+'src/data/pokemon/species_info.h']:
    t=open(f).read()
    for p in re.split(r'\n\s*\[SPECIES_',t)[1:]:
        s=re.match(r'(\w+)\]',p)
        if not s:continue
        n=re.search(r'\.natDexNum = NATIONAL_DEX_(\w+)',p)
        if n:nat[s[1]]=n[1]
        e=re.search(r'\.evolutions = EVOLUTION\((.*?)\)\s*,\s*\n',p,re.S)
        if e:evo[s[1]]=re.findall(r'SPECIES_(\w+)\}',e[1])or re.findall(r'\{EVO_\w+,[^,]+,\s*SPECIES_(\w+)',e[1])
allnat=re.findall(r'NATIONAL_DEX_(\w+)',T.split('enum NationalDexOrder')[1].split('};')[0])
def N(s):
    if s in nat:return nat[s]
    while s and s not in allnat:s=s.rpartition('_')[0]
    return s
kids={};par={}
for s,L in evo.items():
    a=N(s)
    for k in L:
        c=N(k)
        if a and c and a!=c:
            if c not in kids.setdefault(a,[]):kids[a].append(c)
            par.setdefault(c,a)
def fam(s):
    seen=set()
    while s in par and s not in seen:seen.add(s);s=par[s]
    o=[];q=[s]
    while q:
        x=q.pop(0)
        if x in o:continue
        o.append(x);q=kids.get(x,[])+q
    return o
maps=[l.strip() for l in open(sys.argv[1]) if l.strip() and 'BirchsLab' not in l]
ids={json.load(open(R+f'data/maps/{m}/map.json'))['id']:m for m in maps}
W=json.load(open(R+'src/data/wild_encounters.json'));M={}
for g in W['wild_encounter_groups']:
    for e in g['encounters']:
        if e.get('map') in ids:
            for k,v in e.items():
                if isinstance(v,dict) and 'mons' in v:
                    for m in v['mons']:M.setdefault(e['map'],[]).append((k!='land_mons',m['min_level'],N(m['species'][8:])))
lvl=lambda m:sum(x[1] for x in M[m] if not x[0] or all(y[0] for y in M[m]))/max(1,len([x for x in M[m] if not x[0] or all(y[0] for y in M[m])]))
FIRST=['ASTROBUD','CINDRITE','DEWLUNE'];LAST=['NEXSPARK']
order=[]
def add(s):
    for x in fam(s):
        if x and x not in order:order.append(x)
for s in FIRST:add(s)
lastf=[x for s in LAST for x in fam(s)]
for m in sorted(M,key=lvl):
    for _,_,s in sorted(M[m],key=lambda x:x[0]):
        if s not in lastf:add(s)
wild=len(order);scr=[]
for m in maps:
    try:t=open(R+f'data/maps/{m}/scripts.inc').read()
    except OSError:continue
    for s in re.findall(r'(?:givemon|setwildbattle|createmon|giveegg)\s+[^\n]*?SPECIES_(\w+)',t):
        s=N(s)
        if s and s not in lastf:add(s)
got=len(order)
# partners of the trainers in the story: they can be seen, so they get a page too
P=open(R+'src/data/trainers.party').read();tr={}
al=dict(re.findall(r'#define (TRAINER_\w+)\s+(TRAINER_\w+)',open(R+'include/constants/opponents.h').read()))
for p in re.split(r'\n=== ',P)[1:]:
    tr[p.split(' ===')[0]]=[re.sub(r'^.*\((\w[\w -]{2,})\)$',r'\1',re.sub(r' \([MF]\)$','',h.split(' @ ')[0].strip())) for h in re.findall(r'\n\n([A-Z][^\n]*)\n(?=[A-Z-])',p) if ':' not in h]
sn={re.sub(r'\W','',n).upper():n for n in allnat}
seen=[]
for m in maps:
    try:t=open(R+f'data/maps/{m}/scripts.inc').read()
    except OSError:continue
    for x in re.findall(r'TRAINER_\w+',t):
        while x in al:x=al[x]
        for s in tr.get(x,[]):
            k=re.sub(r'\W','',s).upper();n=sn.get(k) or N(re.sub(r'\W+','_',s).upper())
            if n and n not in lastf and n not in order:seen.append(n);add(n)
if 'all' not in sys.argv:order=order[:got] # the foes' partners wait in the NATIONAL DEX, open after the League
for a,b in(('SKITWREN','NOVAWREN'),('CAPCLAW','NEBCLAW'),('GECURL','STARCURL'),('THISTLOP','VOIDLOP'),('CAIRNLET','RIFTCAIRN'),('DRIFTRAY','ASTRORAY'),('DRACINDER','STARDRAKE')):
    order.remove(b);order.insert(order.index(a)+1,b)
order+=lastf
own=re.findall(r'F\((\w+)\)',T[T.index('F(CINDRITE)'):T.index('F(QUASARC)')+20]) if 'F(QUASARC)' in T else []
print(len(order),'entries:',wild,'wild families,',got-wild,'gifts,',len(order)-got-len(lastf),'trainers only',seen[:60])
print('own Pokemon without a page:',[x for x in own if x not in order])
bad=[x for x in order if x not in allnat];print('unknown names',bad)
print('first',order[:24],'\nlast',order[-14:])
if sys.argv[2:]==['write']:
    a=T.index('#define FOREACH_SPECIES_IN_HOENN_DEX_ORDER(F)');b=T.index('// Hoenn Pok')
    T=T[:a]+'#define FOREACH_SPECIES_IN_HOENN_DEX_ORDER(F) \\\n'+' \\\n'.join(f'    F({x})' for x in order)+'\n\n// The regional (MULTIVERSE) order, written by docs/build_scripts/make_dex.py\n'+T[b:]
    T=re.sub(r'(#define HOENN_DEX_COUNT )\(HOENN_DEX_\w+ \+ 1\)',rf'\1(HOENN_DEX_{order[-1]} + 1)',T)
    open(H,'w').write(T)
