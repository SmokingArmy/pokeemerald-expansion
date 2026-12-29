// Read-only database views; never call evolution execution routines.
static const u8 sDexEvolution[] = _("EVOLUTION");
static const u8 sDexForms[] = _("FORMS");
static const u8 sDexUnknown[] = _("UNDISCOVERED");
static const u8 sDexNoPaths[] = _("NO EVOLUTION PATHS");
static const u8 sDexNoForms[] = _("NO OTHER FORMS");
static const u8 sDexOf[] = _("OF");
static const u8 sDexFormId[] = _("ID");
static const u8 sDexLevelReq[] = _("MIN LEVEL");
static const u8 sDexItemReq[] = _("USE ITEM");
static const u8 sDexReq[] = _("REQUIREMENT");
static const u8 sDexNoReq[] = _("NO EXTRA CONDITIONS");
static const u8 sDexSource[] = _("FROM");
static const u8 sDexSplit[] = _("EVOLVE INTO");
static const u8 sDexSourceLocked[] = _("CAPTURE SOURCE TO UNLOCK");
static const u8 sDexAnyLevel[] = _("LEVEL UP - NO MINIMUM");
static const u8 sDexRegionNames[REGIONS_COUNT][12] = {
    [REGION_NONE]=_("NONE"), [REGION_KANTO]=_("KANTO"), [REGION_JOHTO]=_("JOHTO"),
    [REGION_HOENN]=_("HOENN"), [REGION_SINNOH]=_("SINNOH"), [REGION_UNOVA]=_("UNOVA"),
    [REGION_KALOS]=_("KALOS"), [REGION_ALOLA]=_("ALOLA"), [REGION_GALAR]=_("GALAR"),
    [REGION_HISUI]=_("HISUI"), [REGION_PALDEA]=_("PALDEA"),
};
static const u8 sDexWeatherNames[WEATHER_COUNT][20] = {
    [WEATHER_NONE]=_("NONE"), [WEATHER_SUNNY_CLOUDS]=_("SUN AND CLOUDS"), [WEATHER_SUNNY]=_("SUNNY"),
    [WEATHER_RAIN]=_("RAIN OR STORM"), [WEATHER_SNOW]=_("SNOW"), [WEATHER_RAIN_THUNDERSTORM]=_("THUNDERSTORM"),
    [WEATHER_FOG_HORIZONTAL]=_("HORIZONTAL FOG"), [WEATHER_VOLCANIC_ASH]=_("VOLCANIC ASH"),
    [WEATHER_SANDSTORM]=_("SANDSTORM"), [WEATHER_FOG_DIAGONAL]=_("DIAGONAL FOG"),
    [WEATHER_UNDERWATER]=_("UNDERWATER"), [WEATHER_SHADE]=_("OVERCAST"), [WEATHER_DROUGHT]=_("DROUGHT"),
    [WEATHER_DOWNPOUR]=_("DOWNPOUR"), [WEATHER_UNDERWATER_BUBBLES]=_("UNDERWATER BUBBLES"),
    [WEATHER_ABNORMAL]=_("ABNORMAL"), [WEATHER_ROUTE119_CYCLE]=_("ROUTE 119 CYCLE"),
    [WEATHER_ROUTE123_CYCLE]=_("ROUTE 123 CYCLE"), [WEATHER_FOG]=_("FOG"), [WEATHER_DYNAMIC]=_("DYNAMIC"),
};
static const u8 sDexSpinNames[SPIN_EITHER+1][26] = {
    [SPIN_NONE]=_("NONE"), [SPIN_CW_SHORT]=_("CLOCKWISE SHORT"), [SPIN_CW_LONG]=_("CLOCKWISE LONG"),
    [SPIN_CCW_SHORT]=_("COUNTERCLOCKWISE SHORT"), [SPIN_CCW_LONG]=_("COUNTERCLOCKWISE LONG"),
    [SPIN_EITHER]=_("EITHER DIRECTION"),
};
static const u8 sDexTriggerNames[EVO_TRIGGER_OMNEXION_AWAKENING+1][20] = {
    [EVO_TRIGGER_TABLET_CURSE]=_("CURSED TABLET"), [EVO_TRIGGER_DARK_SCROLL]=_("DARK SCROLL"),
    [EVO_TRIGGER_WATER_SCROLL]=_("WATER SCROLL"), [EVO_TRIGGER_OMNEXION_AWAKENING]=_("THE AWAKENING"),
};
static const u8 sDexIceRoom[] = _("SHOAL CAVE ICE ROOM");
static const u8 sDexWoods[] = _("PETALBURG WOODS");
static const u8 sDexMale[] = _("MALE");
static const u8 sDexFemale[] = _("FEMALE");
static const u8 sDexTimes[4][10] = {_("MORNING"),_("DAY"),_("EVENING"),_("NIGHT")};
static const u8 sDexMethods[][19] = {
    [EVO_NONE]=_("NONE"), [EVO_LEVEL]=_("LEVEL UP"), [EVO_TRADE]=_("TRADE"),
    [EVO_ITEM]=_("USE ITEM"), [EVO_SPLIT_FROM_EVO]=_("SPLIT EVOLUTION"),
    [EVO_SCRIPT_TRIGGER]=_("WORLD TRIGGER"), [EVO_LEVEL_BATTLE_ONLY]=_("BATTLE LEVEL"),
    [EVO_BATTLE_END]=_("BATTLE END"), [EVO_SPIN]=_("SPIN"),
};
static const u8 sDexConditionLabels[CONDITIONS_END][23] = {
    [IF_GENDER]=_("GENDER"), [IF_TIME]=_("TIME"), [IF_NOT_TIME]=_("EXCEPT TIME"),
    [IF_MIN_FRIENDSHIP]=_("FRIENDSHIP MIN"), [IF_ATK_GT_DEF]=_("ATK ABOVE DEF"),
    [IF_ATK_EQ_DEF]=_("ATK EQUAL DEF"), [IF_ATK_LT_DEF]=_("ATK BELOW DEF"),
    [IF_HOLD_ITEM]=_("HOLD ITEM"), [IF_PID_UPPER_MODULO_10_GT]=_("PID MOD10 ABOVE"),
    [IF_PID_UPPER_MODULO_10_EQ]=_("PID MOD10 EQUAL"), [IF_PID_UPPER_MODULO_10_LT]=_("PID MOD10 MAX"),
    [IF_MIN_BEAUTY]=_("BEAUTY MIN"), [IF_MIN_COOLNESS]=_("COOLNESS MIN"),
    [IF_MIN_SMARTNESS]=_("SMARTNESS MIN"), [IF_MIN_TOUGHNESS]=_("TOUGHNESS MIN"), [IF_MIN_CUTENESS]=_("CUTENESS MIN"),
    [IF_SPECIES_IN_PARTY]=_("PARTY SPECIES"), [IF_IN_MAP]=_("LOCATION"), [IF_IN_MAPSEC]=_("AREA"),
    [IF_KNOWS_MOVE]=_("KNOW MOVE"), [IF_TRADE_PARTNER_SPECIES]=_("TRADE PARTNER"),
    [IF_TYPE_IN_PARTY]=_("PARTY TYPE"), [IF_WEATHER]=_("WEATHER"), [IF_KNOWS_MOVE_TYPE]=_("KNOW MOVE TYPE"),
    [IF_NATURE]=_("NATURE"), [IF_AMPED_NATURE]=_("AMPED NATURE"), [IF_LOW_KEY_NATURE]=_("LOW KEY NATURE"),
    [IF_RECOIL_DAMAGE_GE]=_("RECOIL MIN"), [IF_CURRENT_DAMAGE_GE]=_("HP LOST MIN"),
    [IF_CRITICAL_HITS_GE]=_("CRITICAL HITS MIN"), [IF_USED_MOVE_X_TIMES]=_("USE MOVE TIMES"),
    [IF_DEFEAT_X_WITH_ITEMS]=_("DEFEAT WITH ITEM"), [IF_PID_MODULO_100_GT]=_("PID MOD100 ABOVE"),
    [IF_PID_MODULO_100_EQ]=_("PID MOD100 EQUAL"), [IF_PID_MODULO_100_LT]=_("PID MOD100 MAX"),
    [IF_MIN_OVERWORLD_STEPS]=_("FOLLOW STEPS MIN"), [IF_BAG_ITEM_COUNT]=_("BAG ITEM COUNT"),
    [IF_REGION]=_("REGION"), [IF_NOT_REGION]=_("EXCEPT REGION"),
};
EWRAM_DATA static u16 sNexusDexCondition = 0;
EWRAM_DATA static u16 sNexusDexConditionCount = 0;

