"""Flying Gym, engine side: decks in the sky, the wind you can turn, the kite that carries you"""
import sys,json,re,os,pickle;sys.path[:0]=['/home/claude/w/flygym','/home/claude/w/wind','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def need(s,a,b,n=1):assert a in s,a;return s if b in s else s.replace(a,b,n)
ZP,ZH=(pickle.load(open(f'/home/claude/w/flygym/{n}.pkl','rb')) for n in('peak','hall'));LV=json.load(open('/home/claude/w/flygym/level.json'))
picmap.write(ZP,'AeriePeak','aerie_peak','LAYOUT_AERIE_PEAK','InitTilesetAnim_AeriePeak');picmap.write(ZH,'AerieGym','aerie_gym','LAYOUT_AERIE_GYM','InitTilesetAnim_AerieGym')
arr=lambda n,z:'static const u16 sValleyBorder_%s[32] = {%s};\n'%(n,', '.join('0x%X'%v for v in z['SK']))
s=rd('src/data/valley_border.h')
s=re.sub(r'static const u16 sValleyBorder_(AeriePeak|AerieGym).*\n','',s);wr('src/data/valley_border.h',s+arr('AeriePeak',ZP)+arr('AerieGym',ZH))
s=rd('src/tileset_anims.c')
if 'AeriePeak' not in s:
    s=s.replace('extern const u32 gTilesetTiles_Aerie[];\n','extern const u32 gTilesetTiles_Aerie[];\nextern const u32 gTilesetTiles_AeriePeak[];\nextern const u32 gTilesetTiles_AerieGym[];\n')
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
''' for n in('AeriePeak','AerieGym'))+'// end of the valley\n');wr('src/tileset_anims.c',s)
ed('include/tileset_anims.h',('void InitTilesetAnim_Aerie(void);','void InitTilesetAnim_Aerie(void);\nvoid InitTilesetAnim_AeriePeak(void);\nvoid InitTilesetAnim_AerieGym(void);'))
s=rd('src/windward.c')
s=s.replace('gMapHeader.mapLayoutId == LAYOUT_WINDWARD || gMapHeader.mapLayoutId == LAYOUT_AERIE;','gMapHeader.mapLayoutId == LAYOUT_WINDWARD || gMapHeader.mapLayoutId == LAYOUT_AERIE\n        || gMapHeader.mapLayoutId == LAYOUT_AERIE_PEAK || gMapHeader.mapLayoutId == LAYOUT_AERIE_GYM;')
s=s.replace('''    const u16 *border = gMapHeader.mapLayoutId == LAYOUT_WINDWARD ? sValleyBorder_Windward : sValleyBorder_Aerie;
''','''    const u16 *border = sValleyBorder_Aerie;

    if (gMapHeader.mapLayoutId == LAYOUT_WINDWARD)
        border = sValleyBorder_Windward;
    else if (gMapHeader.mapLayoutId == LAYOUT_AERIE_PEAK)
        border = sValleyBorder_AeriePeak;
    else if (gMapHeader.mapLayoutId == LAYOUT_AERIE_GYM)
        border = sValleyBorder_AerieGym;
''');assert 'sValleyBorder_AerieGym' in s;wr('src/windward.c',s)
# ---- the puzzle
g=ZH['g'];PADS=[(x,y,i,l) for i,(q,L) in enumerate(zip(LV['pads'],LV['land'])) for (x,y),l in zip(q,L)]
VAN=[((LV['P'][i][0]+LV['P'][i][2])//2,(LV['P'][i][1]+LV['P'][i][3]+1)//2) for i in LV['vanes']]
kind=lambda x,y,i:(1 if x==LV['P'][i][2] else 0)+(2 if y==LV['P'][i][3] else 0)
EX=45;low=lambda x,y:int(g[y,x])&0xFFF
t='// Written by docs/build_scripts/flygym: pads (where the wind carries you, in steps to the north, east, south, west; what they look like still and awake) and wind dials\n'
t+='static const struct SkyPad sSkyPads[] =\n{\n'+''.join(f'    {{{x}, {y}, {{{", ".join(map(str,l))}}}, 0x{low(x,y):X}, 0x{low(1+kind(x,y,i),EX):X}}},\n' for x,y,i,l in PADS)+'};\n\n'
t+='static const u8 sWindDials[][2] = {'+', '.join('{%d, %d}'%v for v in VAN)+'};\nstatic const u16 sDialLooks[4] = {'+', '.join('0x%X'%low(6+k,EX) for k in range(4))+'};\n'
wr('src/data/sky_gym.h',t)
wr('include/sky_gym.h','''#ifndef GUARD_SKY_GYM_H
#define GUARD_SKY_GYM_H

extern bool8 gSkyGymFlying;
extern u8 gSkyGymPath[];

u32 GetSkyGymWind(void);
void SkyGym_Draw(void);
void SkyGym_Turn(void);
void SkyGym_Fly(void);
void SkyGym_Land(void);

#endif // GUARD_SKY_GYM_H
''')
wr('src/sky_gym.c','''// The Flying Gym of Aerie Town: marble decks in the sky. The wind carries whoever steps on a pad to the next deck,
// and every dial turns the wind by a quarter. VAR_TEMP_9 counts the turns; the wind starts from the south and blows north.
#include "global.h"
#include "event_data.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "sky_gym.h"
#include "sprite.h"
#include "constants/event_object_movement.h"
#include "constants/vars.h"

struct SkyPad
{
    u8 x, y;
    u8 steps[4]; // 0: nothing to land on that way
    u16 still, awake;
};

#include "data/sky_gym.h"

EWRAM_DATA bool8 gSkyGymFlying = FALSE;
EWRAM_DATA u8 gSkyGymPath[20] = {0};

// 0 to the north, 1 to the east, 2 to the south, 3 to the west
u32 GetSkyGymWind(void)
{
    return VarGet(VAR_TEMP_9) % 4;
}

// callnative
void SkyGym_Draw(void)
{
    u32 wind = GetSkyGymWind();

    for (u32 i = 0; i < ARRAY_COUNT(sSkyPads); i++)
        MapGridSetMetatileIdAt(sSkyPads[i].x + MAP_OFFSET, sSkyPads[i].y + MAP_OFFSET, sSkyPads[i].steps[wind] ? sSkyPads[i].awake : sSkyPads[i].still);
    for (u32 i = 0; i < ARRAY_COUNT(sWindDials); i++)
        MapGridSetMetatileIdAt(sWindDials[i][0] + MAP_OFFSET, sWindDials[i][1] - 1 + MAP_OFFSET, sDialLooks[wind]);
}

// callnative
void SkyGym_Turn(void)
{
    VarSet(VAR_TEMP_9, (VarGet(VAR_TEMP_9) + 1) % 4);
    SkyGym_Draw();
}

// callnative: writes the way through the air into gSkyGymPath. VAR_RESULT: FALSE if the wind goes nowhere from here
void SkyGym_Fly(void)
{
    static const u8 sWalk[] = {MOVEMENT_ACTION_WALK_FAST_UP, MOVEMENT_ACTION_WALK_FAST_RIGHT, MOVEMENT_ACTION_WALK_FAST_DOWN, MOVEMENT_ACTION_WALK_FAST_LEFT};
    static const u8 sFace[] = {MOVEMENT_ACTION_FACE_UP, MOVEMENT_ACTION_FACE_RIGHT, MOVEMENT_ACTION_FACE_DOWN, MOVEMENT_ACTION_FACE_LEFT};
    u32 wind = GetSkyGymWind(), n = 0;
    s32 x = gSaveBlock1Ptr->pos.x, y = gSaveBlock1Ptr->pos.y;

    gSpecialVar_Result = FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sSkyPads); i++)
    {
        if (sSkyPads[i].x != x || sSkyPads[i].y != y || sSkyPads[i].steps[wind] == 0)
            continue;
        gSkyGymPath[n++] = sFace[wind];
        gSkyGymPath[n++] = MOVEMENT_ACTION_DELAY_16;
        gSkyGymPath[n++] = MOVEMENT_ACTION_DISABLE_ANIMATION;
        for (u32 k = 0; k < sSkyPads[i].steps[wind]; k++)
            gSkyGymPath[n++] = sWalk[wind];
        gSkyGymPath[n++] = MOVEMENT_ACTION_RESTORE_ANIMATION;
        gSkyGymPath[n] = MOVEMENT_ACTION_STEP_END;
        gSkyGymFlying = TRUE;
        gSpecialVar_Result = TRUE;
        return;
    }
}

