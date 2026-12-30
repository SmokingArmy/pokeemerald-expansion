"""the sky: engine side. Everything about flying with the jet pack"""
import sys,json,re,os,pickle;sys.path[:0]=['/home/claude/w/sky','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
import art
ZE,ZI=(pickle.load(open(f'/home/claude/w/sky/{n}.pkl','rb')) for n in('edge','isl'))
picmap.write(ZE,'SkybreakEdge','skybreak_edge','LAYOUT_SKYBREAK_EDGE','InitTilesetAnim_SkybreakEdge')
picmap.write(ZI,'SkybreakIsles','skybreak_isles','LAYOUT_SKYBREAK_ISLES','InitTilesetAnim_SkybreakIsles')
q=np.array(ZI['FRZ'],np.uint8).reshape(-1,64);(q[:,0::2]|q[:,1::2]<<4).astype(np.uint8).tofile(R+'data/tilesets/primary/skybreak_isles/anim/fall.bin')
wr('src/data/sky_border.h','// Written by docs/build_scripts/sky: the open sky, 8x4 blocks that fit themselves\n'+''.join('static const u16 sSkyBorder_%s[32] = {%s};\n'%(n,', '.join('0x%X'%v for v in z['SK'])) for n,z in(('Edge',ZE),('Isles',ZI))))
s=rd('src/tileset_anims.c');s=re.sub(r'// The sky: .*?// end of the sky\n\n','',s,flags=re.S)
wr('src/tileset_anims.c',s.replace('void InitTilesetAnim_General(void)\n',f'''// The sky: a sea of clouds, 128x64 pixels, that drifts by one pixel at a time. It is too many
// pictures to store, so every step is worked out from the one in the tileset.
#define SKY_FIRST_TILE 1
#define SKY_WIDTH      16
#define SKY_HEIGHT     8
#define SKY_STEP       8 // frames per pixel

extern const u32 gTilesetTiles_SkybreakEdge[];
extern const u32 gTilesetTiles_SkybreakIsles[];
static const u16 sTilesetAnims_SkyFall[] = INCBIN_U16("data/tilesets/primary/skybreak_isles/anim/fall.bin");
static EWRAM_DATA u32 sSkyTiles[SKY_WIDTH * SKY_HEIGHT * TILE_SIZE_4BPP / sizeof(u32)] = {{0}};

static void DriftSky(const u32 *tiles, u32 pixels, u32 firstRow, u32 rows)
{{
    u32 shift = (pixels % 8) * 4, skip = pixels / 8;

    tiles += SKY_FIRST_TILE * 8;
    for (u32 row = firstRow; row < firstRow + rows; row++)
    {{
        const u32 *src = tiles + row * SKY_WIDTH * 8;
        u32 *dest = sSkyTiles + row * SKY_WIDTH * 8;

        for (u32 x = 0; x < SKY_WIDTH; x++)
        {{
            const u32 *a = src + ((x + skip) % SKY_WIDTH) * 8;
            const u32 *b = src + ((x + skip + 1) % SKY_WIDTH) * 8;

            for (u32 line = 0; line < 8; line++)
                *dest++ = shift == 0 ? a[line] : (a[line] >> shift) | (b[line] << (32 - shift));
        }}
    }}
}}

static void AnimateSky(const u32 *tiles, u16 timer)
{{
    u32 pixels = (timer / SKY_STEP) % (SKY_WIDTH * 8);

    switch (timer % SKY_STEP)
    {{
    case 0:
        DriftSky(tiles, pixels, 0, 3);
        break;
    case 1:
        DriftSky(tiles, pixels, 3, 3);
        break;
    case 2:
        DriftSky(tiles, pixels, 6, 2);
        break;
    case 3:
        AppendTilesetAnimToBuffer((const u16 *)sSkyTiles, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(SKY_FIRST_TILE)), sizeof(sSkyTiles));
        break;
    }}
}}

static void TilesetAnim_SkybreakEdge(u16 timer)
{{
    AnimateSky(gTilesetTiles_SkybreakEdge, timer);
}}

static void TilesetAnim_SkybreakIsles(u16 timer)
{{
    AnimateSky(gTilesetTiles_SkybreakIsles, timer);
    if (timer % 6 == 5)
        AppendTilesetAnimToBuffer(sTilesetAnims_SkyFall + (timer / 6) % 8 * 16 * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP({ZI['FB']})), 16 * TILE_SIZE_4BPP);
}}

void InitTilesetAnim_SkybreakEdge(void)
{{
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = 3072;
    sPrimaryTilesetAnimCallback = TilesetAnim_SkybreakEdge;
}}

void InitTilesetAnim_SkybreakIsles(void)
{{
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = 3072;
    sPrimaryTilesetAnimCallback = TilesetAnim_SkybreakIsles;
}}
// end of the sky

void InitTilesetAnim_General(void)
''',1))
ed('include/tileset_anims.h',('void InitTilesetAnim_Thalassa(void);','void InitTilesetAnim_Thalassa(void);\nvoid InitTilesetAnim_SkybreakEdge(void);\nvoid InitTilesetAnim_SkybreakIsles(void);'))
# ---- flags, vars
s=rd('include/constants/vars.h');s=re.sub(r'#define VAR_GIFT_UNUSED_7 .*','#define VAR_SKY_STATE                                    0x40E4 // Skybreak: 0 not yet, 1 called, 2 has the jet pack, 3 the four lamps burn and the storm is gone, 4 read the logbook',s);wr('include/constants/vars.h',s)
s=rd('src/event_data.c');wr('src/event_data.c',s.replace('    VarSet(VAR_GIFT_UNUSED_7, 0);\n',''))
FL=['SKY_LAMP_1','SKY_LAMP_2','SKY_LAMP_3','SKY_LAMP_4','JET_PACK','CALL_SKY','MISSION_SKY_ACTIVE','MISSION_SKY_DONE','ITEM_SKY_1','ITEM_SKY_2','ITEM_SKY_3','ITEM_SKY_4','HIDE_SKY_GUARD','SKY_FIRST_LOOK','SKY_GUARD_DONE','SKY_TIN_ITEM']
s=rd('include/constants/flags.h')
for i,n in enumerate(FL):h='0x%X'%(0x4B6+i);s=re.sub(r'FLAG_UNUSED_%s\b.*'%h,f'FLAG_{n}  {h} // Skybreak',s);assert f'FLAG_{n} ' in s,n
wr('include/constants/flags.h',s)
# ---- the sky itself
wr('include/sky_world.h','''#ifndef GUARD_SKY_WORLD_H
#define GUARD_SKY_WORLD_H

bool32 InSkyMap(void);
bool32 IsSkyStormUp(void);
bool32 IsSkyBlockedAt(s32 x, s32 y);
bool32 IsPlayerFacingOpenSky(void);
u16 GetSkyBorderBlock(s32 x, s32 y);
u16 GetJetPackGraphicsId(void);
const u8 *GetSkyInteractionScript(void);
bool32 TryCrossSkyEdge(void);

#endif // GUARD_SKY_WORLD_H
''')
wr('src/sky_world.c','''#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_player_avatar.h"
#include "fieldmap.h"
#include "metatile_behavior.h"
#include "script.h"
#include "sky_world.h"
#include "constants/event_objects.h"
#include "constants/flags.h"
#include "constants/layouts.h"
#include "constants/vars.h"

// Skybreak, where the jungle of the Verdant Expanse ends: islands over a sea of clouds.
// The jet pack uses the engine's surfing state. On these maps the sky takes the place of the water,
// so the hoverboard, fishing and Surf leave it alone.

#include "data/sky_border.h"

#define SKY_EDGE_SOUTH_ROW  29 // flying past this row leads out to the islands
#define SKY_ISLES_NORTH_ROW 1  // and back

extern const u8 Skybreak_EventScript_TakeOff[];
extern const u8 Skybreak_EventScript_CloudsBelow[];
extern const u8 Skybreak_EventScript_Storm[];
extern const u8 Skybreak_EventScript_ToIsles[];
extern const u8 Skybreak_EventScript_ToEdge[];

bool32 InSkyMap(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_EDGE || gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_ISLES;
}

// A ring of storm clouds closes off the island in the middle until its four lamps burn
bool32 IsSkyStormUp(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_ISLES && VarGet(VAR_SKY_STATE) < 3;
}

bool32 IsSkyBlockedAt(s32 x, s32 y)
{
    s32 dx = 2 * (x - MAP_OFFSET) - 65, dy = 2 * (y - MAP_OFFSET) - 66;

    return IsSkyStormUp() && dx * dx * 625 + dy * dy * 784 < 625 * 784;
}

// The clouds go on past the end of the map, and they have to fit
u16 GetSkyBorderBlock(s32 x, s32 y)
{
    const u16 *border = gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_EDGE ? sSkyBorder_Edge : sSkyBorder_Isles;

    return border[((x - MAP_OFFSET) & 7) + ((y - MAP_OFFSET) & 3) * 8] | MAPGRID_IMPASSABLE | (1 << MAPGRID_ELEVATION_SHIFT);
}

bool32 IsPlayerFacingOpenSky(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    s16 x = player->currentCoords.x, y = player->currentCoords.y;

    MoveCoords(player->facingDirection, &x, &y);
    return InSkyMap() && MetatileBehavior_IsSurfableWaterOrUnderwater(MapGridGetMetatileBehaviorAt(x, y))
        && GetCollisionAtCoords(player, x, y, player->facingDirection) == COLLISION_ELEVATION_MISMATCH;
}

u16 GetJetPackGraphicsId(void)
{
    return gPlayerAvatar.gender == FEMALE ? OBJ_EVENT_GFX_JET_PACK_FEMALE : OBJ_EVENT_GFX_JET_PACK_MALE;
}

const u8 *GetSkyInteractionScript(void)
{
    struct ObjectEvent *player = &gObjectEvents[gPlayerAvatar.objectEventId];
    s16 x = player->currentCoords.x, y = player->currentCoords.y;

    if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING))
    {
        MoveCoords(player->facingDirection, &x, &y);
        return IsSkyBlockedAt(x, y) ? Skybreak_EventScript_Storm : NULL;
    }
    if (!IsPlayerFacingOpenSky())
        return NULL;
    return FlagGet(FLAG_JET_PACK) ? Skybreak_EventScript_TakeOff : Skybreak_EventScript_CloudsBelow;
}

bool32 TryCrossSkyEdge(void)
{
    if (!TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING))
        return FALSE;
    if (gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_EDGE && gSaveBlock1Ptr->pos.y >= SKY_EDGE_SOUTH_ROW)
        ScriptContext_SetupScript(Skybreak_EventScript_ToIsles);
    else if (gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_ISLES && gSaveBlock1Ptr->pos.y <= SKY_ISLES_NORTH_ROW)
        ScriptContext_SetupScript(Skybreak_EventScript_ToEdge);
    else
        return FALSE;
    return TRUE;
}
''')
INC=('#include "global.h"\n','#include "global.h"\n#include "sky_world.h"\n')
ed('src/fieldmap.c',INC,('    const struct MapLayout *mapLayout = gMapHeader.mapLayout;\n\n    if (mapLayout->isFrlg)','    const struct MapLayout *mapLayout = gMapHeader.mapLayout;\n\n    if (InSkyMap())\n        return GetSkyBorderBlock(x, y);\n    if (mapLayout->isFrlg)'))
ed('src/field_player_avatar.c',INC,('    if (GetCollisionAtCoords(playerObjEvent, x, y, playerObjEvent->facingDirection) == COLLISION_ELEVATION_MISMATCH\n     && PlayerGetElevation()','    if (InSkyMap()) // that is not water\n        return FALSE;\n    if (GetCollisionAtCoords(playerObjEvent, x, y, playerObjEvent->facingDirection) == COLLISION_ELEVATION_MISMATCH\n     && PlayerGetElevation()'),
 ('    return ApplyPlayerOutfit(GetPlayerAvatarGraphicsIdByStateIdAndGender(state, gPlayerAvatar.gender));','    if (state == PLAYER_AVATAR_STATE_SURFING && InSkyMap())\n        return GetJetPackGraphicsId();\n    return ApplyPlayerOutfit(GetPlayerAvatarGraphicsIdByStateIdAndGender(state, gPlayerAvatar.gender));'),
 ('    graphicsId = RemovePlayerOutfit(graphicsId);\n','    if (graphicsId == OBJ_EVENT_GFX_JET_PACK_MALE || graphicsId == OBJ_EVENT_GFX_JET_PACK_FEMALE)\n        return PLAYER_AVATAR_FLAG_SURFING;\n    graphicsId = RemovePlayerOutfit(graphicsId);\n'),
 ('    u8 i;\n    u8 flags = gPlayerAvatar.flags;\n\n','    u8 i;\n    u8 flags = gPlayerAvatar.flags;\n\n    if ((flags & PLAYER_AVATAR_FLAG_SURFING) && InSkyMap())\n        return GetJetPackGraphicsId();\n'),
 ('    case OBJ_EVENT_GFX_NEXUS_CAPE_FEMALE_SURFING:\n','    case OBJ_EVENT_GFX_NEXUS_CAPE_FEMALE_SURFING:\n    case OBJ_EVENT_GFX_JET_PACK_FEMALE:\n'),
 ('    if (IsStreetCarAt(x, y))\n        return COLLISION_OBJECT_EVENT;','    if (IsStreetCarAt(x, y))\n        return COLLISION_OBJECT_EVENT;\n    if (IsSkyBlockedAt(x, y))\n        return COLLISION_IMPASSABLE;'))
ed('src/field_control_avatar.c',INC,('static const u8 *GetInteractedWaterScript(struct MapPosition *unused1, u8 metatileBehavior, enum Direction direction)\n{\n','static const u8 *GetInteractedWaterScript(struct MapPosition *unused1, u8 metatileBehavior, enum Direction direction)\n{\n    if (InSkyMap())\n        return GetSkyInteractionScript();\n'),
 ('    if (TryStartNexusCall())\n        return TRUE;','    if (TryCrossSkyEdge())\n        return TRUE;\n    if (TryStartNexusCall())\n        return TRUE;'))
s=rd('src/overworld.c')
if 'sky_world.h' not in s:
    s=s.replace(*INC,1);n=s.count('if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING))\n                newMusic');a=s.replace('else if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING))\n            music','else if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING) && !InSkyMap())\n            music').replace('if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING))\n                newMusic','if (TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING) && !InSkyMap())\n                newMusic');assert a.count('&& !InSkyMap()')==2;wr('src/overworld.c',a)
ed('src/field_effect.c',INC,('    if (!gHoverboardRide) // the riding music carries on\n    {','    if (InSkyMap()) // the jet pack\n    {\n        gHoverboardRide = FALSE;\n        Overworld_ClearSavedMusic();\n        Overworld_ChangeMusicToDefault();\n    }\n    else if (!gHoverboardRide) // the riding music carries on\n    {'),
 ('        if (HasHoverboard())\n        {\n            // No Pokemon needed','        if (InSkyMap())\n        {\n            PlaySE(SE_M_FLAMETHROWER);\n            task->tState += 2;\n            return;\n        }\n        if (HasHoverboard())\n        {\n            // No Pokemon needed'))
ed('src/field_effect_helpers.c',INC,('    spriteId = CreateSpriteAtEndUnchecked(gFieldEffectObjectTemplatePointers[FLDEFFOBJ_SURF_BLOB], ','    spriteId = CreateSpriteAtEndUnchecked(InSkyMap() ? &gFieldEffectObjectTemplate_JetFlame : gFieldEffectObjectTemplatePointers[FLDEFFOBJ_SURF_BLOB], '),
 ('extern const struct SpriteFrameImage gPicTable_HoverboardFemale[];','extern const struct SpriteFrameImage gPicTable_HoverboardFemale[];\nextern const struct SpriteTemplate gFieldEffectObjectTemplate_JetFlame;'),
 ("        // The hoverboard glows in the colour of the character riding it\n        if (","        // The hoverboard glows in the colour of the character riding it\n        if (InSkyMap())\n            sprite->oam.paletteNum = LoadObjectEventPalette(OBJ_EVENT_PAL_TAG_JET_FLAME);\n        else if ("))
ed('src/data/field_effects/field_effect_objects.h',('static const struct SpriteFrameImage sPicTable_Arrow[] = {','''// The flame of the jet pack: down, up, side
static const struct SpriteFrameImage sPicTable_JetFlame[] = {
    overworld_ascending_frames(gFieldEffectObjectPic_JetFlame, 8, 4),
};

#define JET_FLAME(name, first, flip)        \\
static const union AnimCmd name[] =         \\
{                                           \\
    ANIMCMD_FRAME(first, 3, .hFlip = flip),     \\
    ANIMCMD_FRAME(first + 1, 3, .hFlip = flip), \\
    ANIMCMD_FRAME(first + 2, 3, .hFlip = flip), \\
    ANIMCMD_FRAME(first + 1, 3, .hFlip = flip), \\
    ANIMCMD_JUMP(0),                        \\
};
JET_FLAME(sJetFlameAnim_FaceSouth, 0, FALSE)
JET_FLAME(sJetFlameAnim_FaceNorth, 3, FALSE)
JET_FLAME(sJetFlameAnim_FaceWest, 6, FALSE)
JET_FLAME(sJetFlameAnim_FaceEast, 6, TRUE)
#undef JET_FLAME

static const union AnimCmd *const sAnimTable_JetFlame[] =
{
    sJetFlameAnim_FaceSouth,
    sJetFlameAnim_FaceNorth,
    sJetFlameAnim_FaceWest,
    sJetFlameAnim_FaceEast,
};

const struct SpriteTemplate gFieldEffectObjectTemplate_JetFlame = {
    .tileTag = TAG_NONE,
    .paletteTag = OBJ_EVENT_PAL_TAG_JET_FLAME,
    .oam = &gObjectEventBaseOam_64x32,
    .anims = sAnimTable_JetFlame,
    .images = sPicTable_JetFlame,
    .callback = UpdateSurfBlobFieldEffect,
};

static const struct SpriteFrameImage sPicTable_Arrow[] = {'''))
D='src/data/object_events/'
P_='graphics/object_events/pics/people/multiverse_test/multiverse_%s_jet.png'
ed(D+'object_event_graphics.h',('const u32 gFieldEffectObjectPic_HoverboardFemale[]','const u32 gFieldEffectObjectPic_JetFlame[] = INCGFX_U32("graphics/field_effects/pics/jet_flame.png", ".4bpp", "-mwidth 8 -mheight 4");\nconst u16 gObjectEventPal_JetFlame[] = INCGFX_U16("graphics/field_effects/palettes/jet_flame.pal", ".gbapal");\nconst u32 gObjectEventPic_JetPackMale[] = INCGFX_U32("'+P_%'male'+'", ".4bpp", "-mwidth 4 -mheight 4");\nconst u32 gObjectEventPic_JetPackFemale[] = INCGFX_U32("'+P_%'female'+'", ".4bpp", "-mwidth 4 -mheight 4");\nconst u32 gFieldEffectObjectPic_HoverboardFemale[]'))
s=rd(D+'object_event_pic_tables.h')
if 'JetPack' not in s:
    m=re.search(r'static const struct SpriteFrameImage sPicTable_MultiverseBrendanSurfing\[\] = \{.*?\n\};\n',s,re.S)[0];wr(D+'object_event_pic_tables.h',s.replace(m,m+'\n'+''.join(re.sub(r'(4, 4, \d)\)',r'\1)',m.replace('MultiverseBrendanSurfing','JetPack'+g))+'\n' for g in('Male','Female')),1))
s=rd(D+'object_event_graphics_info.h')
if 'JetPack' not in s:
    for a,g in(('Brendan','Male'),('May','Female')):
        m=re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%sSurfing = \{.*?\n\};\n'%a,s,re.S)[0];n=m.replace(f'GraphicsInfo_{a}Surfing','GraphicsInfo_JetPack'+g);n=re.sub(r'\.images = \w+',f'.images = sPicTable_JetPack{g}',n);s=s.replace(m,m+'\n'+n,1)
    wr(D+'object_event_graphics_info.h',s)
ed(D+'object_event_graphics_info_pointers.h',('extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KantoRed;','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KantoRed;\nextern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_JetPackMale;\nextern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_JetPackFemale;'),
 ('    [OBJ_EVENT_GFX_KANTO_RED] = ','    [OBJ_EVENT_GFX_JET_PACK_MALE] =          &gObjectEventGraphicsInfo_JetPackMale,\n    [OBJ_EVENT_GFX_JET_PACK_FEMALE] =        &gObjectEventGraphicsInfo_JetPackFemale,\n    [OBJ_EVENT_GFX_KANTO_RED] = '))
ed('include/constants/event_objects.h',('    OBJ_EVENT_GFX_BLUE_FLOWER,\n','    OBJ_EVENT_GFX_BLUE_FLOWER,\n    OBJ_EVENT_GFX_JET_PACK_MALE,\n    OBJ_EVENT_GFX_JET_PACK_FEMALE,\n'),('#define OBJ_EVENT_PAL_TAG_BLUE_FLOWER 0x1AAD\n','#define OBJ_EVENT_PAL_TAG_BLUE_FLOWER 0x1AAD\n#define OBJ_EVENT_PAL_TAG_JET_FLAME 0x1AAE\n'))
ed('src/event_object_movement.c',('    {gObjectEventPal_BlueFlower, OBJ_EVENT_PAL_TAG_BLUE_FLOWER},\n','    {gObjectEventPal_BlueFlower, OBJ_EVENT_PAL_TAG_BLUE_FLOWER},\n    {gObjectEventPal_JetFlame, OBJ_EVENT_PAL_TAG_JET_FLAME},\n'))
# ---- the storm around the middle island
i=[(32.5+12.2*np.cos(t),33+10.6*np.sin(t)) for t in np.linspace(0,2*np.pi,19)[:-1]]+[(32.5+10.4*np.cos(t),33.2+9.0*np.sin(t)) for t in np.linspace(0,2*np.pi,15)[:-1]+.2];i=sorted(i,key=lambda q:-q[1])
ed('src/multiverse_ambient.c',INC,('void UpdateMapAmbience(void)\n{','''// ---------------------------------------------------------------- the storm over Skybreak

#define TAG_STORM 0x5332
#define STORM_PICTURE 64 // tiles
#define sWhich data[0]
#define sFlash data[1]

static const u32 sStorm_Gfx[] = INCGFX_U32("graphics/object_events/pics/misc/storm_cloud.png", ".4bpp", "-mwidth 8 -mheight 8");
static const u16 sStorm_Pal[] = INCGFX_U16("graphics/object_events/palettes/storm_cloud.pal", ".gbapal");
static const struct OamData sOam_Storm = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
// A ring of clouds, in pixels from the corner of the map
static const s16 sStormSpots[][2] =
{
'''+''.join('    {%d, %d},\n'%(round(x*16),round(y*16)) for x,y in i)+'''};

static EWRAM_DATA u32 sStormsShown = 0;
static EWRAM_DATA u16 sStormBreaking = 0;

static void SpriteCB_Storm(struct Sprite *sprite)
{
    u32 which = sprite->sWhich;
    s32 x, y, dx = sStormSpots[which][0] - 520, dy = sStormSpots[which][1] - 528;

    sprite->x2 = Sin((sAmbientClockLong / 2 + which * 40) & 0xFF, 3);
    sprite->y2 = Cos((sAmbientClockLong / 2 + which * 56) & 0xFF, 2);
    if (sStormBreaking != 0) // blown away from the island, faster and faster
    {
        s32 way = sStormBreaking * sStormBreaking / 24;

        sprite->x2 += dx * way / 200;
        sprite->y2 += dy * way / 200;
    }
    if (sprite->sFlash != 0)
        sprite->sFlash--;
    sprite->oam.tileNum = sprite->sBase + (sprite->sFlash % 12 > 5 ? STORM_PICTURE : 0);
    x = ScreenX(sprite);
    y = ScreenY(sprite);
    if (x < -48 || x > DISPLAY_WIDTH + 48 || y < -48 || y > DISPLAY_HEIGHT + 48)
    {
        sStormsShown &= ~(1u << which);
        DestroySprite(sprite);
    }
}

static void UpdateStorm(void)
{
    s16 originX, originY;
    u32 palette;

    if (sStormBreaking != 0 && sStormBreaking < 200)
        sStormBreaking++;
    if (CountSprites(SpriteCB_Storm) == 0)
        sStormsShown = 0;
    if (!IsSkyStormUp() || sStormBreaking != 0)
        return;
    palette = LoadPal(sStorm_Pal, TAG_STORM);
    if (palette == 0xFF || !LoadGfx(sStorm_Gfx, sizeof(sStorm_Gfx), TAG_STORM))
        return;
    SetSpritePosToMapCoords(gSaveBlock1Ptr->pos.x, gSaveBlock1Ptr->pos.y, &originX, &originY);
    for (u32 i = 0; i < ARRAY_COUNT(sStormSpots); i++)
    {
        s32 x = originX + sStormSpots[i][0] - (gSaveBlock1Ptr->pos.x - MAP_OFFSET) * 16 + gSpriteCoordOffsetX;
        s32 y = originY + sStormSpots[i][1] - (gSaveBlock1Ptr->pos.y - MAP_OFFSET) * 16 + gSpriteCoordOffsetY;

        if ((sStormsShown & (1u << i)) || x < -44 || x > DISPLAY_WIDTH + 44 || y < -44 || y > DISPLAY_HEIGHT + 44)
            continue;
        struct Sprite *sprite = CreateAmbientSprite(&sOam_Storm, TAG_STORM, palette, SpriteCB_Storm, x, y, 20 + i);
        if (sprite == NULL)
            return;
        sprite->sWhich = i;
        sStormsShown |= 1u << i;
    }
    if (Random() % 90 == 0)
    {
        u32 which = Random() % ARRAY_COUNT(sStormSpots);

        for (u32 i = 0; i < MAX_SPRITES; i++)
        {
            if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Storm && gSprites[i].sWhich == which)
                gSprites[i].sFlash = 23;
        }
    }
}

// Special: the lamps burn, the wind turns
void SkyStormBreak(void)
{
    sStormBreaking = 1;
}

#undef sWhich
#undef sFlash

void UpdateMapAmbience(void)
{'''),
 ('    sAmbientClock++;\n','    sAmbientClock++;\n    if (gMapHeader.mapLayoutId == LAYOUT_SKYBREAK_ISLES)\n    {\n        sAmbientClockLong++;\n        UpdateStorm();\n    }\n    else\n    {\n        sStormBreaking = 0;\n    }\n'))
s=rd('data/specials.inc')
if 'SkyStormBreak' not in s:wr('data/specials.inc',s.replace('	def_special PortalFlash\n','	def_special PortalFlash\n	def_special SkyStormBreak\n'))
# ---- a name for the place, the battle background, the call
f=R+'src/data/region_map/region_map_sections.json';j=json.load(open(f))
if not any(e['id']=='MAPSEC_SKYBREAK' for e in j['map_sections']):j['map_sections'].append(dict(id='MAPSEC_SKYBREAK',name='SKYBREAK ISLES'));json.dump(j,open(f,'w'),indent=2,ensure_ascii=False)
s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_THALASSA\] =.*?\n    \},\n',s,re.S)[0]
if 'ENVIRONMENT_SKY_ISLES' not in s:
    t=m.replace('ENVIRONMENT_THALASSA]','ENVIRONMENT_SKY_ISLES]').replace('(Thalassa)','(SkyIsles)').replace('Palette_Thalassa','Palette_SkyIsles').replace('_("Sunken City")','_("Open Sky")').replace('TYPE_WATER','TYPE_FLYING');t=re.sub(r'naturePower = \w+','naturePower = MOVE_AIR_SLASH',t);wr('src/data/battle_environment.h',s.replace(m,m+'\n'+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if '_Thalassa[' in l);assert b in s,f;wr(f,s.replace(b,b+'\n'+b.replace('_Thalassa[','_SkyIsles[').replace('/thalassa/','/sky_isles/')))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_THALASSA,\n','    BATTLE_ENVIRONMENT_THALASSA,\n    BATTLE_ENVIRONMENT_SKY_ISLES,\n'))
ed('src/battle_setup.c',INC,('    if (gMapHeader.mapLayoutId == LAYOUT_DRESCO_CITY_GYM)','    if (InSkyMap())\n        return BATTLE_ENVIRONMENT_SKY_ISLES;\n    if (gMapHeader.mapLayoutId == LAYOUT_DRESCO_CITY_GYM)'))
