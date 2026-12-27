// Dedicated read-only Nexus Drive species scanner. No vanilla assets modified.
#define NEXUS_DEX_TABS 9
#define NEXUS_DEX_MOVE_ROWS 7
EWRAM_DATA static u8 sNexusDexTab = 0;
EWRAM_DATA static u16 sNexusDexRow = 0, sNexusDexRows = 0;
EWRAM_DATA static bool8 sNexusDexDetail=FALSE;
EWRAM_DATA static u8 sNexusDexAbility=0;
static const u8 sDexInspect[] = _("A INFO LR TAB B BACK");
static const u8 sDexDetailHelp[] = _("LEFT RIGHT ENTRY B BACK");
static const u8 sDexAbilities[] = _("ABILITY ANALYSIS");
static const u8 sDexHidden[] = _("HIDDEN ABILITY");
static const u8 sDexStandard[] = _("STANDARD ABILITY");
static const u8 sDexScan[] = _("SCAN");
static const u8 sDexStats[] = _("BIO DATA");
static const u8 sDexLevel[] = _("LEVEL MOVES");
static const u8 sDexTeach[] = _("TEACHABLE");
static const u8 sDexEgg[] = _("EGG MOVES");
static const u8 sDexLocked[] = _("CAPTURE TO UNLOCK DATA");
static const u8 sDexNoPortrait[] = _("NO IMAGE BUFFER");
static const u8 sDexNone[] = _("NO RECORDS");
static const u8 sDexEmptyHelp[] = _("ENCOUNTER POKEMON TO BEGIN");
static const u8 sDexDash[] = _("-");
static const u8 sDexHabitatFooter[] = _("LR TAB B BACK");

