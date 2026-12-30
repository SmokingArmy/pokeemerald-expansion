"""The lake village, engine side: rain, radio search, colours of battles, people, two songs"""
import sys,re,os,json;sys.path[:0]=['/home/claude/w/silver']
from build import *
import folk as PP
from coast_helpers import ed,R
from PIL import Image
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def jasc(p,c):open(R+p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in t) for t in (list(c)+[(0,0,0)]*16)[:16]))
def save(a,pal,p):i=Image.fromarray(np.asarray(a).astype(np.uint8),'P');i.putpalette([int(v) for c in (list(pal)+[(0,0,0)]*16)[:16] for v in c]);i.save(R+p,bits=4)
# ---- maps
LK,ZL=lake();pc=BM.center();ph=BM.oldman();ZC,ZH=make(pc),make(ph);LK2=LK
picmap.write(ZL,'SilverLake','silver_lake','LAYOUT_SILVER_LAKE','InitTilesetAnim_SilverLake');np.array([int(ZL['g'][0,0])]*4).astype('<u2').tofile(R+'data/layouts/SilverLake/border.bin')
picmap.write(ZC,'SilverCenter','silver_center','LAYOUT_SILVER_CENTER');picmap.write(ZH,'SilverHut','silver_hut','LAYOUT_SILVER_HUT')
def bins(F,n):q=np.array(F,np.uint8).reshape(-1,64);(q[:,0::2]|q[:,1::2]<<4).astype(np.uint8).tofile(R+'data/tilesets/primary/silver_lake/anim/'+n)
bins(ZL['runs'][0],'rain.bin');bins(ZL['calm'],'calm.bin')
s=rd('src/tileset_anims.c');s=re.sub(r'// The lake village: .*?// end of the lake village\n\n','',s,flags=re.S)
wr('src/tileset_anims.c',s.replace('void InitTilesetAnim_General(void)\n',f'''// The lake village: drops on the water, and small waves once the rain is over
static const u16 sTilesetAnims_SilverRain[] = INCBIN_U16("data/tilesets/primary/silver_lake/anim/rain.bin");
static const u16 sTilesetAnims_SilverCalm[] = INCBIN_U16("data/tilesets/primary/silver_lake/anim/calm.bin");

static void TilesetAnim_SilverLake(u16 timer)
{{
    if (timer % 8 == 0)
        AppendTilesetAnimToBuffer((IsSilverRain() ? sTilesetAnims_SilverRain : sTilesetAnims_SilverCalm) + (timer / 8) % 8 * 16 * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP({ZL['base'][0]})), 16 * TILE_SIZE_4BPP);
}}

void InitTilesetAnim_SilverLake(void)
{{
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = 64;
    sPrimaryTilesetAnimCallback = TilesetAnim_SilverLake;
}}
// end of the lake village

void InitTilesetAnim_General(void)
''',1))
ed('src/tileset_anims.c',('#include "global.h"\n','#include "global.h"\n#include "silver_world.h"\n'))
ed('include/tileset_anims.h',('void InitTilesetAnim_Thalassa(void);','void InitTilesetAnim_Thalassa(void);\nvoid InitTilesetAnim_SilverLake(void);'))
# ---- vars, flags
s=rd('include/constants/vars.h');s=re.sub(r'#define VAR_ROUTE134_STATE( +)(0x\w+).*',r'#define VAR_SILVER_STATE                                 \2 // Third jump, the lake village: 0 not yet, 1 called, 2 falls, 3 awake there, 4 has the radio, 5 the masts are off, 6 the rain is over, 7 on the way home, 8 back; 9 the ring is dialling',s);assert 'VAR_SILVER_STATE' in s;wr('include/constants/vars.h',s)
FL=['SILVER_MAST_1','SILVER_MAST_2','SILVER_MAST_3','HIDE_SILVER_GYARADOS','CALL_SILVER','MISSION_SILVER_ACTIVE','MISSION_SILVER_DONE','SILVER_ADDRESS','ITEM_SILVER_1','ITEM_SILVER_2','HIDE_SILVER_CAPE','HIDE_SILVER_GRUNTS','SILVER_SCARF']
s=rd('include/constants/flags.h')
for i,n in enumerate(FL):h='0x%X'%(0x4DB+i);s,c=re.subn(r'FLAG_UNUSED_%s\b.*'%h,f'FLAG_{n}  {h} // Lake village',s);assert c==1,(n,h)
wr('include/constants/flags.h',s)
# ---- people
os.makedirs(R+'graphics/object_events/pics/people/silver',exist_ok=True);os.makedirs(R+'graphics/object_events/palettes/silver',exist_ok=True)
TH=[]
for n,(a,p) in PP.sheets().items():TH.append((n,16));save(a,p,f'graphics/object_events/pics/people/silver/{n}.png');jasc(f'graphics/object_events/palettes/silver/{n}.pal',p)
for n,a,p in(('mast',PP.mast,PP.MP),('rope',PP.rope,PP.RP)):TH.append((n,16));save(np.hstack([a]*9),p,f'graphics/object_events/pics/people/silver/{n}.png');jasc(f'graphics/object_events/palettes/silver/{n}.pal',p)
a,p=PP.gyarados();fr=[a[:,k*32:k*32+32] for k in range(6)];q=[fr[0],fr[2],fr[4],fr[0],fr[1],fr[2],fr[3],fr[4],fr[5]];TH.append(('gyarados',32));save(np.hstack(q),p,'graphics/object_events/pics/people/silver/gyarados.png');jasc('graphics/object_events/palettes/silver/gyarados.pal',p)
H='include/constants/event_objects.h';OB='src/data/object_events/object_event_';s=rd(H)
CP=lambda n:n.capitalize()
if 'SILVER_FISHER' not in s:
    s=s.replace('    NUM_OBJ_EVENT_GFX,\n',''.join(f'    OBJ_EVENT_GFX_SILVER_{n.upper()},\n' for n,_ in TH)+'    NUM_OBJ_EVENT_GFX,\n',1)
    s=s.replace('#define OBJ_EVENT_PAL_TAG_BOTTLE 0x1AAF\n','#define OBJ_EVENT_PAL_TAG_BOTTLE 0x1AAF\n'+''.join(f'#define OBJ_EVENT_PAL_TAG_SILVER_{n.upper()} {0x1AB0+i:#x}\n' for i,(n,_) in enumerate(TH)));wr(H,s)
    def after(f,mark,t):s=rd(f);assert mark in s,(f,mark);wr(f,s.replace(mark,mark+t,1))
    after(OB+'graphics.h',re.search(r'const u16 gObjectEventPal_KantoRed.*\n',rd(OB+'graphics.h'))[0],''.join(f'const u32 gObjectEventPic_Silver{CP(n)}[] = INCGFX_U32("graphics/object_events/pics/people/silver/{n}.png", ".4bpp", "-mwidth {z//8} -mheight {z//8}");\nconst u16 gObjectEventPal_Silver{CP(n)}[] = INCGFX_U16("graphics/object_events/palettes/silver/{n}.pal", ".gbapal");\n' for n,z in TH))
    after(OB+'pic_tables.h',re.search(r'static const struct SpriteFrameImage sPicTable_KantoRed\[\] = \{\n.*\n\};\n',rd(OB+'pic_tables.h'))[0],''.join(f'static const struct SpriteFrameImage sPicTable_Silver{CP(n)}[] = {{\n    overworld_ascending_frames(gObjectEventPic_Silver{CP(n)}, {z//8}, {z//8}),\n}};\n' for n,z in TH))
    g=rd(OB+'graphics_info.h')
    def inf(n,z):
        src=re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s = \{.*?\n\};\n'%('KantoRed' if z==32 else 'BlueBoy'),g,re.S)[0]
        o=src.replace('_KantoRed',f'_Silver{CP(n)}').replace('_BlueBoy',f'_Silver{CP(n)}').replace('PAL_TAG_KANTO_RED','PAL_TAG_SILVER_'+n.upper()).replace('PAL_TAG_BLUE_BOY','PAL_TAG_SILVER_'+n.upper())
        return o.replace('.inanimate = FALSE','.inanimate = TRUE') if n in('mast','rope') else o
    k=re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KantoRed = \{.*?\n\};\n',g,re.S)[0];after(OB+'graphics_info.h',k,''.join(inf(n,z) for n,z in TH))
    after(OB+'graphics_info_pointers.h','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KantoRed;\n',''.join(f'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Silver{CP(n)};\n' for n,_ in TH))
    m=re.search(r'    \[OBJ_EVENT_GFX_KANTO_RED\].*\n',rd(OB+'graphics_info_pointers.h'))[0];after(OB+'graphics_info_pointers.h',m,''.join(f'    [OBJ_EVENT_GFX_SILVER_{n.upper()}] = &gObjectEventGraphicsInfo_Silver{CP(n)},\n' for n,_ in TH))
    m=re.search(r'    \{gObjectEventPal_KantoRed, .*\n',rd('src/event_object_movement.c'))[0];after('src/event_object_movement.c',m,''.join(f'    {{gObjectEventPal_Silver{CP(n)}, OBJ_EVENT_PAL_TAG_SILVER_{n.upper()}}},\n' for n,_ in TH))
