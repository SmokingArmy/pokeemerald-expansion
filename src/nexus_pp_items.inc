// Field-only PP item bridge. Keep native effect and consumption semantics.
// Return 1 for a selected move, 2 for all moves, 0 for unsupported effects.
static u8 NexusPPItemMode(enum Item item)
{
    const u8 *effect;
    u8 expected4=0, expected5=0, mode=1;
    bool8 boost=FALSE;
    switch(item)
    {
    case ITEM_ETHER: case ITEM_MAX_ETHER: expected4=ITEM4_HEAL_PP|ITEM4_HEAL_PP_ONE;break;
    case ITEM_ELIXIR: case ITEM_MAX_ELIXIR: expected4=ITEM4_HEAL_PP;mode=2;break;
    case ITEM_PP_UP: expected4=ITEM4_PP_UP;expected5=ITEM5_FRIENDSHIP_ALL;boost=TRUE;break;
    case ITEM_PP_MAX: expected5=ITEM5_PP_MAX|ITEM5_FRIENDSHIP_ALL;boost=TRUE;break;
    default:return 0;
    }
    if(GetItemImportance(item) || GetItemFieldFunc(item)!=(boost?ItemUseOutOfBattle_PPUp:ItemUseOutOfBattle_PPRecovery))return 0;
    effect=GetItemEffect(item);
    if(!effect || effect[0] || effect[1] || effect[2] || effect[3] || effect[4]!=expected4 || effect[5]!=expected5)return 0;
    return mode;
}
// Both digital medicine and PP controls use the native data effect; keep
// the same guarded transaction and rollback path for either presentation.
static bool8 NexusApplyConsumedItem(struct Pokemon *mon,enum Item item,u8 slot,u8 moveSlot)
{
    struct Pokemon original=*mon;
    if(ExecuteTableBasedItemEffect(mon,item,slot,moveSlot) || !RemoveBagItem(item,1))
    { *mon=original;return FALSE; }
    return TRUE;
}
static bool8 NexusPPItemCommit(u8 slot,enum Item item,u32 personality,u8 moveSlot,enum Move expectedMove)
{
    struct Pokemon *mon;
    u8 mode=NexusPPItemMode(item);
    if(!mode || !NexusHeldMonValid(slot) || !CheckBagHasItem(item,1))return FALSE;
    mon=&gParties[B_TRAINER_PLAYER][slot];
    if(GetMonData(mon,MON_DATA_PERSONALITY)!=personality)return FALSE;
    if(mode==1)
    {
        if(moveSlot>=MAX_MON_MOVES || expectedMove==MOVE_NONE || GetMonData(mon,MON_DATA_MOVE1+moveSlot)!=expectedMove)return FALSE;
    }
    else moveSlot=0;
    return NexusApplyConsumedItem(mon,item,slot,moveSlot);
}
