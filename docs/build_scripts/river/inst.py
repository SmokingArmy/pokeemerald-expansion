import re,json,os,sys,numpy as np
from PIL import Image
z=np.load('/home/claude/w/river/final.npz');_s=open('/home/claude/w/coast/inst.py').read();R='/home/claude/repo/';exec(_s[_s.index('def ed('):_s.index("O_='data")])
O_='data/tilesets/primary/evermere_outdoors';E_='data/tilesets/secondary/evermere_coast'
assert (z['PM0'].astype('<u2').ravel()==np.fromfile(R+O_+'/metatiles.bin','<u2')).all()
P={k:z['pal%d'%k] for k in range(1,13)};Q={k:z['r%d'%k] for k in range(1,13)}
SETS=[('RiverRoad','secondary/river_road',1,z['T0'],z['SM0'],z['SA0'],E_,{k:Q[k] for k in(6,7,8,9,10,11,12)},'InitTilesetAnim_RiverRoad'),('WillowmereFields','primary/willowmere_fields',0,z['TP'],z['PM'],z['PA'],O_,{k:P[k] for k in(1,3,4)},'InitTilesetAnim_Willowmere'),('WillowmereVillage','secondary/willowmere_village',1,z['T'],z['SM'],z['SA'],E_,{k:P[k] for k in(6,7,8,9,10,11,12)},'NULL')]
H=open(R+'src/data/tilesets/headers.h').read();G=open(R+'src/data/tilesets/graphics.h').read();M=open(R+'src/data/tilesets/metatiles.h').read()
for n,d,sec,T,m,a,src,new,cb in SETS:
    q='data/tilesets/'+d;os.makedirs(R+q,exist_ok=True);png(T,R+q+'/tiles.png');m.astype('<u2').tofile(R+q+'/metatiles.bin');a.astype('<u2').tofile(R+q+'/metatile_attributes.bin');pals(src+'/palettes',q+'/palettes',new)
    if f'gTileset_{n} =' not in H:
        b=f'const struct Tileset gTileset_{n} =\n{{\n    .isCompressed = FALSE,\n    .isSecondary = {"TRUE" if sec else "FALSE"},\n    .tiles = gTilesetTiles_{n},\n    .palettes = gTilesetPalettes_{n},\n    .metatiles = gMetatiles_{n},\n    .metatileAttributes = gMetatileAttributes_{n},\n    .callback = {cb},\n}};\n\n'
        H=H.replace('const struct Tileset gTileset_EvermereOutdoors =',b+'const struct Tileset gTileset_EvermereOutdoors =')
        i=G.index('const u32 gTilesetTiles_EvermereOutdoors[]');G=G[:i]+f'const u32 gTilesetTiles_{n}[] = INCGFX_U32("{q}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{n}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("{q}/palettes/{k:02d}.pal", ".gbapal"),\n' for k in range(16))+'};\n\n'+G[i:]
        i=M.index('const u16 gMetatiles_EvermereOutdoors[]');M=M[:i]+f'const u16 gMetatiles_{n}[] = INCBIN_U16("{q}/metatiles.bin");\nconst u16 gMetatileAttributes_{n}[] = INCBIN_U16("{q}/metatile_attributes.bin");\n'+M[i:]
open(R+'src/data/tilesets/headers.h','w').write(H);open(R+'src/data/tilesets/graphics.h','w').write(G);open(R+'src/data/tilesets/metatiles.h','w').write(M)
# windows and glass that light up at night
def near(k,*cs):p=P[k];return sorted({int(np.abs(p[1:]-np.array(c)).sum(1).argmin())+1 for c in cs})
for f,k,cs in(('primary/willowmere_fields',3,((136,144,248),(160,208,232))),('primary/willowmere_fields',4,((136,216,200),(184,240,224))),('secondary/willowmere_village',6,((96,152,248),(120,208,232)))):
    l=near(k,*cs);print(f,k,l,[P[k][i].tolist() for i in l]);open(R+f'data/tilesets/{f}/palettes/{k:02d}.pla','w').write('# colours that turn into lit windows at night\n'+'\n'.join(map(str,l))+'\n')
