// Dedicated save confirmation. The existing engine owns the actual flash write.
// No save format, slot layout, recovery code, or original art is changed.
enum { NX_SAVE_CONFIRM, NX_SAVE_OVERWRITE, NX_SAVE_SYNC, NX_SAVE_SUCCESS, NX_SAVE_ERROR };
EWRAM_DATA static u8 sNexusSaveState=NX_SAVE_CONFIRM, sNexusSaveCursor=0, sNexusSaveTicks=0;
EWRAM_DATA static u16 sNexusSaveOriginalStatus=0;
EWRAM_DATA static bool8 sNexusSaveOriginalDifferent=FALSE;
static const u8 sNxSaveLocation[] = _("LOCATION");
static const u8 sNxSaveConfirm[] = _("SAVE CURRENT PROGRESS");
static const u8 sNxSaveOverwrite[] = _("REPLACE EXISTING SAVE");
static const u8 sNxSaveOtherFile[] = _("DIFFERENT SAVE FILE FOUND");
static const u8 sNxSaveExisting[] = _("EXISTING SAVE DATA FOUND");
static const u8 sNxSaveSync[] = _("SYNCHRONIZING DATA");
static const u8 sNxSaveWait[] = _("DO NOT TURN OFF POWER");
static const u8 sNxSaveSuccess[] = _("SAVE COMPLETE");
static const u8 sNxSaveError[] = _("SAVE FAILED");
static const u8 sNxSaveErrorInfo[] = _("NO SAVE CONFIRMATION");
static const u8 sNxSaveCancel[] = _("CANCEL");
static const u8 sNxSaveWrite[] = _("SAVE");
static const u8 sNxSaveReplace[] = _("REPLACE");
static const u8 sNxSaveDone[] = _("DONE");
static const u8 sNxSaveHelp[] = _("A CONFIRM  B BACK");
static const u8 sNxSaveFinishHelp[] = _("A OR B CLOSE");
// More conservative than vanilla when another player's save exists:
// always require explicit confirmation even with SKIP_SAVE_CONFIRMATION.
static bool8 NexusSaveNeedsOverwrite(u16 status, bool8 different)
{
    return FieldSaveNeedsOverwrite(status, different, TRUE);
}
static bool8 NexusSaveCanWrite(void)
{
    return sNexusSaveState==NX_SAVE_SYNC && MvNormal() && !gMain.inBattle
        && MvSystemAvailable(0) && gSaveFileStatus==sNexusSaveOriginalStatus
        && gDifferentSaveFile==sNexusSaveOriginalDifferent;
}
static bool8 NexusSaveDraw(void)
{
    bool8 ok;
    MvGlassClose();sMvDexPortrait=FALSE;
    sNexusPageTiles=AllocUnchecked(MV_TILE_BYTES);
    if(!sNexusPageTiles)return FALSE;
    sNexusPageCount=sNexusPageBase=gNexusSaveTileCount;sNexusPageOverflow=FALSE;
    DecompressDataWithHeaderWram((const u32 *)gNexusSaveTilesLz,sNexusPageTiles);
    MvCopy16(gNexusSaveMap,sMvMap,sizeof(sMvMap));
    NexusPageSection(88,55,sNxSaveLocation,8);
    NexusPageTextRole(88,66,sMvHud.location,25,TRUE);
    switch(sNexusSaveState)
    {
    case NX_SAVE_CONFIRM:
    case NX_SAVE_OVERWRITE:
        NexusPageTextRole(52,89,sNexusSaveState==NX_SAVE_CONFIRM?sNxSaveConfirm:sNxSaveOverwrite,32,TRUE);
        if(sNexusSaveState==NX_SAVE_OVERWRITE)NexusPageSection(52,99,sNexusSaveOriginalDifferent?sNxSaveOtherFile:sNxSaveExisting,32);
        NexusPageTextRole(68,124,sNxSaveCancel,6,TRUE);
        NexusPageTextRole(144,124,sNexusSaveState==NX_SAVE_CONFIRM?sNxSaveWrite:sNxSaveReplace,8,TRUE);
        NexusSelectTiles(sNexusSaveCursor?16:6,15,sNexusSaveCursor?23:13,16);
        NexusPageTextRole(49,140,sNxSaveHelp,34,TRUE);
        break;
    case NX_SAVE_SYNC:
        NexusPageSection(52,89,sNxSaveSync,32);NexusPageTextRole(52,99,sNxSaveWait,32,TRUE);
        // Indeterminate pulse, not a fabricated percentage of flash written.
        {u8 x,y;for(y=124;y<130;y++)for(x=52;x<108;x++)NexusPagePixel(x,y,(x/7)%2?3:4);}
        NexusSelectTiles(6,15,13,16);break;
    case NX_SAVE_SUCCESS:
    case NX_SAVE_ERROR:
        NexusPageTextRole(52,89,sNexusSaveState==NX_SAVE_SUCCESS?sNxSaveSuccess:sNxSaveError,32,TRUE);
        if(sNexusSaveState==NX_SAVE_ERROR)NexusPageSection(52,99,sNxSaveErrorInfo,32);
        NexusPageTextRole(148,124,sNxSaveDone,4,TRUE);NexusSelectTiles(16,15,23,16);
        NexusPageTextRole(49,140,sNxSaveFinishHelp,34,TRUE);break;
    }
    if(sNexusPageOverflow){FREE_AND_SET_NULL(sNexusPageTiles);return FALSE;}
    MvCopy16(sNexusPageTiles,(void *)BG_CHAR_ADDR(2),sNexusPageCount*32);
    NexusLoadOverlayPalette();NexusSelectionPalette(sMvNexusLogoTick);MvDrawMap();
    ok=MvPanelGlassOpen(&sNexusPageTiles[0][0],sNexusPageCount);
    FREE_AND_SET_NULL(sNexusPageTiles);return ok;
}
static void NexusSaveOpen(void)
{
    sNexusSavePage=TRUE;sNexusSaveState=NX_SAVE_CONFIRM;sNexusSaveCursor=0;sNexusSaveTicks=0;
    sNexusSaveOriginalStatus=gSaveFileStatus;sNexusSaveOriginalDifferent=gDifferentSaveFile;
    sMvNexusLogoTick=0;
    if(!NexusSaveDraw())MvSystemFallback();
}
static void NexusSaveReturn(void)
{
    sNexusSavePage=FALSE;MvSystemOpen();
}
static bool8 NexusSaveInput(void)
{
    bool8 changed=FALSE;
    MvGlassApply();sMvNexusLogoTick=(sMvNexusLogoTick+(NexusReducedMotion()?0:1))%128;NexusSelectionPalette(sMvNexusLogoTick);
    if((sMvNexusLogoTick&7)==0) NexusRenderLogo(MV_PARTY_LOGO_FIRST,gNexusDriveLogoFrames[sMvNexusLogoTick/8]);
    if(sNexusSaveState==NX_SAVE_SYNC)
    {
        // Give the sync warning time to reach the display before a synchronous flash operation.
        if(++sNexusSaveTicks>=24)
        {
            u8 result=SAVE_STATUS_ERROR;
            MainCallback before=gMain.callback2;
            if(NexusSaveCanWrite())
            {
                SaveMapView();
                result=CommitFieldSave();
            }
            // TrySavingData schedules the original damaged-flash recovery screen.
            // Release our resources before it takes ownership; do not override it.
            if(gMain.callback2!=before){MvClose();NexusRenderReleaseToNative();return TRUE;}
            sNexusSaveState=result==SAVE_STATUS_OK?NX_SAVE_SUCCESS:NX_SAVE_ERROR;
            sNexusSaveTicks=0;
            PlaySE(result==SAVE_STATUS_OK?SE_SAVE:SE_BOO);changed=TRUE;
        }
    }
    else if(sNexusSaveState==NX_SAVE_SUCCESS||sNexusSaveState==NX_SAVE_ERROR)
    {
        if(sNexusSaveTicks<60)sNexusSaveTicks++;
        if(sNexusSaveTicks>=60 && JOY_NEW(A_BUTTON|B_BUTTON|START_BUTTON))
        {MvClose();ScriptUnfreezeObjectEvents();UnlockPlayerFieldControls();SoftResetInBattlePyramid();return TRUE;}
    }
    else
    {
        if(JOY_NEW(B_BUTTON|START_BUTTON)){NexusSaveReturn();return FALSE;}
        if(JOY_NEW(DPAD_LEFT|DPAD_RIGHT|DPAD_UP|DPAD_DOWN)){sNexusSaveCursor^=1;changed=TRUE;PlaySE(SE_SELECT);}
        if(JOY_NEW(A_BUTTON))
        {
            if(!sNexusSaveCursor){NexusSaveReturn();return FALSE;}
            if(sNexusSaveState==NX_SAVE_CONFIRM && NexusSaveNeedsOverwrite(sNexusSaveOriginalStatus,sNexusSaveOriginalDifferent))
            {sNexusSaveState=NX_SAVE_OVERWRITE;sNexusSaveCursor=0;}
            else {sNexusSaveState=NX_SAVE_SYNC;sNexusSaveTicks=0;}
            changed=TRUE;PlaySE(SE_SELECT);
        }
    }
    if(changed&&!NexusSaveDraw())MvSystemFallback();
    return FALSE;
}