#include "nexus_dex_habitat.inc"
// The field is frozen while the scanner is open. Reuse the last resolved
// selection when switching tabs, inspecting moves or scrolling details.
// New scanner entry and search changes invalidate this tiny cache.
static struct {u16 offset,number;enum NationalDexOrder national;enum Species species;u8 letter,ownership,type,sort;bool8 full,valid;} sNxDexCache;
static void NexusDexInvalidate(void){sNxDexCache.valid=FALSE;}
static enum Species NexusDexSelected(enum NationalDexOrder *national, u16 *number)
{
    bool32 full=IsNationalPokedexEnabled();
    u16 i,seen=0,limit=sNexusDexSort?ARRAY_COUNT(gPokedexOrder_Alphabetical):full?NATIONAL_DEX_COUNT:REGIONAL_DEX_COUNT;
    enum Species result=SPECIES_NONE;
    if(sNxDexCache.valid && sNxDexCache.offset==sNexusCatalogOffset && sNxDexCache.full==full
       && sNxDexCache.letter==sNexusDexLetter && sNxDexCache.ownership==sNexusDexOwnership
       && sNxDexCache.type==sNexusDexType && sNxDexCache.sort==sNexusDexSort)
    {*national=sNxDexCache.national;*number=sNxDexCache.number;return sNxDexCache.species;}
    *national=NATIONAL_DEX_NONE; *number=0;
    sNexusDexSeenTotal=sNexusDexCaughtTotal=0;
    for(i=1;i<=limit;i++)
    {
        enum NationalDexOrder n=sNexusDexSort?gPokedexOrder_Alphabetical[sNexusDexSort==2?limit-i:i-1]:full?i:RegionalToNationalOrder(i);
        u16 dexNumber;
        enum Species candidate;
        if(n==NATIONAL_DEX_NONE || n>NATIONAL_DEX_COUNT || !GetSetPokedexFlag(n,FLAG_GET_SEEN))continue;
        dexNumber=full?n:sNexusDexSort?NationalToRegionalOrder(n):i;
        if(!dexNumber || (!full && dexNumber>REGIONAL_DEX_COUNT))continue;
        candidate=NationalPokedexNumToSpecies(n);
        if(candidate==SPECIES_NONE || !IsSpeciesEnabled(candidate))continue;
        sNexusDexSeenTotal++;
        if(GetSetPokedexFlag(n,FLAG_GET_CAUGHT))sNexusDexCaughtTotal++;
        if(!NexusDexFilterMatch(n,candidate))continue;
        if(seen==sNexusCatalogOffset) {result=candidate;*national=n;*number=dexNumber;}
        seen++;
    }
    sNexusCatalogTotal=seen;
    sNxDexCache.offset=sNexusCatalogOffset;sNxDexCache.full=full;
    sNxDexCache.letter=sNexusDexLetter;sNxDexCache.ownership=sNexusDexOwnership;
    sNxDexCache.type=sNexusDexType;sNxDexCache.sort=sNexusDexSort;
    sNxDexCache.national=*national;sNxDexCache.number=*number;sNxDexCache.species=result;sNxDexCache.valid=TRUE;
    return result;
}
static bool8 NexusDexPortrait(enum Species species)
{
    u8 *pic=AllocZeroedUnchecked(MON_PIC_SIZE*MAX_MON_PIC_FRAMES);
    u8 x,y,i,fill=0;
    u16 used=0;
    ALIGNED(4) u16 palette[16];
    if(pic==NULL || sNexusPageCount+64>MV_TOTAL_TILES) {if(pic) Free(pic);return FALSE;}
    LoadSpecialPokePic(pic,species,0,TRUE);
    // 64x64 native first front frame; no resampling or alteration of colored pixels.
    // Palette bank 14 is already owned/restored by the radial menu.
    MvCopy16(GetMonSpritePalFromSpeciesAndPersonality(species,FALSE,0),palette,32);
    for(u16 j=0;j<MON_PIC_SIZE;j++) used|=(1<<(pic[j]&15))|(1<<(pic[j]>>4));
    for(i=1;i<16;i++) if(!(used&(1<<i))) {fill=i;break;}
    if(fill)
    {
        palette[fill]=RGB(2,7,12);
        for(u16 j=0;j<MON_PIC_SIZE;j++)
        { if(!(pic[j]&15)) pic[j]|=fill; if(!(pic[j]&240)) pic[j]|=fill<<4; }
    }
    LoadPalette(palette,14*16,32);
    for(y=0;y<8;y++) for(x=0;x<8;x++)
    {
        MvCopy16(pic+(y*8+x)*32,sNexusPageTiles[sNexusPageCount],32);
        sMvMap[(6+y)*32+6+x]=0xE000|sNexusPageCount++;
    }
    Free(pic);
    sMvDexPortrait=TRUE;
    return TRUE;
}
#include "nexus_dex_lineage.inc"
static const u8 *const sDexTabs[] = {sDexScan,sDexStats,sDexLevel,sDexTeach,sDexEgg,sDexEvolution,sDexForms,sDexHabitat,sDexSearch};
static void NexusDexDecimal(u8 x,u8 y,u32 tenths)
{
    u8 buf[12];u8 *end=ConvertIntToDecimalStringN(buf,tenths/10,STR_CONV_MODE_LEFT_ALIGN,5);
    *end++=CHAR_PERIOD;*end++=CHAR_0+tenths%10;*end=EOS;
    NexusPageText(x,y,buf,7);
}
static void NexusDexDescription(const u8 *p)
{
    // Reflow plain Pokédex text at word boundaries. Newlines become spaces.
    u16 line=0,guard=0;
    u8 out[36],len;
    while(*p!=EOS && guard<1024)
    {
        const u8 *start=p;u8 lastSpace=0xFF;
        len=0;
        while(*p!=EOS && len<35 && guard<1024)
        {
            u8 c=*p;
            if(c==CHAR_NEWLINE) c=CHAR_SPACE;
            else if(c>=CHAR_PROMPT_SCROLL) break;
            if(c==CHAR_SPACE) lastSpace=len;
            out[len++]=c;p++;guard++;
        }
        if(len==35 && *p!=EOS && *p!=CHAR_SPACE && *p!=CHAR_NEWLINE && lastSpace!=0xFF && lastSpace>0)
        {p=start+lastSpace+1;len=lastSpace;}
        if(!len) break;
        out[len]=EOS;
        if(line>=sNexusDexRow && line-sNexusDexRow<3)
            NexusPageTextRole(48,117+(line-sNexusDexRow)*7,out,35,TRUE);
        line++;
        while(*p==CHAR_SPACE || *p==CHAR_NEWLINE) {p++;guard++;}
        if(*p>=CHAR_PROMPT_SCROLL && *p!=EOS) break;
    }
    sNexusDexRows=line;
}
static void NexusDexStatsDraw(enum Species species)
{
    u16 v[6]={GetSpeciesBaseHP(species),GetSpeciesBaseAttack(species),GetSpeciesBaseDefense(species),GetSpeciesBaseSpAttack(species),GetSpeciesBaseSpDefense(species),GetSpeciesBaseSpeed(species)};
    u8 i,x,y;
    for(i=0;i<6;i++)
    {
        y=49+i*9;
        for(x=0;x<min(76,(v[i]*76+254)/255);x++) {NexusPagePixel(88+x,y+1,3);NexusPagePixel(88+x,y+2,1);NexusPagePixel(88+x,y+3,3);}
        NexusPageNumber(171,y,v[i],3);
    }
    for(i=0;i<3;i++)
    {
        enum Ability a=GetSpeciesAbility(species,i);
        NexusPageTextRole(91,110+i*9,a==ABILITY_NONE?sDexDash:gAbilitiesInfo[a].name,24,TRUE);
    }
}
// Bound the native sentinel-terminated lists, including absent optional learnsets.
static enum Move NexusDexMoveAt(enum Species species,u8 tab,u16 index,u16 *count)
{
    const struct LevelUpMove *levels=tab==2?GetSpeciesLevelUpLearnset(species):NULL;
    const u16 *list=tab==3?GetSpeciesTeachableLearnset(species):tab==4?GetSpeciesEggMoves(species):NULL;
    enum Move result=MOVE_NONE;
    u16 i=0;
    if(levels || list)for(;i<1024;i++)
    {
        enum Move move=levels?levels[i].move:list[i];
        if(move==MOVE_UNAVAILABLE)break;
        if(i==index)result=move;
    }
    *count=i;return result;
}
static void NexusDexDetailDraw(enum Species species)
{
    u8 x;
    NexusPartyBlank(6,5,23,16,54);
    NexusPartyFooter(sDexDetailHelp,54);
    for(x=50;x<190;x++)
    {NexusPagePixel(x,57,x<72?3:5);NexusPagePixel(x,94,x<72?3:5);}
    if(sNexusDexTab==1)
    {
        enum Ability ability=GetSpeciesAbility(species,sNexusDexAbility);
        NexusPageSection(50,49,sDexAbilities,30);
        NexusPageSection(50,65,sNexusDexAbility==2?sDexHidden:sDexStandard,30);
        NexusPageNumber(171,65,sNexusDexAbility+1,1);
        NexusPageTextRole(50,79,ability==ABILITY_NONE?sDexNone:gAbilitiesInfo[ability].name,34,TRUE);
        if(ability!=ABILITY_NONE && gAbilitiesInfo[ability].description)NexusMoveDescription(gAbilitiesInfo[ability].description);
    }
    else
    {
        enum Move move=NexusDexMoveAt(species,sNexusDexTab,sNexusDexRow,&sNexusDexRows);
        NexusPageSection(50,49,sNPMoveDetailTitle,30);
        if(move!=MOVE_NONE)
        {
            enum DamageCategory cat=GetMoveCategory(move);
            NexusPageTextRole(50,61,GetMoveName(move),34,TRUE);
            NexusPageSection(50,71,sNPMoveType,4);
            NexusPageTextRole(50,79,gTypesInfo[GetMoveType(move)].name,12,TRUE);
            NexusPageSection(112,71,sNPMoveCategory,8);
            NexusPageTextRole(112,79,cat==DAMAGE_CATEGORY_PHYSICAL?sNPPhysical:cat==DAMAGE_CATEGORY_SPECIAL?sNPSpecial:sNPStatusMove,12,TRUE);
            NexusPageSection(50,88,sNPPp,2);NexusPageNumber(63,88,GetMovePP(move),3);
            NexusPageSection(97,88,sNPPower,3);if(GetMovePower(move))NexusPageNumber(113,88,GetMovePower(move),3);else NexusPageText(113,88,sNexusNoMove,1);
            NexusPageSection(145,88,sNPAccuracy,3);if(GetMoveAccuracy(move))NexusPageNumber(161,88,GetMoveAccuracy(move),3);else NexusPageText(161,88,sNexusNoMove,1);
            NexusMoveDescription(GetMoveDescription(move));
        }
        else NexusPageText(50,65,sDexNone,10);
    }
}
static void NexusDexMovesDraw(enum Species species)
{
    const struct LevelUpMove *levels=GetSpeciesLevelUpLearnset(species);
    const u16 *list=sNexusDexTab==3?GetSpeciesTeachableLearnset(species):GetSpeciesEggMoves(species);
    u16 i;
    if(sNexusDexTab==2?!levels:!list){sNexusDexRows=0;NexusPageText(67,59,sDexNone,10);return;}
    for(i=0;i<1024;i++)
    {
        enum Move move=sNexusDexTab==2?levels[i].move:list[i];
        if(move==MOVE_UNAVAILABLE) break;
        if(i>=sNexusDexRow && i-sNexusDexRow<NEXUS_DEX_MOVE_ROWS)
        {
            u8 y=57+(i-sNexusDexRow)*11;
            if(sNexusDexTab==2) NexusPageNumber(49,y,levels[i].level,3);
            NexusPageTextRole(67,y,GetMoveName(move),20,TRUE);
            NexusPageNumber(154,y,GetMovePower(move),3);
            NexusPageNumber(174,y,GetMoveAccuracy(move),3);
        }
    }
    sNexusDexRows=i;
    if(!i) NexusPageText(67,59,sDexNone,10);
    else NexusSelectTiles(6,7,23,7);
}
static bool8 NexusDexDraw(void)
{
    enum NationalDexOrder national;
    u16 number;
    enum Species species=NexusDexSelected(&national,&number);
    u8 page=min(sNexusDexTab,2),ok;
    bool8 caught=species!=SPECIES_NONE && GetSetPokedexFlag(national,FLAG_GET_CAUGHT);
    MvGlassClose();sMvDexPortrait=FALSE;sNexusDexRows=0;sNexusDexConditionCount=0;
    sNexusPageTiles=AllocUnchecked(MV_TILE_BYTES);
    if(!sNexusPageTiles) return FALSE;
    sNexusPageOverflow=FALSE;
    if(sNexusDexTab>=7)
    {
        page=sNexusDexTab-7;sNexusPageCount=sNexusPageBase=gNexusHabitatCounts[page];
        MvCopy16(gNexusHabitatTiles[page],sNexusPageTiles,sNexusPageBase*32);
        MvCopy16(gNexusHabitatMaps[page],sMvMap,sizeof(sMvMap));
    }
    else if(sNexusDexTab>=5)
    {
        page=sNexusDexTab-5;sNexusPageCount=sNexusPageBase=gNexusLineageCounts[page];
        MvCopy16(gNexusLineageTiles[page],sNexusPageTiles,sNexusPageBase*32);
        MvCopy16(gNexusLineageMaps[page],sMvMap,sizeof(sMvMap));
    }
    else
    {
        sNexusPageCount=sNexusPageBase=gNexusDexCounts[page];
        MvCopy16(gNexusDexTiles[page],sNexusPageTiles,sNexusPageBase*32);
        MvCopy16(gNexusDexMaps[page],sMvMap,sizeof(sMvMap));
    }
    NexusLoadOverlayPalette();
    NexusSelectionPalette(sMvNexusLogoTick);
    NexusPageSection(48,37,sDexTabs[sNexusDexTab],12);
    NexusSelectTiles(6,4,11,5);
    NexusPageNumber(103,37,number,4);
    NexusPageTextRole(124,37,species==SPECIES_NONE?sDexNone:GetSpeciesName(species),17,TRUE);
    if(sNexusDexTab>=7) NexusPageTextRole(48,139,sDexHabitatFooter,20,TRUE);
    if(sNexusDexTab==8) NexusDexSearchDraw(species);
    else if(species!=SPECIES_NONE && sNexusDexTab==0)
    {
        NexusPageText(121,49,caught?sNexusCaught:sNexusSeen,5);
        if(caught)
        {
            NexusPageTextRole(121,57,GetSpeciesCategory(species),17,TRUE);
            NexusDexDecimal(121,76,GetSpeciesHeight(species));
            NexusDexDecimal(121,96,GetSpeciesWeight(species));
            NexusPageText(121,104,gTypesInfo[GetSpeciesType(species,0)].name,8);
            if(GetSpeciesType(species,0)!=GetSpeciesType(species,1))
                NexusPageText(157,104,gTypesInfo[GetSpeciesType(species,1)].name,9);
            NexusDexDescription(GetSpeciesPokedexDescription(species));
        }
        else NexusPageText(48,117,sDexLocked,22);
        // Portrait is installed last; its map tiles cannot be copied by NexusPagePixel.
        if(!NexusDexPortrait(species)) NexusPageTextRole(49,85,sDexNoPortrait,16,TRUE);
    }
    else if(species==SPECIES_NONE || !caught) NexusPageText(49,112,species==SPECIES_NONE?sDexNone:sDexLocked,22);
    else if(sNexusDexDetail && sNexusDexTab>=1 && sNexusDexTab<=4) NexusDexDetailDraw(species);
    else if(sNexusDexTab==1) NexusDexStatsDraw(species);
    else if(sNexusDexTab==5) {if(!NexusDexEvolutionDraw(species)) sNexusPageOverflow=TRUE;}
    else if(sNexusDexTab==6) {if(!NexusDexFormsDraw(species)) sNexusPageOverflow=TRUE;}
    else if(sNexusDexTab==7) NexusHabitatDraw(species);
    else NexusDexMovesDraw(species);
    // Empty scanner is a usable custom screen, not a silent rejected input.
    if(sNexusDexTab==0 && !sNexusDexSeenTotal) NexusPageTextRole(48,139,sDexEmptyHelp,27,TRUE);
    if(caught && !sNexusDexDetail && sNexusDexTab>=1 && sNexusDexTab<=4)NexusPartyFooter(sDexInspect,54);
    if(sNexusPageOverflow){FREE_AND_SET_NULL(sNexusPageTiles);return FALSE;}
    MvCopy16(sNexusPageTiles,(void *)BG_CHAR_ADDR(2),sNexusPageCount*32);
    MvDrawMap();
    ok=MvPanelGlassOpen(&sNexusPageTiles[0][0],sNexusPageCount);
    FREE_AND_SET_NULL(sNexusPageTiles);
    return ok;
}
static bool8 NexusDexInput(void)
{
    bool8 changed=FALSE;
    u8 i,step=sNexusDexTab==7?NEXUS_HABITAT_ROWS:sNexusDexTab>=1?1:3;
    MvGlassApply();
    sMvNexusLogoTick=(sMvNexusLogoTick+(NexusReducedMotion()?0:1))%128;
    NexusSelectionPalette(sMvNexusLogoTick);
    if((sMvNexusLogoTick&7)==0) NexusRenderLogo(MV_PARTY_LOGO_FIRST,gNexusDriveLogoFrames[sMvNexusLogoTick/8]);
    if(sNexusDexDetail && JOY_NEW(B_BUTTON) && !JOY_NEW(START_BUTTON)){sNexusDexDetail=FALSE;PlaySE(SE_SELECT);if(!NexusDexDraw())MvSystemFallback();return FALSE;}
    if(JOY_NEW(B_BUTTON|START_BUTTON))
    {
        sMvCatalogPage=FALSE;sMvDexPortrait=FALSE;MvSystemReturn();
        if(sMvActive && JOY_NEW(START_BUTTON)) sMvClosing=TRUE;
        return FALSE;
    }
    if(JOY_NEW(SELECT_BUTTON))
    {
        // The custom scanner supports an empty list; the original Dex does not.
        if(!GetNationalPokedexCount(FLAG_GET_SEEN)){PlaySE(SE_FAILURE);return FALSE;}
        for(i=0;i<sNumStartMenuActions;i++) if(sCurrentStartMenuActions[i]==MENU_ACTION_POKEDEX)
        {MvClose();sStartMenuCursorPos=i;PlaySE(SE_SELECT);gMenuCallback=sStartMenuItems[MENU_ACTION_POKEDEX].func.u8_void;FadeScreen(FADE_TO_BLACK,0);return FALSE;}
        PlaySE(SE_FAILURE);return FALSE;
    }
    if(JOY_NEW(A_BUTTON))
    {
        enum NationalDexOrder n;u16 number;enum Species species=NexusDexSelected(&n,&number);
        if(sNexusDexTab==8)
        {sNexusDexSearchField=(sNexusDexSearchField+1)%4;changed=TRUE;}
        else if(species!=SPECIES_NONE && sNexusDexTab>=1 && sNexusDexTab<=4 && GetSetPokedexFlag(n,FLAG_GET_CAUGHT))
        {sNexusDexDetail=!sNexusDexDetail;changed=TRUE;}
        else if(sNexusDexTab==5)
        {if(sNexusDexConditionCount){sNexusDexCondition=(sNexusDexCondition+1)%sNexusDexConditionCount;changed=TRUE;}}
        else if(species!=SPECIES_NONE)
        {
            if(sNexusDexTab==6 && GetSetPokedexFlag(n,FLAG_GET_CAUGHT))
            {u16 count;enum Species form=NexusDexFormAt(species,sNexusDexRow,&count);if(form!=SPECIES_NONE) species=form;}
            PlayCry_Normal(species,0);
        }
    }
    if(JOY_NEW(L_BUTTON|R_BUTTON))
    {sNexusDexTab=(sNexusDexTab+(JOY_NEW(L_BUTTON)?NEXUS_DEX_TABS-1:1))%NEXUS_DEX_TABS;sNexusDexRow=0;sNexusDexCondition=0;sNexusDexDetail=FALSE;sNexusDexAbility=0;changed=TRUE;}
    else if(JOY_NEW(DPAD_UP) && sNexusCatalogOffset>0)
    {sNexusCatalogOffset--;sNexusDexRow=0;sNexusDexCondition=0;sNexusDexDetail=FALSE;sNexusDexAbility=0;changed=TRUE;}
    else if(JOY_NEW(DPAD_DOWN) && sNexusCatalogOffset+1<sNexusCatalogTotal)
    {sNexusCatalogOffset++;sNexusDexRow=0;sNexusDexCondition=0;sNexusDexDetail=FALSE;sNexusDexAbility=0;changed=TRUE;}
    else if(sNexusDexTab==8 && JOY_NEW(DPAD_LEFT|DPAD_RIGHT))
    {
        bool8 left=JOY_NEW(DPAD_LEFT)!=0;
        switch(sNexusDexSearchField)
        {
        case 0:sNexusDexLetter=(sNexusDexLetter+(left?26:1))%27;break;
        case 1:sNexusDexOwnership=(sNexusDexOwnership+(left?NEXUS_DEX_FILTER_COUNT-1:1))%NEXUS_DEX_FILTER_COUNT;break;
        case 2:sNexusDexType=(sNexusDexType+(left?NUMBER_OF_MON_TYPES:1))%(NUMBER_OF_MON_TYPES+1);break;
        case 3:sNexusDexSort=(sNexusDexSort+(left?ARRAY_COUNT(sDexSortLabels)-1:1))%ARRAY_COUNT(sDexSortLabels);break;
        }
        sNexusCatalogOffset=0;sNexusDexRow=0;sNexusDexCondition=0;changed=TRUE;
    }
    else if(sNexusDexDetail && sNexusDexTab==1 && JOY_NEW(DPAD_LEFT|DPAD_RIGHT))
    {sNexusDexAbility=(sNexusDexAbility+(JOY_NEW(DPAD_LEFT)?2:1))%3;changed=TRUE;}
    else if(JOY_NEW(DPAD_LEFT) && sNexusDexRow>=step)
    {sNexusDexRow-=step;sNexusDexCondition=0;changed=TRUE;}
    else if(JOY_NEW(DPAD_RIGHT) && sNexusDexRow+step<sNexusDexRows)
    {sNexusDexRow+=step;sNexusDexCondition=0;changed=TRUE;}
    if(changed){PlaySE(SE_SELECT);if(!NexusDexDraw()) MvSystemFallback();}
    return FALSE;
}