// callnative
void SkyGym_Land(void)
{
    gSkyGymFlying = FALSE;
    gSprites[gPlayerAvatar.spriteId].y2 = 0;
}
''')
# ---- wind and kite
v=Image.open(R+'graphics/field_effects/pics/ambient/wind_streak.png');q=np.array(v).T.copy();i=Image.fromarray(q,'P');i.putpalette(v.getpalette());i.save(R+'graphics/field_effects/pics/ambient/wind_streak_v.png',bits=4)
s=rd('src/multiverse_ambient.c')
if 'UpdateSkyGym' not in s:
    s=s.replace('static void UpdateHighlands(void)\n{','''// ---- the Flying Gym

#define TAG_STREAK_V 0x534A

static const u32 sStreakV_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/wind_streak_v.png", ".4bpp", "-mwidth 1 -mheight 4");
static const struct OamData sOam_StreakV = {.shape = SPRITE_SHAPE(8x32), .size = SPRITE_SIZE(8x32), .priority = 1};

// data[0], data[1]: speed
static void SpriteCB_GymStreak(struct Sprite *sprite)
{
    s32 x, y;

    sprite->x += sprite->data[0];
    sprite->y += sprite->data[1];
    x = ScreenX(sprite);
    y = ScreenY(sprite);
    sprite->invisible = y > 104 && ArePlayerFieldControlsLocked() && !gSkyGymFlying;
    if (x < -40 || x > DISPLAY_WIDTH + 40 || y < -40 || y > DISPLAY_HEIGHT + 40)
        DestroySprite(sprite);
}

