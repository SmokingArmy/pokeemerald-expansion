// Read-only regular encounter habitat index. Region and landmark restrictions
// mirror the native area viewer; special encounters remain in native Pokédex.
#define NEXUS_HABITAT_ROWS 5
#define NEXUS_DEX_FILTER_COUNT 3
EWRAM_DATA static u8 sNexusDexLetter=0, sNexusDexOwnership=0, sNexusDexType=0, sNexusDexSort=0, sNexusDexSearchField=0;
EWRAM_DATA static u16 sNexusDexSeenTotal=0,sNexusDexCaughtTotal=0;
// Native alphabetical list covers every base species through Pecharunt in this snapshot.
extern const u16 gPokedexOrder_Alphabetical[NATIONAL_DEX_PECHARUNT];
static const u8 sDexSortNumber[] = _("NUMBER");
static const u8 sDexSortAZ[] = _("A-Z");
static const u8 sDexSortZA[] = _("Z-A");
static const u8 *const sDexSortLabels[]={sDexSortNumber,sDexSortAZ,sDexSortZA};
static const u8 sDexTypeFilter[] = _("TYPE");
static const u8 sDexSortFilter[] = _("SORT");
static const u8 sDexSeenCount[] = _("SEEN");
static const u8 sDexCaughtCount[] = _("OWN");
static const u8 sDexHabitat[] = _("HABITAT");
static const u8 sDexSearch[] = _("SEARCH");
static const u8 sDexAll[] = _("ALL");
static const u8 sDexOwnedOnly[] = _("CAUGHT");
static const u8 sDexUnownedOnly[] = _("SEEN ONLY");
static const u8 *const sDexOwnershipLabels[]={sDexAll,sDexOwnedOnly,sDexUnownedOnly};
static const u8 sDexFilterLetter[] = _("INITIAL");
static const u8 sDexFilterOwned[] = _("OWNERSHIP");
static const u8 sDexFilterMatches[] = _("MATCHES");
static const u8 sDexFilterRecord[] = _("RECORD");
static const u8 sDexFilterControls[] = _("A FIELD LEFT RIGHT EDIT");
static const u8 sDexFilterControls2[] = _("UP DOWN RECORD");
static const u8 sDexHabitatTitle[] = _("REGION RECORDS");
static const u8 sDexHabitatMethods[] = _("L W R F");
static const u8 sDexHabitatLegend[] = _("LAND WATER ROCK FISH");
static const u8 sDexHabitatEmpty[] = _("NO REGULAR RECORDS");
static const u8 sDexHabitatNative[] = _("SELECT FOR DEX TOOLS");
static const u8 sDexHabitatRange[] = _("LV");
static const u8 sDexHabitatOn[] = _("+");
static const u8 sDexHabitatOff[] = _("-");

