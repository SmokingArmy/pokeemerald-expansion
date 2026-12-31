// The end of chapter 8: the player's own LUMINEX is taken away. It is not lost: it waits in the save, with everything it has
// and knows, until it comes back in chapter 9 (GetKeptLuminex).
#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "fieldmap.h"
#include "luminex.h"
#include "main.h"
#include "pokedex.h"
#include "pokemon.h"
#include "pokemon_storage_system.h"
#include "script_pokemon_util.h"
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

#define RETURN_LEVEL 60 // all the light that was fed to it has made it strong

// callnative. VAR_RESULT: TRUE it is back in the party, FALSE there is no room for it
void Luminex_GiveBack(void)
{
    struct BoxPokemon *kept = GetKeptLuminex();
    struct Pokemon *mon;
    u32 species;

    CalculatePlayerPartyCount();
    gSpecialVar_Result = FALSE;
    if (gPartiesCount[B_TRAINER_PLAYER] >= PARTY_SIZE)
        return;
    gSpecialVar_Result = TRUE;
    if (!IsOne(kept, SPECIES_LUMINEX)) // the one from the lab
    {
        ScriptGiveMon(SPECIES_LUMINEX, RETURN_LEVEL, ITEM_NONE);
        gSpecialVar_Result = TRUE;
        return;
    }
    mon = &gParties[B_TRAINER_PLAYER][gPartiesCount[B_TRAINER_PLAYER]];
    BoxMonToMon(kept, mon);
    if (GetMonData(mon, MON_DATA_LEVEL) < RETURN_LEVEL)
    {
        species = GetMonData(mon, MON_DATA_SPECIES);
        SetMonData(mon, MON_DATA_EXP, &gExperienceTables[gSpeciesInfo[species].growthRate][RETURN_LEVEL]);
        CalculateMonStats(mon);
    }
    CpuFill32(0, kept, sizeof(*kept));
    CalculatePlayerPartyCount();
}

// callnative. The POKeMON in slot VAR_0x8004 goes to the PC. VAR_RESULT: did that work?
void Luminex_MakeRoom(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];

    gSpecialVar_Result = FALSE;
    if (gSpecialVar_0x8004 >= PARTY_SIZE || CopyMonToPC(mon) != MON_GIVEN_TO_PC)
        return;
    ZeroMonData(mon);
    CompactPartySlots();
    CalculatePlayerPartyCount();
    gSpecialVar_Result = TRUE;
}

// ---- the black house: pieces of other worlds

#include "data/still_house.h"

// callnative. The first VAR_HOUSE_PIECES pieces have gone home: only the bare floor is left where they were
void House_DrawPieces(void)
{
    for (u32 i = 0; i < ARRAY_COUNT(sPieces); i++)
    {
        for (u32 y = sPieces[i][1]; y < sPieces[i][1] + PIECE_HEIGHT; y++)
        {
            for (u32 x = sPieces[i][0]; x < sPieces[i][0] + PIECE_WIDTH; x++)
            {
                u16 block = i < VarGet(VAR_HOUSE_PIECES) ? PIECE_FLOOR : gMapHeader.mapLayout->map[y * gMapHeader.mapLayout->width + x];

                gBackupMapLayout.map[(y + MAP_OFFSET) * gBackupMapLayout.width + x + MAP_OFFSET] = block;
            }
        }
    }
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

// Every now and then in the black house: LUMINEX is held there until VAR_CROWN_STATE is 12
void Luminex_KeepField(u32 localId)
{
    u32 i, var = gSpecialVar_0x8004;
    u8 object;

    if (TryGetObjectEventIdByLocalIdAndMap(localId, gSaveBlock1Ptr->location.mapNum, gSaveBlock1Ptr->location.mapGroup, &object))
    {
        Luminex_FieldOff();
        return;
    }
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Field)
            return;
    gSpecialVar_0x8004 = localId;
    Luminex_FieldOn();
    gSpecialVar_0x8004 = var;
}

// callnative, for the story jump of the debug menu: fills the party up to four POKeMON that can do the job
void Debug_StoryTeam(void)
{
    static const u16 sTeam[] = {SPECIES_DRACINDER, SPECIES_GARDEVOIR, SPECIES_SWAMPERT, SPECIES_METAGROSS};

    CalculatePlayerPartyCount();
    for (u32 i = 0; i < ARRAY_COUNT(sTeam) && gPartiesCount[B_TRAINER_PLAYER] < 4; i++)
        ScriptGiveMon(sTeam[i], 64, ITEM_NONE);
}

// callnative: one LUMINEX, if there is none yet
void Debug_StoryLuminex(void)
{
    Luminex_Find();
    if (gSpecialVar_Result != 2)
        Luminex_GiveBack();
}
