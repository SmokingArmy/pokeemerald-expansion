// The System page draws itself: its two old rows (PokeNav, DexNav; locked for ever here)
// hold the rules of the game, changed right in the row with LEFT, RIGHT or A.
static const u8 sNrDifficulty[] = _("DIFFICULTY");
static const u8 sNrExpShare[] = _("EXP SHARE");
static const u8 sNrEasy[] = _("EASY");
static const u8 sNrHard[] = _("HARD");
static const u8 *const sNrLevels[] = {[PLAY_NORMAL]=sNxOptionNormal,[PLAY_EASY]=sNrEasy,[PLAY_HARD]=sNrHard};
static const u8 sNrOrder[] = {PLAY_EASY,PLAY_NORMAL,PLAY_HARD};
static bool8 NexusRuleChange(u8 row,bool8 left)
{
    if(row==3)
    {
        u8 i;
        for(i=0;i<PLAY_COUNT;i++)if(sNrOrder[i]==PlayDifficulty())break;
        gSaveBlock2Ptr->optionsDifficulty=sNrOrder[(i+(left?PLAY_COUNT-1:1))%PLAY_COUNT];
        VarSet(VAR_DIFFICULTY_ASKED,1);
        return TRUE;
    }
    if(row==4){gSaveBlock2Ptr->optionsExpShareOff^=1;return TRUE;}
    return FALSE;
}
static void NexusRuleRow(u8 row,const u8 *label,const u8 *value)
{
    u8 x,y,top=5+row*2;
    // The empty middle of the row, border included, over the old words.
    for(y=top;y<top+2;y++)for(x=7;x<23;x++)sMvMap[y*32+x]=sMvMap[y*32+15];
    NexusPageTextRole(58,top*8+4,label,12,7);
    NexusPageTextRole(180-StringLength(value)*4,top*8+4,value,8,TRUE);
}
static void MvSystemDraw(void)
{
    bool8 ok;
    MvGlassClose();
    sNexusPageTiles=AllocUnchecked(MV_TILE_BYTES);
    if(!sNexusPageTiles){MvSystemFallback();return;}
    sNexusPageCount=sNexusPageBase=MV_SYSTEM_TILE_COUNT;sNexusPageOverflow=FALSE;
    MvCopy16(gMultiverseSystemTiles,sNexusPageTiles,MV_SYSTEM_TILE_COUNT*32);
    MvSystemCompose();
    NexusRuleRow(3,sNrDifficulty,sNrLevels[PlayDifficulty()]);
    NexusRuleRow(4,sNrExpShare,gSaveBlock2Ptr->optionsExpShareOff?sNxOptionOff:sNxOptionOn);
    if(sNexusPageOverflow){FREE_AND_SET_NULL(sNexusPageTiles);MvSystemFallback();return;}
    MvCopy16(sNexusPageTiles,(void *)BG_CHAR_ADDR(2),sNexusPageCount*32);
    NexusLoadOverlayPalette();
    NexusSelectionPalette(sMvNexusLogoTick);
    MvDrawMap();
    ok=MvPanelGlassOpen(&sNexusPageTiles[0][0],sNexusPageCount);
    FREE_AND_SET_NULL(sNexusPageTiles);
    if(!ok)MvSystemFallback();
}
