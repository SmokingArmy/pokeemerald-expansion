"""Puts the blended forest, the waterfall and Glimmer Cave into the game."""
import sys,os,re,json,subprocess;sys.path[:0]=['/home/claude/w','/home/claude/w/r102','/home/claude/w/harvest']
from blend import *;import blend as BL
from coast_helpers import *
b=np.load('/home/claude/w/harvest/blend.npz');OUT=R+'data/tilesets/primary/evermere_outdoors/'
def jasc(p,path):open(path,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in p))
# Bellin
q=R+'data/tilesets/primary/bellin_harvest/';b['BPM'].astype('<u2').tofile(q+'metatiles.bin');b['BPA'].astype('<u2').tofile(q+'metatile_attributes.bin')
f=R+'data/layouts/layouts.json';j=json.load(open(f));L={l['id']:l for l in j['layouts'] if l.get('id')}
b['BD'].astype('<u2').tofile(R+L['LAYOUT_OLDALE_TOWN']['blockdata_filepath'])
# the routes on both sides: Evermere's outdoor tiles with autumn leaves in colour set 4
q=R+'data/tilesets/primary/evermere_autumn/';os.makedirs(q+'palettes',exist_ok=True)
open(q+'tiles.png','wb').write(open(OUT+'tiles.png','rb').read());b['APM'].astype('<u2').tofile(q+'metatiles.bin');b['APA'].astype('<u2').tofile(q+'metatile_attributes.bin')
_ok={int(v)&1023 for v in OPM.ravel()};assert all(int(v)&1023 in _ok for k in BL.new for v in k[0]),'the shared trees may only use shared tiles'
for k in range(16):open(q+f'palettes/{k:02d}.pal','w',newline='').write(open(OUT+f'palettes/{k:02d}.pal',newline='').read())
jasc(b['pal4'],q+'palettes/04.pal')
K.d=b['D2'];K.save_set('data/tilesets/secondary/evermere_route',(6,));b['D1'].astype('<u2').tofile(R+L['LAYOUT_ROUTE101']['blockdata_filepath'])
# moving water
FR=np.load('/home/claude/w/r102/frames.npy');base=json.load(open('/home/claude/w/r102/base.json'));q=R+'data/tilesets/secondary/evermere_route/anim/';os.makedirs(q,exist_ok=True)
t=FR.reshape(-1,64);(t[:,0::2]|t[:,1::2]<<4).astype(np.uint8).tofile(q+'falls.bin')
H=open(R+'src/data/tilesets/headers.h').read();G=open(R+'src/data/tilesets/graphics.h').read();M=open(R+'src/data/tilesets/metatiles.h').read()
for n,p,cb in(('EvermereAutumn','primary/evermere_autumn','InitTilesetAnim_Evermere'),('GlimmerCave','primary/glimmer_cave','InitTilesetAnim_GlimmerCave')):
    p='data/tilesets/'+p
    if f'gTileset_{n} =' in H:continue
    H=H.replace('const struct Tileset gTileset_EvermereOutdoors =',f'const struct Tileset gTileset_{n} =\n{{\n    .isCompressed = FALSE,\n    .isSecondary = FALSE,\n    .tiles = gTilesetTiles_{n},\n    .palettes = gTilesetPalettes_{n},\n    .metatiles = gMetatiles_{n},\n    .metatileAttributes = gMetatileAttributes_{n},\n    .callback = {cb},\n}};\n\nconst struct Tileset gTileset_EvermereOutdoors =')
    i=G.index('const u32 gTilesetTiles_EvermereOutdoors[]');G=G[:i]+f'const u32 gTilesetTiles_{n}[] = INCGFX_U32("{p}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{n}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("{p}/palettes/{k:02d}.pal", ".gbapal"),\n' for k in range(16))+'};\n\n'+G[i:]
    i=M.index('const u16 gMetatiles_EvermereOutdoors[]');M=M[:i]+f'const u16 gMetatiles_{n}[] = INCBIN_U16("{p}/metatiles.bin");\nconst u16 gMetatileAttributes_{n}[] = INCBIN_U16("{p}/metatile_attributes.bin");\n'+M[i:]
