// Nexus inventory: original item art, live stack data, native management handoff.
#define NEXUS_CATALOG_ROWS 5
EWRAM_DATA static bool8 sNexusCatalogDex = FALSE;
EWRAM_DATA static u8 sNexusPocket = 0;
EWRAM_DATA static u16 sNexusCatalogOffset = 0, sNexusCatalogTotal = 0;
EWRAM_DATA static u16 sNexusBagCursor = 0;
EWRAM_DATA static bool8 sNexusBagFromParty=FALSE;
static const u8 sNexusItems[] = _("ITEMS");
static const u8 sNexusBalls[] = _("POKE BALLS");
static const u8 sNexusMachines[] = _("TM HM");
static const u8 sNexusBerries[] = _("BERRIES");
static const u8 sNexusKeys[] = _("KEY ITEMS");
static const u8 *const sNexusPocketNames[POCKETS_COUNT] = {
    [POCKET_ITEMS]=sNexusItems, [POCKET_POKE_BALLS]=sNexusBalls,
    [POCKET_TM_HM]=sNexusMachines, [POCKET_BERRIES]=sNexusBerries, [POCKET_KEY_ITEMS]=sNexusKeys,
};
static const u8 sNexusCaught[] = _("OWNED");
static const u8 sNexusSeen[] = _("SEEN");
static const u8 sNexusNoRecords[] = _("NO RECORDS");
static const u8 sNexusCountMark[] = _("X");
static const u8 sNexusBagQty[] = _("QUANTITY");
static const u8 sNexusBagControls[] = _("LR POCKET A ACTIONS SEL TOOLS");
static const u8 sNexusBagGiveControls[] = _("LR POCKET A GIVE B PARTY");
static const u8 sNexusBagScan[] = _("ITEM SCAN");
#include "nexus_dex_scanner.inc"
static struct ItemSlot NexusBagFind(u16 ordinal, u16 *total)
{
    struct ItemSlot result={0};
    struct BagPocket *pocket=&gBagPockets[sNexusPocket];
    u16 i,n=0;
    if(pocket->itemSlots!=NULL) for(i=0;i<pocket->capacity;i++)
    {
        struct ItemSlot slot=BagPocket_GetSlotData(pocket,i);
        if(slot.itemId==ITEM_NONE || !slot.quantity) continue;
        if(n==ordinal) {result=slot;if(!total)return result;}
        n++;
    }
    if(total) *total=n;
    return result;
}
static void NexusBagReadPage(u16 offset,struct ItemSlot rows[NEXUS_CATALOG_ROWS])
{
    struct BagPocket *p=&gBagPockets[sNexusPocket];
    u16 i,n=0;u8 row=0;
    memset(rows,0,sizeof(*rows)*NEXUS_CATALOG_ROWS);
    if(!p->itemSlots)return;
    for(i=0;i<p->capacity && row<NEXUS_CATALOG_ROWS;i++)
    {
        struct ItemSlot v=BagPocket_GetSlotData(p,i);
        if(!v.itemId || !v.quantity)continue;
        if(n++>=offset)rows[row++]=v;
    }
}
static bool8 NexusBagPortrait(enum Item item)
{
    ALIGNED(4) u8 pic[288];
    ALIGNED(4) u16 palette[16];
    u16 used=0,j;u8 fill=0;
    const void *src=GetItemIconPic(item);
    const u16 *pal=GetItemIconPalette(item);
    u8 x,y;
    if(!src || !pal || sNexusPageCount+9>MV_TOTAL_TILES)return FALSE;
    DecompressDataWithHeaderWram(src,pic);
    MvCopy16(pal,palette,32);
    // Keep every nontransparent native item pixel unchanged. Use an unused
    // palette entry for the projection chamber behind the item, if available.
    for(j=0;j<sizeof(pic);j++)used|=(1<<(pic[j]&15))|(1<<(pic[j]>>4));
    for(x=1;x<16;x++)if(!(used&(1<<x))){fill=x;break;}
    if(!fill)
    {
        // All fifteen colours in use (the discs): the two that look most alike become one.
        u32 best=0xFFFF;u8 keep=1;
        for(x=1;x<16;x++)for(y=x+1;y<16;y++)
        {
            s32 r=(palette[x]&31)-(palette[y]&31),g=((palette[x]>>5)&31)-((palette[y]>>5)&31),b=((palette[x]>>10)&31)-((palette[y]>>10)&31);
            u32 d=r*r+g*g+b*b;
            if(d<best){best=d;keep=x;fill=y;}
        }
        for(j=0;j<sizeof(pic);j++)
        {
            if((pic[j]&15)==fill)pic[j]=(pic[j]&240)|keep;
            if((pic[j]>>4)==fill)pic[j]=(pic[j]&15)|(keep<<4);
        }
    }
    if(fill)
    {
        palette[fill]=RGB(2,7,12);
        for(j=0;j<sizeof(pic);j++)
        {if(!(pic[j]&15))pic[j]|=fill;if(!(pic[j]&240))pic[j]|=fill<<4;}
    }
    LoadPalette(palette,14*16,32);
    for(y=0;y<3;y++)for(x=0;x<3;x++)
    {
        MvCopy16(pic+(y*3+x)*32,sNexusPageTiles[sNexusPageCount],32);
        sMvMap[(7+y)*32+7+x]=0xE000|sNexusPageCount++;
    }
    sMvDexPortrait=TRUE; // excludes native palette bank 14 from glass masking
    return TRUE;
}
static void NexusBagDescription(const u8 *p)
{
    u8 line, i, n, buf[36];
    if(!p)return;
    for(line=0;line<2 && *p!=EOS;line++)
    {
        u8 last=0xFF;
        for(n=0;n<35 && p[n]!=EOS;n++)
        {
            if(p[n]>=CHAR_PROMPT_SCROLL && p[n]!=CHAR_NEWLINE)break;
            buf[n]=p[n]==CHAR_NEWLINE?CHAR_SPACE:p[n];
            if(buf[n]==CHAR_SPACE)last=n;
        }
        if(n==35 && p[n]!=EOS && p[n]!=CHAR_SPACE && p[n]!=CHAR_NEWLINE && last!=0xFF && last>0)n=last;
        if(!n)break;
        buf[n]=EOS;
        NexusPageTextRole(48,129+line*7,buf,35,TRUE);
        p+=n;
        for(i=0;i<35 && (*p==CHAR_SPACE || *p==CHAR_NEWLINE);i++)p++;
    }
}
// Local field-only management. Native item use/give remain authoritative.
enum { NB_LIST, NB_ACTION, NB_SORT, NB_QUANTITY, NB_CONFIRM, NB_TRANSFER, NB_GIVE_TARGET, NB_GIVE_CONFIRM, NB_GIVE_RESULT, NB_PP_MOVE };
enum { NBA_NATIVE, NBA_TOSS, NBA_REGISTER, NBA_SORT, NBA_BACK };
EWRAM_DATA static u8 sNexusBagMode=NB_LIST, sNexusBagAction=0;
EWRAM_DATA static u16 sNexusTossCount=0, sNexusTossSlot=0, sNexusTossId=0; // Quantity starts at 1 on entering NB_QUANTITY.
static const u8 sNexusBagManage[] = _("ITEM ACTIONS");
static const u8 sNexusBagNative[] = _("USE OR GIVE");
static const u8 sNexusBagToss[] = _("TOSS");
static const u8 sNexusBagRegister[] = _("REGISTER");
static const u8 sNexusBagDeselect[] = _("DESELECT");
static const u8 sNexusBagSort[] = _("SORT POCKET");
static const u8 sNexusBagBack[] = _("BACK");
static const u8 sNexusBagByName[] = _("BY NAME");
static const u8 sNexusBagByType[] = _("BY TYPE");
static const u8 sNexusBagByAmount[] = _("BY AMOUNT");
static const u8 sNexusBagByIndex[] = _("BY INDEX");
static const u8 sNexusBagDisabled[] = _("LOCKED");
static const u8 sNexusBagHowMany[] = _("TOSS QUANTITY");
static const u8 sNexusBagDiscard[] = _("DISCARD ITEM");
static const u8 sNexusBagConfirm[] = _("CONFIRM TOSS");
static const u8 sNexusBagNo[] = _("CANCEL");
static const u8 sNexusBagYes[] = _("TOSS NOW");
static const u8 sNexusBagConfirmHelp[] = _("ITEMS WILL BE REMOVED");
static const u8 sNexusBagActionHelp[] = _("A SELECT B BACK");
static const u8 sNexusBagCountHelp[] = _("UP DOWN AMOUNT A NEXT B BACK");
static const u8 sNexusBagNativeHelp[] = _("USE OR TRANSFER HELD ITEM");
EWRAM_DATA static u8 sNexusGiveSlot=0;
EWRAM_DATA static u16 sNexusGiveItem=0, sNexusGiveOld=0;
EWRAM_DATA static u32 sNexusGivePersonality=0;
EWRAM_DATA static bool8 sNexusGiveSuccess=FALSE;
static const u8 sNBTransferTitle[] = _("ITEM TRANSFER");
static const u8 sNBUseNative[] = _("OPEN ITEM TOOL");
static const u8 sNBUseMedicine[] = _("USE MEDICINE");
static const u8 sNBUsed[] = _("MEDICINE APPLIED");
static const u8 sNBNoEffect[] = _("USE UNSUCCESSFUL");
static const u8 sNBHealTitle[] = _("MEDICAL LINK");
static const u8 sNBHealConfirm[] = _("CONFIRM MEDICINE");
static const u8 sNBUseNow[] = _("USE ITEM");
static const u8 sNBHp[] = _("HP");
static const u8 sNBHealTarget[] = _("HEAL TARGET");
EWRAM_DATA static bool8 sNexusMedicine=FALSE;
EWRAM_DATA static u8 sNexusPPMode=0,sNexusPPMove=0;
EWRAM_DATA static u16 sNexusPPExpected=0;
static const u8 sNBUsePP[] = _("USE PP ITEM");
static const u8 sNBChooseMove[] = _("SELECT MOVE");
static const u8 sNBPPCurrent[] = _("PP");
static const u8 sNBPPMaximum[] = _("MAX");
static const u8 sNBAllMoves[] = _("ALL MOVES");
static const u8 sNBConfirmPP[] = _("CONFIRM PP ITEM");
static const u8 sNBPPTitle[] = _("PP MANAGEMENT");
static const u8 sNBPPUsed[] = _("PP ITEM APPLIED");
#include "nexus_pp_items.inc"
static const u8 sNBGive[] = _("GIVE TO POKEMON");
static const u8 sNBChoose[] = _("RECIPIENT");
static const u8 sNBConfirmGive[] = _("CONFIRM TRANSFER");
static const u8 sNBEmptyHand[] = _("FREE");
static const u8 sNBGiven[] = _("ITEM TRANSFERRED");
static const u8 sNBNotGiven[] = _("TRANSFER BLOCKED");
static const u8 sNBGiveNow[] = _("GIVE ITEM");
static const u8 sNBReplace[] = _("REPLACE");
static const u8 sNBReturnOld[] = _("RETURN TO BAG");
static const u8 sNBReplaceNow[] = _("SWAP ITEM");
// Native bag semantics: remove incoming first (may free the needed slot),
// then return old item. Snapshot incoming pocket so failed add restores
// quantities AND order without requiring another allocation. Secret base
// bookkeeping and mail stay on native paths.
static bool8 NexusHeldReplace(u8 slot,enum Item item,enum Item old,u32 personality)
{
    struct Pokemon *mon;
    if(!NexusHeldMonValid(slot) || !NexusHeldItemValid(item) || !NexusHeldItemValid(old))return FALSE;
    mon=&gParties[B_TRAINER_PLAYER][slot];
    if(GetMonData(mon,MON_DATA_PERSONALITY)!=personality)return FALSE;
    if(!TryExchangeBagHeldItem(mon,item,old))return FALSE;
    TryFormChange(mon,FORM_CHANGE_ITEM_HOLD,B_TRAINER_PLAYER);
    return TRUE;
}
static bool8 NexusBagGiveTargetValid(u8 slot)
{
    enum Item old;
    if(!NexusHeldMonValid(slot))return FALSE;
    old=GetMonData(&gParties[B_TRAINER_PLAYER][slot],MON_DATA_HELD_ITEM);
    return old==ITEM_NONE || (NexusHeldItemValid(old) && old!=sNexusGiveItem && !CurMapIsSecretBase());
}
// Only audited, consumed-on-use healing items. Other effects retain native UI.
static bool8 NexusMedicineAllowed(enum Item item)
{
    const u8 *effect;
    switch(item)
    {
    case ITEM_POTION: case ITEM_SUPER_POTION: case ITEM_HYPER_POTION:
    case ITEM_MAX_POTION: case ITEM_FULL_RESTORE: case ITEM_REVIVE: case ITEM_MAX_REVIVE:
    case ITEM_ANTIDOTE: case ITEM_PARALYZE_HEAL: case ITEM_BURN_HEAL:
    case ITEM_ICE_HEAL: case ITEM_AWAKENING: case ITEM_FULL_HEAL:
    case ITEM_FRESH_WATER: case ITEM_SODA_POP: case ITEM_LEMONADE: case ITEM_MOOMOO_MILK:
        break;
    default: return FALSE;
    }
    if(GetItemFieldFunc(item)!=ItemUseOutOfBattle_Medicine || GetItemImportance(item))return FALSE;
    effect=GetItemEffect(item);
    return effect && !effect[0] && !effect[1] && !effect[2] && !effect[5]
        && !(effect[3]&~ITEM3_STATUS_ALL) && !(effect[4]&~(ITEM4_HEAL_HP|ITEM4_REVIVE))
        && (effect[3] || (effect[4]&ITEM4_HEAL_HP))
        && (!(effect[4]&ITEM4_REVIVE) || (effect[4]&ITEM4_HEAL_HP));
}
static bool8 NexusMedicineCommit(u8 slot,enum Item item,u32 personality)
{
    struct Pokemon *mon;
    if(!NexusHeldMonValid(slot) || !NexusMedicineAllowed(item) || !CheckBagHasItem(item,1))return FALSE;
    mon=&gParties[B_TRAINER_PLAYER][slot];
    if(GetMonData(mon,MON_DATA_PERSONALITY)!=personality)return FALSE;
    return NexusApplyConsumedItem(mon,item,slot,0);
}
static bool8 NexusBagRecipientValid(u8 slot)
{
    return (sNexusMedicine || sNexusPPMode)?NexusHeldMonValid(slot):NexusBagGiveTargetValid(slot);
}
static bool8 NexusBagCanToss(u8 pocket, enum Item item)
{
    return item!=ITEM_NONE && !GetItemImportance(item) && (pocket==POCKET_ITEMS || pocket==POCKET_POKE_BALLS || pocket==POCKET_BERRIES);
}
static bool8 NexusBagCanSort(u8 pocket,u8 row)
{
    if(row==0 || row==4)return TRUE;
    if(row==1)return pocket==POCKET_ITEMS;
    if(row==2)return pocket!=POCKET_KEY_ITEMS;
    return row==3 && (pocket==POCKET_TM_HM || pocket==POCKET_BERRIES);
}
static bool8 NexusBagFieldSafe(void)
{
    return MvNormal() && !FlagGet(FLAG_STORING_ITEMS_IN_PYRAMID_BAG);
}
static u16 NexusBagPhysicalSlot(u16 ordinal)
{
    struct BagPocket *p=&gBagPockets[sNexusPocket];u16 i,n=0;
    if(p->itemSlots)for(i=0;i<p->capacity;i++)
    {
        struct ItemSlot v=BagPocket_GetSlotData(p,i);
        if(v.itemId==ITEM_NONE || !v.quantity)continue;
        if(n++==ordinal)return i;
    }
    return 0xFFFF;
}
static bool8 NexusBagCommitToss(void)
{
    struct BagPocket *p=&gBagPockets[sNexusPocket];struct ItemSlot v;
    if(!NexusBagFieldSafe() || !p->itemSlots || sNexusTossSlot>=p->capacity || !sNexusTossCount)return FALSE;
    v=BagPocket_GetSlotData(p,sNexusTossSlot);
    if(v.itemId!=sNexusTossId || v.quantity<sNexusTossCount || !NexusBagCanToss(sNexusPocket,v.itemId))return FALSE;
    RemoveBagItemFromSlot(p,sNexusTossSlot,sNexusTossCount);
    // Native UpdatePocketItemList also sorts berries/TMs by index. Avoid its
    // UI-side dependency on gBagMenu; compact or sort the underlying pocket only.
    NormalizeBagPocket(sNexusPocket);
    return TRUE;
}
static bool8 NexusBagActionAllowed(u8 row,struct ItemSlot v)
{
    switch(row){case NBA_NATIVE:return v.itemId!=ITEM_NONE && v.quantity;case NBA_TOSS:return NexusBagCanToss(sNexusPocket,v.itemId) && v.quantity && NexusBagFieldSafe();
    case NBA_REGISTER:return sNexusPocket==POCKET_KEY_ITEMS && v.itemId!=ITEM_NONE && v.quantity && NexusBagFieldSafe();
    case NBA_SORT:return sNexusCatalogTotal>1 && NexusBagFieldSafe();default:return TRUE;}
}
static void NexusBagDrawActions(struct ItemSlot v)
{
    u8 row;const u8 *label;
    if(sNexusBagMode>=NB_TRANSFER)
    {
        if(sNexusBagMode==NB_TRANSFER)
        {
            NexusPageTextRole(100,53,NexusMedicineAllowed(v.itemId)?sNBUseMedicine:NexusPPItemMode(v.itemId)?sNBUsePP:sNBUseNative,23,TRUE);
            NexusPageTextRole(100,69,sNBGive,23,TRUE);
            if(!NexusHeldItemValid(v.itemId))NexusPageText(164,69,sNexusBagDisabled,6);
            NexusPageTextRole(100,101,sNexusBagBack,20,TRUE);
            {u8 y=sNexusBagAction==2?101:53+sNexusBagAction*16;NexusSelectTiles(12,y/8,23,y/8+1);}
        }
        else if(sNexusBagMode==NB_GIVE_TARGET)
        {
            // Six recipient rows need their own geometry, not the five-stack list borders.
            NexusPartyBlank(12,5,23,16,30);
            for(row=0;row<PARTY_SIZE;row++)
            {
                struct Pokemon *mon=&gParties[B_TRAINER_PLAYER][row];u8 name[POKEMON_NAME_BUFFER_SIZE];u8 y=45+row*16,x;
                for(x=98;x<190;x++)NexusPagePixel(x,y+9,5);
                if(GetMonData(mon,MON_DATA_SPECIES)) {GetMonData(mon,MON_DATA_NICKNAME,name);NexusPageTextRole(100,y,name,10,TRUE);}
                else NexusPageText(100,y,sNexusEmpty,10);
                if((sNexusMedicine || sNexusPPMode) && NexusHeldMonValid(row))
                {NexusPageText(151,y,sNBHp,2);NexusPageNumber(164,y,GetMonData(mon,MON_DATA_HP),4);}
                else NexusPageText(160,y,(sNexusMedicine || sNexusPPMode)?sNexusBagDisabled:!NexusBagRecipientValid(row)?sNexusBagDisabled:GetMonData(mon,MON_DATA_HELD_ITEM)?sNBReplace:sNBEmptyHand,7);
                if(row==sNexusGiveSlot)NexusSelectTiles(12,y/8,23,y/8+1);
            }
        }
        else if(sNexusBagMode==NB_PP_MOVE)
        {
            struct Pokemon *mon=&gParties[B_TRAINER_PLAYER][sNexusGiveSlot];
            NexusPageSection(160,45,sNBPPCurrent,2);NexusPageSection(176,45,sNBPPMaximum,3);
            for(row=0;row<MAX_MON_MOVES;row++)
            {
                u8 y=53+row*16;enum Move move=GetMonData(mon,MON_DATA_MOVE1+row);
                NexusPageTextRole(100,y,move?GetMoveName(move):sNexusEmpty,14,TRUE);
                if(move)
                {
                    NexusPageNumber(160,y,GetMonData(mon,MON_DATA_PP1+row),2);
                    NexusPageNumber(176,y,CalculatePPWithBonus(move,GetMonData(mon,MON_DATA_PP_BONUSES),row),2);
                }
                if(row==sNexusPPMove)NexusSelectTiles(12,y/8,23,y/8+1);
            }
        }
        else if(sNexusBagMode==NB_GIVE_CONFIRM)
        {
            u8 name[POKEMON_NAME_BUFFER_SIZE];GetMonData(&gParties[B_TRAINER_PLAYER][sNexusGiveSlot],MON_DATA_NICKNAME,name);
            NexusPageTextRole(100,53,name,10,TRUE);
            if(sNexusPPMode)
            {
                NexusPageSection(100,64,sNBChooseMove,22);
                NexusPageTextRole(100,73,sNexusPPMode==2?sNBAllMoves:GetMoveName(sNexusPPExpected),22,TRUE);
            }
            else if(!sNexusMedicine && sNexusGiveOld!=ITEM_NONE)
            {
                NexusPageSection(100,64,sNBReturnOld,22);
                NexusPageTextRole(100,73,GetItemName(sNexusGiveOld),22,TRUE);
            }
            NexusPageTextRole(100,85,sNexusBagNo,20,TRUE);
            NexusPageTextRole(100,101,(sNexusMedicine || sNexusPPMode)?sNBUseNow:sNexusGiveOld?sNBReplaceNow:sNBGiveNow,20,TRUE);
            NexusSelectTiles(12,10+sNexusBagAction*2,23,11+sNexusBagAction*2);
        }
        else NexusPageTextRole(100,85,sNexusPPMode?(sNexusGiveSuccess?sNBPPUsed:sNBNoEffect):sNexusMedicine?(sNexusGiveSuccess?sNBUsed:sNBNoEffect):(sNexusGiveSuccess?sNBGiven:sNBNotGiven),23,TRUE);
        return;
    }
    if(sNexusBagMode==NB_ACTION || sNexusBagMode==NB_SORT)
    {
        for(row=0;row<5;row++)
        {
            bool8 allowed;
            if(sNexusBagMode==NB_ACTION)
            {
                const u8 *const names[]={sNexusBagNative,sNexusBagToss,sNexusBagRegister,sNexusBagSort,sNexusBagBack};
                label=names[row];allowed=NexusBagActionAllowed(row,v);
                if(row==NBA_REGISTER && v.itemId!=ITEM_NONE && gSaveBlock1Ptr->registeredItem==v.itemId)label=sNexusBagDeselect;
            }
            else
            {
                const u8 *const names[]={sNexusBagByName,sNexusBagByType,sNexusBagByAmount,sNexusBagByIndex,sNexusBagBack};
                label=names[row];allowed=NexusBagCanSort(sNexusPocket,row);
            }
            NexusPageTextRole(100,53+row*16,label,16,TRUE);
            if(!allowed)NexusPageText(164,53+row*16,sNexusBagDisabled,6);
            if(row==sNexusBagAction)NexusSelectTiles(12,6+row*2,23,7+row*2);
        }
        if(sNexusBagMode==NB_ACTION && sNexusBagAction==NBA_NATIVE)NexusPageTextRole(48,129,sNexusBagNativeHelp,35,TRUE);
    }
    else
    {
        NexusPageSection(100,53,sNexusBagHowMany,20);
        NexusPageNumber(100,69,sNexusTossCount,5);
        if(sNexusBagMode==NB_CONFIRM)
        {
            NexusPageTextRole(100,85,sNexusBagNo,16,TRUE);
            NexusPageTextRole(100,101,sNexusBagYes,16,TRUE);
            NexusSelectTiles(12,10+sNexusBagAction*2,23,11+sNexusBagAction*2);
            NexusPageTextRole(48,129,sNexusBagConfirmHelp,35,TRUE);
        }
        else NexusSelectTiles(12,8,23,9);
    }
}

