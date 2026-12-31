"""Frostline Pass and Northveil, engine side: snowballs that fill cracks, a light under the ice"""
import sys,json,re,os,pickle,subprocess;sys.path[:0]=['/home/claude/w/frost','/home/claude/w/wind','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def need(s,a,b,n=1):assert a in s,a;return s if b in s else s.replace(a,b,n)
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
def jasc(p,c):open(R+p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in t) for t in (list(c)+[(0,0,0)]*16)[:16]))
def pic(a,pal,p):i=Image.fromarray(np.asarray(a).astype(np.uint8),'P');i.putpalette([int(v) for c in (list(pal)+[(0,0,0)]*16)[:16] for v in c]);i.save(R+p,bits=4)
ZP,ZN=(pickle.load(open(f'/home/claude/w/frost/{n}.pkl','rb')) for n in('pass','north'));ZT=pickle.load(open('/home/claude/w/wind/town.pkl','rb'));ICE=json.load(open('/home/claude/w/frost/ice.json'))
picmap.write(ZT,'Aerie','aerie','LAYOUT_AERIE','InitTilesetAnim_Aerie')                  # Aerie Town got a bridge to the north
picmap.write(ZP,'FrostlinePass','frostline_pass','LAYOUT_FROSTLINE_PASS','InitTilesetAnim_FrostlinePass');picmap.write(ZN,'Northveil','northveil','LAYOUT_NORTHVEIL','InitTilesetAnim_Northveil')
arr=lambda n,z:'static const u16 sValleyBorder_%s[32] = {%s};\n'%(n,', '.join('0x%X'%v for v in z['SK']))
s=rd('src/data/valley_border.h');s=re.sub(r'static const u16 sValleyBorder_(Aerie|FrostlinePass|Northveil)\[.*\n','',s);wr('src/data/valley_border.h',s+arr('Aerie',ZT)+arr('FrostlinePass',ZP)+arr('Northveil',ZN))
NN=('FrostlinePass','Northveil')
s=rd('src/tileset_anims.c')
if 'FrostlinePass' not in s:
    s=s.replace('extern const u32 gTilesetTiles_Aerie[];\n','extern const u32 gTilesetTiles_Aerie[];\n'+''.join(f'extern const u32 gTilesetTiles_{n}[];\n' for n in NN))
    s=s.replace('// end of the valley\n',''.join(f'''
static void TilesetAnim_{n}(u16 timer)
{{
    AnimateValley(gTilesetTiles_{n});
}}

void InitTilesetAnim_{n}(void)
{{
    InitTilesetAnim_MirrorPlain();
    sPrimaryTilesetAnimCallback = TilesetAnim_{n};
}}
''' for n in NN)+'// end of the valley\n');wr('src/tileset_anims.c',s)
ed('include/tileset_anims.h',('void InitTilesetAnim_Aerie(void);','void InitTilesetAnim_Aerie(void);\n'+'\n'.join(f'void InitTilesetAnim_{n}(void);' for n in NN)))
s=rd('src/windward.c')
if 'FROSTLINE' not in s:
    s=s.replace('LAYOUT_AERIE_GYM;\n}','LAYOUT_AERIE_GYM || InFrostland();\n}').replace('    else if (gMapHeader.mapLayoutId == LAYOUT_AERIE_PEAK)','    else if (gMapHeader.mapLayoutId == LAYOUT_FROSTLINE_PASS)\n        border = sValleyBorder_FrostlinePass;\n    else if (gMapHeader.mapLayoutId == LAYOUT_NORTHVEIL)\n        border = sValleyBorder_Northveil;\n    else if (gMapHeader.mapLayoutId == LAYOUT_AERIE_PEAK)').replace('#include "windward.h"\n','#include "frostline.h"\n#include "windward.h"\n');assert 'InFrostland' in s;wr('src/windward.c',s)
