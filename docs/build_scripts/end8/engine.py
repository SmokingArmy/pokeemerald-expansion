"""End of chapter 8, engine side: the light that is taken, the ring that stays open"""
import sys,json,re,os;sys.path[:0]=['/home/claude/w/tunnel','/home/claude/w']
import numpy as np
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def need(s,a,b,n=1):assert a in s,a;return s if b in s else s.replace(a,b,n)
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
# ---- the field: a ball of light with a honeycomb on it, two looks
PL=[(0,255,0)]+[C(c) for c in('ffd0f0','f870c8','d02890','801868','f8f8f8','60e0f0')];F=[]
Y,X=np.mgrid[0:64,0:64];r=np.hypot(X-31.5,Y-31.5)
for f in range(4):
    a=np.zeros((64,64),int);u=np.arcsin(np.clip((X-31.5)/28,-1,1))*18;v=np.arcsin(np.clip((Y-31.5)/28,-1,1))*18+f*2.6      # bulging lines
    q=np.full((64,64),9.)
    for k in(0,60,120):t=np.radians(k);w=u*np.cos(t)+v*np.sin(t);q=np.minimum(q,np.abs((w+4.5)%9-4.5))
    a[(r<27)&(q<.55)&((X+Y+f)%2==0)]=3;a[(r>=26.4)&(r<29.4)]=3;a[(r>=27.2)&(r<28.6)]=2;a[(r>=27.2)&(r<28.6)&(X+Y<40)]=1
    g=np.degrees(np.arctan2(Y-31.5,X-31.5))%360
    for k in range(3):
        d=np.abs((g-(k*120+f*30)+180)%360-180);a[(r>=26)&(r<30)&(d<9)]=5;a[(r>=26)&(r<30)&(d>=9)&(d<15)]=6
    F.append(a)
