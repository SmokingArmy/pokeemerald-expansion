// Nexus Drive field-overlay pages. Included only by start_menu.c; all vanilla
// party, battle and summary graphics are untouched. Shared shell and logo are
// sourced from the dedicated Multiverse graphics library.
EWRAM_DATA static u8 (*sNexusPageTiles)[32] = NULL;
EWRAM_DATA static u16 sNexusPageCount = 0, sNexusPageBase = 0;
EWRAM_DATA static bool8 sNexusPageOverflow = FALSE, sNexusSummary = FALSE;
EWRAM_DATA static u8 sNexusPartyCursor = 0;
enum { NP_GRID, NP_ACTION, NP_SWITCH, NP_STATS, NP_HIDDEN, NP_IDENTITY, NP_MOVES, NP_CONTEST, NP_MOVE_DETAIL, NP_MOVE_SWAP, NP_HELD, NP_TAKE_CONFIRM, NP_HELD_RESULT, NP_RELEARN_LIST, NP_RELEARN_SLOT, NP_RELEARN_CONFIRM, NP_RELEARN_RESULT, NP_FIELD };
EWRAM_DATA static u8 sNexusPartyMode=NP_GRID, sNexusPartyAction=0, sNexusPartyOrigin=0;
// Native field party menu swaps the full Pokemon records (not the battle-order indices).
static bool8 NexusPartyCanSwap(u8 a,u8 b)
{
    return MvNormal() && !gMain.inBattle && a<PARTY_SIZE && b<PARTY_SIZE && a!=b
        && GetMonData(&gParties[B_TRAINER_PLAYER][a],MON_DATA_SPECIES)
        && GetMonData(&gParties[B_TRAINER_PLAYER][b],MON_DATA_SPECIES);
}
static bool8 NexusPartyCommitSwap(u8 a,u8 b)
{
    if(!NexusPartyCanSwap(a,b)) return FALSE;
    SwapPartyPokemon(&gParties[B_TRAINER_PLAYER][a], &gParties[B_TRAINER_PLAYER][b]);
    return TRUE;
}