static bool8 NexusDexKnownSpecies(enum Species species)
{
    enum NationalDexOrder n;
    if(species<=SPECIES_NONE || species>=NUM_SPECIES || !IsSpeciesEnabled(species))return FALSE;
    n=SpeciesToNationalPokedexNum(species);
    return n != NATIONAL_DEX_NONE && n <= NATIONAL_DEX_COUNT
        && (IsNationalPokedexEnabled() || NationalToRegionalOrder(n)) && GetSetPokedexFlag(n, FLAG_GET_SEEN);
}
// Find a real parent from the same species tables as the native engine.
// EVO_NONE links describe breeding, not evolutions, and must not select roots.
static bool8 NexusDexRealEdge(const struct Evolution *e)
{
    return e->method!=EVO_NONE && e->targetSpecies>SPECIES_NONE && e->targetSpecies<NUM_SPECIES && IsSpeciesEnabled(e->targetSpecies);
}
static enum Species NexusDexFamilyParent(enum Species current)
{
    enum Species parent;
    for(parent=SPECIES_NONE+1;parent<NUM_SPECIES;parent++)
    {
        const struct Evolution *e;
        if(!IsSpeciesEnabled(parent))continue;
        e=GetSpeciesEvolutions(parent);
        if(e)for(;e->method!=EVOLUTIONS_END;e++)
            if(NexusDexRealEdge(e) && e->targetSpecies==current)return parent;
    }
    return SPECIES_NONE;
}
static enum Species NexusDexFamilyRoot(enum Species species)
{
    enum Species current=species,visited[32];
    u8 count=0,i;
    while(count<ARRAY_COUNT(visited))
    {
        enum Species parent=NexusDexFamilyParent(current);
        visited[count++]=current;
        if(parent==SPECIES_NONE)return current;
        for(i=0;i<count;i++)if(visited[i]==parent)return species;
        current=parent;
    }
    return species;
}
// Breadth-first traversal retains alternate methods for the same target while
// visiting each species only once; protects against cycles in custom data.
static const struct Evolution *NexusDexFamilyAt(enum Species species,u16 index,u16 *total,enum Species *source)
{
    u16 *queue;
    u16 head=0,tail=0,i;
    const struct Evolution *chosen=NULL;
    *total=0;*source=SPECIES_NONE;
    queue=AllocUnchecked(sizeof(*queue)*NUM_SPECIES);
    if(!queue) {sNexusPageOverflow=TRUE;return NULL;}
    queue[tail++]=NexusDexFamilyRoot(species);
    while(head<tail)
    {
        enum Species from=queue[head++];
        const struct Evolution *e=GetSpeciesEvolutions(from);
        if(!e)continue;
        for(;e->method!=EVOLUTIONS_END;e++)
        {
            if(!NexusDexRealEdge(e))continue;
            if(*total==index){chosen=e;*source=from;}
            if(*total<65535)(*total)++;
            for(i=0;i<tail;i++) if(queue[i]==e->targetSpecies)break;
            if(i==tail && tail<NUM_SPECIES)queue[tail++]=e->targetSpecies;
        }
    }
    Free(queue);
    return chosen;
}
static enum Species NexusDexFormAt(enum Species species, u16 index, u16 *total)
{
    const u16 *forms=GetSpeciesFormTable(species);
    enum Species chosen=SPECIES_NONE;
    *total=0;
    if(forms==NULL) return SPECIES_NONE;
    for(;*forms!=FORM_SPECIES_END;forms++)
    {
        if(!IsSpeciesEnabled(*forms)) continue;
        if(*total==index) chosen=*forms;
        (*total)++;
    }
    return *total>1?chosen:SPECIES_NONE;
}
static void NexusDexLineageIndex(u16 total)
{
    NexusPageNumber(121,57,sNexusDexRow+1,4);
    NexusPageText(142,57,sDexOf,2);
    NexusPageNumber(154,57,total,4);
}
static void NexusDexConditionDraw(const struct EvolutionParam *p)
{
    u16 c=p->condition;
    if(c>=CONDITIONS_END) return;
    NexusPageText(48,124,sDexConditionLabels[c],22);
    switch(c)
    {
    case IF_ATK_GT_DEF: case IF_ATK_EQ_DEF: case IF_ATK_LT_DEF:
    case IF_AMPED_NATURE: case IF_LOW_KEY_NATURE: break;
    case IF_GENDER: NexusPageText(48,131,p->arg1==MON_MALE?sDexMale:p->arg1==MON_FEMALE?sDexFemale:sDexUnknown,15);break;
    case IF_TIME: case IF_NOT_TIME:
        if(p->arg1<ARRAY_COUNT(sDexTimes)) NexusPageText(48,131,sDexTimes[p->arg1],10);
        else NexusPageNumber(48,131,p->arg1,5);
        break;
    case IF_NATURE:
        if(p->arg1<NUM_NATURES) NexusPageTextRole(48,131,gNaturesInfo[p->arg1].name,35,TRUE);
        else NexusPageNumber(48,131,p->arg1,5);
        break;
    case IF_WEATHER:
        if(p->arg1<WEATHER_COUNT) NexusPageTextRole(48,131,sDexWeatherNames[p->arg1],35,TRUE);
        else NexusPageNumber(48,131,p->arg1,5);
        break;
    case IF_REGION: case IF_NOT_REGION:
        if(p->arg1<REGIONS_COUNT) NexusPageTextRole(48,131,sDexRegionNames[p->arg1],35,TRUE);
        else NexusPageNumber(48,131,p->arg1,5);
        break;
    case IF_IN_MAPSEC:
        if(p->arg1<MAPSEC_NONE && NexusKnownMapSection(p->arg1))
        {u8 name[64];GetMapNameGeneric(name,p->arg1);NexusPageTextRole(48,131,name,35,TRUE);}
        else NexusPageTextRole(48,131,sDexUnknown,35,TRUE);
        break;
    case IF_IN_MAP:
        if(p->arg1==MAP_PETALBURG_WOODS) NexusPageTextRole(48,131,sDexWoods,35,TRUE);
        else if(p->arg1==MAP_SHOAL_CAVE_LOW_TIDE_ICE_ROOM) NexusPageTextRole(48,131,sDexIceRoom,35,TRUE);
        else NexusPageNumber(48,131,p->arg1,5);
        break;
    case IF_HOLD_ITEM: NexusPageText(48,131,GetItemName(p->arg1),35);break;
    case IF_SPECIES_IN_PARTY: case IF_TRADE_PARTNER_SPECIES:
        NexusPageText(48,131,NexusDexKnownSpecies(p->arg1)?GetSpeciesName(p->arg1):sDexUnknown,35);break;
    case IF_KNOWS_MOVE: NexusPageText(48,131,GetMoveName(p->arg1),35);break;
    case IF_TYPE_IN_PARTY: case IF_KNOWS_MOVE_TYPE:
        if(p->arg1<NUMBER_OF_MON_TYPES) NexusPageText(48,131,gTypesInfo[p->arg1].name,20);
        else NexusPageNumber(48,131,p->arg1,5);
        break;
    case IF_USED_MOVE_X_TIMES:
        NexusPageText(48,131,GetMoveName(p->arg1),24);NexusPageNumber(156,131,p->arg2,5);break;
    case IF_BAG_ITEM_COUNT:
        NexusPageText(48,131,GetItemName(p->arg1),24);NexusPageNumber(156,131,p->arg2,5);break;
    case IF_DEFEAT_X_WITH_ITEMS:
        NexusPageTextRole(48,131,NexusDexKnownSpecies(p->arg1)?GetSpeciesName(p->arg1):sDexUnknown,13,TRUE);
        NexusPageTextRole(104,131,GetItemName(p->arg2),17,TRUE);
        NexusPageNumber(176,131,p->arg3,4);break;
    default: NexusPageNumber(48,131,p->arg1,5);break;
    }
}
static bool8 NexusDexEvolutionDraw(enum Species species)
{
    enum Species source;
    const struct Evolution *e=NexusDexFamilyAt(species,sNexusDexRow,&sNexusDexRows,&source);
    bool8 known,sourceKnown,sourceCaught;
    sNexusDexConditionCount=0;
    if(e==NULL){NexusPageText(48,117,sDexNoPaths,25);return TRUE;}
    known=NexusDexKnownSpecies(e->targetSpecies);
    sourceKnown=NexusDexKnownSpecies(source);
    sourceCaught=sourceKnown && GetSetPokedexFlag(SpeciesToNationalPokedexNum(source),FLAG_GET_CAUGHT);
    NexusDexLineageIndex(sNexusDexRows);
    NexusPageTextRole(121,77,known?GetSpeciesName(e->targetSpecies):sDexUnknown,18,TRUE);
    NexusPageSection(121,86,sDexSource,4);
    NexusPageTextRole(141,86,sourceKnown?GetSpeciesName(source):sDexUnknown,13,TRUE);
    if(!sourceCaught)
    {
        NexusPageTextRole(48,117,sDexSourceLocked,35,TRUE);
        return known?NexusDexPortrait(e->targetSpecies):TRUE;
    }
    NexusPageText(121,104,e->method<ARRAY_COUNT(sDexMethods)?sDexMethods[e->method]:sDexUnknown,18);
    if(e->method==EVO_LEVEL || e->method==EVO_LEVEL_BATTLE_ONLY)
    {if(e->param){NexusPageText(48,117,sDexLevelReq,10);NexusPageNumber(96,117,e->param,3);}else NexusPageTextRole(48,117,sDexAnyLevel,35,TRUE);}
    else if(e->method==EVO_ITEM)
    {NexusPageText(48,117,sDexItemReq,9);NexusPageText(88,117,GetItemName(e->param),25);}
    else if(e->method==EVO_SPLIT_FROM_EVO)
    {NexusPageText(48,117,sDexSplit,11);NexusPageTextRole(96,117,NexusDexKnownSpecies(e->param)?GetSpeciesName(e->param):sDexUnknown,23,TRUE);}
    else if(e->method==EVO_SCRIPT_TRIGGER || e->method==EVO_SPIN)
    {
        NexusPageText(48,117,sDexReq,12);
        if(e->method==EVO_SCRIPT_TRIGGER && e->param<ARRAY_COUNT(sDexTriggerNames)) NexusPageTextRole(96,117,sDexTriggerNames[e->param],23,TRUE);
        else if(e->method==EVO_SPIN && e->param<ARRAY_COUNT(sDexSpinNames)) NexusPageTextRole(96,117,sDexSpinNames[e->param],23,TRUE);
        else NexusPageNumber(104,117,e->param,5);
    }
    if(e->params!=NULL) while(e->params[sNexusDexConditionCount].condition!=CONDITIONS_END) sNexusDexConditionCount++;
    if(sNexusDexConditionCount)
    {
        if(sNexusDexCondition>=sNexusDexConditionCount)sNexusDexCondition=0;
        NexusPageNumber(148,124,sNexusDexCondition+1,3);NexusPageText(161,124,sDexOf,2);NexusPageNumber(174,124,sNexusDexConditionCount,3);
        NexusDexConditionDraw(&e->params[sNexusDexCondition]);
    }
    else NexusPageText(48,131,sDexNoReq,23);
    if(known) return NexusDexPortrait(e->targetSpecies);
    NexusPageText(54,78,sDexUnknown,12);return TRUE;
}
static bool8 NexusDexFormsDraw(enum Species species)
{
    enum Species form=NexusDexFormAt(species,sNexusDexRow,&sNexusDexRows);
    if(form==SPECIES_NONE){sNexusDexRows=0;NexusPageText(48,78,sDexNoForms,16);return TRUE;}
    NexusDexLineageIndex(sNexusDexRows);
    NexusPageTextRole(121,77,GetSpeciesName(form),18,TRUE);
    NexusPageText(121,86,sDexFormId,2);
    NexusPageNumber(137,86,GetFormIdFromFormSpeciesId(form),3);
    NexusPageText(121,104,gTypesInfo[GetSpeciesType(form,0)].name,8);
    if(GetSpeciesType(form,0)!=GetSpeciesType(form,1)) NexusPageText(157,104,gTypesInfo[GetSpeciesType(form,1)].name,9);
    return NexusDexPortrait(form);
}
