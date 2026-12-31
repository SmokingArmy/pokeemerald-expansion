// Dedicated Nexus Drive trainer ID and gameplay settings; no native asset edits.
enum { NX_UTIL_NONE, NX_UTIL_TRAINER, NX_UTIL_OPTIONS };
enum { NX_OPT_TEXT, NX_OPT_SCENE, NX_OPT_STYLE, NX_OPT_SOUND, NX_OPT_BUTTON, NX_OPT_FRAME, NX_OPT_APPLY, NX_OPT_COUNT };
EWRAM_DATA static u8 sNexusUtilityCursor=0;
enum { NX_TRAINER_ID, NX_TRAINER_PORTRAIT, NX_TRAINER_RECORDS };
EWRAM_DATA static u8 sNexusTrainerPage=NX_TRAINER_ID;
EWRAM_DATA static bool8 sNexusFramePreview=FALSE;
static const u8 sNxPortraitTitle[] = _("TRAINER IDENTIFICATION");
static const u8 sNxPortraitHelp[] = _("A RECORDS  B ID");
static const u8 sNxPortraitUnavailable[] = _("PORTRAIT UNAVAILABLE");
static const u8 sNxFrameTitle[] = _("TEXTBOX FRAME PREVIEW");
static const u8 sNxFrameHelp[] = _("LR CHANGE  A BACK");
static const u8 sNxFramePrompt[] = _("SELECT PREVIEW");
EWRAM_DATA static u8 sNexusGameOptions[NX_OPT_APPLY]={0};
static const u8 sNxTrainerId[] = _("ID");
static const u8 sNxTrainerFunds[] = _("FUNDS");
static const u8 sNxTrainerTime[] = _("TIME");
static const u8 sNxTrainerSeen[] = _("SEEN");
static const u8 sNxTrainerCaught[] = _("CAUGHT");
static const u8 sNxTrainerStars[] = _("STARS");
static const u8 sNxTrainerBattles[] = _("BATTLES");
static const u8 sNxTrainerTrades[] = _("TRADES");
static const u8 sNxTrainerFooter[] = _("A PORTRAIT SEL RECORDS B BACK");
static const u8 sNxTrainerLocked[] = _("LOCKED");
static const u8 sNxOptionFooter[] = _("B CANCEL");
static const u8 sNxOptionSlow[] = _("SLOW");
static const u8 sNxOptionMid[] = _("MID");
static const u8 sNxOptionFast[] = _("FAST");
static const u8 sNxOptionInstant[] = _("INSTANT");
static const u8 sNxOptionOn[] = _("ON");
static const u8 sNxOptionOff[] = _("OFF");
static const u8 sNxOptionShift[] = _("SHIFT");
static const u8 sNxOptionSet[] = _("SET");
static const u8 sNxOptionMono[] = _("MONO");
static const u8 sNxOptionStereo[] = _("STEREO");
static const u8 sNxOptionNormal[] = _("NORMAL");
static const u8 sNxOptionLR[] = _("LR");
static const u8 sNxOptionLA[] = _("L AS A");
static const u8 sNxOptionType[] = _("TYPE");
static const u8 *const sNxTextSpeeds[]={sNxOptionSlow,sNxOptionMid,sNxOptionFast,sNxOptionInstant};
static const u8 *const sNxButtonModes[]={sNxOptionNormal,sNxOptionLR,sNxOptionLA};
// Both frontends now use the native model in option_menu.c. Keep the
// Nexus-only transactional Apply/Cancel and its frame preview presentation.
STATIC_ASSERT((int)NX_OPT_TEXT == (int)GAME_OPT_TEXT && (int)NX_OPT_SCENE == (int)GAME_OPT_SCENE
    && (int)NX_OPT_STYLE == (int)GAME_OPT_STYLE && (int)NX_OPT_SOUND == (int)GAME_OPT_SOUND
    && (int)NX_OPT_BUTTON == (int)GAME_OPT_BUTTON && (int)NX_OPT_FRAME == (int)GAME_OPT_FRAME
    && (int)NX_OPT_APPLY == (int)GAME_OPT_COUNT, NexusOptionsOrder);