# the mill turns
run,n=[int(v) for v in z['millrun']];a=z['mill'].reshape(6*n,8,8);os.makedirs(R+'data/tilesets/primary/willowmere_fields/anim',exist_ok=True);(a[:,:,0::2]|a[:,:,1::2]<<4).astype(np.uint8).tofile(R+'data/tilesets/primary/willowmere_fields/anim/mill.bin')
q_='data/tilesets/secondary/river_road/anim';os.makedirs(R+q_,exist_ok=True);a=z['fire'].reshape(-1,8,8);(a[:,:,0::2]|a[:,:,1::2]<<4).astype(np.uint8).tofile(R+q_+'/fire.bin')
ed('include/tileset_anims.h',('void InitTilesetAnim_Willowmere(void);','void InitTilesetAnim_Willowmere(void);\nvoid InitTilesetAnim_RiverRoad(void);'))
ed('include/tileset_anims.h',('void InitTilesetAnim_TideGym(void);','void InitTilesetAnim_TideGym(void);\nvoid InitTilesetAnim_Willowmere(void);'))
s=open(R+'src/tileset_anims.c').read();b=f'''// Willowmere: the sails of the mill. build_scripts/river/inst.py writes mill.bin.
#define MILL_TILES {n}
#define MILL_FIRST_TILE {run}
static const u16 sTilesetAnims_Mill[] = INCBIN_U16("data/tilesets/primary/willowmere_fields/anim/mill.bin");

static void TilesetAnim_Willowmere(u16 timer)
{{
    if (timer % 9 == 0)
        AppendTilesetAnimToBuffer(sTilesetAnims_Mill + (timer / 9) % 6 * MILL_TILES * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(MILL_FIRST_TILE)), MILL_TILES * TILE_SIZE_4BPP);
}}

void InitTilesetAnim_Willowmere(void)
{{
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = 54;
    sPrimaryTilesetAnimCallback = TilesetAnim_Willowmere;
}}

'''
if 'Willowmere: the sails' in s:s=re.sub(r'// Willowmere: the sails.*?sPrimaryTilesetAnimCallback = TilesetAnim_Willowmere;\n\}\n\n',lambda m:b,s,flags=re.S)
else:s=s.replace('void InitTilesetAnim_General(void)\n',b+'void InitTilesetAnim_General(void)\n',1)
b=f'''// River road: the campfire. build_scripts/river/inst.py writes fire.bin.
#define CAMPFIRE_FIRST_TILE {int(z['firerun'])}
static const u16 sTilesetAnims_Campfire[] = INCBIN_U16("data/tilesets/secondary/river_road/anim/fire.bin");

static void TilesetAnim_RiverRoad(u16 timer)
{{
    if (timer % 8 == 0)
        AppendTilesetAnimToBuffer(sTilesetAnims_Campfire + (timer / 8) % 4 * 6 * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(CAMPFIRE_FIRST_TILE)), 6 * TILE_SIZE_4BPP);
}}

void InitTilesetAnim_RiverRoad(void)
{{
    sSecondaryTilesetAnimCounter = 0;
    sSecondaryTilesetAnimCounterMax = 32;
    sSecondaryTilesetAnimCallback = TilesetAnim_RiverRoad;
}}

'''
if 'River road: the campfire' in s:s=re.sub(r'// River road: the campfire.*?sSecondaryTilesetAnimCallback = TilesetAnim_RiverRoad;\n\}\n\n',lambda m:b,s,flags=re.S)
else:s=s.replace('void InitTilesetAnim_General(void)\n',b+'void InitTilesetAnim_General(void)\n',1)
open(R+'src/tileset_anims.c','w').write(s)
hp=R+'src/data/tilesets/headers.h';h=open(hp).read();k=h.index('gTileset_RiverRoad =');e=h.index('};',k);h=h[:k]+h[k:e].replace('.callback = NULL','.callback = InitTilesetAnim_RiverRoad')+h[e:];open(hp,'w').write(h)
f=R+'data/layouts/layouts.json';j=json.load(open(f))
for nm,lid,b,prim,sec,bo in(('RiverRoad','LAYOUT_RIVER_ROAD',z['route'],'EvermereOutdoors','RiverRoad',[97|1<<10|1<<12]*4),('Willowmere','LAYOUT_WILLOWMERE',z['town'],'WillowmereFields','WillowmereVillage',None)):
    p=f'data/layouts/{nm}';os.makedirs(R+p,exist_ok=True);b.astype('<u2').tofile(R+p+'/map.bin')
    if bo is None:bo=[int(v)&1023|1<<10|3<<12 for v in(b[0,20],b[0,21],b[1,20],b[1,21])]
    np.array(bo,'<u2').tofile(R+p+'/border.bin');l=dict(next(x for x in j['layouts'] if x.get('id')=='LAYOUT_TIDEHAVEN'));l.update(id=lid,name=nm+'_Layout',width=b.shape[1],height=b.shape[0],primary_tileset='gTileset_'+prim,secondary_tileset='gTileset_'+sec,border_filepath=p+'/border.bin',blockdata_filepath=p+'/map.bin')
    k=[i for i,x in enumerate(j['layouts']) if x.get('id')==lid]
    if k:j['layouts'][k[0]]=l
    else:j['layouts'].append(l)
json.dump(j,open(f,'w'),indent=2);print('ok')