static bool8 NexusDexFilterMatch(enum NationalDexOrder n, enum Species species)
{
    const u8 *name=GetSpeciesName(species);
    bool8 caught=GetSetPokedexFlag(n,FLAG_GET_CAUGHT);
    if(sNexusDexOwnership==1 && !caught) return FALSE;
    if(sNexusDexOwnership==2 && caught) return FALSE;
    // Typing is capture-gated in the species scanner, so a type filter must
    // not disclose undiscovered types through search membership.
    if(sNexusDexType && (!caught || (GetSpeciesType(species,0)!=sNexusDexType-1 && GetSpeciesType(species,1)!=sNexusDexType-1))) return FALSE;
    if(sNexusDexLetter && name[0] != CHAR_A+sNexusDexLetter-1
       && name[0] != CHAR_a+sNexusDexLetter-1) return FALSE;
    return TRUE;
}
static bool8 NexusKnownMapSection(mapsec_u16_t section)
{
    static const struct { mapsec_u16_t section; u16 flag; } landmarks[]={
        {MAPSEC_SKY_PILLAR,FLAG_LANDMARK_SKY_PILLAR},
        {MAPSEC_SEAFLOOR_CAVERN,FLAG_LANDMARK_SEAFLOOR_CAVERN},
        {MAPSEC_ALTERING_CAVE,FLAG_LANDMARK_ALTERING_CAVE},
        {MAPSEC_MIRAGE_TOWER,FLAG_LANDMARK_MIRAGE_TOWER},
        {MAPSEC_DESERT_UNDERPASS,FLAG_LANDMARK_DESERT_UNDERPASS},
        {MAPSEC_ARTISAN_CAVE,FLAG_LANDMARK_ARTISAN_CAVE},
    };
    u8 i;
    if(section>=MAPSEC_NONE || section==MAPSEC_MARINE_CAVE || section==MAPSEC_UNDERWATER_MARINE_CAVE || section==MAPSEC_TERRA_CAVE) return FALSE;
    for(i=0;i<ARRAY_COUNT(landmarks);i++) if(section==landmarks[i].section && !FlagGet(landmarks[i].flag)) return FALSE;
    return TRUE;
}
static bool8 NexusHabitatSectionVisible(mapsec_u16_t section)
{
    return NexusKnownMapSection(section) && GetRegionMapType(section)==GetRegionMapType(gMapHeader.regionMapSectionId);
}
struct NexusHabitatRecord { u8 methods, low, high; };
static void NexusHabitatCollect(struct NexusHabitatRecord *record,const struct WildPokemonInfo *info,u8 count,u8 method,enum Species species)
{
    u8 i;
    if(!info || !info->wildPokemon || !info->encounterRate) return;
    for(i=0;i<count;i++) if(info->wildPokemon[i].species==species)
    {
        u8 low=min(info->wildPokemon[i].minLevel,info->wildPokemon[i].maxLevel);
        u8 high=max(info->wildPokemon[i].minLevel,info->wildPokemon[i].maxLevel);
        if(!record->methods || low<record->low) record->low=low;
        if(high>record->high) record->high=high;
        record->methods|=method;
    }
}
static void NexusHabitatDraw(enum Species species)
{
    struct NexusHabitatRecord *records=AllocZeroedUnchecked(sizeof(*records)*MAPSEC_COUNT);
    u16 i,found=0,altering=0,active=VarGet(VAR_ALTERING_CAVE_WILD_SET);
    if(!records){sNexusPageOverflow=TRUE;return;}
    if(active>=NUM_ALTERING_CAVE_TABLES) active=0;
    NexusPageText(49,49,sDexHabitatTitle,25);
    NexusPageText(133,49,sDexHabitatRange,2);
    NexusPageText(161,49,sDexHabitatMethods,7);
    for(i=0;gWildMonHeaders[i].mapGroup!=MAP_GROUP(MAP_UNDEFINED);i++)
    {
        const struct WildPokemonHeader *h=&gWildMonHeaders[i];
        const struct MapHeader *map=Overworld_GetMapHeaderByGroupAndId(h->mapGroup,h->mapNum);
        mapsec_u16_t sec;
        struct NexusHabitatRecord *r;
        if(!map)continue;
        if(h->mapGroup!=MAP_GROUP(MAP_PETALBURG_CITY) && h->mapGroup!=MAP_GROUP(MAP_PALLET_TOWN)
           && h->mapGroup!=MAP_GROUP(MAP_METEOR_FALLS_1F_1R) && h->mapGroup!=MAP_GROUP(MAP_VIRIDIAN_FOREST)
           && h->mapGroup!=MAP_GROUP(MAP_SAFARI_ZONE_NORTHWEST) && h->mapGroup!=MAP_GROUP(MAP_NAVEL_ROCK_EXTERIOR_FRLG))continue;
        sec=map->regionMapSectionId;
        if(sec==MAPSEC_ALTERING_CAVE && altering++!=active) continue;
        if(!NexusHabitatSectionVisible(sec))continue;
        r=&records[sec];
        NexusHabitatCollect(r,h->encounterTypes[GetTimeOfDayForEncounters(i,WILD_AREA_LAND)].landMonsInfo,NUM_LAND_MONS_ENCOUNTER_SLOTS,1,species);
        NexusHabitatCollect(r,h->encounterTypes[GetTimeOfDayForEncounters(i,WILD_AREA_WATER)].waterMonsInfo,NUM_WATER_MONS_ENCOUNTER_SLOTS,2,species);
        NexusHabitatCollect(r,h->encounterTypes[GetTimeOfDayForEncounters(i,WILD_AREA_ROCKS)].rockSmashMonsInfo,NUM_ROCK_SMASH_MONS_ENCOUNTER_SLOTS,4,species);
        NexusHabitatCollect(r,h->encounterTypes[GetTimeOfDayForEncounters(i,WILD_AREA_FISHING)].fishingMonsInfo,NUM_FISHING_MONS_ENCOUNTER_SLOTS,8,species);
    }
    for(i=0;i<MAPSEC_NONE;i++) if(records[i].methods)
    {
        if(found>=sNexusDexRow && found-sNexusDexRow<NEXUS_HABITAT_ROWS)
        {
            u8 y=60+(found-sNexusDexRow)*12,j,name[64];
            GetMapNameGeneric(name,i);
            NexusPageTextRole(49,y,name,20,TRUE);
            NexusPageNumber(133,y,records[i].low,3);
            NexusPageText(145,y,sDexHabitatOff,1);
            NexusPageNumber(149,y,records[i].high,3);
            for(j=0;j<4;j++) NexusPageTextRole(161+j*8,y,(records[i].methods&(1<<j))?sDexHabitatOn:sDexHabitatOff,1,!!(records[i].methods&(1<<j)));
        }
        found++;
    }
    Free(records);
    sNexusDexRows=found;
    if(!found) NexusPageTextRole(49,72,sDexHabitatEmpty,24,TRUE);
    NexusPageSection(49,121,sDexHabitatLegend,25);
    NexusPageTextRole(49,130,sDexHabitatNative,34,TRUE);
}
static void NexusDexSearchDraw(enum Species species)
{
    u8 initial[2]={sNexusDexLetter?CHAR_A+sNexusDexLetter-1:EOS,EOS};
    NexusPageSection(50,53,sDexFilterLetter,7);
    NexusPageTextRole(84,53,sNexusDexLetter?initial:sDexAll,3,TRUE);
    NexusPageSection(104,53,sDexTypeFilter,4);
    NexusPageTextRole(124,53,sNexusDexType?gTypesInfo[sNexusDexType-1].name:sDexAll,16,TRUE);
    NexusPageSection(50,69,sDexFilterOwned,9);
    NexusPageTextRole(91,69,sDexOwnershipLabels[sNexusDexOwnership],9,TRUE);
    NexusPageSection(132,69,sDexSortFilter,4);
    NexusPageTextRole(152,69,sDexSortLabels[sNexusDexSort],8,TRUE);
    NexusPageSection(50,85,sDexFilterMatches,7);
    NexusPageNumber(81,85,sNexusCatalogTotal,4);
    NexusPageSection(103,85,sDexSeenCount,4);
    NexusPageNumber(123,85,sNexusDexSeenTotal,4);
    NexusPageSection(145,85,sDexCaughtCount,3);
    NexusPageNumber(161,85,sNexusDexCaughtTotal,4);
    NexusPageSection(50,101,sDexFilterRecord,6);
    NexusPageTextRole(82,101,species==SPECIES_NONE?sDexNone:GetSpeciesName(species),27,TRUE);
    NexusPageTextRole(50,119,sDexFilterControls,32,TRUE);
    NexusPageTextRole(50,130,sDexFilterControls2,35,TRUE);
    // One active search field, sharing the theme-responsive selection palette.
    switch(sNexusDexSearchField)
    {
    case 0:NexusSelectTiles(6,6,12,7);break;
    case 1:NexusSelectTiles(6,8,15,9);break;
    case 2:NexusSelectTiles(13,6,23,7);break;
    case 3:NexusSelectTiles(16,8,23,9);break;
    }
}
