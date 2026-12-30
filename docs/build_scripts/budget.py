import json,re,glob,os
S='src/data/object_events/object_event_'
info=dict(re.findall(r'GraphicsInfo_(\w+) = \{.*?paletteTag = (\w+)',open(S+'graphics_info.h').read(),re.S))
ptr=dict(re.findall(r'\[(OBJ_EVENT_GFX_\w+)\]\s*=\s*&gObjectEventGraphicsInfo_(\w+)',open(S+'graphics_info_pointers.h').read()))
res=[]
for f in glob.glob('data/maps/*/map.json'):
    m=json.load(open(f));o=[(e['x'],e['y'],info.get(ptr.get(e['graphics_id'],''),e['graphics_id']),e.get('flag'),e['graphics_id']) for e in m.get('object_events') or [] if 'x' in e]
    best=(0,)
    for cx in {a[0] for a in o}:
        for cy in {a[1] for a in o}:
            w=[a for a in o if cx<=a[0]<=cx+18 and cy<=a[1]<=cy+15]
            s={a[2] for a in w}; s0={a[2] for a in w if a[3] in('0',0,None)}
            if len(s)>best[0]: best=(len(s),len(s0),len(w),cx,cy)
    if o: res.append((best,os.path.basename(os.path.dirname(f))))
res.sort(reverse=True)
import collections
print(collections.Counter(r[0][0] for r in res))
for r in res[:30]:print(r)
print('----')
for n in ['ContestHall','BattleFrontier_BattleDomeBattleRoom','LilycoveCity_ContestHall','LilycoveCity_ContestLobby']+[r[1] for r in res if r[0][0] in(8,9,10)]:
    m=json.load(open(f'data/maps/{n}/map.json'));print(n,collections.Counter((e['graphics_id'][14:],info.get(ptr.get(e['graphics_id'],''),'?')[18:]) for e in m['object_events']).most_common(24))