i=H.index('const struct Tileset gTileset_EvermereRoute =');k=H.index('.callback',i);H=H[:k]+'.callback = InitTilesetAnim_EvermereRoute'+H[H.index(',',k):]
open(R+'src/data/tilesets/headers.h','w').write(H);open(R+'src/data/tilesets/graphics.h','w').write(G);open(R+'src/data/tilesets/metatiles.h','w').write(M)
for l in('LAYOUT_ROUTE101','LAYOUT_ROUTE102'):L[l]['primary_tileset']='gTileset_EvermereAutumn'
import cinst as CC
if 'LAYOUT_GLIMMER_CAVE' not in L:j['layouts'].append(dict(id='LAYOUT_GLIMMER_CAVE',name='GlimmerCave_Layout',width=CC.W,height=CC.H,primary_tileset='gTileset_GlimmerCave',secondary_tileset='gTileset_EvermereTown',border_filepath='data/layouts/GlimmerCave/border.bin',blockdata_filepath='data/layouts/GlimmerCave/map.bin',layout_version='emerald'))
json.dump(j,open(f,'w'),indent=2)
ed('include/tileset_anims.h',('void InitTilesetAnim_VerdantExpanse(void);','void InitTilesetAnim_VerdantExpanse(void);\nvoid InitTilesetAnim_EvermereRoute(void);\nvoid InitTilesetAnim_GlimmerCave(void);'))
ed('include/tilesets.h',('extern const struct Tileset gTileset_EvermereOutdoors;','extern const struct Tileset gTileset_EvermereOutdoors;\nextern const struct Tileset gTileset_EvermereAutumn;'))
ed('src/battle_setup.c',('if (gMapHeader.mapLayout->primaryTileset == &gTileset_EvermereOutdoors ||','if (gMapHeader.mapLayout->primaryTileset == &gTileset_EvermereOutdoors || gMapHeader.mapLayout->primaryTileset == &gTileset_EvermereAutumn ||'))
p=R+'src/tileset_anims.c';s=open(p).read();C=f'''// Route 102: the waterfall in front of Glimmer Cave. build_scripts/r102/inst102.py writes falls.bin.
#define ROUTE102_FALLS_TILE {base}
#define ROUTE102_FALLS_TILES 12
static const u16 sTilesetAnims_Route102Falls[] = INCBIN_U16("data/tilesets/secondary/evermere_route/anim/falls.bin");

static void TilesetAnim_EvermereRoute(u16 timer)
{{
    if (timer % 6 == 0)
        AppendTilesetAnimToBuffer(sTilesetAnims_Route102Falls + (timer / 6) % 8 * ROUTE102_FALLS_TILES * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(ROUTE102_FALLS_TILE)), ROUTE102_FALLS_TILES * TILE_SIZE_4BPP);
}}

void InitTilesetAnim_EvermereRoute(void)
{{
    sSecondaryTilesetAnimCounter = 0;
    sSecondaryTilesetAnimCounterMax = 240;
    sSecondaryTilesetAnimCallback = TilesetAnim_EvermereRoute;
}}

// Glimmer Cave: the crystals breathe slowly
static void TilesetAnim_GlimmerCave(u16 timer)
{{
    static const u8 sPulse[16] = {{0, 0, 1, 2, 3, 4, 5, 6, 6, 6, 5, 4, 3, 2, 1, 0}};
    u32 level;

    if (gPaletteFade.active || timer % 8 != 0)
        return;
    level = sPulse[(timer / 8) % 16];
    BlendPalettes(1 << 3, level, RGB(26, 31, 31));
}}

void InitTilesetAnim_GlimmerCave(void)
{{
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = 128;
    sPrimaryTilesetAnimCallback = TilesetAnim_GlimmerCave;
}}

'''
if 'Route102Falls' not in s:s=s.replace('void InitTilesetAnim_General(void)\n',C+'void InitTilesetAnim_General(void)\n',1);open(p,'w').write(s)
else:open(p,'w').write(re.sub(r'#define ROUTE102_FALLS_TILE \d+',f'#define ROUTE102_FALLS_TILE {base}',s))
# ---- maps
ed('include/constants/flags.h',('#define FLAG_UNUSED_0x1DA                    0x1DA // Unused Flag','#define FLAG_GLIMMER_CARBINK                 0x1DA // the sleeper in Glimmer Cave is gone'),('#define FLAG_UNUSED_0x1DE                    0x1DE // Unused Flag','#define FLAG_ITEM_GLIMMER_MOON_STONE         0x1DE'),('#define FLAG_UNUSED_0x1DF                    0x1DF // Unused Flag','#define FLAG_ITEM_GLIMMER_ESCAPE_ROPE        0x1DF'))
J=R+'src/data/region_map/region_map_sections.json';g=json.load(open(J))
if not any(x['id']=='MAPSEC_GLIMMER_CAVE' for x in g['map_sections']):g['map_sections'].append(dict(id='MAPSEC_GLIMMER_CAVE',name='GLIMMER CAVE'));json.dump(g,open(J,'w'),indent=2)
BAL=lambda x,y,i,f:O('ITEM_BALL',x,y,'Common_EventScript_FindItem',rx=0,ry=0,flag=f,tid=i)
m=mp('GlimmerCave','MAP_GLIMMER_CAVE','LAYOUT_GLIMMER_CAVE','MUS_PETALBURG_WOODS','MAPSEC_GLIMMER_CAVE','MAP_TYPE_UNDERGROUND',None,[O('SPECIES(CARBINK)',13,3,'GlimmerCave_Carbink',rx=0,ry=0,flag='FLAG_GLIMMER_CARBINK'),O('HIKER',14,12,'GlimmerCave_Hiker','LOOK_AROUND'),BAL(20,14,'ITEM_MOON_STONE','FLAG_ITEM_GLIMMER_MOON_STONE'),BAL(4,9,'ITEM_ESCAPE_ROPE','FLAG_ITEM_GLIMMER_ESCAPE_ROPE')],
 [W(x,21,'MAP_ROUTE102',3) for x in(11,12,13)],[S(x,y,'GlimmerCave_Crystal') for _,x,y in CC.CRY],show=True,weather='WEATHER_NONE')