# ---- snowballs
g=ZP['g'];low=lambda x,y:int(g[y,x])&0xFFF
CR=((57,1),(43,2),(25,3));cells=[]
wr('include/frostline.h','''#ifndef GUARD_FROSTLINE_H
#define GUARD_FROSTLINE_H

extern u8 gSnowballPath[];

bool32 InFrostland(void);
void Frostline_DrawCracks(void);
void Frostline_PushSnowball(void);
void Frostline_FillCrack(void);
u32 GetLightSpot(s32 *x, s32 *y);

#endif // GUARD_FROSTLINE_H
''')
wr('src/frostline.c','''// The snow country: Frostline Pass and Northveil.
// A snowball rolls until something stops it. If it rolls into a crack, it fills one cell of it, and there you can cross.
#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "frostline.h"
#include "constants/event_object_movement.h"
#include "constants/flags.h"
#include "constants/layouts.h"
#include "constants/vars.h"

#define FILLED_CRACK 0x%X
#define MAX_ROLL 24

static const struct {u8 y; u16 flag, var;} sCracks[] =
{
    {%d, FLAG_FROST_CRACK_1, 0},
    {%d, FLAG_FROST_CRACK_2, 0},
    {%d, FLAG_FROST_CRACK_3, 0},
};

EWRAM_DATA u8 gSnowballPath[MAX_ROLL + 6] = {0};
static EWRAM_DATA s16 sFallX = 0;
static EWRAM_DATA s16 sFallY = 0;

bool32 InFrostland(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_FROSTLINE_PASS || gMapHeader.mapLayoutId == LAYOUT_NORTHVEIL;
}

static s32 FindCrack(s32 y)
{
    for (u32 i = 0; i < ARRAY_COUNT(sCracks); i++)
        if (y == sCracks[i].y + MAP_OFFSET)
            return i;
    return -1;
}

// Where each crack was filled: VAR_FROST_CRACKS holds the three columns, five bits each, counted from cell 10
static u32 GetFilledColumn(u32 crack)
{
    return 10 + ((VarGet(VAR_FROST_CRACKS) >> (crack * 5)) & 31);
}

// callnative
void Frostline_DrawCracks(void)
{
    for (u32 i = 0; i < ARRAY_COUNT(sCracks); i++)
        if (FlagGet(sCracks[i].flag))
            MapGridSetMetatileIdAt(GetFilledColumn(i) + MAP_OFFSET, sCracks[i].y + MAP_OFFSET, FILLED_CRACK);
}

// callnative. VAR_RESULT: 0 it does not move, 1 it rolls, 2 it rolls into a crack
void Frostline_PushSnowball(void)
{
    static const u8 sRoll[] = {[DIR_SOUTH] = MOVEMENT_ACTION_WALK_FAST_DOWN, [DIR_NORTH] = MOVEMENT_ACTION_WALK_FAST_UP, [DIR_WEST] = MOVEMENT_ACTION_WALK_FAST_LEFT, [DIR_EAST] = MOVEMENT_ACTION_WALK_FAST_RIGHT};
    struct ObjectEvent *ball = &gObjectEvents[gSelectedObjectEvent];
    u32 direction = GetPlayerFacingDirection(), n = 0;
    s16 x = ball->currentCoords.x, y = ball->currentCoords.y;

    gSpecialVar_Result = 0;
    while (n < MAX_ROLL)
    {
        s32 crack;

        MoveCoords(direction, &x, &y);
        crack = FindCrack(y);
        if (crack >= 0 && !FlagGet(sCracks[crack].flag) && (direction == DIR_NORTH || direction == DIR_SOUTH))
        {
            gSnowballPath[n++] = sRoll[direction];
            sFallX = x;
            sFallY = y;
            gSpecialVar_Result = 2;
            break;
        }
        if (MapGridGetCollisionAt(x, y) != 0 || MapGridGetElevationAt(x, y) != 3 || GetObjectEventIdByXY(x, y) != OBJECT_EVENTS_COUNT)
            break;
        gSnowballPath[n++] = sRoll[direction];
        gSpecialVar_Result = 1;
    }
    gSnowballPath[n] = MOVEMENT_ACTION_STEP_END;
}

// callnative
void Frostline_FillCrack(void)
{
    s32 crack = FindCrack(sFallY);
    u32 value = VarGet(VAR_FROST_CRACKS);

    if (crack < 0)
        return;
    value &= ~(31 << (crack * 5));
    value |= ((sFallX - MAP_OFFSET - 10) & 31) << (crack * 5);
    VarSet(VAR_FROST_CRACKS, value);
    FlagSet(sCracks[crack].flag);
    Frostline_DrawCracks();
}

// The light under the ice of Northveil, in pixels of the map. Returns 0 when there is nothing to see
u32 GetLightSpot(s32 *x, s32 *y)
{
    static const u8 sSpots[][2] = {%s};
    u32 state = VarGet(VAR_FROST_STATE);

    if (gMapHeader.mapLayoutId != LAYOUT_NORTHVEIL || state < 2)
        return 0;
    state = min(state - 2, ARRAY_COUNT(sSpots) - 1);
    *x = sSpots[state][0] * 16 + 8;
    *y = sSpots[state][1] * 16 + 8;
    return 1 + state;
}
'''%(low(3,77),57,43,25,', '.join('{%d, %d}'%tuple(p) for p in ICE['spots'])))
# ---- the light
LP=[(0,255,0)]+[C(c) for c in('98d8f8','80ccf8','60b8f8','48a0f0','d0f4f8','f8f8f8','2868b0','204878','183050','4888c8')]
Y,X=np.mgrid[0:64,0:64];r=np.hypot((X-31.5)/30,(Y-31.5)/19);a=np.zeros((64,64),int);dz=((X+Y)%2)*.05
for k,c in((1,1),(.82,2),(.62,3),(.42,4),(.27,5),(.13,6)):a[r+dz<k]=c
pic(a,LP,'graphics/field_effects/pics/ambient/ice_light.png')
q=np.zeros((64,64),int);r2=np.hypot((X-31.5)/30.5,(Y-31.5)/20)                             # the ring that lies down there
q[r2<1]=9;q[r2<.95]=8;q[r2<.86]=7;q[r2<.78]=9;q[r2<.72]=0;th=np.degrees(np.arctan2((Y-31.5)/20,(X-31.5)/30.5))%30
q[(r2<.93)&(r2>.8)&(th<5)]=10;q[(r2<.9)&(r2>.83)&(np.abs(th-15)<4)]=5
pic(q,LP,'graphics/field_effects/pics/ambient/ice_ring.png');jasc('graphics/field_effects/pics/ambient/ice_light.pal',LP)
s=rd('src/multiverse_ambient.c')
if 'UpdateFrostland' not in s:
    s=s.replace('static void UpdateHighlands(void)\n{','''// ---- the light under the ice

#define TAG_ICE_LIGHT 0x534B
#define TAG_ICE_RING  0x534C

static const u32 sIceLight_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/ice_light.png", ".4bpp", "-mwidth 8 -mheight 8");
static const u32 sIceRing_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/ice_ring.png", ".4bpp", "-mwidth 8 -mheight 8");
static const u16 sIceLight_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/ice_light.pal", ".gbapal");
static const struct OamData sOam_UnderIce = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 3};

static EWRAM_DATA s16 sLightX = 0; // in pixels of the map
static EWRAM_DATA s16 sLightY = 0;

static void PlaceUnderIce(struct Sprite *sprite, s32 mapX, s32 mapY)
{
    s32 x, y;

    GetMapSpot(mapX, mapY, &x, &y, 40);
    sprite->x = x - gSpriteCoordOffsetX;
    sprite->y = y - gSpriteCoordOffsetY;
    if (x < -48 || x > DISPLAY_WIDTH + 48 || y < -48 || y > DISPLAY_HEIGHT + 48)
        DestroySprite(sprite);
}

// It glides to where it wants to be, slower and slower, like something that swims
static void SpriteCB_IceLight(struct Sprite *sprite)
{
    s32 x, y;

    if (GetLightSpot(&x, &y) == 0)
    {
        DestroySprite(sprite);
        return;
    }
    if (sAmbientClock % 2 == 0)
    {
        sLightX += (x - sLightX) / 24 + (x > sLightX) - (x < sLightX);
        sLightY += (y - sLightY) / 24 + (y > sLightY) - (y < sLightY);
    }
    sprite->x2 = Sin((sAmbientClockLong / 2) & 0xFF, 5);
    sprite->y2 = Cos((sAmbientClockLong / 3) & 0xFF, 3);
    sprite->invisible = (sAmbientClockLong / 4) % 24 == 0; // it blinks
    PlaceUnderIce(sprite, sLightX, sLightY);
}

static void SpriteCB_IceRing(struct Sprite *sprite)
{
    s32 x, y;

    if (GetLightSpot(&x, &y) == 0)
        DestroySprite(sprite);
    else
        PlaceUnderIce(sprite, x, y);
}

static void UpdateFrostland(void)
{
    s32 x, y, screenX, screenY;
    u32 spot = GetLightSpot(&x, &y), palette;

    sAmbientClockLong++;
    if (spot == 0 || sAmbientClock % 4 != 1)
        return;
    palette = LoadPal(sIceLight_Pal, TAG_ICE_LIGHT);
    if (palette == 0xFF)
        return;
    if (CountSprites(SpriteCB_IceLight) == 0 && CountSprites(SpriteCB_IceRing) == 0 && !ArePlayerFieldControlsLocked())
    {
        sLightX = x;
        sLightY = y;
    }
    if (CountSprites(SpriteCB_IceLight) == 0 && HasRoom(2, 0) && GetMapSpot(sLightX, sLightY, &screenX, &screenY, 40) && LoadGfx(sIceLight_Gfx, sizeof(sIceLight_Gfx), TAG_ICE_LIGHT))
        CreateAmbientSprite(&sOam_UnderIce, TAG_ICE_LIGHT, palette, SpriteCB_IceLight, screenX, screenY, 200);
    if (VarGet(VAR_FROST_STATE) >= 5 && CountSprites(SpriteCB_IceRing) == 0 && HasRoom(2, 0) && GetMapSpot(x, y, &screenX, &screenY, 40) && LoadGfx(sIceRing_Gfx, sizeof(sIceRing_Gfx), TAG_ICE_RING))
        CreateAmbientSprite(&sOam_UnderIce, TAG_ICE_RING, palette, SpriteCB_IceRing, screenX, screenY, 201);
}

static void UpdateHighlands(void)
{''',1)
    a='    if (InHighlands())\n        UpdateHighlands();\n';assert a in s
    s=s.replace(a,'    if (InFrostland())\n        UpdateFrostland();\n    else if (InHighlands())\n        UpdateHighlands();\n').replace('#include "windward.h"\n','#include "frostline.h"\n#include "windward.h"\n',1);wr('src/multiverse_ambient.c',s)
