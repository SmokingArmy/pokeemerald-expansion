// Field overlay: read-only mission ledger until story scripts provide records.
EWRAM_DATA static u8 sNexusMissionCategory=0;
EWRAM_DATA static u16 sNexusMissionCursor=0;
EWRAM_DATA static bool8 sNexusMissionDetail=FALSE;
static const u8 sMissionEmpty[] = _("NO ACTIVE MISSIONS");
static const u8 sMissionNoneDone[] = _("NO COMPLETED MISSIONS");
static const u8 sMissionAwait[] = _("AWAITING MISSION DATA");
static const u8 sMissionControls[] = _("L R CATEGORY  A VIEW  B BACK");
static const u8 sMissionEmptyControls[] = _("L R CATEGORY  B BACK");
static const u8 sMissionDetailControls[] = _("B LIST");
static const u8 sMissionTrackControls[] = _("A TRACK  B LIST");
static const u8 sMissionUntrackControls[] = _("A UNTRACK  B LIST");
static const u8 sMissionTracked[] = _("TRACK");
static const u8 sMissionActive[] = _("ACTIVE");
static const u8 sMissionDone[] = _("DONE");
static const u8 sMissionObjective[] = _("OBJECTIVE");
static const u8 sMissionReward[] = _("REWARD");
static const u8 sMissionProgress[] = _("PROGRESS");
static const u8 sMissionPlace[] = _("WHERE");
static const u8 sMissionGiver[] = _("FROM");
static const u8 sMissionOf[] = _("OF");
static void NexusMissionEmptyArt(void)
{
    u8 x,y;
    // Native one-pixel geometric document glyph, not a rasterized illustration.
    for(y=72;y<100;y++)for(x=106;x<134;x++)
    {
        int dx=(int)x-120,dy=(int)y-86;
        if(dx*dx+dy*dy>=144 && dx*dx+dy*dy<=180)NexusPagePixel(x,y,5);
        if(x>=114&&x<=126&&y>=76&&y<=95)
        {
            if(x==114||x==126||y==76||y==95)NexusPagePixel(x,y,4);
            else if((y==82||y==86||y==90)&&x<124)NexusPagePixel(x,y,3);
        }
    }
}
static bool8 NexusMissionDraw(void)
{
    u16 count=NexusMissionCount(sNexusMissionCategory),first,i;
    const struct NexusMission *m;
    bool8 ok;
    MvGlassClose();sMvDexPortrait=FALSE;
    sNexusPageTiles=AllocUnchecked(MV_TILE_BYTES);
    if(!sNexusPageTiles)return FALSE;
    sNexusPageCount=sNexusPageBase=gNexusMissionTileCount;sNexusPageOverflow=FALSE;
    DecompressDataWithHeaderWram((const u32 *)gNexusMissionTilesLz,sNexusPageTiles);
    MvCopy16(gNexusMissionMap,sMvMap,sizeof(sMvMap));
    NexusSelectTiles(6+sNexusMissionCategory*5,5,sNexusMissionCategory==3?23:9+sNexusMissionCategory*5,6);
    if(!count)
    {
        sNexusMissionCursor=0;sNexusMissionDetail=FALSE;
        NexusMissionEmptyArt();
        NexusPageTextRole(sNexusMissionCategory==NX_MISSION_COMPLETE?78:86,105,sNexusMissionCategory==NX_MISSION_COMPLETE?sMissionNoneDone:sMissionEmpty,22,TRUE);
        NexusPageSection(78,116,sMissionAwait,21);
        NexusPageTextRole(49,139,sMissionEmptyControls,34,TRUE);
    }
    else
    {
        if(sNexusMissionCursor>=count)sNexusMissionCursor=count-1;
        m=NexusMissionAt(sNexusMissionCategory,sNexusMissionCursor);
        if(sNexusMissionDetail && m)
        {
            NexusPageTextRole(52,68,m->title,24,TRUE);
            NexusPageTextRole(52,77,m->description,33,TRUE);
            NexusPageSection(52,86,sMissionObjective,9);NexusPageTextRole(52,93,m->objective,33,TRUE);
            if(m->target){NexusPageNumber(116,86,NexusMissionProgress(m),5);NexusPageSection(140,86,sMissionOf,2);NexusPageNumber(152,86,m->target,5);}
            NexusPageSection(52,103,sMissionPlace,5);NexusPageTextRole(80,102,m->place,25,TRUE);
            NexusPageSection(52,112,sMissionGiver,4);NexusPageTextRole(80,111,m->giver,25,TRUE);
            NexusPageSection(52,120,sMissionReward,6);NexusPageTextRole(52,127,m->reward,33,TRUE);
            NexusPageTextRole(49,139,NexusMissionCanTrack()&&NexusMissionState(m)==NX_MISSION_ACTIVE?(NexusMissionTracked()==m->id?sMissionUntrackControls:sMissionTrackControls):sMissionDetailControls,34,TRUE);
        }
        else
        {
            first=sNexusMissionCursor/3*3;
            for(i=0;i<3&&first+i<count;i++)
            {
                u8 y=68+i*20,x;
                m=NexusMissionAt(sNexusMissionCategory,first+i);
                if(!m)break;
                NexusPageTextRole(52,y,m->title,24,TRUE);
                NexusPageSection(52,y+8,NexusMissionState(m)==NX_MISSION_DONE?sMissionDone:NexusMissionTracked()==m->id?sMissionTracked:sMissionActive,6);
                if(m->target){NexusPageNumber(90,y+8,NexusMissionProgress(m),5);NexusPageSection(114,y+8,sMissionOf,2);NexusPageNumber(126,y+8,m->target,5);}
                if(first+i==sNexusMissionCursor)
                {
                    for(x=49;x<191;x++)NexusPagePixel(x,y-2,4);
                    NexusSelectTiles(6,(y-2)/8,23,(y+13)/8);
                }
            }
            NexusPageTextRole(49,139,sMissionControls,34,TRUE);
        }
    }
    if(sNexusPageOverflow){FREE_AND_SET_NULL(sNexusPageTiles);return FALSE;}
    MvCopy16(sNexusPageTiles,(void *)BG_CHAR_ADDR(2),sNexusPageCount*32);
    NexusLoadOverlayPalette();NexusSelectionPalette(sMvNexusLogoTick);MvDrawMap();
    ok=MvPanelGlassOpen(&sNexusPageTiles[0][0],sNexusPageCount);
    FREE_AND_SET_NULL(sNexusPageTiles);return ok;
}
static void NexusMissionOpen(void)
{
    u8 i;
    sMvMissionPage=TRUE;sNexusMissionCategory=0;sNexusMissionCursor=0;sNexusMissionDetail=FALSE;sMvNexusLogoTick=0;
    for(i=0;i<MV_ICON_COUNT;i++)if(sMvIconSprites[i]<MAX_SPRITES)gSprites[sMvIconSprites[i]].invisible=TRUE;
    for(i=0;i<8;i++)if(sMvHudSprites[i]<MAX_SPRITES)gSprites[sMvHudSprites[i]].invisible=TRUE;
    if(!NexusMissionDraw())MvSystemFallback();
}
static bool8 NexusMissionInput(void)
{
    bool8 changed=FALSE;
    u16 count=NexusMissionCount(sNexusMissionCategory);
    MvGlassApply();sMvNexusLogoTick=(sMvNexusLogoTick+(NexusReducedMotion()?0:1))%128;
    NexusSelectionPalette(sMvNexusLogoTick);
    if((sMvNexusLogoTick&7)==0)NexusRenderLogo(MV_PARTY_LOGO_FIRST,gNexusDriveLogoFrames[sMvNexusLogoTick/8]);
    if(JOY_NEW(START_BUTTON)||(!sNexusMissionDetail&&JOY_NEW(B_BUTTON)))
    {sMvMissionPage=FALSE;MvSystemReturn();if(sMvActive&&JOY_NEW(START_BUTTON))sMvClosing=TRUE;return FALSE;}
    if(sNexusMissionDetail)
    {
        if(JOY_NEW(B_BUTTON)){sNexusMissionDetail=FALSE;changed=TRUE;}
        else if(JOY_NEW(A_BUTTON)&&MvNormal()&&!gMain.inBattle)changed=NexusMissionTrack(NexusMissionAt(sNexusMissionCategory,sNexusMissionCursor));
    }
    else if(JOY_NEW(L_BUTTON|R_BUTTON))
    {sNexusMissionCategory=(sNexusMissionCategory+(JOY_NEW(L_BUTTON)?NX_MISSION_CATEGORY_COUNT-1:1))%NX_MISSION_CATEGORY_COUNT;sNexusMissionCursor=0;changed=TRUE;}
    else if(count)
    {
        if(JOY_NEW(DPAD_UP)){sNexusMissionCursor=sNexusMissionCursor?sNexusMissionCursor-1:count-1;changed=TRUE;}
        else if(JOY_NEW(DPAD_DOWN)){sNexusMissionCursor=(sNexusMissionCursor+1)%count;changed=TRUE;}
        else if(JOY_NEW(A_BUTTON)){sNexusMissionDetail=TRUE;changed=TRUE;}
    }
    if(changed){PlaySE(SE_SELECT);if(!NexusMissionDraw())MvSystemFallback();}
    return FALSE;
}