m['allow_escaping']=True;m['allow_cycling']=False
sc='''GlimmerCave_MapScripts::
	.byte 0

GlimmerCave_Carbink::
	lock
	faceplayer
	msgbox GlimmerCave_Carbink_Text, MSGBOX_DEFAULT
	waitse
	playmoncry SPECIES_CARBINK, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_CARBINK, 12, ITEM_NONE
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, GlimmerCave_CarbinkStays
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, GlimmerCave_CarbinkStays
	setflag FLAG_GLIMMER_CARBINK
	removeobject VAR_LAST_TALKED
	release
	end

@ Ran away: it goes back to sleep and can be met again
GlimmerCave_CarbinkStays:
	release
	end

GlimmerCave_Crystal::
	msgbox GlimmerCave_Crystal_Text, MSGBOX_SIGN
	end

'''+T('GlimmerCave_Carbink_Text','You thought it was a crystal.\\n','It opened its eyes!$')+T('GlimmerCave_Crystal_Text','The crystal is warm. If you hold\\n','your breath, you can hear it hum.$')+talk('GlimmerCave_Hiker','I only came in here to stay dry!\\p',"The crystals weren't glowing when I\\n",'was a kid. They started a few weeks\\l','ago, all in one night.$')
save([(m,sc)],'Tidehaven')
f=R+'data/maps/Route102/map.json';m=json.load(open(f))
if not any(w['dest_map']=='MAP_GLIMMER_CAVE' for w in m['warp_events']):m['warp_events'].append(W(36,5,'MAP_GLIMMER_CAVE',1))
if not any(o['script']=='Route102_FallsGirl' for o in m['object_events']):m['object_events'].append(O('GIRL_2',34,10,'Route102_FallsGirl','FACE_UP'));m['bg_events'].append(dict(type='hidden_item',x=39,y=10,elevation=3,item='ITEM_PEARL',flag='FLAG_HIDDEN_ITEM_ROUTE_102_FALLS')) if 0 else 0
json.dump(m,open(f,'w'),indent=2,ensure_ascii=False)
f=R+'data/maps/Route102/scripts.inc';s=open(f).read()
if 'Route102_FallsGirl' not in s:s=s.rstrip()+'\n\n'+talk('Route102_FallsGirl','Pretty, right? I come here to draw.\\p','At dusk, a blue light shines through\\n','the water. Rocks do not do that…\\p','The stones go right up to it. I keep\\n','telling myself I will look tomorrow.$')
s=s.replace('"The stones go right up to it. I keep\\\\n"','"The stones go right up to it. I keep\\\\n"');open(f,'w').write(s)
f=R+'src/data/wild_encounters.json';d=json.load(open(f))
for g in d['wild_encounter_groups']:
    if any(e.get('map')=='MAP_ROUTE102' for e in g['encounters']):
        q=next(e for e in g['encounters'] if e.get('map')=='MAP_ROUTE102');mm=lambda l:[dict(min_level=a,max_level=c,species='SPECIES_'+n) for n,a,c in l]
        e=dict(map='MAP_GLIMMER_CAVE',base_label='gGlimmerCave',land_mons=dict(encounter_rate=8,mons=mm([('ZUBAT',6,7),('ROGGENROLA',6,7),('CAIRNLET',6,8),('ZUBAT',7,8),('ROGGENROLA',7,8),('CAIRNLET',7,8),('WHISMUR',6,8),('WHISMUR',7,8),('NOIBAT',7,9),('SABLEYE',8,9),('NOIBAT',8,9),('SABLEYE',9,9)])))
        fi=[('MAGIKARP',5,8),('GOLDEEN',5,8),('MAGIKARP',10,14),('CHINCHOU',10,14),('BARBOACH',10,14)]+[('CHINCHOU',18,22),('BARBOACH',18,22),('CHINCHOU',22,26),('WHISCASH',28,32),('LANTURN',28,32)]
        e['water_mons']=dict(encounter_rate=4,mons=mm([('GOLDEEN',10,14),('CHINCHOU',10,14),('BARBOACH',12,15),('CHINCHOU',14,16),('LANTURN',27,28)]));e['fishing_mons']=dict(encounter_rate=30,mons=mm(fi));g['encounters']=[x for x in g['encounters'] if x.get('map')!='MAP_GLIMMER_CAVE']+[e]
json.dump(d,open(f,'w'),indent=2,ensure_ascii=False)
print('installed')