# ---- battle background
s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_HIGHLANDS\] =.*?\n    \},\n',s,re.S)[0]
if 'FROSTLINE' not in s:
    t=m.replace('ENVIRONMENT_HIGHLANDS]','ENVIRONMENT_FROSTLINE]').replace('(Highlands)','(Frostline)').replace('Palette_Highlands','Palette_Frostline').replace('_("Highlands")','_("Snow country")').replace('MOVE_AIR_SLASH','MOVE_ICE_BEAM').replace('TYPE_FLYING','TYPE_ICE');wr('src/data/battle_environment.h',s.replace(m,m+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if '_Highlands[' in l);assert b in s,f;wr(f,s.replace(b,b+'\n'+b.replace('_Highlands[','_Frostline[').replace('/highlands/','/frostline/')))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_HIGHLANDS,\n','    BATTLE_ENVIRONMENT_HIGHLANDS,\n    BATTLE_ENVIRONMENT_FROSTLINE,\n'))
ed('src/battle_setup.c',('    if (InHighlands())\n','    if (InFrostland())\n        return BATTLE_ENVIRONMENT_FROSTLINE;\n    if (InHighlands())\n'),('#include "windward.h"\n','#include "frostline.h"\n#include "windward.h"\n'))
# ---- the snowball: nine frames, it turns while it rolls
BP=[(120,170,120)]+[C(c) for c in('f8f8f8','e8f0f8','c8d8f0','98b0d8','6078a8','a8c0e0')]
b=np.zeros((32,288),int);Y,X=np.mgrid[0:32,0:32]
for f in range(9):
    o=b[:,f*32:f*32+32];sh_=((X-15.5)/11)**2+((Y-28)/3.4)**2<1;o[sh_]=6
    r=np.hypot(X-15.5,Y-18.5);o[r<11]=5;o[r<10]=1;o[(r<10)&((X-15.5)+(Y-18.5)*1.3>5)]=2;o[(r<10)&((X-15.5)+(Y-18.5)*1.3>11)]=3
    t=f*1.1
    for k in range(5):
        x,y=15.5+6.2*np.cos(t+k*1.256),18.5+6.2*np.sin(t+k*1.256);d=np.hypot(X-x,Y-y)<1.7;o[d&(r<9)]=4 if k%2 else 3
pic(b,BP,'graphics/object_events/pics/people/multiverse_test/snowball.png');jasc('graphics/object_events/palettes/snowball.pal',BP)
def dup(p,pairs):
    s=rd(p)
    if 'Snowball' in s and 'MULTIVERSE' in p or 'SNOWBALL' in s or '_Snowball' in s:return
    pairs=[x for a in pairs for x in([a] if a in s else [l+'\n' for l in a.split('\n') if l])]
    for a in pairs:assert a in s,(p,a);s=s.replace(a,a+a.replace('SkyLeader','Snowball').replace('SKY_LEADER','SNOWBALL').replace('sky_leader','snowball'),1)
    wr(p,s)
def lines(p,pat):return ''.join(l+'\n' for l in rd(p).split('\n') if re.search(pat,l))
def block(p,pat):return re.search(pat,rd(p),re.S)[0]
D='src/data/object_events/'
s=rd('include/constants/event_objects.h')
if 'GFX_SNOWBALL' not in s:
    used={int(x,16) for x in re.findall(r'PAL_TAG_\w+\s+0x([0-9A-Fa-f]{4})',s)};tag=next(t for t in range(0x1A85,0x1B00) if t not in used)
    s=re.sub(r'(    OBJ_EVENT_GFX_SKY_LEADER,\n)',r'\1    OBJ_EVENT_GFX_SNOWBALL,\n',s);s=re.sub(r'(#define OBJ_EVENT_PAL_TAG_SKY_LEADER 0x\w+\n)',lambda m:m[1]+'#define OBJ_EVENT_PAL_TAG_SNOWBALL 0x%X\n'%tag,s);assert s.count('SNOWBALL')==2;wr('include/constants/event_objects.h',s)
dup(D+'object_event_graphics.h',[lines(D+'object_event_graphics.h','SkyLeader')]);dup(D+'object_event_graphics_info.h',[block(D+'object_event_graphics_info.h',r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_SkyLeader = \{.*?\n\};\n')]);dup(D+'object_event_pic_tables.h',[block(D+'object_event_pic_tables.h',r'static const struct SpriteFrameImage sPicTable_SkyLeader\[\] = \{.*?\};\n')])
dup(D+'object_event_graphics_info_pointers.h',[lines(D+'object_event_graphics_info_pointers.h',r'^extern.*SkyLeader'),lines(D+'object_event_graphics_info_pointers.h',r'\[OBJ_EVENT_GFX_SKY_LEADER')]);dup('src/event_object_movement.c',[lines('src/event_object_movement.c','SKY_LEADER')])
# ---- footprints in snow are blue, not brown
v=Image.open(R+'graphics/field_effects/pics/sand_footprints.png');q=np.array(v).copy();q[q==14]=7;q[q==13]=6;i=Image.fromarray(q,'P');i.putpalette(v.getpalette());i.save(R+'graphics/field_effects/pics/snow_footprints.png',bits=4)
ed('src/data/object_events/object_event_graphics.h',('const u32 gFieldEffectObjectPic_SandFootprints[]','const u32 gFieldEffectObjectPic_SnowFootprints[] = INCGFX_U32("graphics/field_effects/pics/snow_footprints.png", ".4bpp", "-mwidth 2 -mheight 2");\nconst u32 gFieldEffectObjectPic_SandFootprints[]'))
ed('src/data/field_effects/field_effect_objects.h',('static const struct SpriteFrameImage sPicTable_SandFootprints[] = {','const struct SpriteFrameImage gPicTable_SnowFootprints[] = {\n    overworld_ascending_frames(gFieldEffectObjectPic_SnowFootprints, 2, 2),\n};\n\nstatic const struct SpriteFrameImage sPicTable_SandFootprints[] = {'))
s=rd('src/field_effect_helpers.c')
if 'SnowFootprints' not in s:
    a='        sprite->sFldEff = FLDEFF_SAND_FOOTPRINTS;\n';assert a in s
    s=s.replace(a,a+'        if (InFrostland())\n            sprite->images = gPicTable_SnowFootprints;\n').replace('#include "constants/rgb.h"\n','#include "frostline.h"\n#include "constants/rgb.h"\n',1).replace('u32 FldEff_SandFootprints(void)\n','extern const struct SpriteFrameImage gPicTable_SnowFootprints[];\n\nu32 FldEff_SandFootprints(void)\n',1);wr('src/field_effect_helpers.c',s)
ed('src/nexus_dialogue.c',('weather == WEATHER_SUNNY) &&','weather == WEATHER_SUNNY || weather == WEATHER_SNOW) &&'))      # snow does not blend anything: the good text box works there
# ---- vars and flags
s=rd('include/constants/vars.h')
s=re.sub(r'#define VAR_ROUTE131_STATE( +)(0x\w+).*',r'#define VAR_FROST_STATE                                  \2 // Chapter 7: 0 not yet, 1 the PROFESSOR has called, 2 been to Northveil, 3 and 4 followed the light, 5 saw the ring under the ice',s)
s=re.sub(r'#define VAR_ROUTE130_STATE( +)(0x\w+).*',r'#define VAR_FROST_CRACKS                                 \2 // where the snowballs fell into the three cracks',s);assert 'VAR_FROST_STATE' in s and 'VAR_FROST_CRACKS' in s;wr('include/constants/vars.h',s)
FL=dict(CALL_FROST='127_HEART_SCALE',MISSION_FROST_ACTIVE='127_HP_UP')
s=rd('include/constants/flags.h');free=open('/home/claude/w/free_flags.txt').read().split()
names=['CALL_FROST','MISSION_FROST_ACTIVE','MISSION_FROST_DONE','FROST_CRACK_1','FROST_CRACK_2','FROST_CRACK_3','ITEM_FROST_1','ITEM_FROST_2','FROST_COCOA','FROST_FISHER']
if 'FLAG_FROST_CRACK_1' not in s:
    assert len(free)>=len(names),free;i=s.rindex('#endif');wr('include/constants/flags.h',s[:i]+'// The snow country\n'+''.join(f'#define FLAG_{k:<24}{v}\n' for k,v in zip(names,free))+'\n'+s[i:])
# ---- rooms of the old game that are needed again
old=json.loads(subprocess.run(['git','-C',R,'show','before-room-3:data/layouts/layouts.json'],capture_output=True,text=True).stdout)['layouts'];old={l['id']:l for l in old if l.get('id')}
ROOMS=dict(HUT='LAYOUT_ROUTE116_TUNNELERS_REST_HOUSE',HA='LAYOUT_ROUTE124_DIVING_TREASURE_HUNTERS_HOUSE',HB='LAYOUT_RUSTBORO_CITY_CUTTERS_HOUSE',HD='LAYOUT_ROUTE114_LANETTES_HOUSE')
f='data/layouts/layouts.json';j=json.loads(rd(f))
for k,l in enumerate(j['layouts']):
    if l.get('id') in ROOMS.values():j['layouts'][k]=old[l['id']]
wr(f,json.dumps(j,indent=2))
VAN=dict(HUT='Route116_TunnelersRestHouse',HA='Route124_DivingTreasureHuntersHouse',HB='RustboroCity_CuttersHouse',HD='Route114_LanettesHouse')
OUT={k:[(w['x'],w['y']) for w in json.loads(rd(f'data/maps/{v}/map.json'))['warp_events']] for k,v in VAN.items()};print(OUT)
def grid(k):
    l=old[ROOMS[k]];a=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']);return a
if __name__=='__main__':
    for k in ROOMS:print(k);print('\n'.join(''.join('.' if not v>>10&3 else '#' for v in r) for r in grid(k)))