// Hangs over the player as long as the flight takes
static void SpriteCB_GymKite(struct Sprite *sprite)
{
    struct Sprite *player = &gSprites[gPlayerAvatar.spriteId];

    if (!gSkyGymFlying)
    {
        DestroySprite(sprite);
        return;
    }
    if (sprite->data[0] < 8)
        sprite->data[0]++;
    player->y2 = -sprite->data[0];
    sprite->x = player->x + player->x2;
    sprite->y = player->y + player->y2 - 24;
    sprite->x2 = Sin((sAmbientClockLong * 6) & 0xFF, 2);
}

static void UpdateSkyGym(u32 palette)
{
    static const s8 sBlow[4][2] = {{0, -5}, {5, 0}, {0, 5}, {-5, 0}};
    u32 wind = GetSkyGymWind();
    bool32 across = wind % 2;
    struct Sprite *sprite;

    if (gSkyGymFlying && CountSprites(SpriteCB_GymKite) == 0 && LoadGfx(sKite_Gfx, sizeof(sKite_Gfx), TAG_KITE))
    {
        sprite = CreateAmbientSprite(&sOam_Kite, TAG_KITE, palette, SpriteCB_GymKite, DISPLAY_WIDTH / 2, 50, 0);
        if (sprite != NULL)
            SpriteCB_GymKite(sprite);
    }
    if (sAmbientClock % 11 != 3 || CountSprites(SpriteCB_GymStreak) >= 8 || !HasRoom(3, 0))
        return;
    if (across ? !LoadGfx(sStreak_Gfx, sizeof(sStreak_Gfx), TAG_STREAK) : !LoadGfx(sStreakV_Gfx, sizeof(sStreakV_Gfx), TAG_STREAK_V))
        return;
    if (across)
        sprite = CreateAmbientSprite(&sOam_Streak, TAG_STREAK, palette, SpriteCB_GymStreak, wind == 1 ? -20 : DISPLAY_WIDTH + 20, Random() % DISPLAY_HEIGHT, 1);
    else
        sprite = CreateAmbientSprite(&sOam_StreakV, TAG_STREAK_V, palette, SpriteCB_GymStreak, Random() % DISPLAY_WIDTH, wind == 2 ? -20 : DISPLAY_HEIGHT + 20, 1);
    if (sprite == NULL)
        return;
    sprite->data[0] = sBlow[wind][0];
    sprite->data[1] = sBlow[wind][1];
}

