#include "global.h"
#include "event_data.h"
#include "event_object_movement.h"
#include "field_weather.h"
#include "palette.h"
#include "quest_signs.h"
#include "script.h"
#include "sprite.h"
#include "trig.h"
#include "constants/flags.h"
#include "constants/vars.h"

// A small sign over people who have a side quest: "!" for a new one, "?" when it is time to go back
// and tell them. People are found by their script, so moving them around on a map changes nothing.

#define TAG_QUEST_SIGN 0x5340
#define SIGN_NEW   0
#define SIGN_READY 1
#define SIGN_NONE  2

struct QuestGiver
{
    const u8 *script;
    u16 accepted;     // flag; 0 if the quest needs no yes
    u16 completed;    // flag
    u16 readyVar;     // var or flag that says it is time to come back, 0 if nothing does
    u16 readyValue;   // 0: readyVar is a flag
};

extern const u8 DrescoCity_Npc6[];
extern const u8 Willowmere_Farmer[];
extern const u8 MountainRoad_Pim[];
extern const u8 NebulaneHQ_Tech1[];
extern const u8 VerdantExpanse_Surveyor[];
extern const u8 Tidehaven_Lady[];
extern const u8 Emberline_Cook[];
extern const u8 Meridian_Ludo[];
extern const u8 Harvest_Farmer[];

static const struct QuestGiver sQuestGivers[] =
{
    {DrescoCity_Npc6,         FLAG_MISSION_LUNCH_ACTIVE,  FLAG_MISSION_LUNCH_DONE,    VAR_LUNCH_COUNT,         3},
    {Willowmere_Farmer,       FLAG_MISSION_TRAIL_ACTIVE,  FLAG_MISSION_TRAIL_DONE,    VAR_TRAIL_COUNT,         4},
    {MountainRoad_Pim,        FLAG_MISSION_GEODE_ACTIVE,  FLAG_MISSION_GEODE_DONE,    0,                       0},
    {NebulaneHQ_Tech1,        FLAG_MISSION_COSMIC_ACTIVE, FLAG_MISSION_COSMIC_DONE,   VAR_COSMIC_RESEARCH,     6},
    {VerdantExpanse_Surveyor, 0,                          FLAG_VERDANT_DRONE_REWARD,  FLAG_VERDANT_DRONE_GONE, 0},
    {Tidehaven_Lady,          FLAG_MISSION_BOTTLE_ACTIVE, FLAG_MISSION_BOTTLE_DONE,   FLAG_BOTTLE_ALL,         0},
    {Emberline_Cook,          FLAG_MISSION_NOODLE_ACTIVE, FLAG_MISSION_NOODLE_DONE,   0,                       0},
    {Meridian_Ludo,           FLAG_MISSION_SONG_ACTIVE,   FLAG_MISSION_SONG_DONE,     FLAG_SONG_ALL,           0},
    {Harvest_Farmer,          FLAG_MISSION_CROW_ACTIVE,   FLAG_MISSION_CROW_DONE,     FLAG_CROW_ALL,           0},
};

static const u32 sQuestSign_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/quest_sign.png", ".4bpp", "-mwidth 2 -mheight 2");
static const u16 sQuestSign_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/quest_sign.pal", ".gbapal");
static const struct OamData sOam_QuestSign = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};

#define sObject data[0]
#define sGiver  data[1]
#define sTimer  data[2]
#define sBase   data[7]

static u32 GetSignKind(const struct QuestGiver *giver)
{
    if (FlagGet(giver->completed) || ArePlayerFieldControlsLocked())
        return SIGN_NONE;
    if (giver->script == NebulaneHQ_Tech1 && (VarGet(VAR_NEBULANE_HQ_STATE) == 0 || VarGet(VAR_NEBULANE_HQ_STATE) == 2))
        return SIGN_NONE; // busy with the story
    if (giver->readyVar != 0 && (giver->readyValue != 0 ? VarGet(giver->readyVar) >= giver->readyValue : FlagGet(giver->readyVar)))
        return SIGN_READY;
    if (giver->accepted != 0 && FlagGet(giver->accepted))
        return SIGN_NONE;
    return SIGN_NEW;
}

static bool32 IsGiver(u32 objectEventId, const struct QuestGiver *giver)
{
    return gObjectEvents[objectEventId].active && !gObjectEvents[objectEventId].isPlayer
        && GetObjectEventScriptPointerByObjectEventId(objectEventId) == giver->script;
}

static void SpriteCB_QuestSign(struct Sprite *sprite)
{
    struct ObjectEvent *object = &gObjectEvents[sprite->sObject];
    struct Sprite *person = &gSprites[object->spriteId];
    u32 kind = SIGN_NONE;

    if (!IsGiver(sprite->sObject, &sQuestGivers[sprite->sGiver]))
    {
        DestroySprite(sprite);
        return;
    }
    if (!object->invisible && !person->invisible)
        kind = GetSignKind(&sQuestGivers[sprite->sGiver]);
    sprite->invisible = kind == SIGN_NONE;
    if (kind != SIGN_NONE)
        sprite->oam.tileNum = sprite->sBase + kind * 4;
    sprite->sTimer++;
    sprite->x = person->x + person->x2;
    sprite->y = person->y + person->y2 + person->centerToCornerVecY - 8 + Sin((sprite->sTimer * 4) & 0xFF, 2);
}

void UpdateQuestSigns(void)
{
    for (u32 i = 0; i < OBJECT_EVENTS_COUNT; i++)
    {
        for (u32 j = 0; j < ARRAY_COUNT(sQuestGivers); j++)
        {
            struct SpriteTemplate template = gDummySpriteTemplate;
            struct SpriteSheet sheet = {sQuestSign_Gfx, sizeof(sQuestSign_Gfx), TAG_QUEST_SIGN};
            struct SpritePalette palette = {sQuestSign_Pal, TAG_QUEST_SIGN};
            bool32 shown = FALSE;
            u32 id;

            if (!IsGiver(i, &sQuestGivers[j]) || GetSignKind(&sQuestGivers[j]) == SIGN_NONE)
                continue;
            for (u32 k = 0; k < MAX_SPRITES; k++)
                shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_QuestSign && gSprites[k].sObject == i;
            if (shown)
                continue;
            if (GetSpriteTileStartByTag(TAG_QUEST_SIGN) == TAG_NONE)
                LoadSpriteSheet(&sheet);
            if (IndexOfSpritePaletteTag(TAG_QUEST_SIGN) == 0xFF && LoadSpritePalette(&palette) == 0xFF)
                return;
            if (GetSpriteTileStartByTag(TAG_QUEST_SIGN) == TAG_NONE)
                return;
            template.tileTag = TAG_QUEST_SIGN;
            template.paletteTag = TAG_QUEST_SIGN;
            template.oam = &sOam_QuestSign;
            template.callback = SpriteCB_QuestSign;
            id = CreateSprite(&template, 0, 0, 1);
            if (id == MAX_SPRITES)
                return;
            gSprites[id].coordOffsetEnabled = TRUE;
            gSprites[id].invisible = TRUE;
            gSprites[id].sObject = i;
            gSprites[id].sGiver = j;
            gSprites[id].sBase = gSprites[id].oam.tileNum;
        }
    }
}