static bool8 NexusCatalogDraw(void)
{
    u8 row;bool8 ok;
    struct ItemSlot selected,rows[NEXUS_CATALOG_ROWS];
    if(sNexusCatalogDex)return NexusDexDraw();
    MvGlassClose();sMvDexPortrait=FALSE;
    selected=NexusBagFind(sNexusBagCursor,&sNexusCatalogTotal);
    if(sNexusCatalogTotal && sNexusBagCursor>=sNexusCatalogTotal)
    {sNexusBagCursor=sNexusCatalogTotal-1;selected=NexusBagFind(sNexusBagCursor,NULL);}
    if(!sNexusCatalogTotal)sNexusBagCursor=0;
    if(sNexusBagMode==NB_GIVE_RESULT){selected.itemId=sNexusGiveItem;selected.quantity=CountTotalItemQuantityInBag(sNexusGiveItem);}
    sNexusCatalogOffset=(sNexusBagCursor/NEXUS_CATALOG_ROWS)*NEXUS_CATALOG_ROWS;
    sNexusPageTiles=AllocUnchecked(MV_TILE_BYTES);if(!sNexusPageTiles)return FALSE;
    sNexusPageCount=sNexusPageBase=gNexusInventoryCount;sNexusPageOverflow=FALSE;
    MvCopy16(gNexusInventoryTiles,sNexusPageTiles,sNexusPageBase*32);
    MvCopy16(gNexusInventoryMap,sMvMap,sizeof(sMvMap));
    NexusPageSection(48,37,sNexusBagMode==NB_LIST?sNexusPocketNames[sNexusPocket]:sNexusBagMode==NB_ACTION?sNexusBagManage:sNexusBagMode==NB_SORT?sNexusBagSort:sNexusBagMode==NB_CONFIRM?sNexusBagConfirm:sNexusBagMode==NB_TRANSFER?sNBTransferTitle:sNexusBagMode==NB_PP_MOVE?sNBChooseMove:sNexusBagMode==NB_GIVE_TARGET?(sNexusMedicine?sNBHealTarget:sNBChoose):sNexusBagMode==NB_GIVE_CONFIRM?(sNexusPPMode?sNBConfirmPP:sNexusMedicine?sNBHealConfirm:sNBConfirmGive):sNexusBagMode==NB_GIVE_RESULT?(sNexusPPMode?sNBPPTitle:sNexusMedicine?sNBHealTitle:sNBTransferTitle):sNexusBagDiscard,20);
    if(sNexusBagMode==NB_LIST)
    {
        NexusPageNumber(150,37,sNexusCatalogOffset/NEXUS_CATALOG_ROWS+1,3);
        NexusPagePixel(163,39,3);NexusPagePixel(164,38,3);NexusPagePixel(165,37,3);
        NexusPageNumber(168,37,max(1,(sNexusCatalogTotal+NEXUS_CATALOG_ROWS-1)/NEXUS_CATALOG_ROWS),4);
    }
    NexusPageSection(50,88,sNexusBagScan,9);
    NexusPageText(50,100,sNexusBagQty,8);
    if(selected.itemId!=ITEM_NONE)
    {
        if(!NexusBagPortrait(selected.itemId))sNexusPageOverflow=TRUE;
        NexusPageNumber(50,108,selected.quantity,5);
        if(sNexusBagMode==NB_LIST)NexusBagDescription(GetItemDescription(selected.itemId));
    }
    else if(sNexusBagMode==NB_LIST)NexusPageTextRole(100,53,sNexusNoRecords,10,TRUE);
    if(sNexusBagMode!=NB_LIST)
    {
        NexusBagDrawActions(selected);
        if(selected.itemId!=ITEM_NONE)NexusPageTextRole(48,136,GetItemName(selected.itemId),35,TRUE);
    }
    else {
    NexusBagReadPage(sNexusCatalogOffset,rows);
    for(row=0;row<NEXUS_CATALOG_ROWS && sNexusCatalogOffset+row<sNexusCatalogTotal;row++)
    {
        struct ItemSlot item=rows[row];
        u8 y=53+row*16;
        NexusPageTextRole(100,y,GetItemName(item.itemId),16,TRUE);
        if(GetItemTMHMIndex(item.itemId)) // which move it is matters, the count does not: discs last for ever
            NexusPageTextRole(120,y,GetMoveName(GetItemTMHMMoveId(item.itemId)),17,TRUE);
        else
        {
            NexusPageText(168,y,sNexusCountMark,1);
            NexusPageNumber(172,y,item.quantity,5);
        }
        if(sNexusCatalogOffset+row==sNexusBagCursor)NexusSelectTiles(12,6+row*2,23,7+row*2);
    }
    }
    NexusPageTextRole(48,143,sNexusBagMode==NB_LIST?(sNexusBagFromParty?sNexusBagGiveControls:sNexusBagControls):sNexusBagMode==NB_QUANTITY?sNexusBagCountHelp:sNexusBagActionHelp,35,TRUE);
    if(sNexusPageOverflow){FREE_AND_SET_NULL(sNexusPageTiles);return FALSE;}
    MvCopy16(sNexusPageTiles,(void *)BG_CHAR_ADDR(2),sNexusPageCount*32);
    NexusLoadOverlayPalette();NexusSelectionPalette(sMvNexusLogoTick);MvDrawMap();
    ok=MvPanelGlassOpen(&sNexusPageTiles[0][0],sNexusPageCount);
    FREE_AND_SET_NULL(sNexusPageTiles);return ok;
}
static void NexusCatalogOpen(bool8 dex)
{
    u8 i;
    sNexusBagFromParty=FALSE;NexusDexInvalidate();
    sMvCatalogPage=TRUE;sNexusMedicine=FALSE;sNexusPPMode=0;sNexusBagMode=NB_LIST;sNexusBagAction=0;sNexusCatalogDex=dex;sNexusPocket=0;sNexusBagCursor=0;sNexusCatalogOffset=0;sMvNexusLogoTick=0;sNexusDexTab=0;sNexusDexDetail=FALSE;sNexusDexAbility=0;sNexusDexRow=0;sNexusDexCondition=0;sNexusDexLetter=0;sNexusDexOwnership=0;sNexusDexType=0;sNexusDexSort=0;sNexusDexSearchField=0;
    for(i=0;i<MV_ICON_COUNT;i++)if(sMvIconSprites[i]<MAX_SPRITES)gSprites[sMvIconSprites[i]].invisible=TRUE;
    for(i=0;i<8;i++)if(sMvHudSprites[i]<MAX_SPRITES)gSprites[sMvHudSprites[i]].invisible=TRUE;
    if(!NexusCatalogDraw())MvSystemFallback();
}
// Enter the same custom inventory from the Party held-item screen, but
// keep the recipient fixed and return to Party after confirmation/cancel.
static void NexusBagOpenForParty(void)
{
    struct Pokemon *mon=&gParties[B_TRAINER_PLAYER][sNexusPartyCursor];
    enum Item held=GetMonData(mon,MON_DATA_HELD_ITEM);
    if(!NexusHeldMonValid(sNexusPartyCursor) || (held && (!NexusHeldItemValid(held) || CurMapIsSecretBase())))
    {PlaySE(SE_FAILURE);return;}
    sMvPartyPage=FALSE;
    sNexusBagFromParty=TRUE;sNexusCatalogDex=FALSE;sMvCatalogPage=TRUE;
    sNexusMedicine=FALSE;sNexusPPMode=0;sNexusBagMode=NB_LIST;sNexusBagAction=0;
    sNexusPocket=POCKET_ITEMS;sNexusBagCursor=0;sNexusCatalogOffset=0;
    sNexusGiveSlot=sNexusPartyCursor;
    sNexusGivePersonality=GetMonData(mon,MON_DATA_PERSONALITY);
    PlaySE(SE_SELECT);
    if(!NexusCatalogDraw())MvSystemFallback();
}
static void NexusBagReturnToParty(void)
{
    sNexusBagFromParty=FALSE;sMvCatalogPage=FALSE;sMvPartyPage=TRUE;
    sNexusHeldRow=1;NexusPartySetMode(NP_HELD);
}
static bool8 NexusCatalogInput(void)
{
    bool8 changed=FALSE;u8 i;
    if(sNexusCatalogDex)return NexusDexInput();
    MvGlassApply();sMvNexusLogoTick=(sMvNexusLogoTick+(NexusReducedMotion()?0:1))%128;
    NexusSelectionPalette(sMvNexusLogoTick);
    if((sMvNexusLogoTick&7)==0)NexusRenderLogo(MV_PARTY_LOGO_FIRST,gNexusDriveLogoFrames[sMvNexusLogoTick/8]);
    if(sNexusBagFromParty)
    {
        if(JOY_NEW(START_BUTTON)){sNexusBagFromParty=FALSE;sMvCatalogPage=FALSE;MvSystemReturn();if(sMvActive)sMvClosing=TRUE;return FALSE;}
        if(JOY_NEW(B_BUTTON))
        {
            if(sNexusBagMode==NB_GIVE_CONFIRM){sNexusBagMode=NB_LIST;if(!NexusCatalogDraw())MvSystemFallback();}
            else NexusBagReturnToParty();
            return FALSE;
        }
        if(sNexusBagMode==NB_GIVE_RESULT && JOY_NEW(A_BUTTON)){NexusBagReturnToParty();return FALSE;}
        if(sNexusBagMode==NB_LIST && JOY_NEW(A_BUTTON))
        {
            struct ItemSlot v=NexusBagFind(sNexusBagCursor,NULL);
            struct Pokemon *mon=&gParties[B_TRAINER_PLAYER][sNexusGiveSlot];
            sNexusGiveItem=v.itemId;
            if(!v.quantity || !NexusHeldItemValid(v.itemId) || !NexusBagGiveTargetValid(sNexusGiveSlot)
                || GetMonData(mon,MON_DATA_PERSONALITY)!=sNexusGivePersonality)
            {PlaySE(SE_FAILURE);return FALSE;}
            sNexusGiveOld=GetMonData(mon,MON_DATA_HELD_ITEM);
            sNexusBagAction=0;sNexusBagMode=NB_GIVE_CONFIRM;PlaySE(SE_SELECT);
            if(!NexusCatalogDraw())MvSystemFallback();return FALSE;
        }
        if(JOY_NEW(SELECT_BUTTON)){PlaySE(SE_FAILURE);return FALSE;}
    }
    if(JOY_NEW(B_BUTTON) && sNexusBagMode!=NB_LIST)
    {
        if(sNexusBagMode==NB_GIVE_RESULT){sNexusBagMode=NB_LIST;sNexusBagAction=0;}
        else if(sNexusBagMode==NB_GIVE_CONFIRM)sNexusBagMode=sNexusPPMode==1?NB_PP_MOVE:NB_GIVE_TARGET;
        else if(sNexusBagMode==NB_PP_MOVE)sNexusBagMode=NB_GIVE_TARGET;
        else if(sNexusBagMode==NB_GIVE_TARGET){sNexusBagMode=NB_TRANSFER;sNexusBagAction=(sNexusMedicine || sNexusPPMode)?0:1;}
        else if(sNexusBagMode==NB_TRANSFER){sNexusBagMode=NB_ACTION;sNexusBagAction=NBA_NATIVE;}
        else if(sNexusBagMode==NB_CONFIRM)sNexusBagMode=NB_QUANTITY;
        else if(sNexusBagMode==NB_ACTION)sNexusBagMode=NB_LIST;
        else {sNexusBagMode=NB_ACTION;sNexusBagAction=0;}
        PlaySE(SE_SELECT);if(!NexusCatalogDraw())MvSystemFallback();return FALSE;
    }
    if(JOY_NEW(B_BUTTON|START_BUTTON))
    {sMvCatalogPage=FALSE;sMvDexPortrait=FALSE;MvSystemReturn();if(sMvActive && JOY_NEW(START_BUTTON))sMvClosing=TRUE;return FALSE;}
    if(sNexusBagMode==NB_LIST && sNexusCatalogTotal && JOY_NEW(A_BUTTON))
    {sNexusBagMode=NB_ACTION;sNexusBagAction=0;PlaySE(SE_SELECT);if(!NexusCatalogDraw())MvSystemFallback();return FALSE;}
    if(sNexusBagMode==NB_TRANSFER && sNexusBagAction==0 && JOY_NEW(A_BUTTON))
    {
        struct ItemSlot v=NexusBagFind(sNexusBagCursor,NULL);
        if(NexusMedicineAllowed(v.itemId) || NexusPPItemMode(v.itemId))
        {
            if(!v.quantity || !NexusHeldFieldSafe()){PlaySE(SE_FAILURE);return FALSE;}
            sNexusMedicine=NexusMedicineAllowed(v.itemId);sNexusPPMode=NexusPPItemMode(v.itemId);sNexusPPMove=0;sNexusPPExpected=MOVE_NONE;sNexusGiveItem=v.itemId;sNexusGiveSlot=0;sNexusBagMode=NB_GIVE_TARGET;
            PlaySE(SE_SELECT);if(!NexusCatalogDraw())MvSystemFallback();return FALSE;
        }
    }
    if(sNexusBagMode!=NB_LIST && !(sNexusBagMode==NB_TRANSFER && sNexusBagAction==0 && JOY_NEW(A_BUTTON)))
    {
        struct ItemSlot v=NexusBagFind(sNexusBagCursor,NULL);
        if(sNexusBagMode==NB_ACTION || sNexusBagMode==NB_SORT)
        {
            if(JOY_NEW(DPAD_UP|DPAD_DOWN))
            {sNexusBagAction=(sNexusBagAction+(JOY_NEW(DPAD_UP)?4:1))%5;changed=TRUE;}
            else if(JOY_NEW(A_BUTTON))
            {
                if(sNexusBagMode==NB_ACTION && NexusBagActionAllowed(sNexusBagAction,v))
                {
                    if(sNexusBagAction==NBA_NATIVE){sNexusBagMode=NB_TRANSFER;sNexusBagAction=0;}
                    else if(sNexusBagAction==NBA_TOSS){sNexusTossSlot=NexusBagPhysicalSlot(sNexusBagCursor);sNexusTossId=v.itemId;sNexusTossCount=1;sNexusBagMode=NB_QUANTITY;}
                    else if(sNexusBagAction==NBA_REGISTER){ToggleRegisteredBagItem(v.itemId);}
                    else if(sNexusBagAction==NBA_SORT){sNexusBagMode=NB_SORT;sNexusBagAction=0;}
                    else if(sNexusBagAction==NBA_BACK)sNexusBagMode=NB_LIST;
                    changed=TRUE;
                }
                else if(sNexusBagMode==NB_SORT && NexusBagCanSort(sNexusPocket,sNexusBagAction) && NexusBagFieldSafe())
                {
                    if(sNexusBagAction==4){sNexusBagMode=NB_ACTION;sNexusBagAction=NBA_SORT;}
                    else {SortItemsInBag(&gBagPockets[sNexusPocket],sNexusBagAction);sNexusBagCursor=0;sNexusBagMode=NB_LIST;}
                    changed=TRUE;
                }
                else PlaySE(SE_FAILURE);
            }
        }
        else if(sNexusBagMode==NB_TRANSFER)
        {
            if(JOY_NEW(DPAD_UP|DPAD_DOWN)){u8 old=sNexusBagAction,oy=old==2?101:53+old*16,ny;sNexusBagAction=(sNexusBagAction+(JOY_NEW(DPAD_UP)?2:1))%3;ny=sNexusBagAction==2?101:53+sNexusBagAction*16;NexusMoveRowHighlight(12,23,oy/8,oy/8+1,ny/8,ny/8+1);MvDrawMap();PlaySE(SE_SELECT);return FALSE;}
            else if(JOY_NEW(A_BUTTON))
            {
                if(sNexusBagAction==2){sNexusBagMode=NB_ACTION;sNexusBagAction=NBA_NATIVE;changed=TRUE;}
                else if(sNexusBagAction==1 && v.quantity && NexusHeldItemValid(v.itemId) && NexusHeldFieldSafe())
                {sNexusMedicine=FALSE;sNexusPPMode=0;sNexusGiveItem=v.itemId;sNexusGiveSlot=0;sNexusBagMode=NB_GIVE_TARGET;changed=TRUE;}
                else PlaySE(SE_FAILURE);
            }
        }
        else if(sNexusBagMode==NB_GIVE_TARGET)
        {
            if(JOY_NEW(DPAD_UP|DPAD_DOWN)){u8 old=sNexusGiveSlot;sNexusGiveSlot=(sNexusGiveSlot+(JOY_NEW(DPAD_UP)?PARTY_SIZE-1:1))%PARTY_SIZE;NexusMoveRowHighlight(12,23,5+old*2,6+old*2,5+sNexusGiveSlot*2,6+sNexusGiveSlot*2);MvDrawMap();PlaySE(SE_SELECT);return FALSE;}
            else if(JOY_NEW(A_BUTTON))
            {
                if(NexusBagRecipientValid(sNexusGiveSlot) && v.itemId==sNexusGiveItem && v.quantity)
                {sNexusGivePersonality=GetMonData(&gParties[B_TRAINER_PLAYER][sNexusGiveSlot],MON_DATA_PERSONALITY);sNexusGiveOld=GetMonData(&gParties[B_TRAINER_PLAYER][sNexusGiveSlot],MON_DATA_HELD_ITEM);sNexusBagAction=0;sNexusPPMove=0;sNexusPPExpected=MOVE_NONE;sNexusBagMode=sNexusPPMode==1?NB_PP_MOVE:NB_GIVE_CONFIRM;changed=TRUE;}
                else PlaySE(SE_FAILURE);
            }
        }
        else if(sNexusBagMode==NB_PP_MOVE)
        {
            if(JOY_NEW(DPAD_UP|DPAD_DOWN)){u8 old=sNexusPPMove;sNexusPPMove=(sNexusPPMove+(JOY_NEW(DPAD_UP)?MAX_MON_MOVES-1:1))%MAX_MON_MOVES;NexusMoveRowHighlight(12,23,6+old*2,7+old*2,6+sNexusPPMove*2,7+sNexusPPMove*2);MvDrawMap();PlaySE(SE_SELECT);return FALSE;}
            else if(JOY_NEW(A_BUTTON))
            {
                struct Pokemon *mon=&gParties[B_TRAINER_PLAYER][sNexusGiveSlot];
                enum Move move=GetMonData(mon,MON_DATA_MOVE1+sNexusPPMove);
                if(NexusHeldMonValid(sNexusGiveSlot) && GetMonData(mon,MON_DATA_PERSONALITY)==sNexusGivePersonality && move!=MOVE_NONE)
                {sNexusPPExpected=move;sNexusBagAction=0;sNexusBagMode=NB_GIVE_CONFIRM;changed=TRUE;}
                else PlaySE(SE_FAILURE);
            }
        }
        else if(sNexusBagMode==NB_GIVE_CONFIRM)
        {
            if(JOY_NEW(DPAD_UP|DPAD_DOWN)){u8 old=sNexusBagAction;sNexusBagAction^=1;NexusMoveRowHighlight(12,23,10+old*2,11+old*2,10+sNexusBagAction*2,11+sNexusBagAction*2);MvDrawMap();PlaySE(SE_SELECT);return FALSE;}
            else if(JOY_NEW(A_BUTTON))
            {
                if(!sNexusBagAction)sNexusBagMode=sNexusBagFromParty?NB_LIST:sNexusPPMode==1?NB_PP_MOVE:NB_GIVE_TARGET;
                else
                {
                    sNexusGiveSuccess=v.itemId==sNexusGiveItem && v.quantity && (sNexusPPMode
                        ?NexusPPItemCommit(sNexusGiveSlot,sNexusGiveItem,sNexusGivePersonality,sNexusPPMove,sNexusPPExpected)
                        :sNexusMedicine?NexusMedicineCommit(sNexusGiveSlot,sNexusGiveItem,sNexusGivePersonality)
                        :sNexusGiveOld?NexusHeldReplace(sNexusGiveSlot,sNexusGiveItem,sNexusGiveOld,sNexusGivePersonality)
                        :NexusHeldGive(sNexusGiveSlot,sNexusGiveItem,sNexusGivePersonality));
                    sNexusBagMode=NB_GIVE_RESULT;
                    if(sNexusGiveSuccess && !NexusPartyRefreshHud()){MvSystemFallback();return FALSE;}
                    if(!sNexusGiveSuccess)PlaySE(SE_FAILURE);
                }
                changed=TRUE;
            }
        }
        else if(sNexusBagMode==NB_GIVE_RESULT && JOY_NEW(A_BUTTON)){sNexusBagMode=NB_LIST;sNexusBagAction=0;changed=TRUE;}
        else if(sNexusBagMode==NB_QUANTITY)
        {
            if(JOY_NEW(DPAD_UP) && sNexusTossCount<v.quantity){sNexusTossCount++;changed=TRUE;}
            else if(JOY_NEW(DPAD_DOWN) && sNexusTossCount>1){sNexusTossCount--;changed=TRUE;}
            else if(JOY_NEW(DPAD_RIGHT) && sNexusTossCount<v.quantity){sNexusTossCount=min(v.quantity,sNexusTossCount+10);changed=TRUE;}
            else if(JOY_NEW(DPAD_LEFT) && sNexusTossCount>1){sNexusTossCount=max(1,(s32)sNexusTossCount-10);changed=TRUE;}
            else if(JOY_NEW(A_BUTTON)){sNexusBagMode=NB_CONFIRM;sNexusBagAction=0;changed=TRUE;}
        }
        else if(sNexusBagMode==NB_CONFIRM)
        {
            if(JOY_NEW(DPAD_UP|DPAD_DOWN)){u8 old=sNexusBagAction;sNexusBagAction^=1;NexusMoveRowHighlight(12,23,10+old*2,11+old*2,10+sNexusBagAction*2,11+sNexusBagAction*2);MvDrawMap();PlaySE(SE_SELECT);return FALSE;}
            else if(JOY_NEW(A_BUTTON))
            {
                if(sNexusBagAction==0)sNexusBagMode=NB_QUANTITY;
                else {if(!NexusBagCommitToss())PlaySE(SE_FAILURE);sNexusBagMode=NB_LIST;}
                changed=TRUE;
            }
        }
        if(changed){PlaySE(SE_SELECT);if(!NexusCatalogDraw())MvSystemFallback();}return FALSE;
    }
    if((sNexusBagMode==NB_TRANSFER && JOY_NEW(A_BUTTON)) || JOY_NEW(SELECT_BUTTON))
    {
        for(i=0;i<sNumStartMenuActions;i++)if(sCurrentStartMenuActions[i]==MENU_ACTION_BAG)
        {
            // Native bag compacts/sorts before displaying. Apply its same policy
            // only on explicit handoff, then locate the selected item by ID.
            struct ItemSlot item=NexusBagFind(sNexusBagCursor,NULL);u16 j,pos=0;
            NormalizeBagPocket(sNexusPocket);
            if(item.itemId!=ITEM_NONE)for(j=0;j<gBagPockets[sNexusPocket].capacity;j++)
            {struct ItemSlot v=BagPocket_GetSlotData(&gBagPockets[sNexusPocket],j);if(!v.itemId)break;if(v.itemId==item.itemId){pos=j;break;}}
            gBagPosition.pocket=sNexusPocket;gBagPosition.scrollPosition[sNexusPocket]=pos>7?pos-7:0;gBagPosition.cursorPosition[sNexusPocket]=min(pos,7);
            NexusBagRequestItemTool(sNexusBagMode==NB_TRANSFER && sNexusBagAction==0 && JOY_NEW(A_BUTTON) && item.quantity ? item.itemId : ITEM_NONE);
            MvClose();sStartMenuCursorPos=i;PlaySE(SE_SELECT);gMenuCallback=sStartMenuItems[MENU_ACTION_BAG].func.u8_void;FadeScreen(FADE_TO_BLACK,0);return FALSE;
        }
    }
    if(JOY_NEW(L_BUTTON|R_BUTTON))
    {sNexusPocket=(sNexusPocket+(JOY_NEW(L_BUTTON)?POCKETS_COUNT-1:1))%POCKETS_COUNT;sNexusBagCursor=0;changed=TRUE;}
    else if(JOY_NEW(DPAD_UP) && sNexusBagCursor){sNexusBagCursor--;changed=TRUE;}
    else if(JOY_NEW(DPAD_DOWN) && sNexusBagCursor+1<sNexusCatalogTotal){sNexusBagCursor++;changed=TRUE;}
    else if(JOY_NEW(DPAD_LEFT) && sNexusBagCursor>=NEXUS_CATALOG_ROWS){sNexusBagCursor-=NEXUS_CATALOG_ROWS;changed=TRUE;}
    else if(JOY_NEW(DPAD_RIGHT) && sNexusBagCursor+NEXUS_CATALOG_ROWS<sNexusCatalogTotal){sNexusBagCursor+=NEXUS_CATALOG_ROWS;changed=TRUE;}
    if(changed){PlaySE(SE_SELECT);if(!NexusCatalogDraw())MvSystemFallback();}return FALSE;
}