static void UpdateHighlands(void)
{''',1)
    a='''    if (gMapHeader.mapLayoutId == LAYOUT_WINDWARD)
        UpdateRotors(palette);
    else if (sAmbientClock % 8 == 3)
'''
    assert a in s;s=s.replace(a,'''    if (gMapHeader.mapLayoutId == LAYOUT_AERIE_GYM)
    {
        UpdateSkyGym(palette);
        return;
    }
    if (gMapHeader.mapLayoutId == LAYOUT_WINDWARD)
        UpdateRotors(palette);
    else if (sAmbientClock % 8 == 3 && gMapHeader.mapLayoutId == LAYOUT_AERIE)
''').replace('#include "windward.h"\n','#include "sky_gym.h"\n#include "windward.h"\n',1);wr('src/multiverse_ambient.c',s)
# ---- battle background
s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_STAR_GYM\] =.*?\n    \},\n',s,re.S)[0]
if 'SKY_GYM' not in s:
    t=m.replace('STAR_GYM','SKY_GYM').replace('Observatory','Flying Gym').replace('StarGym','SkyGym').replace('MOVE_PSYCHIC','MOVE_AIR_SLASH').replace('TYPE_PSYCHIC','TYPE_FLYING');wr('src/data/battle_environment.h',s.replace(m,m+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if 'StarGym' in l);assert b in s;wr(f,s.replace(b,b+'\n'+b.replace('StarGym','SkyGym').replace('star_gym','sky_gym')))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_STAR_GYM,\n','    BATTLE_ENVIRONMENT_STAR_GYM,\n    BATTLE_ENVIRONMENT_SKY_GYM,\n'))
ed('src/battle_setup.c',('    if (InHighlands())\n','    if (gMapHeader.mapLayoutId == LAYOUT_AERIE_GYM)\n        return BATTLE_ENVIRONMENT_SKY_GYM;\n    if (InHighlands())\n'))
ed('src/battle_bg.c',('gBattleEnvironment == BATTLE_ENVIRONMENT_STAR_GYM)','gBattleEnvironment == BATTLE_ENVIRONMENT_STAR_GYM || gBattleEnvironment == BATTLE_ENVIRONMENT_SKY_GYM)'))
# ---- the LEADER's pictures
def dup(p,pairs):
    s=rd(p)
    if 'SkyLeader' in s or 'SKY_LEADER' in s:return
    pairs=[b for a in pairs for b in([a] if a in s else [l+'\n' for l in a.split('\n') if l])]
    for a in pairs:assert a in s,(p,a);s=s.replace(a,a+a.replace('StarLeader','SkyLeader').replace('STAR_LEADER','SKY_LEADER').replace('star_leader','sky_leader'),1)
    wr(p,s)
def lines(p,pat):return ''.join(l+'\n' for l in rd(p).split('\n') if re.search(pat,l))
def block(p,pat):return re.search(pat,rd(p),re.S)[0]
D='src/data/object_events/'
dup('include/constants/trainers.h',['    TRAINER_PIC_STAR_LEADER,\n']);dup('src/data/graphics/trainers.h',[lines('src/data/graphics/trainers.h',r'^const.*StarLeader'),block('src/data/graphics/trainers.h',r'    \[TRAINER_PIC_STAR_LEADER\] =.*?\n    \},\n')])
s=rd('include/constants/event_objects.h')
if 'SKY_LEADER' not in s:
    used={int(x,16) for x in re.findall(r'PAL_TAG_\w+\s+0x([0-9A-Fa-f]{4})',s)};tag=next(t for t in range(0x1A85,0x1B00) if t not in used)
    s=s.replace('    OBJ_EVENT_GFX_STAR_LEADER,\n','    OBJ_EVENT_GFX_STAR_LEADER,\n    OBJ_EVENT_GFX_SKY_LEADER,\n').replace('#define OBJ_EVENT_PAL_TAG_STAR_LEADER 0x1A89\n','#define OBJ_EVENT_PAL_TAG_STAR_LEADER 0x1A89\n#define OBJ_EVENT_PAL_TAG_SKY_LEADER 0x%X\n'%tag);assert s.count('SKY_LEADER')==2;wr('include/constants/event_objects.h',s)
dup(D+'object_event_graphics.h',[lines(D+'object_event_graphics.h','StarLeader')]);dup(D+'object_event_graphics_info.h',[block(D+'object_event_graphics_info.h',r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_StarLeader = \{.*?\n\};\n')]);dup(D+'object_event_pic_tables.h',[block(D+'object_event_pic_tables.h',r'static const struct SpriteFrameImage sPicTable_StarLeader\[\] = \{.*?\};\n')])
dup(D+'object_event_graphics_info_pointers.h',[lines(D+'object_event_graphics_info_pointers.h',r'^extern.*StarLeader'),lines(D+'object_event_graphics_info_pointers.h',r'\[OBJ_EVENT_GFX_STAR_LEADER')]);dup('src/event_object_movement.c',[lines('src/event_object_movement.c','STAR_LEADER')])
import subprocess;subprocess.run(['python3','/home/claude/w/flygym/lead.py'],check=True,stdout=subprocess.DEVNULL)
# ---- vars and flags
s=rd('include/constants/vars.h');s=s.replace('4 met the friend at the harp\n','4 met the friend at the harp, 5 beat the LEADER, 6 met the friend outside the GYM\n');wr('include/constants/vars.h',s)
FL=dict(MISSION_SKYGYM_ACTIVE='126_IRON',MISSION_SKYGYM_DONE='126_BIG_PEARL',SKYGYM_TM='124_CALCIUM',ITEM_SKYGYM='124_HEART_SCALE_2')
s=rd('include/constants/flags.h')
if 'FLAG_SKYGYM_TM' not in s:
    i=s.rindex('#endif');wr('include/constants/flags.h',s[:i]+'// The Flying Gym\n'+''.join(f'#define FLAG_{k:<24}FLAG_HIDDEN_ITEM_UNDERWATER_{v}\n' for k,v in FL.items())+'\n'+s[i:])
