"""Static check of every map the player can reach"""
import sys;sys.argv=['x']
src=open('/home/claude/w/audit.py').read();i=src.find("\nif __name__");exec(src[:i] if i>0 else src)
import collections,re,numpy
SC={n:open(R+f'data/maps/{n}/scripts.inc').read() if os.path.exists(R+f'data/maps/{n}/scripts.inc') else '' for n in NAMES}
seen=['LittlerootTown'];
for n in seen:
    j=J[n];to=[w['dest_map'] for w in j['warp_events']]+[c['map'] for c in (j['connections'] or [])]+re.findall(r'\bwarp\w*\s+(MAP_\w+)',SC[n])
    for t in to:
        if t in ID and ID[t] not in seen:seen.append(ID[t])
# maps the ship, the dreams and the C code lead to: every map of our own counts
import subprocess
own=subprocess.run(['git','diff','--name-only','--diff-filter=A','3f765d33c','--','data/maps'],cwd=R,capture_output=True,text=True).stdout
seen+=[x.split('/')[2] for x in own.split() if x.endswith('map.json') and x.split('/')[2] in J and x.split('/')[2] not in seen]
print(len(seen),' '.join(seen));open('/tmp/reach.txt','w').write('\n'.join(seen))
for n in('NeonCity','VerdantExpanse','CorruptedWorld')+tuple(m for m in NAMES if m.startswith(('Neon','Verdant','Corrupted','Dresco','Nebulane','Outer'))):
    if n in J and n not in seen and not n.startswith('Verdanturf'):seen.append(n)
for n in seen:
    j=J[n]
    for w in j['warp_events']:
        if ID.get(w['dest_map']) and ID[w['dest_map']] not in seen:seen.append(ID[w['dest_map']])
seen=[s for s in seen if s not in('UnionRoom','TradeCenter')]
print(len(seen))
for n in seen:
    for q in audit(n):
        if '!!' in q:print(n,'|',q)
# text: vanilla leftovers and lines that run off the box
used=''.join(SC[n] for n in seen)
lab=collections.defaultdict(str);cur=None
import glob
for f in [R+f'data/maps/{n}/scripts.inc' for n in NAMES if os.path.exists(R+f'data/maps/{n}/scripts.inc')]+glob.glob(R+'data/text/*.inc')+glob.glob(R+'data/scripts/*.inc'):
    for l in open(f):
        m=re.match(r'(\w+):{1,2}',l)
        if m:cur=m[1]
        elif cur:lab[cur]+=l
start=set()
for n in seen:
    for k in('object_events','bg_events','coord_events'):start|={e.get('script','') for e in J[n][k]}
    start.add(n+'_MapScripts')
R_=set();q=[s for s in start if s in lab]
while q:
    s=q.pop()
    if s in R_:continue
    R_.add(s);q+=[t for t in re.findall(r'\b([A-Z]\w+)\b',lab[s]) if t in lab and t not in R_]
    if not re.search(r'\n\t(end|return|step_end|goto\s|\.2byte 0|\.byte 0|gotostd)',lab[s]) and '.string' not in lab[s]:pass
bad=re.compile(r'LITTLEROOT|OLDALE|PETALBURG|BIRCH|HOENN|RUSTBORO|SLATEPORT|DEVON|\bAQUA\b|MAGMA|NORMAN|BRENDAN|\bMAY\b|WALLY|MAUVILLE|DEWFORD|STEVEN')
import subprocess
for s in sorted(R_):
    for t in re.findall(r'\.string "(.*?)"',lab[s]):
        if bad.search(t):print('OLD NAME',s,t)
        z=re.sub(r'\{PLAYER\}','AAAAAAA',t);z=re.sub(r'\{[A-Z_0-9]+\}|\\[nlp]|\$','',z)
        if len(z)>40:print('LONG',s,len(z),t)
print('scripts',len(R_))
print('=====')
for s in sorted(R_):
    if re.match(r'(Rustur|Route116|Verdantu|Terra|BattleTent|MatchCall|LittlerootTown_Prof)',s):continue
    txt=''.join(re.findall(r'\.string "(.*?)"',lab[s]))
    for part in re.split(r'\\[nlp]|\$',txt):
        z=re.sub(r'\{PLAYER\}','AAAAAAA',part);z=re.sub(r'\{[A-Z_0-9]+\}','X',z)
        w=sum({'i':3,'l':3,'I':5,' ':3,'.':3,"'":3,',':3,'!':3,'t':5,'f':5,'r':5,'j':5}.get(c,6) for c in z)
        if w>212:print('WIDE',s,w,part)
    n=[len(re.findall(r'\\n',p)) for p in re.split(r'\\p',txt)]
    for p in re.split(r'\\p',txt):
        if p.count('\\n')>1:print('TWO-N',s,p[:90])
        if '\\l' in p and '\\n' not in p:print('L-FIRST',s,p[:90])
