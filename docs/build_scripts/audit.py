import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
import re,glob,subprocess
en=re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)
G=json.load(open(R+'data/maps/map_groups.json'));NAMES=[m for k in G['group_order'] for m in G[k]]
J={n:json.load(open(R+f'data/maps/{n}/map.json')) for n in NAMES};ID={j['id']:n for n,j in J.items()}
def attrs(l):
    a=[]
    s=open(R+'src/data/tilesets/headers.h').read();mt=open(R+'src/data/tilesets/metatiles.h').read()
    for t in(l['primary_tileset'],l['secondary_tileset']):
        h=s[s.index('struct Tileset '+t+' '):];sym=re.search(r'metatileAttributes\s*=\s*(\w+)',h).group(1)
        p=re.search(re.escape(sym)+r'\[\]\s*=\s*INCBIN_U(\d+)\("([^"]+)"',mt);b=int(p.group(1))
        a.append(np.fromfile(R+p.group(2),'<u2' if b==16 else '<u4'))
    return a
WARP=lambda b:any(k in b for k in('WARP','DOOR','LADDER','ESCALATOR','STAIR','CAVE_','ENTRANCE','PORTAL','MT_PYRE'))
def load(n):
    l=LAY[J[n]['layout']];d=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']);a=attrs(l)
    beh=np.vectorize(lambda v:en[int(a[0][v&1023] if (v&1023)<512 else a[1][(v&1023)-512])&255])(d)
    return d,beh
def audit(n):
    d,b=load(n);h,w=d.shape;col=(d>>10)&3;el=d>>12;j=J[n];out=[]
    st=[]
    for i,wp in enumerate(j['warp_events']):
        x,y=wp['x'],wp['y']
        if not(0<=x<w and 0<=y<h):out.append(f'WARP {i} off map');continue
        be=b[y,x];dn=ID.get(wp['dest_map'])
        info=f"warp {i} ({x},{y}) {be} col{col[y,x]} -> {dn}#{wp['dest_warp_id']}"
        nb=[(x+a,y+c) for a,c in((0,1),(0,-1),(1,0),(-1,0)) if 0<=x+a<w and 0<=y+c<h and not col[y+c,x+a]]
        if not WARP(be):info+='  !! tile is not a warp tile'
        if col[y,x] and 'DOOR' not in be:info+='  !! blocked tile'
        if not nb:info+='  !! no open tile beside it'
        try:
            k=int(wp['dest_warp_id']);dw=J[dn]['warp_events'][k]
            if ID.get(dw['dest_map'])!=n:info+=f"  !! other side leads to {dw['dest_map']}"
        except Exception as e:info+='  !! bad destination'
        out.append(info);st+=[(x,y)]+nb
    st+=[(c['x'],c['y']) for c in j['coord_events'] if 0<=c['x']<w and 0<=c['y']<h]
    seen={p for p in st if not col[p[1],p[0]]};q=list(seen)
    while q:
        x,y=q.pop()
        for a,c in((1,0),(-1,0),(0,1),(0,-1)):
            p=(x+a,y+c)
            if 0<=p[0]<w and 0<=p[1]<h and p not in seen and not col[p[1],p[0]]:seen.add(p);q.append(p)
    pos={}
    for i,o in enumerate(j['object_events'],1):
        x,y=o['x'],o['y'];g=o['graphics_id'][14:]
        if not(0<=x<w and 0<=y<h):continue
        t=''
        if col[y,x]:t+=' !! inside a solid tile'
        elif (x,y) not in seen:t+=' !! unreachable spot'
        if (x,y) in [(wp['x'],wp['y']) for wp in j['warp_events']]:t+=' !! standing on a door/warp'
        if any((x,y)==(wp['x'],wp['y']+1) and 'DOOR' in b[wp['y'],wp['x']] for wp in j['warp_events'] if wp['y']+1<h):t+=' !! right outside a door'
        if t:out.append(f'npc {i} {g} ({x},{y}) flag {o["flag"]}{t}')
    for s in j['bg_events']:
        x,y=s['x'],s['y']
        if not any((x+a,y+c) in seen for a,c in((0,1),(0,-1),(1,0),(-1,0))) :out.append(f'sign ({x},{y}) !! cannot be reached')
    return out
if __name__=='__main__':
    t=sys.argv[1:] or [n for n in NAMES if n.startswith(('LittlerootTown','OldaleTown','Evermere')) or n in('Route101','Route102')]
    for n in t:
        print('==',n,LAY[J[n]['layout']]['width'],LAY[J[n]['layout']]['height'],LAY[J[n]['layout']]['primary_tileset'][9:],LAY[J[n]['layout']]['secondary_tileset'][9:]);print('\n'.join('  '+q for q in audit(n)))