i=Image.fromarray(np.concatenate(F).astype(np.uint8),'P');P=(PL+[(0,0,0)]*16)[:16];i.putpalette([v for c in P for v in c]);i.save(R+'graphics/field_effects/pics/ambient/capture_field.png',bits=4)
open(R+'graphics/field_effects/pics/ambient/capture_field.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in P))
if __name__!='inst':i.convert('RGB').resize((256,1024),0).rotate(90,expand=True).save('/tmp/fr/c.png')
wr('include/luminex.h','''#ifndef GUARD_LUMINEX_H
#define GUARD_LUMINEX_H

struct BoxPokemon *GetKeptLuminex(void);
void Luminex_Find(void);
void Luminex_Take(void);
void Luminex_FieldOn(void);
void Luminex_FieldOff(void);

#endif // GUARD_LUMINEX_H
''')
wr('src/luminex.c','''// The end of chapter 8: the player's own LUMINEX is taken away. It is not lost: it waits in the save, with everything it has
// and knows, until it comes back in chapter 9 (GetKeptLuminex).
#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "luminex.h"
#include "main.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "sprite.h"
#include "string_util.h"
#include "trig.h"
#include "constants/event_objects.h"

// The place where old games kept their list of seen POKeMON; nothing else uses it
STATIC_ASSERT(sizeof(struct BoxPokemon) <= sizeof(((struct Pokedex *)0)->filler), KeptLuminexFits);

struct BoxPokemon *GetKeptLuminex(void)
{
    return (struct BoxPokemon *)gSaveBlock2Ptr->pokedex.filler;
}

static bool32 IsOne(struct BoxPokemon *mon, u32 species)
{
    return GetBoxMonData(mon, MON_DATA_SPECIES_OR_EGG) == species;
}

// The grown one first, the party before the boxes
static struct BoxPokemon *Find(u32 *partySlot, u32 *species)
{
    static const u16 sSpecies[] = {SPECIES_LUMINEX, SPECIES_NEXSPARK};

    for (u32 k = 0; k < ARRAY_COUNT(sSpecies); k++)
    {
        *species = sSpecies[k];
        for (u32 i = 0; i < PARTY_SIZE; i++)
        {
            *partySlot = i;
            if (IsOne(&gParties[B_TRAINER_PLAYER][i].box, sSpecies[k]))
                return &gParties[B_TRAINER_PLAYER][i].box;
        }
        *partySlot = PARTY_SIZE;
        for (u32 box = 0; box < TOTAL_BOXES_COUNT; box++)
        {
            for (u32 i = 0; i < IN_BOX_COUNT; i++)
            {
                if (IsOne(GetBoxedMonPtr(box, i), sSpecies[k]))
                    return GetBoxedMonPtr(box, i);
            }
        }
    }
    *species = SPECIES_NONE;
    return NULL;
}

// callnative. VAR_RESULT: 0 the player has none, 1 a NEXSPARK, 2 a LUMINEX
void Luminex_Find(void)
{
    u32 slot, species;

    Find(&slot, &species);
    gSpecialVar_Result = species == SPECIES_LUMINEX ? 2 : species == SPECIES_NEXSPARK ? 1 : 0;
}

// callnative. Puts it into the save and out of the player's hands. VAR_RESULT: how many POKeMON in the party can still battle
void Luminex_Take(void)
{
    u32 slot, species, able = 0;
    struct BoxPokemon *kept = GetKeptLuminex(), *mon = Find(&slot, &species);

    CpuFill32(0, kept, sizeof(*kept));
    if (mon != NULL)
    {
        if (species == SPECIES_NEXSPARK) // it grew up a minute ago
        {
            u8 name[POKEMON_NAME_BUFFER_SIZE];
            u16 grown = SPECIES_LUMINEX;

            GetBoxMonData(mon, MON_DATA_NICKNAME, name);
            SetBoxMonData(mon, MON_DATA_SPECIES, &grown);
            if (StringCompare(name, GetSpeciesName(SPECIES_NEXSPARK)) == 0)
                SetBoxMonData(mon, MON_DATA_NICKNAME, GetSpeciesName(SPECIES_LUMINEX));
            GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_LUMINEX), FLAG_SET_SEEN);
            GetSetPokedexFlag(SpeciesToNationalPokedexNum(SPECIES_LUMINEX), FLAG_SET_CAUGHT);
        }
        *kept = *mon;
        if (slot < PARTY_SIZE)
        {
            ZeroMonData(&gParties[B_TRAINER_PLAYER][slot]);
            CompactPartySlots();
            CalculatePlayerPartyCount();
        }
        else
        {
            ZeroBoxMonData(mon);
        }
    }
    for (u32 i = 0; i < PARTY_SIZE; i++)
    {
        u32 one = GetMonData(&gParties[B_TRAINER_PLAYER][i], MON_DATA_SPECIES_OR_EGG);

        able += one != SPECIES_NONE && one != SPECIES_EGG;
    }
    gSpecialVar_Result = able;
}

// ---- the field that closes around it

#define TAG_FIELD 0x5352

static const u32 sField_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/capture_field.png", ".4bpp");
static const u16 sField_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/capture_field.pal", ".gbapal");
static const struct SpriteFrameImage sPicTable_Field[] =
{
    overworld_frame(sField_Gfx, 8, 8, 0),
    overworld_frame(sField_Gfx, 8, 8, 1),
    overworld_frame(sField_Gfx, 8, 8, 2),
    overworld_frame(sField_Gfx, 8, 8, 3),
};
static const union AnimCmd sAnim_Field[] = {ANIMCMD_FRAME(0, 6), ANIMCMD_FRAME(1, 6), ANIMCMD_FRAME(2, 6), ANIMCMD_FRAME(3, 6), ANIMCMD_JUMP(0)};
static const union AnimCmd *const sAnims_Field[] = {sAnim_Field};
static const struct OamData sOam_Field = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};

// data[0]: frames, data[1]: whose sprite it holds
static void SpriteCB_Field(struct Sprite *sprite)
{
    struct Sprite *held = &gSprites[sprite->data[1]];

    if (!held->inUse)
    {
        DestroySpriteAndFreeResources(sprite);
        return;
    }
    if (++sprite->data[0] > 40)
        held->y2 = -min(8, (sprite->data[0] - 40) / 6) + Sin((sprite->data[0] * 4) & 0xFF, 2);
    sprite->x = held->x + held->x2;
    sprite->y = held->y + held->y2;
    sprite->invisible = sprite->data[0] < 24 && sprite->data[0] % 6 < 3; // it flickers on
}

// special: VAR_0x8004 = local id of the one it closes around
void Luminex_FieldOn(void)
{
    struct SpritePalette palette = {sField_Pal, TAG_FIELD};
    struct SpriteTemplate template = {.tileTag = TAG_NONE, .paletteTag = TAG_FIELD, .oam = &sOam_Field, .anims = sAnims_Field, .images = sPicTable_Field, .affineAnims = gDummySpriteAffineAnimTable, .callback = SpriteCB_Field};
    u8 object;
    u32 id;

    if (TryGetObjectEventIdByLocalIdAndMap(gSpecialVar_0x8004, gSaveBlock1Ptr->location.mapNum, gSaveBlock1Ptr->location.mapGroup, &object) || LoadSpritePalette(&palette) == 0xFF)
        return;
    id = CreateSprite(&template, 0, 0, 0);
    if (id == MAX_SPRITES)
        return;
    gSprites[id].coordOffsetEnabled = TRUE;
    gSprites[id].data[1] = gObjectEvents[object].spriteId;
    SpriteCB_Field(&gSprites[id]);
}

void Luminex_FieldOff(void)
{
    for (u32 i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Field)
            DestroySpriteAndFreeResources(&gSprites[i]);
}
''')
f='data/specials.inc';s=rd(f)
if 'Luminex_FieldOn' not in s:i=s.rindex('\tdef_special ');j=s.index('\n',i)+1;wr(f,s[:j]+'\tdef_special Luminex_FieldOn\n\tdef_special Luminex_FieldOff\n'+s[j:])
# ---- the ring at HQ and the way back out of the Corrupted World stay open by themselves
s=rd('src/rift.c')
if 'Rift_KeepOpen' not in s:
    s=need(s,'// VAR_0x8004, VAR_0x8005: tile of the map; VAR_0x8006: pixels further to the right\nvoid RiftOpen(void)\n{','static void OpenRift(s32 mapX, s32 mapY, s32 right)\n{')
    s=need(s,'    s16 x = gSpecialVar_0x8004 + MAP_OFFSET, y = gSpecialVar_0x8005 + MAP_OFFSET;\n','    s16 x = mapX + MAP_OFFSET, y = mapY + MAP_OFFSET;\n');s=need(s,'SetSpritePosToOffsetMapCoords(&x, &y, 8 + gSpecialVar_0x8006, 8);','SetSpritePosToOffsetMapCoords(&x, &y, 8 + right, 8);')
    s=need(s,'    u32 spriteId;\n\n    if (LoadSpritePalette(&palette) == 0xFF)','    struct Sprite *rift = GetRift();\n    u32 spriteId;\n\n    if (rift != NULL && !rift->sClosing)\n        return; // it is open already\n    if (LoadSpritePalette(&palette) == 0xFF)')
    s=need(s,'void RiftClose(void)\n','''// VAR_0x8004, VAR_0x8005: tile of the map; VAR_0x8006: pixels further to the right
void RiftOpen(void)
{
    OpenRift(gSpecialVar_0x8004, gSpecialVar_0x8005, gSpecialVar_0x8006);
}

// For rifts that belong to a place: looks after them from time to time
void Rift_KeepOpen(s32 mapX, s32 mapY, s32 right)
{
    s32 dx = gSaveBlock1Ptr->pos.x - mapX, dy = gSaveBlock1Ptr->pos.y - mapY;
    struct Sprite *rift = GetRift();

    if (abs(dx) > 11 || abs(dy) > 9)
    {
        if (rift != NULL)
            DestroySpriteAndFreeResources(rift);
    }
    else if (rift == NULL && (gMapHeader.mapLayoutId == LAYOUT_CORRUPTED_WORLD || !ArePlayerFieldControlsLocked()))
    {
        OpenRift(mapX, mapY, right);
    }
}

void RiftClose(void)
''');s=s if 'constants/layouts.h' in s else s.replace('#include "constants/event_objects.h"\n','#include "constants/event_objects.h"\n#include "constants/layouts.h"\n',1);wr('src/rift.c',s)
s=rd('src/multiverse_ambient.c')
if 'Rift_KeepOpen' not in s:
    s=need(s,'''    if (gMapHeader.mapLayoutId == LAYOUT_SILVER_LAKE)
        UpdateLakeVillage();
''','''    if (sAmbientClock % 8 == 3 && gMapHeader.mapLayoutId == LAYOUT_CORRUPTED_WORLD)
        Rift_KeepOpen(11, 60, 0);
    if (sAmbientClock % 8 == 3 && gMapHeader.mapLayoutId == LAYOUT_NEBULANE_BASE_HQ && VarGet(VAR_CROWN_STATE) >= 5)
        Rift_KeepOpen(21, 4, 8);
    if (gMapHeader.mapLayoutId == LAYOUT_SILVER_LAKE)
        UpdateLakeVillage();
''').replace('#include "summit.h"\n','#include "summit.h"\nvoid Rift_KeepOpen(s32 mapX, s32 mapY, s32 right);\n',1);wr('src/multiverse_ambient.c',s)
# ---- vars and flags
s=rd('include/constants/vars.h');s=s.replace('2 beat the LEADER\n','2 beat the LEADER, 3 was called to HQ, 4 in front of the ring, 5 LUMINEX is gone, 6 came to the Corrupted World, 7 found the gate shut\n');assert '7 found the gate' in s;wr('include/constants/vars.h',s)
free=open('/home/claude/w/free_flags.txt').read().split()[21:]
s=rd('include/constants/flags.h')
if 'FLAG_CALL_CROWN' not in s:i=s.rindex('#endif');wr('include/constants/flags.h',s[:i]+'// The light is taken\n'+''.join(f'#define FLAG_{k:<24}{v}\n' for k,v in zip(('CALL_CROWN','MISSION_LIGHT_ACTIVE','MISSION_LIGHT_DONE','MISSION_DARK_ACTIVE','MISSION_DARK_DONE'),free))+'\n'+s[i:])
