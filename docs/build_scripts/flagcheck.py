"""Flags/vars that the reachable game asks for but nobody in the reachable game ever sets; items a scene wants but nobody gives.
usage: flagcheck.py <reachable maps> <hoenn.py-style reach script>"""
import re,sys,glob,runpy,io,contextlib,collections
R='/home/claude/repo/'
with contextlib.redirect_stdout(io.StringIO()):H=runpy.run_path('/home/claude/w/hoenn.py')
B,why,root=H['B'],H['why'],H['root']
live={l:B[l][1] for l in why if 'debug' not in B[l][0] and 'BirchsLab' not in B[l][0]}
code={f:open(f,errors='ignore').read() for f in glob.glob(R+'src/*.c')+glob.glob(R+'src/*.inc') if 'debug' not in f}
C='\n'.join(code.values());ng=open(R+'data/scripts/new_game.inc').read()
setf=set();useF=collections.defaultdict(list);setv=collections.defaultdict(set);useV=collections.defaultdict(list);give=set();ask=collections.defaultdict(list)
for l,b in live.items():
    for t in b:
        t=t.split('@')[0]
        m=re.match(r'\s*setflag (\w+)',t)
        if m:setf.add(m[1])
        for x in re.findall(r'(?:goto|call)_if_(?:un)?set (\w+)|checkflag (\w+)',t):useF[x[0] or x[1]].append(l)
        m=re.match(r'\s*(setvar|addvar|copyvar) (\w+), (\w+)',t)
        if m:setv[m[2]].add(m[3] if m[1]=='setvar' else '*')
        for v,n in re.findall(r'(VAR_\w+), (\d+)',t):
            if '_if_' in t or 'map_script_2' in t:useV[v].append((n,l,t.strip()))
        for i in re.findall(r'(?:giveitem|additem|finditem)\w* (ITEM_\w+)',t):give.add(i)
        for i in re.findall(r'(?:checkitem|removeitem) (ITEM_\w+)',t):ask[i].append(l)
import json
for m in H['maps']:
    j=json.load(open(R+f'data/maps/{m}/map.json'))
    for k in('coord_events',):
        for o in j.get(k) or []:
            if o.get('var','').startswith('VAR_'):useV[o['var']].append((o['var_value'],o['script'],m))
    for o in j['object_events']+(j.get('bg_events') or []):
        for v in o.values():
            if str(v).startswith('ITEM_'):give.add(v)
    for o in j['object_events']:
        if o['flag'] not in('0','') and o['flag'].startswith('FLAG_ITEM'):setf.add(o['flag'])
cs=set(re.findall(r'(?:FlagSet|FlagToggle)\((\w+)',C))
trn=lambda f:f.startswith(('TRAINER_','FLAG_TEMP','FLAG_DEFEATED'))
print('== flags asked for, set nowhere');
for f,L in sorted(useF.items()):
    if f not in setf and f not in cs and not trn(f) and f not in ng and len(re.findall(r'\b'+f+r'\b',C))<1:print(f,sorted(set(L))[:3])
print('== asked for in scripts, named in C, but no FlagSet')
for f,L in sorted(useF.items()):
    if f not in setf and f not in cs and not trn(f) and re.search(r'\b'+f+r'\b',C):print(f,sorted(set(L))[:3])
print('== flags the C code asks for, set nowhere')
for f in sorted(set(re.findall(r'FlagGet\((FLAG_\w+)',C))):
    if f not in setf and f not in cs and f not in ng:print(f,[k.split('/')[-1] for k,v in code.items() if 'FlagGet('+f in v][:4])
print('== var values waited for, set nowhere')
CV=collections.defaultdict(set)
for v,n in re.findall(r'VarSet\((VAR_\w+), ([^;]+)\)',C):CV[v].add(n)
for v,L in sorted(useV.items()):
    if v.startswith(('VAR_TEMP','VAR_0x8','VAR_RESULT','VAR_FACING')):continue
    s=setv.get(v,set())
    if '*' in s or any(not x.isdigit() for x in CV[v]):continue
    have=s|CV[v]|{'0'}|set(re.findall(v+r', (\d+)',ng))
    for n,l,t in L:
        if n not in have and('_eq' in t or 'map_script' in t or len(t)<40):print(v,n,l,t,'| set:',sorted(have))
print('== items asked for, given nowhere')
for i,L in sorted(ask.items()):
    if i not in give and i not in C:print(i,L[:3])
print('== debug jump sets, the story never does')
d=open(R+'data/scripts/debug.inc').read()
for f in sorted(set(re.findall(r'setflag (\w+)',d))):
    if f not in setf and f not in cs and f not in ng:print(f)
