// Display settings is an application under System / Game Options.
static const u8 sNdDefault[] = _("ORIGINAL");
static const u8 sNdCyan[] = _("CYAN");
static const u8 sNdPink[] = _("PINK");
static const u8 sNdPurple[] = _("PURPLE");
static const u8 sNdBlack[] = _("BLACK");
static const u8 sNdRed[] = _("RED");
static const u8 sNdGreen[] = _("GREEN");
static const u8 sNdGold[] = _("GOLD");
static const u8 sNdIce[] = _("ICE");
static const u8 sNdLow[] = _("38 PCT");
static const u8 sNdHalf[] = _("50 PCT");
static const u8 sNdMid[] = _("63 PCT");
static const u8 sNdHigh[] = _("81 PCT");
static const u8 sNdNormal[] = _("ADAPTIVE");
static const u8 sNdContrast[] = _("CONTRAST");
static const u8 sNdOn[] = _("ON");
static const u8 sNdOff[] = _("OFF");
static const u8 sNdFull[] = _("FULL");
static const u8 sNdReduced[] = _("REDUCED");
static const u8 sNdOpen[] = _("OPEN");
static const u8 sNdReset[] = _("RESET");
static const u8 *const sNdThemes[]={sNdCyan,sNdPink,sNdPurple,sNdBlack,sNdRed,sNdGreen,sNdGold,sNdIce};
static const u8 *const sNdCores[]={sNdDefault,sNdCyan,sNdPink,sNdPurple,sNdRed,sNdGreen,sNdGold,sNdIce};
static const u8 *const sNdGlass[]={sNdLow,sNdHalf,sNdMid,sNdHigh};
static bool8 NexusDisplayDraw(void)
{
    const u8 *values[]={sNdThemes[NexusThemeId()],sNdCores[NexusCoreId()],sNdGlass[NexusGlassId()],NexusHighContrast()?sNdContrast:sNdNormal,NexusLinkedGlow()?sNdOn:sNdOff,NexusReducedMotion()?sNdReduced:sNdFull,sNdOpen,sNdReset};
    u8 i,y,ok;
    MvGlassClose();
    sNexusPageTiles=AllocUnchecked(MV_TILE_BYTES);
    if(!sNexusPageTiles) return FALSE;
    sNexusPageCount=sNexusPageBase=gNexusDisplayTileCount;sNexusPageOverflow=FALSE;
    DecompressDataWithHeaderWram((const u32 *)gNexusDisplayTilesLz,sNexusPageTiles);
    MvCopy16(gNexusDisplayMap,sMvMap,sizeof(sMvMap));
    for(i=0;i<8;i++)
    {
        y=40+i*12;
        NexusPageTextRole(146,y,values[i],10,i!=sNexusDisplayCursor);
        if(i==sNexusDisplayCursor)
        {
            NexusSelectTiles(6,y/8,23,(y+5)/8);
            NexusPagePixel(50,y,1);NexusPagePixel(51,y+1,1);NexusPagePixel(52,y+2,1);NexusPagePixel(51,y+3,3);NexusPagePixel(50,y+4,3);
        }
    }
    if(sNexusPageOverflow) {FREE_AND_SET_NULL(sNexusPageTiles);return FALSE;}
    MvCopy16(sNexusPageTiles,(void *)BG_CHAR_ADDR(2),sNexusPageCount*32);
    NexusLoadOverlayPalette();
    NexusSelectionPalette(sMvNexusLogoTick);
    MvDrawMap();ok=MvPanelGlassOpen(&sNexusPageTiles[0][0],sNexusPageCount);
    FREE_AND_SET_NULL(sNexusPageTiles);return ok;
}
static void NexusDisplayOpen(void)
{
    sNexusDisplayPage=TRUE;sNexusDisplayCursor=0;sMvNexusLogoTick=0;
    if(!NexusDisplayDraw()) MvSystemFallback();
}
static bool8 NexusDisplayInput(void)
{
    u8 shift=0,mask=7,value;bool8 changed=FALSE;
    MvGlassApply();
    if(!NexusReducedMotion()) sMvNexusLogoTick=(sMvNexusLogoTick+1)%128;
    NexusSelectionPalette(sMvNexusLogoTick);
    if((sMvNexusLogoTick&7)==0) NexusRenderLogo(MV_PARTY_LOGO_FIRST,gNexusDriveLogoFrames[sMvNexusLogoTick/8]);
    if(JOY_NEW(B_BUTTON|START_BUTTON))
    {
        sNexusDisplayPage=FALSE;
        if(JOY_NEW(START_BUTTON)) {MvSystemReturn();if(sMvActive)sMvClosing=TRUE;}
        else {MvSystemOpen();if(sMvActive){sMvSystemCursor=1;MvSystemDraw();}}
        return FALSE;
    }
    if(JOY_NEW(DPAD_UP|DPAD_DOWN)) {sNexusDisplayCursor=(sNexusDisplayCursor+(JOY_NEW(DPAD_UP)?7:1))%8;changed=TRUE;}
    else if(JOY_NEW(DPAD_LEFT|DPAD_RIGHT|A_BUTTON|L_BUTTON|R_BUTTON))
    {
        if(sNexusDisplayCursor==6)
        {
            if(!JOY_NEW(A_BUTTON)) return FALSE;
            NexusGameplayOptionsOpen();
            return FALSE;
        }
        if(sNexusDisplayCursor==7)
        {if(!JOY_NEW(A_BUTTON))return FALSE;sNexusDisplay=NEXUS_DISPLAY_DEFAULT;}
        else
        {
            switch(sNexusDisplayCursor)
            {
            case 0:shift=0;break;
            case 1:shift=3;break;
            case 2:shift=6;mask=3;break;
            default:shift=sNexusDisplayCursor+5;mask=1;break;
            }
            value=((sNexusDisplay>>shift)&mask);
            value=(value+(JOY_NEW(DPAD_LEFT|L_BUTTON)?mask:1))&mask;
            sNexusDisplay=(sNexusDisplay&~(mask<<shift))|(value<<shift);
        }
        NexusDisplayWrite();changed=TRUE;
    }
    if(changed){PlaySE(SE_SELECT);if(!NexusDisplayDraw())MvSystemFallback();}
    return FALSE;
}
