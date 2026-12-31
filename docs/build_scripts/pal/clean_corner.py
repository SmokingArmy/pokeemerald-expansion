# hide the spare door picture (it peeked in at the bottom left) and make the rooms' mats plain floor: no way back once a run began
import json,numpy as np,re,os
os.chdir('/home/claude/repo')
L={l['id']:l for l in json.load(open('data/layouts/layouts.json'))['layouts'] if 'id' in l}
B=[x for x in re.findall(r'^\s+(MB_\w+)',open('include/constants/metatile_behaviors.h').read(),re.M)]
h=open('src/data/tilesets/headers.h').read();mt=open('src/data/tilesets/metatiles.h').read()
def attr(t):
    k=h[h.index('struct Tileset '+t+' '):];s=re.search(r'metatileAttributes\s*=\s*(\w+)',k)[1];return re.search(s+r'\[\]\s*=\s*INCBIN_U16\("([^"]+)"',mt)[1]
for n in('Lobby','Stone','Dojo','Books','Stage','Garden'):
    j=json.load(open(f'data/maps/Palace{n}/map.json'));l=L[j['layout']];f=l['blockdata_filepath'];d=np.fromfile(f,'<u2').reshape(l['height'],l['width'])
    d[19:22,0:3]=d[19:22,8:11];d.tofile(f)
    if n=='Lobby':continue
    for t,o in((l['primary_tileset'],0),(l['secondary_tileset'],512)):
        p=attr(t);a=np.fromfile(p,'<u2');k=0
        for i,v in enumerate(a):
            if B[v&255]=='MB_SOUTH_ARROW_WARP':a[i]=v&0xff00;k+=1
        a.tofile(p);print(n,t,k)