# ---- small pictures: a drop, its splash, the radio with its bars
DP=[(0,255,0),(248,248,248),(120,168,248),(24,16,24),(248,216,72),(248,72,72)]
a=np.zeros((8,16),int)
for i in range(8):a[i,6-i//2]=1 if i<5 else 2
a[5,10]=1;a[5,13]=1;a[6,11:13]=2;a[4,9]=2;a[4,14]=2
save(a,DP,'graphics/field_effects/pics/ambient/old_rain.png');jasc('graphics/field_effects/pics/ambient/old_rain.pal',DP)
W_=np.zeros((16,80),int)
for k in range(5):
    b=W_[:,k*16:k*16+16];b[1:14,1:15]=3;b[2:13,2:14]=1;b[14,7:9]=3;b[13,6:10]=3
    b[4:12,4]=3;b[4,3:6]=3;b[5,3]=0+3;b[5,5]=3
    for j in range(4):
        h=2+j*2;x=6+j*2
        b[12-h:12,x]=(5 if k==4 else 4) if j<k else 2
        b[12-h:12,x+1]=1
save(W_,DP,'graphics/field_effects/pics/ambient/old_radio.png')
wr('include/silver_world.h','''#ifndef GUARD_SILVER_WORLD_H
#define GUARD_SILVER_WORLD_H

bool32 InSilverWorld(void);
bool32 InOldWorld(void);
bool32 IsSilverRain(void);
void SilverWorld_SetLight(void);
u32 GetSilverSignal(void);
bool32 TryFindSilverMast(void);
const u16 *SilverWorld_FourColors(const u16 *palette, u16 *buffer);

#endif // GUARD_SILVER_WORLD_H
''')
MASTS=[(4,12),(22,1),(36,14)]
wr('src/silver_world.c','''#include "global.h"
#include "blue_world.h"
#include "event_data.h"
#include "fieldmap.h"
#include "overworld.h"
#include "palette.h"
#include "script.h"
#include "silver_world.h"
#include "task.h"
#include "constants/flags.h"
#include "constants/layouts.h"
#include "constants/map_groups.h"
#include "constants/rgb.h"
#include "constants/vars.h"

// The lake village: a world drawn in the colours of the second handheld, four to a tile.
// It rains there until the red GYARADOS is calm. Then the light comes back.

#define SILVER_CALM 6 // VAR_SILVER_STATE
#define FULL_LIGHT  32

extern const u8 SLake_Mast1[];
extern const u8 SLake_Mast2[];
extern const u8 SLake_Mast3[];

static const struct {u16 flag; u8 x, y; const u8 *script;} sMasts[] =
{
'''+''.join(f'    {{FLAG_SILVER_MAST_{i+1}, {x}, {y}, SLake_Mast{i+1}}},\n' for i,(x,y) in enumerate(MASTS))+'''};

static EWRAM_DATA u8 sLight = 0; // while the clouds open: 1 to FULL_LIGHT

bool32 InSilverWorld(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_SILVER_LAKE);
}

// Worlds that are older than the player's own: no phone, no way to fly home, plain text boxes
bool32 InOldWorld(void)
{
    return InBlueWorld() || InSilverWorld();
}

bool32 IsSilverRain(void)
{
    return gMapHeader.mapLayoutId == LAYOUT_SILVER_LAKE && VarGet(VAR_SILVER_STATE) < SILVER_CALM && sLight == 0;
}

// Rain takes away red first and blue last
void SilverWorld_SetLight(void)
{
    static const u8 sRainLight[] = {180, 195, 235}; // of 256
    const struct MapLayout *layout = gMapHeader.mapLayout;
    u32 light;

    if (gMapHeader.mapLayoutId != LAYOUT_SILVER_LAKE)
        return;
    light = sLight != 0 ? sLight : VarGet(VAR_SILVER_STATE) < SILVER_CALM ? 0 : FULL_LIGHT;
    if (light == FULL_LIGHT && sLight == 0)
        return;
    for (u32 pal = 0; pal < 13; pal++)
    {
        const u16 *src = pal < NUM_PALS_IN_PRIMARY ? layout->primaryTileset->palettes[pal] : layout->secondaryTileset->palettes[pal];

        for (u32 i = 1; i < 16; i++)
        {
            u32 r = GET_R(src[i]) * (sRainLight[0] + (256 - sRainLight[0]) * light / FULL_LIGHT) / 256;
            u32 g = GET_G(src[i]) * (sRainLight[1] + (256 - sRainLight[1]) * light / FULL_LIGHT) / 256;
            u32 b = GET_B(src[i]) * (sRainLight[2] + (256 - sRainLight[2]) * light / FULL_LIGHT) / 256;

            gPlttBufferUnfaded[BG_PLTT_ID(pal) + i] = RGB(r, g, b);
            if (sLight != 0)
                gPlttBufferFaded[BG_PLTT_ID(pal) + i] = RGB(r, g, b);
        }
    }
}

static void Task_CloudsOpen(u8 taskId)
{
    if (++gTasks[taskId].data[0] % 4 != 0)
        return;
    sLight++;
    SilverWorld_SetLight();
    if (sLight >= FULL_LIGHT)
    {
        sLight = 0;
        DestroyTask(taskId);
        ScriptContext_Enable();
    }
}

// Special with waitstate. The script sets VAR_SILVER_STATE first.
void SilverCloudsOpen(void)
{
    sLight = 1;
    CreateTask(Task_CloudsOpen, 10);
}

// How loud the radio hums: 0 far away, 4 on top of the nearest mast that is still sending
u32 GetSilverSignal(void)
{
    u32 best = 0xFF;

    if (gMapHeader.mapLayoutId != LAYOUT_SILVER_LAKE || VarGet(VAR_SILVER_STATE) != 4)
        return 0xFF;
    for (u32 i = 0; i < ARRAY_COUNT(sMasts); i++)
    {
        s32 dx = abs(sMasts[i].x - gSaveBlock1Ptr->pos.x), dy = abs(sMasts[i].y - gSaveBlock1Ptr->pos.y);
        u32 distance = max(dx, dy) + min(dx, dy) / 2;

        if (!FlagGet(sMasts[i].flag) && distance < best)
            best = distance;
    }
    return best <= 3 ? 4 : best <= 7 ? 3 : best <= 12 ? 2 : best <= 18 ? 1 : 0;
}

bool32 TryFindSilverMast(void)
{
    if (gMapHeader.mapLayoutId != LAYOUT_SILVER_LAKE || VarGet(VAR_SILVER_STATE) != 4)
        return FALSE;
    for (u32 i = 0; i < ARRAY_COUNT(sMasts); i++)
    {
        s32 dx = abs(sMasts[i].x - gSaveBlock1Ptr->pos.x), dy = abs(sMasts[i].y - gSaveBlock1Ptr->pos.y);

        if (!FlagGet(sMasts[i].flag) && dx + dy == 1)
        {
            ScriptContext_SetupScript(sMasts[i].script);
            return TRUE;
        }
    }
    return FALSE;
}

// Pokemon of that world: white, black and two colours between them
const u16 *SilverWorld_FourColors(const u16 *palette, u16 *buffer)
{
    u32 sum[2][4] = {0}, light[16];
    u16 middle[2];

    for (u32 i = 0; i < 16; i++)
    {
        light[i] = (GET_R(palette[i]) * 77 + GET_G(palette[i]) * 151 + GET_B(palette[i]) * 28) / 256;
        if (i != 0 && light[i] >= 5 && light[i] < 26)
        {
            u32 k = light[i] >= 14 ? 0 : 1;

            sum[k][0] += GET_R(palette[i]);
            sum[k][1] += GET_G(palette[i]);
            sum[k][2] += GET_B(palette[i]);
            sum[k][3]++;
        }
    }
    for (u32 k = 0; k < 2; k++)
        middle[k] = sum[k][3] == 0 ? (k == 0 ? RGB(22, 22, 22) : RGB(10, 10, 11)) : RGB(sum[k][0] / sum[k][3], sum[k][1] / sum[k][3], sum[k][2] / sum[k][3]);
    for (u32 i = 0; i < 16; i++)
        buffer[i] = light[i] >= 26 ? RGB(31, 31, 31) : light[i] >= 14 ? middle[0] : light[i] >= 5 ? middle[1] : RGB(3, 2, 3);
    return buffer;
}
''')
# ---- the hooks of the four-shade world now ask for both
B_='src/blue_world.c';I_=('#include "blue_world.h"\n','#include "blue_world.h"\n#include "silver_world.h"\n')
ed(B_,I_,('    if (!enemy || !InBlueWorld())\n        return palette;','    if (enemy && InSilverWorld())\n        return SilverWorld_FourColors(palette, buffer);\n    if (!enemy || !InBlueWorld())\n        return palette;'),
 ('    if (InBlueWorld())\n        FillPalette(sShades[0]','    if (InSilverWorld())\n        FillPalette(RGB_WHITE, BG_PLTT_ID(2), 3 * PLTT_SIZE_4BPP);\n    if (InBlueWorld())\n        FillPalette(sShades[0]'),
 ('    return InBlueWorld() && !gMain.inBattle','    return InOldWorld() && !gMain.inBattle'),
 ('static bool32 InTheField(void)','// Paper, ink and the soft shadow of the letters, like sBox_Pal\nstatic const u16 sSilverBox_Pal[16] =\n{\n    RGB(0, 31, 0), RGB(31, 31, 31), RGB(3, 2, 3), RGB(24, 23, 22), RGB(13, 12, 13), RGB(3, 2, 3), RGB(24, 23, 22), RGB(31, 31, 31), RGB(13, 12, 13),\n    RGB(3, 2, 3), RGB(3, 2, 3), RGB(3, 2, 3), RGB(3, 2, 3), RGB(3, 2, 3), RGB(3, 2, 3), RGB(3, 2, 3),\n};\n\nstatic bool32 InTheField(void)'))
s=rd(B_).replace('    LoadPalette(sBox_Pal, paletteOffset','    LoadPalette(InSilverWorld() ? sSilverBox_Pal : sBox_Pal, paletteOffset');wr(B_,s)
for f in('src/nexus_dialogue.c','src/nexus_calls.c','src/field_effect.c','src/overworld.c'):s=rd(f);s=s.replace('InBlueWorld()','InOldWorld()');s=s if 'silver_world.h' in s else s.replace('#include "blue_world.h"\n','#include "blue_world.h"\n#include "silver_world.h"\n',1);assert 'silver_world.h' in s,f;wr(f,s)
ed('src/fieldmap.c',('#include "sky_world.h"\n','#include "sky_world.h"\n#include "silver_world.h"\n'),('        LoadSecondaryTilesetPalette(mapLayout, FALSE);\n    }\n}\n\nbool32 AreCoordsInsideMap','        LoadSecondaryTilesetPalette(mapLayout, FALSE);\n        SilverWorld_SetLight();\n    }\n}\n\nbool32 AreCoordsInsideMap'))
ed('src/field_control_avatar.c',('#include "jet_pads.h"\n','#include "jet_pads.h"\n#include "silver_world.h"\n'),('    if (TryStartJetPadScript())\n        return TRUE;\n','    if (TryStartJetPadScript())\n        return TRUE;\n    if (TryFindSilverMast())\n        return TRUE;\n'))
s=rd('data/specials.inc')
if 'SilverCloudsOpen' not in s:wr('data/specials.inc',s.replace('	def_special SkyStormBreak\n','	def_special SkyStormBreak\n	def_special SilverCloudsOpen, waitstate=1\n'))
ed('src/multiverse_ambient.c',('#include "quest_signs.h"\n','#include "quest_signs.h"\n#include "silver_world.h"\n'),('void UpdateMapAmbience(void)\n{','''// ---------------------------------------------------------------- the lake village

#define TAG_OLD_RAIN  0x5342
#define TAG_OLD_RADIO 0x5343
#define OLD_DROPS 30

static const u32 sOldRain_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/old_rain.png", ".4bpp");
static const u32 sOldRadio_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/old_radio.png", ".4bpp", "-mwidth 2 -mheight 2");
static const u16 sOldRain_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/old_rain.pal", ".gbapal");
static const struct OamData sOam_OldDrop = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 1};
static const struct OamData sOam_OldRadio = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 0};

// data[0]: frames until it lands, below 0 a splash
static void SpriteCB_OldDrop(struct Sprite *sprite)
{
    if (--sprite->data[0] > 0)
    {
        sprite->y += 7;
        sprite->x -= 3;
        return;
    }
    sprite->oam.tileNum = sprite->sBase + 1;
    if (sprite->data[0] < -5)
        DestroySprite(sprite);
}

// data[0]: signal shown, data[1]: beep clock
static void SpriteCB_OldRadio(struct Sprite *sprite)
{
    static const u8 sBeeps[] = {100, 70, 44, 26, 13};
    struct Sprite *player = &gSprites[gPlayerAvatar.spriteId];
    u32 signal = GetSilverSignal();

    if (signal > 4)
    {
        DestroySprite(sprite);
        return;
    }
    sprite->invisible = ArePlayerFieldControlsLocked();
    sprite->x = player->x + player->x2 + 14;
    sprite->y = player->y + player->y2 - 18;
    sprite->oam.tileNum = sprite->sBase + signal * 4;
    if (!sprite->invisible && ++sprite->data[1] >= sBeeps[signal])
    {
        sprite->data[1] = 0;
        if (signal != 0)
            PlaySE(SE_CLICK);
    }
}

static void UpdateLakeVillage(void)
{
    u32 palette;

    if (!IsSilverRain())
        return;
    palette = LoadPal(sOldRain_Pal, TAG_OLD_RAIN);
    if (palette == 0xFF)
        return;
    if (LoadGfx(sOldRain_Gfx, sizeof(sOldRain_Gfx), TAG_OLD_RAIN) && HasRoom(1, 0) && CountSprites(SpriteCB_OldDrop) < OLD_DROPS)
    {
        struct Sprite *drop = CreateAmbientSprite(&sOam_OldDrop, TAG_OLD_RAIN, palette, SpriteCB_OldDrop, Random() % (DISPLAY_WIDTH + 40), Random() % 100 - 20, 0);

        if (drop != NULL)
            drop->data[0] = 5 + Random() % 9;
    }
    if (GetSilverSignal() <= 4 && LoadGfx(sOldRadio_Gfx, sizeof(sOldRadio_Gfx), TAG_OLD_RADIO) && CountSprites(SpriteCB_OldRadio) == 0)
        CreateAmbientSprite(&sOam_OldRadio, TAG_OLD_RADIO, palette, SpriteCB_OldRadio, 120, 60, 0);
}

void UpdateMapAmbience(void)
{'''),('        UpdateQuestSigns();\n','        UpdateQuestSigns();\n    if (gMapHeader.mapLayoutId == LAYOUT_SILVER_LAKE)\n        UpdateLakeVillage();\n'))
# ---- two songs for two pulses, a wave and a hiss
src=open('/home/claude/w/blue/engine.py').read();ns={};exec('import re\n'+src[src.index("NN={n:i"):src.index("E=12\nA1=")],ns);track,seq=ns['track'],ns['seq'];Y=12
A='D4 A4 D5 D#5 D5 A4 G4 A4 '*2+'C4 G4 C5 D5 C5 G4 D#4 G4 '*2+'A#3 F4 A#4 D5 A#4 F4 D4 F4 '*2+'A3 E4 A4 A#4 A4 E4 D#4 E4 '*2
rl=seq('D5:2 C5:1 A4:1 G4:1 A4:3 C5:2 D5:1 D#5:1 D5:4 F5:1.5 D#5:.5 D5:1 C5:1 A#4:2 D5:2 A4:3 A#4:.5 A4:.5 G4:1 A4:3 '+'G5:2 F5:1 D5:1 C5:1 D5:3 D#5:1 D5:1 C5:1 A4:1 G4:4 A#4:1 C5:1 D5:1 F5:1 D#5:2 D5:2 A4:6 -:2 ',24)
ra=seq(A*2,Y);rb=seq('D2:3 D2:1 D2:3 A2:1 C2:3 C2:1 C2:3 G2:1 A#1:3 A#1:1 A#1:3 F2:1 A1:3 A1:1 A1:2 C2:2 '*2,24)
B='D4 F#4 A4 D5 A4 F#4 A4 F#4 G3 D4 G4 B4 G4 D4 G4 D4 A3 E4 A4 C#5 A4 E4 A4 E4 D4 F#4 A4 D5 A4 F#4 A4 F#4 '
sl=seq('A5:1 F#5:1 D5:1 E5:1 F#5:3 D5:1 B4:1 D5:1 G5:1.5 F#5:.5 E5:4 C#5:1 E5:1 A5:1 G5:1 F#5:2 E5:1 D5:1 B4:1 D5:1 E5:1 C#5:1 D5:3 -:1 '*2,24);sa=seq(B*4,Y);sb=seq('D2:1 A2:1 D3:1 A2:1 G2:1 D3:1 B2:1 D3:1 A2:1 E3:1 C#3:1 E3:1 D2:1 A2:1 D3:1 F#2:1 '*4,24)
hs=lambda q,n:seq(q*n,Y);T_=lambda *a,**k:track(*a,**k)
for l in(rl,ra,rb,sl,sa,sb):print(sum(q for _,q in l)/96,end=' ')
def song(n,L):return ''.join(L)+f'{n}::\n\t.byte {len(L)}, 0, 10, 0\n\t.4byte BlueChipVoices, '+', '.join(re.match(r'\w+',x)[0] for x in L)+'\n\t.align 2\n\n'
o='@ The lake village: in the rain, and after it\n'+song('mus_silver_rain',[T_('SilverRain0',1,82,ra,92,.7,-22),T_('SilverRain1',0,72,rl,None,.95,18),T_('SilverRain2',2,108,rb,None,.92),T_('SilverRain3',3,24,hs('C5 - C5 - C5 - C5 C5 ',16))])+song('mus_silver_sun',[T_('SilverSun0',1,70,sa,126,.6,-22),T_('SilverSun1',0,84,sl,None,.88,16),T_('SilverSun2',2,108,sb,None,.75),T_('SilverSun3',3,36,hs('- - C5 - - C5 C5 - ',16))])
s=rd('sound/blue_songs.inc');s=s.split('@ The lake village')[0];wr('sound/blue_songs.inc',s.rstrip()+'\n\n'+o)
ed('sound/song_table.inc',('	song mus_blue_color, MUSIC_PLAYER_BGM, 0\n','	song mus_blue_color, MUSIC_PLAYER_BGM, 0\n	song mus_silver_rain, MUSIC_PLAYER_BGM, 0\n	song mus_silver_sun, MUSIC_PLAYER_BGM, 0\n'))
ed('include/constants/songs.h',('#define MUS_BLUE_COLOR 620\n','#define MUS_BLUE_COLOR 620\n#define MUS_SILVER_RAIN 621 // the lake village\n#define MUS_SILVER_SUN 622\n'))

ed('src/event_object_movement.c',('    StartSpriteAnimInDirection(objectEvent, sprite, DIR_SOUTH, ANIM_NURSE_BOW);\n    return FALSE;','    if (InOldWorld()) // the nurses there are small and have no bow\n    {\n        SetStepAnimHandleAlternation(objectEvent, sprite, GetFaceDirectionAnimNum(DIR_SOUTH));\n        sprite->sActionFuncId = 1;\n        return TRUE;\n    }\n    StartSpriteAnimInDirection(objectEvent, sprite, DIR_SOUTH, ANIM_NURSE_BOW);\n    return FALSE;'),('#include "blue_world.h"\n','#include "blue_world.h"\n#include "silver_world.h"\n'))
