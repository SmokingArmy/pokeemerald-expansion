import numpy as np,json,subprocess
R='/home/claude/repo/';f='data/tilesets/secondary/evermere_town/metatiles.bin'
O=np.frombuffer(subprocess.check_output(['git','-C',R,'show','HEAD:'+f]),'<u2').reshape(-1,12)
E=np.fromfile(R+f,'<u2').reshape(-1,12);ids=json.load(open('fix6.json'))['p']
T=[O[i-512][8:].tolist() for i in(704,705,712,713)]
G=[[T[0][0],T[0][1],T[1][0],T[1][1]],[T[0][2],T[0][3],T[1][2],T[1][3]],[T[2][0],T[2][1],T[3][0],T[3][1]],[T[2][2],T[2][3],T[3][2],T[3][3]]]
print([[hex(v) for v in r] for r in G])
g=np.fromfile(R+'data/tilesets/primary/evermere_outdoors/metatiles.bin','<u2')[:12];g=g[4:8] if g[4:8].any() else g[:4]
for r in(0,1):
    for k in(0,1,2):
        w=[0]*12;w[:4]=g
        for q in range(4):
            c=k*2+q%2-1
            if 0<=c<4:w[4+q]=G[r*2+q//2][c]
        E[ids[r*3+k]-512]=w
E.tofile(R+f)
import sys
L=json.load(open(R+'data/layouts/layouts.json'));l=next(l for l in L['layouts'] if l.get('id')=='LAYOUT_LITTLEROOT_TOWN')
d=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width'])
bad={(9,5),(8,4),(9,4),(8,5),(10,4),(10,5)};D={(9,6):0};q=[(9,6)]
for a in q:
    for u,v in((1,0),(-1,0),(0,1),(0,-1)):
        n=(a[0]+u,a[1]+v)
        if 0<=n[0]<l['width'] and 0<=n[1]<l['height'] and not d[n[1],n[0]]>>10&3 and n not in D and n not in bad:D[n]=D[a]+1;q.append(n)
cut=[k for k,v in D.items() if v==3];print(cut)
p=R+'data/maps/LittlerootTown/map.json';m=json.load(open(p));old=[e for e in m['coord_events'] if e.get('script')=='EvermereTown_PortalAppears'];m['coord_events']=[e for e in m['coord_events'] if e not in old]+[dict(old[0],x=x,y=y) for x,y in cut];json.dump(m,open(p,'w'),indent=2)