static bool8 NexusOptionsApply(void)
{
    if (!MvNormal() || gMain.inBattle) return FALSE;
    return GameOptions_Apply(sNexusGameOptions);
}
static void NexusTrainerBadgeRow(void)
{
    u8 i,x,y,j,region=IS_FRLG?1:0;
    ALIGNED(4) u16 pal[16];
    MvCopy16(gNexusTrainerBadgePal[region],pal,32);
    // Index 5 is unused in both verified badge atlases. Only transparent pixels
    // receive the chamber fill; all original nonzero badge colors stay intact.
    pal[5]=RGB(2,7,12);LoadPalette(pal,14*16,32);
    for(i=0;i<NUM_BADGES && i<8;i++)
    {
        if(!FlagGet(gBadgeFlags[i]))continue;
        if(sNexusPageCount+4>MV_TOTAL_TILES){sNexusPageOverflow=TRUE;return;}
        for(y=0;y<2;y++)for(x=0;x<2;x++)
        {
            MvCopy16(gNexusTrainerBadgeTiles[region]+i*128+(y*2+x)*32,sNexusPageTiles[sNexusPageCount],32);
            for(j=0;j<32;j++)
            {u8 *p=&sNexusPageTiles[sNexusPageCount][j];if(!(*p&15))*p|=5;if(!(*p&240))*p|=5<<4;}
            sMvMap[(13+y)*32+7+i*2+x]=0xE000|sNexusPageCount++;
        }
    }
    sMvDexPortrait=TRUE;
}
#define NX_PORTRAIT_BACK RGB(2,4,8)
static bool8 NexusTrainerPortrait(void)
{
    enum TrainerPicID id=IS_FRLG?(gSaveBlock2Ptr->playerGender==FEMALE?TRAINER_PIC_LEAF:TRAINER_PIC_RED)
        :(gSaveBlock2Ptr->playerGender==FEMALE?TRAINER_PIC_MAY:TRAINER_PIC_BRENDAN);
    const u32 *src=GetTrainerFrontPicData(id);
    const u16 *pal=GetTrainerFrontPicPalette(id);
    ALIGNED(4) u16 colors[16];
    u8 *pic,x,y;
    u16 i;
    // Accept only native 64x64 4bpp portraits, never scale or reinterpret other dimensions.
    if(!src || !pal || GetDecompressedDataSize(src)!=2048 || sNexusPageCount+64>MV_TOTAL_TILES)return FALSE;
    pic=AllocUnchecked(2048);if(!pic)return FALSE;
    DecompressDataWithHeaderWram(src,pic);
    // Transparent pixels would show the map through the panel. The darkest skin shade (12) joins
    // the next one (13), and its slot becomes the color of the panel.
    for(i=0;i<2048;i++)
    {
        u8 lo=pic[i]&15,hi=pic[i]>>4;
        lo=lo==0?12:lo==12?13:lo;hi=hi==0?12:hi==12?13:hi;
        pic[i]=lo|hi<<4;
    }
    // a thin frame behind the hero, like a card photo
    for(i=0;i<64;i++)
    {
        static const u8 sEdge[4]={0,63,0,63};
        for(x=0;x<4;x++)
        {
            u8 px=x<2?sEdge[x]:i,py=x<2?i:sEdge[x];
            u8 *p=&pic[((py/8)*8+px/8)*32+(py%8)*4+(px%8)/2];
            u8 shift=(px&1)*4;
            if(((*p>>shift)&15)==12)*p=(*p&~(15<<shift))|(10<<shift);
        }
    }
    MvCopy16(pal,colors,32);colors[12]=NX_PORTRAIT_BACK;
    LoadPalette(colors,14*16,32);
    for(y=0;y<8;y++)for(x=0;x<8;x++)
    {
        MvCopy16(pic+(y*8+x)*32,sNexusPageTiles[sNexusPageCount],32);
        sMvMap[(6+y)*32+7+x]=0xE000|sNexusPageCount++;
    }
    Free(pic);sMvDexPortrait=TRUE;return TRUE;
}
static bool8 NexusOptionFramePreview(void)
{
    const struct TilesPal *frame=GetWindowFrameTilesPal(sNexusGameOptions[NX_OPT_FRAME]);
    u8 x,y,i;u16 first=sNexusPageCount;
    if(!frame || !frame->tiles || !frame->pal || first+9>MV_TOTAL_TILES)return FALSE;
    LoadPalette(frame->pal,14*16,32);
    for(i=0;i<9;i++)MvCopy16(frame->tiles+i*32,sNexusPageTiles[sNexusPageCount++],32);
    // Native border tiles, tiled at 1x in a sample 80x32 window.
    for(y=0;y<4;y++)for(x=0;x<10;x++)
    {
        u8 row=y==0?0:y==3?2:1,col=x==0?0:x==9?2:1;
        sMvMap[(8+y)*32+10+x]=0xE000|(first+row*3+col);
    }
    sMvDexPortrait=TRUE;return TRUE;
}
// The records screen is another presentation of the native card snapshot.
// Use its capped statistics and Hall of Fame time, not a second data model.
static const u8 sNxRecordsTitle[] = _("TRAINER RECORDS");
static const u8 sNxRecordsHof[] = _("HALL OF FAME");
static const u8 sNxRecordsNoHof[] = _("NOT RECORDED");
static const u8 sNxRecordsWins[] = _("LINK WINS");
static const u8 sNxRecordsLosses[] = _("LINK LOSSES");
static const u8 sNxRecordsBlocks[] = _("LINK POKEBLOCKS");
static const u8 sNxRecordsContests[] = _("LINK CONTEST WINS");
static const u8 sNxRecordsBP[] = _("FRONTIER POINTS");
static const u8 sNxRecordsUnion[] = _("UNION ROOM");
static const u8 sNxRecordsBerry[] = _("BERRY CRUSH");
static const u8 sNxRecordsProfile[] = _("PROFILE");
static const u8 sNxRecordsHelp[] = _("A ID  SEL ID  B BACK");
static void NexusTrainerRecordRow(u8 y, const u8 *label, u32 value, u8 digits)
{
    NexusPageSection(52,y,label,24);
    NexusPageNumber(160,y,value,digits);
}
static void NexusTrainerRecords(const struct TrainerCard *card)
{
    u8 i, x, word[32], time[10];
    NexusPartyBlank(6,5,23,17,30);
    NexusPageSection(52,42,sNxRecordsTitle,34);
    for(x=52;x<187;x++)
    {NexusPagePixel(x,49,5);NexusPagePixel(x,115,5);}
    NexusPageSection(52,53,sNxRecordsHof,20);
    if(GetGameStat(GAME_STAT_ENTERED_HOF))
    {
        ConvertIntToDecimalStringN(time,card->hofDebutHours,STR_CONV_MODE_LEADING_ZEROS,3);
        time[3]=CHAR_COLON;
        ConvertIntToDecimalStringN(time+4,card->hofDebutMinutes,STR_CONV_MODE_LEADING_ZEROS,2);
        time[6]=CHAR_COLON;
        ConvertIntToDecimalStringN(time+7,card->hofDebutSeconds,STR_CONV_MODE_LEADING_ZEROS,2);
        NexusPageTextRole(148,53,time,9,TRUE);
    }
    else NexusPageTextRole(128,53,sNxRecordsNoHof,12,TRUE);
    NexusTrainerRecordRow(63,sNxRecordsWins,card->linkBattleWins,4);
    NexusTrainerRecordRow(72,sNxRecordsLosses,card->linkBattleLosses,4);
    NexusTrainerRecordRow(81,sNxTrainerTrades,card->pokemonTrades,5);
    if(IS_FRLG)
    {
        NexusTrainerRecordRow(90,sNxRecordsUnion,card->unionRoomNum,5);
        NexusTrainerRecordRow(99,sNxRecordsBerry,card->linkPoints.berryCrush,5);
    }
    else
    {
        NexusTrainerRecordRow(90,sNxRecordsBlocks,card->pokeblocksWithFriends,5);
        NexusTrainerRecordRow(99,sNxRecordsContests,card->contestsWithFriends,3);
        NexusTrainerRecordRow(108,sNxRecordsBP,card->frontierBP,5);
    }
    NexusPageSection(52,117,sNxRecordsProfile,16);
    for(i=0;i<TRAINER_CARD_PROFILE_LENGTH && i<4;i++)
    {
        CopyEasyChatWord(word,card->easyChatProfile[i]);
        NexusPageTextRole(52+(i%2)*68,123+(i/2)*7,word,13,TRUE);
    }
    NexusPageTextRole(49,137,sNxRecordsHelp,35,TRUE);
}
static bool8 NexusUtilityDraw(void)
{
    u8 i,y;bool8 ok;
    const u8 *values[NX_OPT_FRAME];
    MvGlassClose();sMvDexPortrait=FALSE;
    sNexusPageTiles=AllocUnchecked(MV_TILE_BYTES);
    if(!sNexusPageTiles)return FALSE;
    sNexusPageOverflow=FALSE;
    if(sNexusUtilityPage==NX_UTIL_TRAINER)
    {
        sNexusPageCount=sNexusPageBase=gNexusTrainerCount;
        DecompressDataWithHeaderWram((const u32 *)gNexusTrainerTilesLz,sNexusPageTiles);
        MvCopy16(gNexusTrainerMap,sMvMap,sizeof(sMvMap));
        struct TrainerCard card;
        TrainerCard_GenerateCardForPlayer(&card);
        if(sNexusTrainerPage==NX_TRAINER_RECORDS)
            NexusTrainerRecords(&card);
        else if(sNexusTrainerPage==NX_TRAINER_PORTRAIT)
        {
            NexusPartyBlank(6,5,23,17,30);
            NexusPageSection(50,41,sNxPortraitTitle,34);
            if(!NexusTrainerPortrait())NexusPageTextRole(51,70,sNxPortraitUnavailable,34,TRUE);
            NexusPageTextRole(124,59,card.playerName,PLAYER_NAME_LENGTH,TRUE);
            NexusPageSection(124,77,sNxTrainerId,2);
            {u8 id[6];ConvertIntToDecimalStringN(id,card.trainerId,STR_CONV_MODE_LEADING_ZEROS,5);NexusPageTextRole(124,87,id,5,TRUE);}
            NexusPageTextRole(49,143,sNxPortraitHelp,34,TRUE);
        }
        else {
        NexusPageTextRole(52,53,card.playerName,PLAYER_NAME_LENGTH,TRUE);
        NexusPageSection(52,61,sNxTrainerId,2);
        { u8 id[6]; ConvertIntToDecimalStringN(id,card.trainerId,STR_CONV_MODE_LEADING_ZEROS,5);NexusPageTextRole(76,61,id,5,TRUE); }
        NexusPageSection(52,69,sNxTrainerFunds,5);NexusPageNumber(76,69,card.money,MAX_MONEY_DIGITS);
        NexusPageSection(52,77,sNxTrainerTime,4);NexusPageNumber(76,77,card.playTimeHours,3);
        {u8 minute[3];static const u8 colon[] = _(":");ConvertIntToDecimalStringN(minute,card.playTimeMinutes,STR_CONV_MODE_LEADING_ZEROS,2);NexusPageTextRole(88,77,colon,1,TRUE);NexusPageTextRole(92,77,minute,2,TRUE);}
        if(card.hasPokedex)
        {
            NexusPageSection(148,53,sNxTrainerSeen,4);NexusPageNumber(148,61,IsNationalPokedexEnabled()?GetNationalPokedexCount(FLAG_GET_SEEN):GetRegionalPokedexCount(FLAG_GET_SEEN),4);
            NexusPageSection(148,69,sNxTrainerCaught,6);NexusPageNumber(148,77,card.caughtMonsCount,4);
        }
        else NexusPageTextRole(148,61,sNxTrainerLocked,6,TRUE);
        NexusPageSection(49,129,sNxTrainerStars,5);NexusPageNumber(72,129,card.stars,2);
        NexusPageSection(87,129,sNxTrainerTrades,6);NexusPageNumber(114,129,card.pokemonTrades,5);
        NexusPageSection(49,136,sNxTrainerBattles,7);NexusPageNumber(80,136,GetGameStat(GAME_STAT_TOTAL_BATTLES),10);
        NexusPageTextRole(49,143,sNxTrainerFooter,35,TRUE);
        NexusTrainerBadgeRow();
        }
    }
    else
    {
        sNexusPageCount=sNexusPageBase=gNexusOptionsCount;
        DecompressDataWithHeaderWram((const u32 *)gNexusOptionsTilesLz,sNexusPageTiles);
        MvCopy16(gNexusOptionsMap,sMvMap,sizeof(sMvMap));
        if(sNexusFramePreview)
        {
            NexusPartyBlank(6,5,23,17,30);
            NexusPageSection(50,45,sNxFrameTitle,34);
            NexusPageSection(50,56,sNxOptionType,4);NexusPageNumber(74,56,sNexusGameOptions[NX_OPT_FRAME]+1,2);
            if(!NexusOptionFramePreview())sNexusPageOverflow=TRUE;
            NexusPageTextRole(49,140,sNxFrameHelp,34,TRUE);
        }
        else {
        values[0]=sNxTextSpeeds[sNexusGameOptions[0]];values[1]=sNexusGameOptions[1]?sNxOptionOff:sNxOptionOn;
        values[2]=sNexusGameOptions[2]?sNxOptionSet:sNxOptionShift;values[3]=sNexusGameOptions[3]?sNxOptionStereo:sNxOptionMono;
        values[4]=sNxButtonModes[sNexusGameOptions[4]];
        for(i=0;i<NX_OPT_FRAME;i++)
        {
            u8 j,phase=sNexusGameOptions[i];
            NexusPageTextRole(132,45+i*16,values[i],10,TRUE);
            // Small switch/step indicator, independent of the readable value.
            for(j=0;j<12;j++)NexusPagePixel(177+j,48+i*16,5);
            for(j=0;j<3;j++)NexusPagePixel(177+min(9,phase*9/(gGameOptionCounts[i]-1))+j,48+i*16,1);
        }
        NexusPageSection(132,125,sNxOptionType,4);NexusPageNumber(152,125,sNexusGameOptions[NX_OPT_FRAME]+1,2);
        NexusPageTextRole(132,139,sNexusUtilityCursor==NX_OPT_FRAME?sNxFramePrompt:sNxOptionFooter,14,TRUE);
        y=40+sNexusUtilityCursor*16;
        NexusSelectTiles(6,y/8,23,min(18,(y+15)/8));
        }
    }
    if(sNexusPageOverflow){FREE_AND_SET_NULL(sNexusPageTiles);return FALSE;}
    MvCopy16(sNexusPageTiles,(void *)BG_CHAR_ADDR(2),sNexusPageCount*32);
    NexusLoadOverlayPalette();NexusSelectionPalette(sMvNexusLogoTick);MvDrawMap();
    ok=MvPanelGlassOpen(&sNexusPageTiles[0][0],sNexusPageCount);
    FREE_AND_SET_NULL(sNexusPageTiles);return ok;
}
static void NexusTrainerOpen(void)
{
    sNexusTrainerPage=NX_TRAINER_ID;sNexusUtilityPage=NX_UTIL_TRAINER;sMvNexusLogoTick=0;
    if(!NexusUtilityDraw())MvSystemFallback();
}
static void NexusGameplayOptionsOpen(void)
{
    GameOptions_Read(sNexusGameOptions);sNexusFramePreview=FALSE;sNexusUtilityPage=NX_UTIL_OPTIONS;sNexusUtilityCursor=0;
    sNexusDisplayPage=FALSE;sMvNexusLogoTick=0;
    if(!NexusUtilityDraw())MvSystemFallback();
}
static void NexusUtilityReturn(bool8 options)
{
    sNexusUtilityPage=NX_UTIL_NONE;sMvDexPortrait=FALSE;
    if(options){sNexusDisplayPage=TRUE;sNexusDisplayCursor=6;sMvNexusLogoTick=0;if(!NexusDisplayDraw())MvSystemFallback();}
    else {MvSystemOpen();if(sMvActive){sMvSystemCursor=2;MvSystemDraw();}}
}
static bool8 NexusUtilityInput(void)
{
    bool8 changed=FALSE,options=sNexusUtilityPage==NX_UTIL_OPTIONS;u8 i;
    MvGlassApply();sMvNexusLogoTick=(sMvNexusLogoTick+(NexusReducedMotion()?0:1))%128;NexusSelectionPalette(sMvNexusLogoTick);
    if((sMvNexusLogoTick&7)==0)NexusRenderLogo(MV_PARTY_LOGO_FIRST,gNexusDriveLogoFrames[sMvNexusLogoTick/8]);
    if(options && sNexusFramePreview)
    {
        if(JOY_NEW(A_BUTTON|B_BUTTON)){sNexusFramePreview=FALSE;changed=TRUE;}
        else if(JOY_NEW(DPAD_LEFT|DPAD_RIGHT|L_BUTTON|R_BUTTON))
        {sNexusGameOptions[NX_OPT_FRAME]=GameOptions_Cycle(sNexusGameOptions[NX_OPT_FRAME],WINDOW_FRAMES_COUNT,JOY_NEW(DPAD_LEFT|L_BUTTON)!=0);changed=TRUE;}
        if(changed){PlaySE(SE_SELECT);if(!NexusUtilityDraw())MvSystemFallback();}return FALSE;
    }
    if(!options)
    {
        if(JOY_NEW(START_BUTTON)) {NexusUtilityReturn(FALSE);return FALSE;}
        if(JOY_NEW(B_BUTTON))
        {
            if(sNexusTrainerPage==NX_TRAINER_ID){NexusUtilityReturn(FALSE);return FALSE;}
            sNexusTrainerPage=NX_TRAINER_ID;changed=TRUE;
        }
        else if(JOY_NEW(SELECT_BUTTON))
        {sNexusTrainerPage=sNexusTrainerPage==NX_TRAINER_RECORDS?NX_TRAINER_ID:NX_TRAINER_RECORDS;changed=TRUE;}
        else if(JOY_NEW(A_BUTTON))
        {sNexusTrainerPage=(sNexusTrainerPage+1)%3;changed=TRUE;}
        if(changed){PlaySE(SE_SELECT);if(!NexusUtilityDraw())MvSystemFallback();}
        return FALSE;
    }
    if(JOY_NEW(B_BUTTON|START_BUTTON)){NexusUtilityReturn(TRUE);return FALSE;}
    if(sNexusUtilityCursor==NX_OPT_FRAME && JOY_NEW(SELECT_BUTTON)){sNexusFramePreview=TRUE;changed=TRUE;}
    else if(JOY_NEW(DPAD_UP|DPAD_DOWN)){sNexusUtilityCursor=(sNexusUtilityCursor+(JOY_NEW(DPAD_UP)?NX_OPT_COUNT-1:1))%NX_OPT_COUNT;changed=TRUE;}
    else if(sNexusUtilityCursor<NX_OPT_APPLY && JOY_NEW(DPAD_LEFT|DPAD_RIGHT|A_BUTTON))
    {i=sNexusUtilityCursor;sNexusGameOptions[i]=GameOptions_Cycle(sNexusGameOptions[i],gGameOptionCounts[i],JOY_NEW(DPAD_LEFT)!=0);changed=TRUE;}
    else if(sNexusUtilityCursor==NX_OPT_APPLY && JOY_NEW(A_BUTTON))
    {if(NexusOptionsApply()){PlaySE(SE_SELECT);NexusUtilityReturn(TRUE);}return FALSE;}
    if(changed){PlaySE(SE_SELECT);if(!NexusUtilityDraw())MvSystemFallback();}return FALSE;
}
