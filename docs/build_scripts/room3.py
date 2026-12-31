"""Room in the ROM: maps of the original games that nobody can reach keep their number and nothing else.
Their layouts become one empty cell; tilesets that no reachable map uses become empty. Restore one: take it back from git (tag before-room-3)."""
exec(open('/tmp/r2.py').read().replace("print(","(lambda *a:0)("))
KEEPM=seen|{'MAP_CORRUPTED_WORLD','MAP_TRADE_CENTER','MAP_UNION_ROOM','MAP_RECORD_CORNER','MAP_BATTLE_COLOSSEUM_2P','MAP_BATTLE_COLOSSEUM_4P'}
keep={M[i][0]['layout'] for i in KEEPM}
S=''.join(open(M[i][1]+'/scripts.inc').read() for i in KEEPM if os.path.exists(M[i][1]+'/scripts.inc'))+''.join(open(f).read() for f in glob.glob('data/scripts/*.inc'))
keep|=set(re.findall(r'LAYOUT_[A-Z0-9_]+',S))
co=set()
for f in glob.glob('src/*.c'):
    c=set(re.findall(r'\bLAYOUT_[A-Z0-9_]+',open(f,errors='ignore').read()))
    co|=c
keep|={l['id'] for l in Lj.values() if any(l['blockdata_filepath'].startswith(d+'/') for d in open('/tmp/newdirs').read().split())}
rom=set(re.findall(r'incbin "(data/layouts/[^"]*map\.bin)"',open('data/layouts/layouts.inc').read()))
J=json.load(open('data/layouts/layouts.json'));n=0;sv=0;C_only=[]
os.makedirs('data/layouts/Stub',exist_ok=True);open('data/layouts/Stub/map.bin','wb').write(b'\x01\x04')
used=set()
for l in J['layouts']:
    if not l.get('id'):continue
    if l['id'] in keep or l['blockdata_filepath'] not in rom:
        if l['id'] in keep:used|={l['primary_tileset'],l['secondary_tileset']}
        continue
    if l['id'] in co:C_only.append(l['id'])
    sv+=os.path.getsize(l['blockdata_filepath']);l['width']=l['height']=1;l['blockdata_filepath']='data/layouts/Stub/map.bin';n+=1
json.dump(J,open('data/layouts/layouts.json','w'),indent=2)
import builtins;p=builtins.print
p('layouts emptied',n,sv,'named in C:',C_only)
hd=open('src/data/tilesets/headers.h').read();arrs=set();T={}
for m in re.finditer(r'const struct Tileset (gTileset_\w+) =\s*\{(.*?)\n\};',hd,re.S):T[m[1]]=set(re.findall(r'\b(g(?:TilesetTiles|TilesetPalettes|Metatiles|MetatileAttributes)_\w+)',m[2]))
cr=set()
for f in glob.glob('src/*.c'):cr|=set(re.findall(r'\bgTileset(?:Tiles|Palettes)?_\w+',open(f,errors='ignore').read()))
used|={x for x in cr if x in T};p('tilesets named in C',sorted(x for x in cr if x in T))
for u in used:arrs|=T.get(u,set())
arrs|=cr;siz={l.split()[3]:int(l.split()[1],16) for l in open('/tmp/ts.txt') if len(l.split())==4};tot=0
for f in('src/data/tilesets/graphics.h','src/data/tilesets/metatiles.h'):
    s=open(f).read()
    def sub(m):
        global tot
        if m[2] in arrs or m[2] not in siz:return m[0]
        tot+=siz[m[2]];return m[1]+m[2]+m[3].replace('[]','[1]' if '[][16]' not in m[3] else '[1]')+'= {0};'
    s=re.sub(r'(const u(?:16|32) (?:ALIGNED\(4\) )?)(g\w+)((?:\[\w*\])+\s*)=\s*(?:INC\w+\([^;]*?\)|\{.*?\});',sub,s,flags=re.S);open(f,'w').write(s)
p('tileset bytes',tot)