EWRAM_DATA static u8 sNexusMoveCursor=0, sNexusMoveOrigin=0;
// Swap the complete move slot, including its two-bit PP Up count, matching the native summary.
static bool8 NexusMoveSwap(u8 slot,u8 a,u8 b)
{
    struct Pokemon *mon;
    if(!MvNormal() || gMain.inBattle || InBattleFactory() || InSlateportBattleTent()
        || slot>=PARTY_SIZE || a>=MAX_MON_MOVES || b>=MAX_MON_MOVES || a==b) return FALSE;
    mon=&gParties[B_TRAINER_PLAYER][slot];
    if(!GetMonData(mon,MON_DATA_SPECIES) || GetMonData(mon,MON_DATA_IS_EGG)
       || GetMonData(mon,MON_DATA_SANITY_IS_BAD_EGG)) return FALSE;
    if(!GetMonData(mon,MON_DATA_MOVE1+a) || !GetMonData(mon,MON_DATA_MOVE1+b)) return FALSE;
    SwapBoxMonMoveSlots(&mon->box,a,b);
    return TRUE;
}
static void NexusPagePixel(u16 x, u16 y, u8 color)
{
    u16 *entry, tile;
    u8 *p;
    if (x >= 240 || y >= 160) return;
    entry = &sMvMap[(y/8)*32+x/8];
    tile = *entry & 0x3FF;
    if (tile < sNexusPageBase)
    {
        if (sNexusPageCount >= MV_TOTAL_TILES) { sNexusPageOverflow = TRUE; return; }
        MvCopy16(sNexusPageTiles[tile], sNexusPageTiles[sNexusPageCount], 32);
        tile = sNexusPageCount++;
        *entry = (*entry & 0xF000) | tile;
    }
    p = &sNexusPageTiles[tile][(y%8)*4+(x%8)/2];
    if (x&1) *p = (*p & 15) | (color<<4); else *p = (*p & 240) | color;
}
// Native 3x5 pixel glyphs. Keep punctuation legible without new tiles/assets.
static u16 NexusPageGlyph(u8 c)
{
    if(c>=CHAR_0 && c<=CHAR_9) return sMvGlyphs[c-CHAR_0];
    if(c>=CHAR_A && c<=CHAR_Z) return sMvGlyphs[10+c-CHAR_A];
    if(c>=CHAR_a && c<=CHAR_z) return sMvGlyphs[10+c-CHAR_a];
    switch(c)
    {
    case CHAR_COLON: return sMvGlyphs[36];
    case CHAR_HYPHEN: return sMvGlyphs[37];
    case CHAR_PLUS: return 0x05D0;
    case CHAR_SLASH: return 0x1294;
    case CHAR_PERCENT: return 0x52A5;
    case CHAR_PERIOD: return 0x0002;
    case CHAR_COMMA: return 0x0014;
    case CHAR_SGL_QUOTE_LEFT: case CHAR_SGL_QUOTE_RIGHT: return 0x2400;
    case CHAR_DBL_QUOTE_LEFT: case CHAR_DBL_QUOTE_RIGHT: return 0x5A00;
    case CHAR_EXCL_MARK: return 0x2482;
    case CHAR_QUESTION_MARK: return 0x7282;
    case CHAR_LEFT_PAREN: return 0x2922;
    case CHAR_RIGHT_PAREN: return 0x4494;
    case CHAR_EQUALS: return 0x0E38;
    case CHAR_AMPERSAND: return 0x2AAB;
    case CHAR_MULT_SIGN: return 0x0AA8;
    case CHAR_ELLIPSIS: return 0x0007;
    case CHAR_E_ACUTE: case CHAR_e_ACUTE: return sMvGlyphs[14];
    default: return 0;
    }
}
static void NexusPageTextRole(u8 x, u8 y, const u8 *str, u8 limit, u8 role)
{
    u8 pass,i,j,k;
    for (pass=0;pass<2;pass++) for (i=0;i<limit && str[i]!=EOS;i++)
    {
        u16 glyph=NexusPageGlyph(str[i]);
        if ((u16)x+i*4 >= 240) break;
        for(j=0;j<5;j++) for(k=0;k<3;k++)
            if(glyph & (1<<(14-j*3-k)))
                NexusPagePixel(x+i*4+k+(pass==0),y+j+(pass==0),pass==0?12:role==7?1:(role>=3?(role==3?2:role==4?6:11):role==2?10:(j<2?15:14)));
    }
}
static void NexusPageText(u8 x,u8 y,const u8 *str,u8 limit) { NexusPageTextRole(x,y,str,limit,FALSE); }
static void NexusPageSection(u8 x,u8 y,const u8 *str,u8 limit) { NexusPageTextRole(x,y,str,limit,2); }
static void NexusPageNumber(u8 x,u8 y,u32 n,u8 digits)
{
    u8 text[12];
    ConvertIntToDecimalStringN(text,n,STR_CONV_MODE_LEFT_ALIGN,digits);
    NexusPageTextRole(x,y,text,digits,TRUE);
}
static const u8 sNexusEmpty[] = _("EMPTY");
static const u8 sNexusEgg[] = _("EGG");
static const u8 sNexusLv[] = _("LV");
static const u8 sNexusHp[] = _("HP");
static const u8 sNexusFaint[] = _("FAINT");
static const u8 sNexusStatus[] = _("STATUS");
static const u8 sNexusSleep[] = _("SLP");
static const u8 sNexusPoison[] = _("PSN");
static const u8 sNexusBurn[] = _("BRN");
static const u8 sNexusFreeze[] = _("FRZ");
static const u8 sNexusParalysis[] = _("PAR");
static const u8 sNexusFrostbite[] = _("FROST");
static const u8 sNexusOk[] = _("OK");
static const u8 sNexusNoMove[] = _("-");
// Bank 14 is free in the party overlay: portraits are native OBJ sprites.
// Only health/status tiles use this bank. Keep UI text and fill indices identical
// to the overlay palette; reserve 2, 6, 11 (unused in these local tiles).
static u8 NexusHealthInk(u16 hp,u16 maxHp)
{
    if(!hp || !maxHp) return 11;
    if((u32)hp*2>maxHp) return 2;
    if((u32)hp*5>maxHp) return 6;
    return 11;
}
static void NexusHealthPalette(void)
{
    ALIGNED(4) u16 pal[16];
    MvCopy16(gMultiverseMenuFramePalette,pal,32);NexusOverlayPalette(pal);
    pal[2]=RGB(5,30,15);pal[6]=RGB(31,23,4);pal[11]=RGB(31,8,10);
    LoadPalette(pal,14*16,32);
}
static void NexusHealthTiles(u8 x,u8 y,u8 width,u8 height)
{
    u8 xx,yy;
    for(yy=y/8;yy<=(y+height-1)/8;yy++)for(xx=x/8;xx<=(x+width-1)/8;xx++)
        sMvMap[yy*32+xx]=(sMvMap[yy*32+xx]&0x0FFF)|0xE000;
}
static void NexusPartyHealth(u8 x,u8 y,u8 width,const struct MultiversePartySlot *slot)
{
    u8 i,filled=slot->maxHp?min(width,(slot->hp*width+(u32)slot->maxHp-1)/slot->maxHp):0;
    u8 ink=NexusHealthInk(slot->hp,slot->maxHp);
    for(i=0;i<width;i++) NexusPagePixel(x+i,y,i<filled?ink:12);
    for(i=0;i<width;i++) NexusPagePixel(x+i,y+1,i<filled?ink:12);
    NexusHealthTiles(x,y,width,2);
}
static void NexusPartyCard(u8 i)
{
    u8 x=48+(i%3)*48, y=40+(i/3)*48;
    const struct MultiversePartySlot *slot=&sMvHud.party[i];
    u8 name[POKEMON_NAME_BUFFER_SIZE];
    if (!slot->species) { NexusPageText(x+14,y+20,sNexusEmpty,5); return; }
    if (slot->isEgg) { NexusPageText(x+18,y+2,sNexusEgg,3); return; }
    GetMonData(&gParties[B_TRAINER_PLAYER][i],MON_DATA_NICKNAME,name);
    NexusPageTextRole(x+3,y+2,name,10,TRUE);
    NexusPageText(x+3,y+40,sNexusLv,2);
    NexusPageNumber(x+12,y+40,slot->level,3);
    NexusPartyHealth(x+27,y+42,17,slot);
}
static const u8 *NexusStatusLabel(const struct MultiversePartySlot *slot, u32 status)
{
    if (!slot->hp) return sNexusFaint;
    if (status & STATUS1_SLEEP) return sNexusSleep;
    if (status & STATUS1_PSN_ANY) return sNexusPoison;
    if (status & STATUS1_BURN) return sNexusBurn;
    if (status & STATUS1_FREEZE) return sNexusFreeze;
    if (status & STATUS1_PARALYSIS) return sNexusParalysis;
    if (status & STATUS1_FROSTBITE) return sNexusFrostbite;
    return status ? sNexusStatus : sNexusOk;
}
static void NexusPartyData(void)
{
    static const u8 fields[]={MON_DATA_ATK,MON_DATA_DEF,MON_DATA_SPATK,MON_DATA_SPDEF,MON_DATA_SPEED};
    struct Pokemon *mon=&gParties[B_TRAINER_PLAYER][sNexusPartyCursor];
    const struct MultiversePartySlot *slot=&sMvHud.party[sNexusPartyCursor];
    u8 name[POKEMON_NAME_BUFFER_SIZE],i;
    GetMonData(mon,MON_DATA_NICKNAME,name);
    NexusPageTextRole(51,42,name,10,TRUE);
    NexusPageText(51,80,sNexusLv,2); NexusPageNumber(60,80,slot->level,3);
    NexusPageText(86,80,sNexusHp,2);
    NexusPageNumber(51,86,slot->hp,5);
    for(i=0;i<5;i++) NexusPagePixel(72+(i<2?2:i<4?1:0),86+i,3);
    NexusPageNumber(75,86,slot->maxHp,5);
    NexusPartyHealth(51,92,42,slot);
    NexusPageNumber(146,44,GetMonData(mon,fields[0]),5);
    for(i=1;i<5;i++) NexusPageNumber(146,44+i*10,GetMonData(mon,fields[i]),5);
    {
        u32 status=GetMonData(mon,MON_DATA_STATUS);
        const u8 *label=NexusStatusLabel(slot,status);
        // Independent semantic text ink, with the normal dark shadow.
        NexusPageTextRole(168,84,label,5,!slot->hp?5:status?4:3);
        NexusHealthTiles(168,84,20,6);
    }
    for(i=0;i<4;i++)
    {
        u16 move=GetMonData(mon,MON_DATA_MOVE1+i);
        NexusPageTextRole(61,100+i*10,move?GetMoveName(move):sNexusNoMove,25,TRUE);
    }
}
// Field-only held-item transfers. Native mail, replacement, and item-use
// handlers remain available. Use the data-level form-change API, never the
// native party UI helper (which touches sPartyMenuBoxes).
static bool8 NexusHeldFieldSafe(void)
{
    return MvNormal() && !gMain.inBattle && !InBattleFactory() && !InSlateportBattleTent()
        && !FlagGet(FLAG_STORING_ITEMS_IN_PYRAMID_BAG);
}
static bool8 NexusHeldMonValid(u8 slot)
{
    struct Pokemon *mon;
    if(slot>=PARTY_SIZE || !NexusHeldFieldSafe())return FALSE;
    mon=&gParties[B_TRAINER_PLAYER][slot];
    return GetMonData(mon,MON_DATA_SPECIES) && !GetMonData(mon,MON_DATA_IS_EGG)
        && !GetMonData(mon,MON_DATA_SANITY_IS_BAD_EGG);
}
static bool8 NexusHeldItemValid(enum Item item)
{
    return item>ITEM_NONE && item<ITEMS_COUNT && !ItemIsMail(item) && !GetItemImportance(item);
}
static bool8 NexusHeldTake(u8 slot,enum Item expected,u32 personality)
{
    struct Pokemon *mon;
    if(!NexusHeldMonValid(slot) || !NexusHeldItemValid(expected))return FALSE;
    mon=&gParties[B_TRAINER_PLAYER][slot];
    if(GetMonData(mon,MON_DATA_PERSONALITY)!=personality || GetMonData(mon,MON_DATA_HELD_ITEM)!=expected)return FALSE;
    if(TryTakeHeldItemToBag(mon)!=TAKE_OK)return FALSE;
    TryFormChange(mon,FORM_CHANGE_ITEM_HOLD,B_TRAINER_PLAYER);
    return TRUE;
}
static bool8 NexusHeldGive(u8 slot,enum Item item,u32 personality)
{
    struct Pokemon *mon;
    if(!NexusHeldMonValid(slot) || !NexusHeldItemValid(item))return FALSE;
    mon=&gParties[B_TRAINER_PLAYER][slot];
    if(GetMonData(mon,MON_DATA_PERSONALITY)!=personality || GetMonData(mon,MON_DATA_HELD_ITEM)!=ITEM_NONE)return FALSE;
    // Remove exactly one unit via the engine, including native bag bookkeeping.
    if(!TryGiveBagItemToEmptyMon(mon,item))return FALSE;
    TryFormChange(mon,FORM_CHANGE_ITEM_HOLD,B_TRAINER_PLAYER);
    return TRUE;
}
EWRAM_DATA static u8 sNexusHeldRow=0;
EWRAM_DATA static u16 sNexusHeldExpected=0;
EWRAM_DATA static u32 sNexusHeldPersonality=0;
EWRAM_DATA static bool8 sNexusHeldSuccess=FALSE;
// Digital level-up relearner. Match native summary configuration and learnset
// ordering. Do not enable egg/TM/tutor modes here; they retain native handling.
// sNexusRelearnMoves uses the main-menu HUD work union in start_menu.c.
EWRAM_DATA static u16 sNexusRelearnCount=0, sNexusRelearnCursor=0;
EWRAM_DATA static u16 sNexusRelearnMove=0, sNexusRelearnOld=0;
EWRAM_DATA static u32 sNexusRelearnPersonality=0;
EWRAM_DATA static u8 sNexusRelearnSlot=0, sNexusRelearnChoice=0;
EWRAM_DATA static bool8 sNexusRelearnSuccess=FALSE;
static bool8 NexusRelearnAllowed(u8 slot)
{
    return P_SUMMARY_SCREEN_MOVE_RELEARNER && NexusHeldMonValid(slot);
}
static u16 NexusRelearnCollect(u8 slot,u16 *out)
{
    if(!NexusRelearnAllowed(slot))return 0;
    u32 count=CollectBoxMonLevelUpMoves(&gParties[B_TRAINER_PLAYER][slot].box,out,MOVES_COUNT);
    if(P_SORT_MOVES)SortMovesAlphabetically(out,count);
    return count;
}
static bool8 NexusRelearnCommit(u8 slot,u8 dest,u16 move,u16 expected,u32 personality)
{
    struct Pokemon *mon;
    u16 count,i;
    if(!NexusRelearnAllowed(slot) || dest>=MAX_MON_MOVES || !move || move>=MOVES_COUNT)return FALSE;
    mon=&gParties[B_TRAINER_PLAYER][slot];
    if(GetMonData(mon,MON_DATA_PERSONALITY)!=personality || GetMonData(mon,MON_DATA_MOVE1+dest)!=expected)return FALSE;
    if(expected && CannotForgetMove(expected))return FALSE;
    for(i=0;i<MAX_MON_MOVES;i++)if(!GetMonData(mon,MON_DATA_MOVE1+i))break;
    if(i<MAX_MON_MOVES && i!=dest)return FALSE;
    count=NexusRelearnCollect(slot,sNexusRelearnMoves);
    for(i=0;i<count;i++)if(sNexusRelearnMoves[i]==move)break;
    if(i==count)return FALSE;
    // Native LearnMove uses full PP for a new slot, and the configured PP
    // recovery rule when replacing a move. Clear only the destination bonus.
    ReplaceBoxMonMove(&mon->box,dest,move,!expected || P_SUMMARY_MOVE_RELEARNER_FULL_PP);
    return TRUE;
}
static const u8 sNRTitle[] = _("LEVEL UP RELEARNER");
static const u8 sNREmpty[] = _("NO AVAILABLE LEVEL MOVES");
static const u8 sNRSlot[] = _("CHOOSE MOVE SLOT");
static const u8 sNRConfirm[] = _("CONFIRM LEARNING");
static const u8 sNRNewMove[] = _("LEARN");
static const u8 sNROldMove[] = _("REPLACE");
static const u8 sNRLearn[] = _("LEARN MOVE");
static const u8 sNRCancel[] = _("CANCEL");
static const u8 sNRLearned[] = _("MOVE LEARNED");
static const u8 sNRResultTitle[] = _("LEARNING RESULT");
static const u8 sNRBlocked[] = _("LEARNING UNAVAILABLE");
static const u8 sNRProtected[] = _("LOCK");
static const u8 sNRListHelp[] = _("A SELECT B BACK SEL TOOLS");
static const u8 sNRSlotHelp[] = _("A SELECT B CANCEL");
static const u8 sNRResultHelp[] = _("A OR B RETURN");
static const u8 sNPHeldTitle[] = _("HELD ITEM CONTROL");
static const u8 sNPTake[] = _("TAKE ITEM");
static const u8 sNPConfirmTake[] = _("RETURN ITEM TO BAG");
static const u8 sNPCancelTake[] = _("CANCEL");
static const u8 sNPNativeItems[] = _("GIVE ITEM");
static void NexusBagOpenForParty(void);
static const u8 sNPItemStored[] = _("ITEM STORED IN BAG");
static const u8 sNPItemBlocked[] = _("TRANSFER UNAVAILABLE");
static const u8 sNPItemNoSpace[] = _("CHECK BAG SPACE OR ITEM");
static const u8 sNPItemLocked[] = _("LOCKED");
static const u8 sNPActionTitle[] = _("PARTY COMMANDS");
static const u8 sNPView[] = _("SUMMARY");
static const u8 sNPSwitch[] = _("CHANGE ORDER");
static const u8 sNPNative[] = _("HELD ITEMS");
static const u8 sNPFieldTitle[] = _("FIELD MOVES");
static const u8 sNPFieldReady[] = _("UNLOCKED");
static const u8 sNPFieldLocked[] = _("LOCKED");
static const u8 sNPFieldEmpty[] = _("NO FIELD MOVES");
static const u8 sNPFieldHelp[] = _("A USE B RETURN");
EWRAM_DATA static u8 sNexusFieldRow=0;
EWRAM_DATA static enum FieldMove sNexusFieldChosen=0;
EWRAM_DATA static u32 sNexusFieldPersonality=0,sNexusFieldOt=0;
static const u8 sNPBack[] = _("RETURN");
static const u8 sNPGridHelp[] = _("A ACTIONS   B BACK   SEL TOOLS");
static const u8 sNPSwitchHelp[] = _("A SWAP   B CANCEL");
static const u8 sNPSelectHelp[] = _("A SELECT   B BACK");
static const u8 sNPHidden[] = _("HIDDEN STATS");
static const u8 sNPIv[] = _("IV");
static const u8 sNPEv[] = _("EV");
static const u8 sNPIvBorn[] = _("IV: BIRTH");
static const u8 sNPIvBest[] = _("BEST IS 31");
static const u8 sNPEvTotal[] = _("EV: TRAINED");
static const u8 sNPEvMax[] = _("/ 510");
static const u8 sNPStatHp[] = _("HP");
static const u8 sNPStatAtk[] = _("ATTACK");
static const u8 sNPStatDef[] = _("DEFENSE");
static const u8 sNPStatSpa[] = _("SP ATK");
static const u8 sNPStatSpd[] = _("SP DEF");
static const u8 sNPStatSpe[] = _("SPEED");
static const u8 *const sNPStatNames[] = {sNPStatHp,sNPStatAtk,sNPStatDef,sNPStatSpa,sNPStatSpd,sNPStatSpe};
static const u8 sNPSummaryHelp[] = _("L R PAGES   B BACK   SEL TOOLS");
static const u8 sNPSource[] = _("FROM");
static const u8 sNPIdentity[] = _("IDENTITY - ORIGIN");
static const u8 sNPCombat[] = _("BATTLE MOVES");
static const u8 sNPContestTitle[] = _("CONTEST MOVES");
static const u8 sNPContestCool[] = _("COOL");
static const u8 sNPContestBeauty[] = _("BEAUTY");
static const u8 sNPContestCute[] = _("CUTE");
static const u8 sNPContestSmart[] = _("SMART");
static const u8 sNPContestTough[] = _("TOUGH");
static const u8 sNPContestAppeal[] = _("APPEAL");
static const u8 sNPContestJam[] = _("JAM");
static const u8 *const sNPContestNames[]={sNPContestCool,sNPContestBeauty,sNPContestCute,sNPContestSmart,sNPContestTough};
static const u8 sNPNature[] = _("NATURE");
static const u8 sNPAbility[] = _("ABILITY");
static const u8 sNPItem[] = _("HELD ITEM");
static const u8 sNPTrainer[] = _("OT NAME");
static const u8 sNPMet[] = _("MET LEVEL");
static const u8 sNPFriend[] = _("FRIENDSHIP");
static const u8 sNPExp[] = _("EXPERIENCE");
static const u8 sNPPp[] = _("PP");
static const u8 sNPPower[] = _("PWR");
static const u8 sNPAccuracy[] = _("ACC");
static const u8 sNPNone[] = _("NONE");
static const u8 sNPMoveHelp[] = _("A INFO L R PAGE SEL RELEARN");
static const u8 sNPMoveDetailHelp[] = _("A REORDER  B BACK");
static const u8 sNPMoveSwapHelp[] = _("A SWAP  B CANCEL");
static const u8 sNPMoveDetailTitle[] = _("MOVE ANALYSIS");
static const u8 sNPMoveType[] = _("TYPE");
static const u8 sNPMoveCategory[] = _("CATEGORY");
static const u8 sNPPhysical[] = _("PHYSICAL");
static const u8 sNPSpecial[] = _("SPECIAL");
static const u8 sNPStatusMove[] = _("STATUS");
static const u8 sNPMoveChoose[] = _("CHOOSE DESTINATION");
static void NexusMoveDescription(const u8 *p)
{
    u8 line=0,buf[35];
    while(*p!=EOS && line<5)
    {
        u8 len=0,last=0xFF;const u8 *start=p;
        while(*p!=EOS && len<34)
        {
            u8 c=*p;
            if(c==CHAR_NEWLINE)c=CHAR_SPACE;
            else if(c>=CHAR_PROMPT_SCROLL)break;
            if(c==CHAR_SPACE)last=len;
            buf[len++]=c;p++;
        }
        if(len==34 && *p!=EOS && *p!=CHAR_SPACE && *p!=CHAR_NEWLINE && last!=0xFF && last>0)
        {p=start+last+1;len=last;}
        if(!len)break;
        buf[len]=EOS;NexusPageTextRole(51,96+line*7,buf,34,TRUE);line++;
        while(*p==CHAR_SPACE || *p==CHAR_NEWLINE)p++;
    }
}
static const u8 *NexusNumberText(u8 *out,u32 n) {ConvertIntToDecimalStringN(out,n,STR_CONV_MODE_LEFT_ALIGN,3);return out;}
static void NexusPartyBlank(u8 left,u8 top,u8 right,u8 bottom,u16 tile)
{
    u8 x,y;
    for(y=top;y<=bottom;y++) for(x=left;x<=right;x++) sMvMap[y*32+x]=0xD000|tile;
}
static void NexusPartyFooter(const u8 *text,u16 blank)
{
    u8 x,y;
    NexusPartyBlank(6,17,23,17,blank);
    // Preserve the bottom border in tile row 18; only erase old glyph pixels.
    for(y=144;y<=145;y++) for(x=48;x<192;x++) NexusPagePixel(x,y,13);
    NexusPageTextRole(49,140,text,35,TRUE);
}
static void NexusPartyExtraDraw(void)
{
    u8 row,x,y,name[POKEMON_NAME_BUFFER_SIZE],number[8];
    struct Pokemon *mon=&gParties[B_TRAINER_PLAYER][sNexusPartyCursor];
    static const u8 *const actions[]={sNPView,sNPSwitch,sNPNative,sNPFieldTitle,sNPBack};
    // Use the existing party shell and its verified uniform glass tile, retaining the animated logo.
    NexusPartyBlank(6,5,23,16,sNexusSummary?68:65);
    GetMonData(mon,MON_DATA_NICKNAME,name);
    if(sNexusPartyMode==NP_ACTION)
    {
        NexusPageSection(51,42,sNPActionTitle,20);
        NexusPageTextRole(51,49,name,10,TRUE);
        for(row=0;row<5;row++)
        {
            y=56+row*16;
            for(x=50;x<190;x++) {NexusPagePixel(x,y+1,5);NexusPagePixel(x,y+14,5);}
            NexusPageTextRole(54,y+5,actions[row],30,TRUE);
            if(row==0 && sMvHud.party[sNexusPartyCursor].isEgg) NexusPageSection(158,y+5,sNPNone,4);
            if(row==sNexusPartyAction) NexusSelectTiles(6,y/8,23,(y+15)/8);
        }
        NexusPartyFooter(sNPSelectHelp,78);
    }
    else if(sNexusPartyMode==NP_FIELD)
    {
        enum FieldMove moves[MAX_MON_MOVES];
        u8 count=NexusCollectFieldMoves(mon,moves);
        NexusPageSection(51,42,sNPFieldTitle,20);
        NexusPageTextRole(51,54,name,10,TRUE);
        if(!count) NexusPageTextRole(51,88,sNPFieldEmpty,34,TRUE);
        else
        {
            if(sNexusFieldRow>=count) sNexusFieldRow=0;
            for(row=0;row<count;row++)
            {
                y=64+row*16;
                for(x=50;x<190;x++) {NexusPagePixel(x,y+1,5);NexusPagePixel(x,y+14,5);}
                NexusPageTextRole(54,y+5,GetMoveName(FieldMove_GetMoveId(moves[row])),22,TRUE);
                NexusPageSection(160,y+5,IsFieldMoveUnlocked(moves[row])?sNPFieldReady:sNPFieldLocked,8);
                if(row==sNexusFieldRow) NexusSelectTiles(6,y/8,23,(y+15)/8);
            }
        }
        NexusPartyFooter(sNPFieldHelp,78);
    }
    else if(sNexusPartyMode>=NP_RELEARN_LIST)
    {
        NexusPageSection(51,42,sNexusPartyMode==NP_RELEARN_LIST?sNRTitle:sNexusPartyMode==NP_RELEARN_SLOT?sNRSlot:sNexusPartyMode==NP_RELEARN_RESULT?sNRResultTitle:sNRConfirm,26);
        NexusPageTextRole(51,53,name,10,TRUE);
        if(sNexusPartyMode==NP_RELEARN_LIST)
        {
            u16 first=(sNexusRelearnCursor/5)*5;
            if(!sNexusRelearnCount)NexusPageTextRole(51,80,sNREmpty,34,TRUE);
            else
            {
                NexusPageNumber(158,53,sNexusRelearnCursor+1,3);
                NexusPageNumber(174,53,sNexusRelearnCount,3);
                NexusPageSection(154,60,sNPPower,3); NexusPageSection(174,60,sNPPp,2);
                for(row=0;row<5 && first+row<sNexusRelearnCount;row++)
                {
                    enum Move move=sNexusRelearnMoves[first+row];y=72+row*12;
                    NexusPageTextRole(51,y,GetMoveName(move),22,TRUE);
                    NexusPageNumber(154,y,GetMovePower(move),3);
                    NexusPageNumber(174,y,GetMovePP(move),2);
                    if(first+row==sNexusRelearnCursor)NexusSelectTiles(6,y/8,23,(y+5)/8);
                }
            }
            NexusPartyFooter(sNRListHelp,113);
        }
        else if(sNexusPartyMode==NP_RELEARN_SLOT)
        {
            NexusPageTextRole(51,61,GetMoveName(sNexusRelearnMove),30,TRUE);
            for(row=0;row<MAX_MON_MOVES;row++)
            {
                enum Move old=GetMonData(mon,MON_DATA_MOVE1+row);y=72+row*16;
                NexusPageTextRole(51,y,old?GetMoveName(old):sNexusEmpty,24,TRUE);
                if(old && CannotForgetMove(old))NexusPageSection(164,y,sNRProtected,4);
                if(row==sNexusRelearnSlot)NexusSelectTiles(6,y/8,23,(y+5)/8);
            }
            NexusPartyFooter(sNRSlotHelp,113);
        }
        else if(sNexusPartyMode==NP_RELEARN_CONFIRM)
        {
            NexusPageSection(51,64,sNRNewMove,5); NexusPageTextRole(83,64,GetMoveName(sNexusRelearnMove),26,TRUE);
            if(sNexusRelearnOld){NexusPageSection(51,82,sNROldMove,7); NexusPageTextRole(83,82,GetMoveName(sNexusRelearnOld),26,TRUE);}
            NexusPageTextRole(54,104,sNRCancel,20,TRUE);
            NexusPageTextRole(54,120,sNRLearn,20,TRUE);
            NexusSelectTiles(6,13+sNexusRelearnChoice*2,23,13+sNexusRelearnChoice*2);
            NexusPartyFooter(sNRSlotHelp,113);
        }
        else
        {
            NexusPageTextRole(51,68,GetMoveName(sNexusRelearnMove),30,TRUE);
            NexusPageTextRole(51,96,sNexusRelearnSuccess?sNRLearned:sNRBlocked,34,TRUE);
            NexusPartyFooter(sNRResultHelp,113);
        }
    }
    else if(sNexusPartyMode>=NP_HELD)
    {
        enum Item held=GetMonData(mon,MON_DATA_HELD_ITEM);
        NexusPageSection(51,42,sNPHeldTitle,24);
        NexusPageTextRole(51,54,name,10,TRUE);
        NexusPageSection(51,66,sNPItem,12);
        NexusPageTextRole(51,76,held?GetItemName(held):sNPNone,30,TRUE);
        if(sNexusPartyMode==NP_HELD)
        {
            NexusPageTextRole(54,88,sNPTake,25,TRUE);
            if(!NexusHeldMonValid(sNexusPartyCursor)||!NexusHeldItemValid(held))NexusPageText(157,88,sNPItemLocked,6);
            NexusPageTextRole(54,104,sNPNativeItems,30,TRUE);
            if(!NexusHeldMonValid(sNexusPartyCursor) || (held && (!NexusHeldItemValid(held) || CurMapIsSecretBase())))NexusPageText(157,104,sNPItemLocked,6);
            NexusPageTextRole(54,120,sNPBack,20,TRUE);
            NexusSelectTiles(6,11+sNexusHeldRow*2,23,12+sNexusHeldRow*2);
        }
        else if(sNexusPartyMode==NP_TAKE_CONFIRM)
        {
            NexusPageSection(51,88,sNPConfirmTake,30);
            NexusPageTextRole(54,104,sNPCancelTake,20,TRUE);
            NexusPageTextRole(54,120,sNPTake,20,TRUE);
            NexusSelectTiles(6,13+sNexusHeldRow*2,23,14+sNexusHeldRow*2);
        }
        else
        {
            NexusPageTextRole(51,96,sNexusHeldSuccess?sNPItemStored:sNPItemBlocked,34,TRUE);
            if(!sNexusHeldSuccess)NexusPageText(51,111,sNPItemNoSpace,34);
        }
        NexusPartyFooter(sNPSelectHelp,78);
    }
    else if(sNexusPartyMode==NP_IDENTITY)
    {
        u8 ot[PLAYER_NAME_LENGTH+1];
        enum Item held=GetMonData(mon,MON_DATA_HELD_ITEM);
        GetMonData(mon,MON_DATA_OT_NAME,ot);
        NexusPageSection(51,42,sNPIdentity,22);
        NexusPageTextRole(51,54,name,10,TRUE);
        NexusPageSection(100,54,sNPNature,9);
        NexusPageTextRole(100,61,gNaturesInfo[GetNature(mon)].name,22,TRUE);
        NexusPageSection(100,70,sNPAbility,10);
        NexusPageTextRole(100,77,gAbilitiesInfo[GetMonAbility(mon)].name,22,TRUE);
        NexusPageSection(100,86,sNPItem,12);
        NexusPageTextRole(100,93,held?GetItemName(held):sNPNone,22,TRUE);
        NexusPageSection(51,104,sNPTrainer,20);
        NexusPageTextRole(51,111,ot,PLAYER_NAME_LENGTH,TRUE);
        NexusPageSection(51,120,sNPMet,10); NexusPageNumber(93,120,GetMonData(mon,MON_DATA_MET_LEVEL),3);
        NexusPageSection(116,104,sNPFriend,15); NexusPageNumber(116,111,GetMonData(mon,MON_DATA_FRIENDSHIP),3);
        NexusPageSection(116,120,sNPExp,10); NexusPageNumber(116,127,GetMonData(mon,MON_DATA_EXP),7);
        NexusPartyFooter(sNPSummaryHelp,113);
    }
    else if(sNexusPartyMode==NP_HIDDEN)
    {
        // What a stat is worth beyond its number: born with (IV, 0-31), trained (EV, 0-252)
        static const u8 ivs[]={MON_DATA_HP_IV,MON_DATA_ATK_IV,MON_DATA_DEF_IV,MON_DATA_SPATK_IV,MON_DATA_SPDEF_IV,MON_DATA_SPEED_IV};
        static const u8 evs[]={MON_DATA_HP_EV,MON_DATA_ATK_EV,MON_DATA_DEF_EV,MON_DATA_SPATK_EV,MON_DATA_SPDEF_EV,MON_DATA_SPEED_EV};
        u16 total=0;
        NexusPageSection(51,42,sNPHidden,22);
        NexusPageTextRole(51,54,name,10,TRUE);
        NexusPageSection(150,54,sNPIv,2);NexusPageSection(171,54,sNPEv,2);
        for(row=0;row<6;row++)
        {
            u32 iv=GetMonData(mon,ivs[row]),ev=GetMonData(mon,evs[row]);
            y=64+row*11;total+=ev;
            NexusPageTextRole(110,y,sNPStatNames[row],8,7);
            NexusPageTextRole(150,y,NexusNumberText(number,iv),3,iv==31?2:TRUE);
            NexusPageTextRole(171,y,NexusNumberText(number,ev),3,ev>=252?2:TRUE);
        }
        NexusPageSection(51,102,sNPIvBorn,13);NexusPageTextRole(51,109,sNPIvBest,12,TRUE);
        NexusPageSection(51,119,sNPEvTotal,12);NexusPageNumber(51,126,total,3);NexusPageTextRole(67,126,sNPEvMax,5,TRUE);
        NexusPartyFooter(sNPSummaryHelp,113);
    }
    else if(sNexusPartyMode==NP_CONTEST)
    {
        NexusPageSection(51,42,sNPContestTitle,22);
        NexusPageTextRole(51,53,name,10,TRUE);
        NexusPageSection(121,64,sNPMoveType,4);NexusPageSection(155,64,sNPContestAppeal,6);NexusPageSection(180,64,sNPContestJam,3);
        for(row=0;row<MAX_MON_MOVES;row++)
        {
            enum Move move=GetMonData(mon,MON_DATA_MOVE1+row);y=72+row*16;
            NexusPageTextRole(51,y,move?GetMoveName(move):sNexusNoMove,16,TRUE);
            if(move)
            {
                u32 cat=GetMoveContestCategory(move);
                const struct ContestEffect *effect=&gContestEffects[GetMoveContestEffect(move)];
                if(cat<ARRAY_COUNT(sNPContestNames))NexusPageTextRole(121,y,sNPContestNames[cat],6,TRUE);
                if(effect->appeal!=255)NexusPageNumber(159,y,effect->appeal/10,2);else NexusPageText(159,y,sNexusNoMove,1);
                if(effect->jam!=255)NexusPageNumber(180,y,effect->jam/10,2);else NexusPageText(180,y,sNexusNoMove,1);
            }
        }
        NexusPartyFooter(sNPSummaryHelp,113);
    }
    else if(sNexusPartyMode==NP_MOVE_DETAIL)
    {
        enum Move move=GetMonData(mon,MON_DATA_MOVE1+sNexusMoveCursor);
        NexusPageSection(51,42,sNPMoveDetailTitle,20);
        if(move)
        {
            enum DamageCategory cat=GetMoveCategory(move);
            NexusPageTextRole(51,53,GetMoveName(move),32,TRUE);
            NexusPageSection(51,64,sNPMoveType,4);
            NexusPageTextRole(51,72,gTypesInfo[GetMoveType(move)].name,12,TRUE);
            NexusPageSection(112,64,sNPMoveCategory,8);
            NexusPageTextRole(112,72,cat==DAMAGE_CATEGORY_PHYSICAL?sNPPhysical:cat==DAMAGE_CATEGORY_SPECIAL?sNPSpecial:sNPStatusMove,12,TRUE);
            NexusPageSection(51,84,sNPPp,2);NexusPageNumber(63,84,GetMonData(mon,MON_DATA_PP1+sNexusMoveCursor),2);
            NexusPageSection(97,84,sNPPower,3);if(GetMovePower(move))NexusPageNumber(113,84,GetMovePower(move),3);else NexusPageText(113,84,sNexusNoMove,1);
            NexusPageSection(145,84,sNPAccuracy,3);if(GetMoveAccuracy(move))NexusPageNumber(161,84,GetMoveAccuracy(move),3);else NexusPageText(161,84,sNexusNoMove,1);
            NexusMoveDescription(GetMoveDescription(move));
        }
        NexusPartyFooter(sNPMoveDetailHelp,113);
    }
    else
    {
        NexusPageSection(51,42,sNexusPartyMode==NP_MOVE_SWAP?sNPMoveChoose:sNPCombat,22);
        NexusPageTextRole(51,53,name,10,TRUE);
        NexusPageSection(130,64,sNPPp,2); NexusPageSection(158,64,sNPPower,3); NexusPageSection(176,64,sNPAccuracy,3);
        for(row=0;row<4;row++)
        {
            enum Move move=GetMonData(mon,MON_DATA_MOVE1+row);
            y=72+row*16;
            if(row==sNexusMoveCursor) { NexusPagePixel(49,y+1,9); NexusPagePixel(49,y+2,9); NexusPagePixel(49,y+3,9); NexusPagePixel(49,y+4,9); NexusSelectTiles(6,y/8,23,(y+7)/8); }
            if(sNexusPartyMode==NP_MOVE_SWAP && row==sNexusMoveOrigin) { NexusPagePixel(48,y+1,10); NexusPagePixel(48,y+2,10); NexusPagePixel(48,y+3,10); }
            NexusPageTextRole(51,y,move?GetMoveName(move):sNexusNoMove,18,TRUE);
            if(move)
            {
                NexusPageNumber(130,y,GetMonData(mon,MON_DATA_PP1+row),2);
                { u8 k; for(k=0;k<5;k++) NexusPagePixel(139+(4-k)/2,y+k,3); }
                NexusPageNumber(142,y,CalculatePPWithBonus(move,GetMonData(mon,MON_DATA_PP_BONUSES),row),2);
                if(GetMovePower(move)) NexusPageNumber(158,y,GetMovePower(move),3); else NexusPageText(158,y,sNexusNoMove,1);
                if(GetMoveAccuracy(move)) NexusPageNumber(176,y,GetMoveAccuracy(move),3); else NexusPageText(176,y,sNexusNoMove,1);
            }
        }
        NexusPartyFooter(sNexusPartyMode==NP_MOVE_SWAP?sNPMoveSwapHelp:sNPMoveHelp,113);
    }
}
// Rebuild main HUD using the new order; all sprite palettes and tags are recreated
// together rather than changing a sprite's tile data while retaining a stale palette.
static bool8 NexusPartyRefreshHud(void)
{
    u8 i;
    if(!MvRebuildHud()) return FALSE;
    for(i=0;i<8;i++) if(sMvHudSprites[i]<MAX_SPRITES) gSprites[sMvHudSprites[i]].invisible=TRUE;
    return TRUE;
}
static void NexusPartySelection(void)
{
    u8 i,x,y;
    if (sNexusPartyMode==NP_GRID || sNexusPartyMode==NP_SWITCH)
        for(i=0;i<PARTY_SIZE;i++)
            for(y=5+(i/3)*6;y<11+(i/3)*6;y++)
                for(x=6+(i%3)*6;x<12+(i%3)*6;x++)
                    if((sMvMap[y*32+x]&0xF000)!=0xE000)
                        sMvMap[y*32+x]=(sMvMap[y*32+x]&0x0FFF)|(i==sNexusPartyCursor?0xF000:0xD000);
    MvDrawMap();
}
static void NexusPartyPositions(bool8 compact)
{
    u8 i;
    ALIGNED(4) u8 fitted[512];
    for(i=0;i<PARTY_SIZE;i++) if(sMvHudSprites[i]<MAX_SPRITES)
    {
        struct Sprite *spr=&gSprites[sMvHudSprites[i]];
        const u16 *palette=NULL;
        const u8 *tiles=MultiverseHud_GetPartyPortrait(&sMvHud.party[i],&palette);
        u16 start=GetSpriteTileStartByTag(MV_HUD_TAG(i));
        if(tiles==NULL || start==TAG_NONE) continue;
        if(compact)
        {
            MvFitPartyIcon(tiles,fitted);
            MvCopy16(fitted,(void *)(OBJ_VRAM0+start*32),512);
            spr->x=sMvHudX[i]; spr->y=76;
        }
        else
        {
            MvCopy16(tiles,(void *)(OBJ_VRAM0+start*32),512);
            spr->x=sNexusSummary?72:72+(i%3)*48;
            spr->y=sNexusPartyMode==NP_IDENTITY || sNexusPartyMode==NP_HIDDEN?78:sNexusSummary?64:64+(i/3)*48;
        }
        spr->invisible=!compact && ((sNexusPartyMode==NP_ACTION || sNexusPartyMode>=NP_MOVES) || (sNexusSummary && i!=sNexusPartyCursor));
    }
}
static bool8 NexusPartyDraw(void)
{
    u8 i,page=sNexusSummary?1:0;
    MvGlassClose();
    sNexusPageTiles=AllocUnchecked(MV_TILE_BYTES);
    if(sNexusPageTiles==NULL) return FALSE;
    sNexusPageCount=sNexusPageBase=gNexusPartyPageTileCounts[page];
    sNexusPageOverflow=FALSE;
    MvCopy16(gNexusPartyPageTiles[page],sNexusPageTiles,sNexusPageBase*32);
    MvCopy16(gNexusPartyPageMaps[page],sMvMap,sizeof(sMvMap));
    if(sNexusPartyMode==NP_STATS) {NexusPartyData(); NexusPartyFooter(sNPSummaryHelp,113);}
    else if(sNexusPartyMode==NP_GRID || sNexusPartyMode==NP_SWITCH)
    {
        for(i=0;i<PARTY_SIZE;i++) NexusPartyCard(i);
        NexusPartyFooter(sNexusPartyMode==NP_SWITCH?sNPSwitchHelp:sNPGridHelp,78);
        if(sNexusPartyMode==NP_SWITCH)
            { NexusPageSection(142,140,sNPSource,4); NexusPageNumber(163,140,sNexusPartyOrigin+1,1); }
    }
    else NexusPartyExtraDraw();
    if(sNexusPageOverflow) { FREE_AND_SET_NULL(sNexusPageTiles); return FALSE; }
    MvCopy16(sNexusPageTiles,(void *)BG_CHAR_ADDR(2),sNexusPageCount*32);
    NexusLoadOverlayPalette();
    NexusHealthPalette();
    NexusSelectionPalette(sMvNexusLogoTick);
    NexusPartySelection();
    i=MvPanelGlassOpen(&sNexusPageTiles[0][0],sNexusPageCount);
    FREE_AND_SET_NULL(sNexusPageTiles);
    if(!i) return FALSE;
    NexusPartyPositions(FALSE);
    return TRUE;
}
static void NexusPartyOpen(void)
{
    u8 i;
    sMvPartyPage=TRUE; sNexusSummary=FALSE; sNexusPartyMode=NP_GRID; sNexusPartyCursor=0; sMvNexusLogoTick=0;
    for(i=0;i<PARTY_SIZE;i++) if(sMvHud.party[i].species) {sNexusPartyCursor=i; break;}
    for(i=0;i<MV_ICON_COUNT;i++) if(sMvIconSprites[i]<MAX_SPRITES) gSprites[sMvIconSprites[i]].invisible=TRUE;
    for(i=0;i<8;i++) if(sMvHudSprites[i]<MAX_SPRITES) gSprites[sMvHudSprites[i]].invisible=TRUE;
    if(!NexusPartyDraw()) MvSystemFallback();
}
static void NexusPartyReturn(void)
{
    sMvPartyPage=FALSE;
    MvSystemReturn();
}
// Use the existing native field-party initializer that preserves slotId.
// Its historical Fly-map name is misleading, but its implementation simply
// opens the standard field party menu with keepCursorPos=TRUE.
static bool8 NexusPartyNativeCallback(void)
{
    if(gPaletteFade.active) return FALSE;
    if(sNexusPartyCursor>=PARTY_SIZE || !GetMonData(&gParties[B_TRAINER_PLAYER][sNexusPartyCursor],MON_DATA_SPECIES))
        return StartMenuPokemonCallback();
    PlayRainStoppingSoundEffect();
    RemoveExtraStartMenuWindows();
    CleanupOverworldWindowsAndTilemaps();
    gPartyMenu.slotId=sNexusPartyCursor;
    SetMainCallback2(CB2_ReturnToPartyMenuFromFlyMap);
    return TRUE;
}
static void NexusPartyNative(void)
{
    u8 i;
    for(i=0;i<sNumStartMenuActions;i++) if(sCurrentStartMenuActions[i]==MENU_ACTION_POKEMON)
    {
        MvClose(); sStartMenuCursorPos=i; PlaySE(SE_SELECT);
        gMenuCallback=NexusPartyNativeCallback; FadeScreen(FADE_TO_BLACK,0); return;
    }
}
static bool8 NexusFieldNativeCallback(void)
{
    if(gPaletteFade.active) return FALSE;
    PlayRainStoppingSoundEffect();
    RemoveExtraStartMenuWindows();
    CleanupOverworldWindowsAndTilemaps();
    NexusPartyStartFieldMove(sNexusPartyCursor,sNexusFieldChosen,sNexusFieldPersonality,sNexusFieldOt);
    return TRUE;
}
static bool8 NexusFieldLaunch(enum FieldMove field)
{
    struct Pokemon *mon;
    u8 i;
    if(!NexusHeldFieldSafe() || sNexusPartyCursor>=PARTY_SIZE) return FALSE;
    mon=&gParties[B_TRAINER_PLAYER][sNexusPartyCursor];
    if(!NexusFieldMoveAllowed(mon,field)) return FALSE;
    for(i=0;i<sNumStartMenuActions;i++) if(sCurrentStartMenuActions[i]==MENU_ACTION_POKEMON)
    {
        sNexusFieldChosen=field;
        sNexusFieldPersonality=GetMonData(mon,MON_DATA_PERSONALITY);
        sNexusFieldOt=GetMonData(mon,MON_DATA_OT_ID);
        MvClose();sStartMenuCursorPos=i;
        gMenuCallback=NexusFieldNativeCallback;FadeScreen(FADE_TO_BLACK,0);
        return TRUE;
    }
    return FALSE;
}
static void NexusPartySetMode(u8 mode)
{
    sNexusPartyMode=mode;
    sNexusSummary=(mode>=NP_STATS && mode<=NP_MOVE_SWAP) || (mode>=NP_RELEARN_LIST && mode<=NP_RELEARN_RESULT);
    if(!NexusPartyDraw()) MvSystemFallback();
}
static void NexusRelearnOpen(void)
{
    sNexusRelearnCount=NexusRelearnCollect(sNexusPartyCursor,sNexusRelearnMoves);
    sNexusRelearnCursor=0;
    NexusPartySetMode(NP_RELEARN_LIST);
}
static void NexusRelearnInput(void)
{
    struct Pokemon *mon=&gParties[B_TRAINER_PLAYER][sNexusPartyCursor];
    u8 i;
    if(JOY_NEW(SELECT_BUTTON)){NexusPartyNative();return;}
    if(JOY_NEW(B_BUTTON))
    {
        if(sNexusPartyMode==NP_RELEARN_LIST)NexusPartySetMode(NP_MOVES);
        else if(sNexusPartyMode==NP_RELEARN_CONFIRM)NexusPartySetMode(NP_RELEARN_SLOT);
        else NexusRelearnOpen();
        return;
    }
    if(sNexusPartyMode==NP_RELEARN_LIST)
    {
        if(!sNexusRelearnCount)return;
        if(JOY_NEW(DPAD_UP|DPAD_DOWN))
        {
            sNexusRelearnCursor=(sNexusRelearnCursor+(JOY_NEW(DPAD_UP)?sNexusRelearnCount-1:1))%sNexusRelearnCount;
            PlaySE(SE_SELECT);NexusPartySetMode(NP_RELEARN_LIST);
        }
        else if(JOY_NEW(A_BUTTON))
        {
            sNexusRelearnMove=sNexusRelearnMoves[sNexusRelearnCursor];
            sNexusRelearnPersonality=GetMonData(mon,MON_DATA_PERSONALITY);
            sNexusRelearnSlot=0;
            for(i=0;i<MAX_MON_MOVES;i++)if(!GetMonData(mon,MON_DATA_MOVE1+i)){sNexusRelearnSlot=i;break;}
            NexusPartySetMode(NP_RELEARN_SLOT);
        }
    }
    else if(sNexusPartyMode==NP_RELEARN_SLOT)
    {
        if(JOY_NEW(DPAD_UP|DPAD_DOWN))
        {
            sNexusRelearnSlot=(sNexusRelearnSlot+(JOY_NEW(DPAD_UP)?MAX_MON_MOVES-1:1))%MAX_MON_MOVES;
            PlaySE(SE_SELECT);NexusPartySetMode(NP_RELEARN_SLOT);
        }
        else if(JOY_NEW(A_BUTTON))
        {
            sNexusRelearnOld=GetMonData(mon,MON_DATA_MOVE1+sNexusRelearnSlot);
            if(sNexusRelearnOld && CannotForgetMove(sNexusRelearnOld)){PlaySE(SE_FAILURE);return;}
            // Native behavior fills the first empty slot before replacing any move.
            for(i=0;i<MAX_MON_MOVES;i++)if(!GetMonData(mon,MON_DATA_MOVE1+i))break;
            if(i<MAX_MON_MOVES && i!=sNexusRelearnSlot){PlaySE(SE_FAILURE);return;}
            sNexusRelearnChoice=0;NexusPartySetMode(NP_RELEARN_CONFIRM);
        }
    }
    else if(sNexusPartyMode==NP_RELEARN_CONFIRM)
    {
        if(JOY_NEW(DPAD_UP|DPAD_DOWN)){sNexusRelearnChoice^=1;PlaySE(SE_SELECT);NexusPartySetMode(NP_RELEARN_CONFIRM);}
        else if(JOY_NEW(A_BUTTON))
        {
            if(!sNexusRelearnChoice){NexusPartySetMode(NP_RELEARN_SLOT);return;}
            sNexusRelearnSuccess=NexusRelearnCommit(sNexusPartyCursor,sNexusRelearnSlot,sNexusRelearnMove,sNexusRelearnOld,sNexusRelearnPersonality);
            PlaySE(sNexusRelearnSuccess?SE_SELECT:SE_FAILURE);NexusPartySetMode(NP_RELEARN_RESULT);
        }
    }
    else if(JOY_NEW(A_BUTTON))NexusRelearnOpen();
}
static bool8 NexusPartyInput(void)
{
    u8 i,next=sNexusPartyCursor;
    MvGlassApply();
    sMvNexusLogoTick=(sMvNexusLogoTick+(NexusReducedMotion()?0:1))%128;
    NexusSelectionPalette(sMvNexusLogoTick);
    if((sMvNexusLogoTick&7)==0)
        NexusRenderLogo(MV_PARTY_LOGO_FIRST,gNexusDriveLogoFrames[sMvNexusLogoTick/8]);
    if(JOY_NEW(START_BUTTON)) { NexusPartyReturn(); if(sMvActive) sMvClosing=TRUE; return FALSE; }
    if(sNexusPartyMode==NP_FIELD)
    {
        enum FieldMove list[MAX_MON_MOVES];
        u8 count=NexusCollectFieldMoves(&gParties[B_TRAINER_PLAYER][sNexusPartyCursor],list);
        if(JOY_NEW(B_BUTTON)){NexusPartySetMode(NP_ACTION);return FALSE;}
        if(JOY_NEW(SELECT_BUTTON)){NexusPartyNative();return FALSE;}
        if(!count) return FALSE;
        if(sNexusFieldRow>=count) sNexusFieldRow=0;
        if(JOY_NEW(DPAD_UP|DPAD_DOWN))
        {u8 old=sNexusFieldRow;sNexusFieldRow=(sNexusFieldRow+(JOY_NEW(DPAD_UP)?count-1:1))%count;NexusMoveRowHighlight(6,23,8+old*2,9+old*2,8+sNexusFieldRow*2,9+sNexusFieldRow*2);MvDrawMap();PlaySE(SE_SELECT);}
        else if(JOY_NEW(A_BUTTON) && !NexusFieldLaunch(list[sNexusFieldRow])) PlaySE(SE_FAILURE);
        return FALSE;
    }
    if(sNexusPartyMode>=NP_RELEARN_LIST){NexusRelearnInput();return FALSE;}
    if(JOY_NEW(B_BUTTON))
    {
        if(sNexusPartyMode==NP_GRID) NexusPartyReturn();
        else if(sNexusPartyMode==NP_ACTION) NexusPartySetMode(NP_GRID);
        else if(sNexusPartyMode==NP_HELD) NexusPartySetMode(NP_ACTION);
        else if(sNexusPartyMode==NP_TAKE_CONFIRM || sNexusPartyMode==NP_HELD_RESULT) {sNexusHeldRow=0;NexusPartySetMode(NP_HELD);}
        else if(sNexusPartyMode==NP_MOVE_DETAIL) NexusPartySetMode(NP_MOVES);
        else if(sNexusPartyMode==NP_MOVE_SWAP) {sNexusMoveCursor=sNexusMoveOrigin;NexusPartySetMode(NP_MOVE_DETAIL);}
        else
        {
            // Summary and cancelled reorder return to their parent action menu.
            if(sNexusPartyMode==NP_SWITCH) sNexusPartyCursor=sNexusPartyOrigin;
            NexusPartySetMode(NP_ACTION);
        }
        return FALSE;
    }
    if(JOY_NEW(SELECT_BUTTON)) { if(sNexusPartyMode==NP_MOVES && NexusRelearnAllowed(sNexusPartyCursor))NexusRelearnOpen();else NexusPartyNative(); return FALSE; }
    if(sNexusPartyMode>=NP_HELD)
    {
        struct Pokemon *mon=&gParties[B_TRAINER_PLAYER][sNexusPartyCursor];
        u8 count=sNexusPartyMode==NP_HELD?3:2;
        if(sNexusPartyMode!=NP_HELD_RESULT && JOY_NEW(DPAD_UP|DPAD_DOWN))
        {u8 old=sNexusHeldRow,base=sNexusPartyMode==NP_HELD?11:13;sNexusHeldRow=(sNexusHeldRow+(JOY_NEW(DPAD_UP)?count-1:1))%count;NexusMoveRowHighlight(6,23,base+old*2,base+old*2+1,base+sNexusHeldRow*2,base+sNexusHeldRow*2+1);MvDrawMap();PlaySE(SE_SELECT);}
        else if(JOY_NEW(A_BUTTON))
        {
            if(sNexusPartyMode==NP_HELD_RESULT) {sNexusHeldRow=0;NexusPartySetMode(NP_HELD);}
            else if(sNexusPartyMode==NP_HELD)
            {
                if(sNexusHeldRow==1)NexusBagOpenForParty();
                else if(sNexusHeldRow==2)NexusPartySetMode(NP_ACTION);
                else if(NexusHeldMonValid(sNexusPartyCursor) && NexusHeldItemValid(GetMonData(mon,MON_DATA_HELD_ITEM)))
                {sNexusHeldExpected=GetMonData(mon,MON_DATA_HELD_ITEM);sNexusHeldPersonality=GetMonData(mon,MON_DATA_PERSONALITY);sNexusHeldRow=0;NexusPartySetMode(NP_TAKE_CONFIRM);}
                else PlaySE(SE_FAILURE);
            }
            else if(!sNexusHeldRow)NexusPartySetMode(NP_HELD);
            else
            {
                sNexusHeldSuccess=NexusHeldTake(sNexusPartyCursor,sNexusHeldExpected,sNexusHeldPersonality);
                if(sNexusHeldSuccess && !NexusPartyRefreshHud()){MvSystemFallback();return FALSE;}
                PlaySE(sNexusHeldSuccess?SE_SELECT:SE_FAILURE);NexusPartySetMode(NP_HELD_RESULT);
            }
        }
        return FALSE;
    }
    if(sNexusSummary)
    {
        if(sNexusPartyMode==NP_MOVES || sNexusPartyMode==NP_MOVE_SWAP)
        {
            struct Pokemon *mon=&gParties[B_TRAINER_PLAYER][sNexusPartyCursor];
            if(JOY_NEW(DPAD_UP|DPAD_DOWN))
            {
                u8 step;
                for(step=0;step<MAX_MON_MOVES;step++)
                {
                    sNexusMoveCursor=(sNexusMoveCursor+(JOY_NEW(DPAD_UP)?MAX_MON_MOVES-1:1))%MAX_MON_MOVES;
                    if(GetMonData(mon,MON_DATA_MOVE1+sNexusMoveCursor))break;
                }
                PlaySE(SE_SELECT);NexusPartySetMode(sNexusPartyMode);return FALSE;
            }
            if(JOY_NEW(A_BUTTON))
            {
                if(sNexusPartyMode==NP_MOVES && GetMonData(mon,MON_DATA_MOVE1+sNexusMoveCursor))
                {PlaySE(SE_SELECT);NexusPartySetMode(NP_MOVE_DETAIL);}
                else if(sNexusPartyMode==NP_MOVE_SWAP)
                {
                    if(sNexusMoveCursor==sNexusMoveOrigin || NexusMoveSwap(sNexusPartyCursor,sNexusMoveOrigin,sNexusMoveCursor))
                    {PlaySE(SE_SELECT);NexusPartySetMode(NP_MOVES);}
                    else PlaySE(SE_FAILURE);
                }
                return FALSE;
            }
            if(sNexusPartyMode==NP_MOVE_SWAP)return FALSE;
        }
        if(sNexusPartyMode==NP_MOVE_DETAIL)
        {
            if(JOY_NEW(A_BUTTON)){sNexusMoveOrigin=sNexusMoveCursor;PlaySE(SE_SELECT);NexusPartySetMode(NP_MOVE_SWAP);}
            return FALSE;
        }
        if(JOY_NEW(L_BUTTON|R_BUTTON|DPAD_LEFT|DPAD_RIGHT))
        {
            static const u8 pages[]={NP_IDENTITY,NP_STATS,NP_HIDDEN,NP_MOVES,NP_CONTEST};
            u8 page,count=C_HIDE_CONTEST_DATA?4:5;
            for(page=0;page<count;page++)if(pages[page]==sNexusPartyMode)break;
            page=(page+(JOY_NEW(L_BUTTON|DPAD_LEFT)?count-1:1))%count;
            sNexusMoveCursor=0; PlaySE(SE_SELECT); NexusPartySetMode(pages[page]);
        }
        return FALSE;
    }
    if(sNexusPartyMode==NP_ACTION)
    {
        if(JOY_NEW(DPAD_UP|DPAD_DOWN))
        {u8 old=sNexusPartyAction;sNexusPartyAction=(sNexusPartyAction+(JOY_NEW(DPAD_UP)?4:1))%5;NexusMoveRowHighlight(6,23,7+old*2,8+old*2,7+sNexusPartyAction*2,8+sNexusPartyAction*2);MvDrawMap();PlaySE(SE_SELECT);return FALSE;}
        if(JOY_NEW(A_BUTTON))
        {
            PlaySE(SE_SELECT);
            if(sNexusPartyAction==0 && !sMvHud.party[next].isEgg) NexusPartySetMode(NP_IDENTITY);
            else if(sNexusPartyAction==1) {sNexusPartyOrigin=next;NexusPartySetMode(NP_SWITCH);}
            else if(sNexusPartyAction==2) {sNexusHeldRow=0;NexusPartySetMode(NP_HELD);}
            else if(sNexusPartyAction==3) {sNexusFieldRow=0;NexusPartySetMode(NP_FIELD);}
            else if(sNexusPartyAction==4) NexusPartySetMode(NP_GRID);
        }
        return FALSE;
    }
    if(JOY_NEW(DPAD_LEFT|DPAD_RIGHT))
    {
        for(i=0;i<PARTY_SIZE;i++) {next=(next+(JOY_NEW(DPAD_LEFT)?PARTY_SIZE-1:1))%PARTY_SIZE; if(sMvHud.party[next].species) break;}
    }
    else if(JOY_NEW(DPAD_UP|DPAD_DOWN)) {i=(next+3)%PARTY_SIZE; if(sMvHud.party[i].species) next=i;}
    if(sMvHud.party[next].species && next!=sNexusPartyCursor) {sNexusPartyCursor=next; PlaySE(SE_SELECT); NexusPartySelection();}
    if(JOY_NEW(A_BUTTON) && sMvHud.party[sNexusPartyCursor].species)
    {
        if(sNexusPartyMode==NP_SWITCH)
        {
            if(NexusPartyCommitSwap(sNexusPartyOrigin,sNexusPartyCursor))
            {
                PlaySE(SE_SELECT);
                if(!NexusPartyRefreshHud()) {MvSystemFallback();return FALSE;}
                NexusPartySetMode(NP_GRID);
            }
            else if(sNexusPartyOrigin==sNexusPartyCursor) NexusPartySetMode(NP_GRID);
            else PlaySE(SE_FAILURE);
        }
        else {sNexusPartyAction=sMvHud.party[sNexusPartyCursor].isEgg?1:0;PlaySE(SE_SELECT);NexusPartySetMode(NP_ACTION);}
    }
    return FALSE;
}
