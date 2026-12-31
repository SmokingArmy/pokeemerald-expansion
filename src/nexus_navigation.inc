// Dedicated current-region map: native geography and engine map-section lookup.
// START on a town the player knows leads there (nexus_travel.c); asked once before leaving.
#define NEXUS_NAV_W 28
#define NEXUS_NAV_H 15
EWRAM_DATA static u8 sNexusNavRegion=0,sNexusNavX=0,sNexusNavY=0;
EWRAM_DATA static u8 sNexusNavPlayerRegion=0,sNexusNavPlayerX=0,sNexusNavPlayerY=0;
EWRAM_DATA static bool8 sNexusNavPositionValid=FALSE;
static const u8 sNexusNavHoenn[] = _("HOME WORLD");
static const u8 sNexusNavKanto[] = _("STAR CHART");
static const u8 sNexusNavSevii123[] = _("SEVII 1 2 3");
static const u8 sNexusNavSevii45[] = _("SEVII 4 5");
static const u8 sNexusNavSevii67[] = _("SEVII 6 7");
static const u8 *const sNexusNavRegions[]={sNexusNavHoenn,sNexusNavKanto,sNexusNavSevii123,sNexusNavSevii45,sNexusNavSevii67};
static const u8 sNexusNavUnknown[] = _("NO MAP RECORD");
static const u8 sNexusNavControls[] = _("LR PAGE A ZOOM L+A HOME SEL MAP");
static const u8 sNexusNavZoomLabel[] = _("B BACK");
static const u8 sNexusNavOverviewLabel[] = _("B BACK");
static const u8 sNexusNavTravel[] = _("START GO HERE  A ZOOM  LR PAGE");
static const u8 sNexusNavAskControls[] = _("A YES  B NO");
static const u8 sNexusNavAskLead[] = _("GO TO ");
extern const u8 EventScript_NexusTravel[];
EWRAM_DATA static bool8 sNexusNavAsk=FALSE;
EWRAM_DATA static bool8 sNexusNavZoom=FALSE;
EWRAM_DATA static u8 sNexusNavRadarColumn=0; // Reset to 0xFF in NexusNavDraw.
EWRAM_DATA static u8 sNexusNavOriginX=0,sNexusNavOriginY=0;
static bool8 NexusNavCycleRegion(bool8 backward)
{
    u8 step,region=sNexusNavRegion;
    for(step=1;step<ARRAY_COUNT(sNexusNavRegions);step++)
    {
        region=(region+(backward?ARRAY_COUNT(sNexusNavRegions)-1:1))%ARRAY_COUNT(sNexusNavRegions);
        if(MultiverseHud_CanBrowseRegion(region))
        {
            sNexusNavRegion=region;
            // Another page starts on Evermere, or on the home world among the stars
            sNexusNavX=region==sNexusNavPlayerRegion && sNexusNavPositionValid?sNexusNavPlayerX:region==REGION_MAP_KANTO?3:12;
            sNexusNavY=region==sNexusNavPlayerRegion && sNexusNavPositionValid?sNexusNavPlayerY:region==REGION_MAP_KANTO?10:9;
            return TRUE;
        }
    }
    return FALSE;
}
// Native 8x8 map cell detail viewport, centered on the cursor and clamped at edges.
static u8 NexusNavOrigin(u8 cursor,u8 cells,u8 viewport)
{
    if(cursor>=cells)cursor=cells-1;
    if(cursor<viewport/2)return 0;
    return min(cursor-viewport/2,cells-viewport);
}
static bool8 NexusNavScreenCell(u8 x,u8 y,u8 *px,u8 *py,u8 *size)
{
    if(x>=NEXUS_NAV_W || y>=NEXUS_NAV_H)return FALSE;
    if(sNexusNavZoom)
    {
        if(x<sNexusNavOriginX || x>=sNexusNavOriginX+18 || y<sNexusNavOriginY || y>=sNexusNavOriginY+9)return FALSE;
        *px=48+(x-sNexusNavOriginX)*8;*py=48+(y-sNexusNavOriginY)*8;*size=8;
    }
    else {*px=50+x*5;*py=48+y*5;*size=5;}
    return TRUE;
}
static bool8 NexusNavZoomLayout(void)
{
    u8 x,y;
    sNexusNavOriginX=NexusNavOrigin(sNexusNavX,NEXUS_NAV_W,18);
    sNexusNavOriginY=NexusNavOrigin(sNexusNavY,NEXUS_NAV_H,9);
    sNexusPageCount=gNexusNavZoomShellCount;
    if(sNexusPageCount+18*9>MV_TOTAL_TILES)return FALSE;
    MvCopy16(gNexusNavZoomShellTiles,sNexusPageTiles,sNexusPageCount*32);
    MvCopy16(gNexusNavZoomShellMap,sMvMap,sizeof(sMvMap));
    for(y=0;y<9;y++)for(x=0;x<18;x++)
    {
        u8 tile=gNexusNavZoomCells[sNexusNavRegion][(sNexusNavOriginY+y)*NEXUS_NAV_W+sNexusNavOriginX+x];
        MvCopy16(gNexusNavZoomTiles[sNexusNavRegion]+tile*32,sNexusPageTiles[sNexusPageCount],32);
        sMvMap[(6+y)*32+6+x]=0xD000|sNexusPageCount++;
    }
    // Viewport tiles are unique; the copy-on-write layer may mutate them directly.
    sNexusPageBase=gNexusNavZoomShellCount;
    return TRUE;
}
static void NexusNavMarker(u8 x,u8 y,bool8 selected)
{
    u8 i,px,py,size,mid;
    if(!NexusNavScreenCell(x,y,&px,&py,&size))return;
    mid=size/2;
    if(selected)
    {
        // Broken corners preserve the map and the player marker at the center.
        for(i=0;i<size;i++)if(i<2 || i>=size-2)
        {NexusPagePixel(px+i,py,4);NexusPagePixel(px+i,py+size-1,4);NexusPagePixel(px,py+i,4);NexusPagePixel(px+size-1,py+i,4);}
        NexusSelectTiles(px/8,py/8,(px+size-1)/8,(py+size-1)/8);
    }
    else
    {
        for(i=mid-1;i<=mid+1;i++){NexusPagePixel(px+mid,py+i,15);NexusPagePixel(px+i,py+mid,15);}
    }
}
// Radar travels in tile-aligned bands. Palette-only; never edits native map art,
// text, glass mask, logo or bank-15 cursor. No additional sprites or tiles.
static void NexusNavRadarPalette(void)
{
    ALIGNED(4) u16 colors[16];
    const u8 inks[]={2,5,6,11,12};
    u8 i;
    MvCopy16(gMultiverseMenuFramePalette,colors,32);NexusOverlayPalette(colors);
    for(i=0;i<ARRAY_COUNT(inks);i++)
    {
        u16 c=colors[inks[i]];
        colors[inks[i]]=RGB((c&31)+(31-(c&31))/4,((c>>5)&31)+(31-((c>>5)&31))/4,((c>>10)&31)+(31-((c>>10)&31))/4);
    }
    LoadPalette(colors,14*16,32);
}
static bool8 NexusNavRadarStep(u8 column)
{
    u8 y;u16 *entry;
    if(column>=18 && column!=0xFF)return FALSE;
    if(column==sNexusNavRadarColumn)return FALSE;
    for(y=6;y<15;y++)
    {
        if(sNexusNavRadarColumn<18)
        {
            entry=&sMvMap[y*32+6+sNexusNavRadarColumn];
            if((*entry&0xF000)==0xE000)*entry=(*entry&0x0FFF)|0xD000;
        }
        if(column<18)
        {
            entry=&sMvMap[y*32+6+column];
            if((*entry&0xF000)==0xD000)*entry=(*entry&0x0FFF)|0xE000;
        }
    }
    sNexusNavRadarColumn=column;
    return TRUE;
}
// A navigation cursor may share an 8x8 tile with geography. Only its
// dedicated color changes during animation; all other indices remain identical.
static void NexusNavSelectionPalette(u8 tick)
{
    ALIGNED(4) u16 colors[16];
    u8 p=(tick>>1)&31,phase=p<16?p:31-p;
    if(NexusReducedMotion())phase=8;
    MvCopy16(gMultiverseMenuFramePalette,colors,32);
    NexusOverlayPalette(colors);
    colors[4]=NexusTint(RGB(0,22+phase/2,31),NexusThemeId());
    LoadPalette(colors,15*16,32);
}
static bool8 NexusNavCanTravel(void)
{
    return sNexusNavRegion==REGION_MAP_HOENN && NexusTravel_CanLeave()
        && NexusTravel_CanGoTo(MultiverseHud_GetMapSection(sNexusNavRegion,sNexusNavX,sNexusNavY));
}
static bool8 NexusNavDraw(void)
{
    mapsec_u16_t section;
    u8 name[64]; bool8 ok;
    if(sNexusNavRegion>=ARRAY_COUNT(sNexusNavRegions))return FALSE;
    MvGlassClose();
    sNexusPageTiles=AllocUnchecked(MV_TILE_BYTES);
    if(!sNexusPageTiles)return FALSE;
    sNexusPageOverflow=FALSE;sNexusNavRadarColumn=0xFF;
    if(sNexusNavZoom)
    {
        if(!NexusNavZoomLayout()){FREE_AND_SET_NULL(sNexusPageTiles);return FALSE;}
    }
    else
    {
        sNexusPageCount=sNexusPageBase=gNexusNavCounts[sNexusNavRegion];
        MvCopy16(gNexusNavTiles[sNexusNavRegion],sNexusPageTiles,sNexusPageBase*32);
        MvCopy16(gNexusNavMaps[sNexusNavRegion],sMvMap,sizeof(sMvMap));
    }
    NexusPageSection(48,37,sNexusNavRegions[sNexusNavRegion],14);
    NexusPageTextRole(152,37,sNexusNavZoom?sNexusNavZoomLabel:sNexusNavOverviewLabel,10,TRUE);
    if(sNexusNavPositionValid && sNexusNavRegion==sNexusNavPlayerRegion)NexusNavMarker(sNexusNavPlayerX,sNexusNavPlayerY,FALSE);
    NexusNavMarker(sNexusNavX,sNexusNavY,TRUE);
    section=MultiverseHud_GetMapSection(sNexusNavRegion,sNexusNavX,sNexusNavY);
    if(NexusKnownMapSection(section) && MultiverseHud_MapSectionVisible(section))GetMapNameGeneric(name,section);
    else StringCopy(name,sNexusNavUnknown);
    if(sNexusNavAsk)
    {
        u8 ask[64];
        StringCopy(ask,sNexusNavAskLead);StringAppend(ask,name);ask[StringLength(ask)+1]=EOS;ask[StringLength(ask)]=CHAR_QUESTION_MARK;
        NexusPageTextRole(48,126,ask,34,TRUE);
    }
    else NexusPageTextRole(48,126,name,34,TRUE);
    NexusPageTextRole(48,139,sNexusNavAsk?sNexusNavAskControls:NexusNavCanTravel()?sNexusNavTravel:sNexusNavControls,35,TRUE);
    if(sNexusPageOverflow){FREE_AND_SET_NULL(sNexusPageTiles);return FALSE;}
    MvCopy16(sNexusPageTiles,(void *)BG_CHAR_ADDR(2),sNexusPageCount*32);
    NexusLoadOverlayPalette();NexusNavSelectionPalette(sMvNexusLogoTick);NexusNavRadarPalette();MvDrawMap();
    ok=MvPanelGlassOpen(&sNexusPageTiles[0][0],sNexusPageCount);
    FREE_AND_SET_NULL(sNexusPageTiles);
    return ok;
}
static void NexusNavOpen(void)
{
    u8 i;
    sNexusNavAsk=FALSE;
    sMvNavPage=TRUE;sMvNexusLogoTick=0;sNexusNavZoom=FALSE;
    sNexusNavPositionValid=MultiverseHud_GetMapPosition(&sNexusNavPlayerRegion,&sNexusNavPlayerX,&sNexusNavPlayerY);
    sNexusNavRegion=sNexusNavPlayerRegion;
    if(sNexusNavRegion>=ARRAY_COUNT(sNexusNavRegions))
    {
        sNexusNavPositionValid=FALSE;
        for(i=0;i<ARRAY_COUNT(sNexusNavRegions);i++)if(MultiverseHud_CanBrowseRegion(i))break;
        if(i>=ARRAY_COUNT(sNexusNavRegions))
        {sMvNavPage=FALSE;PlaySE(SE_FAILURE);return;}
        sNexusNavRegion=i;
    }
    if(sNexusNavPlayerX>=NEXUS_NAV_W || sNexusNavPlayerY>=NEXUS_NAV_H)sNexusNavPositionValid=FALSE;
    sNexusNavX=sNexusNavPositionValid?sNexusNavPlayerX:12;
    sNexusNavY=sNexusNavPositionValid?sNexusNavPlayerY:9;
    for(i=0;i<MV_ICON_COUNT;i++)if(sMvIconSprites[i]<MAX_SPRITES)gSprites[sMvIconSprites[i]].invisible=TRUE;
    for(i=0;i<8;i++)if(sMvHudSprites[i]<MAX_SPRITES)gSprites[sMvHudSprites[i]].invisible=TRUE;
    if(!NexusNavDraw())MvSystemFallback();
}
static bool8 NexusNavInput(void)
{
    bool8 changed=FALSE;
    MvGlassApply();
    sMvNexusLogoTick=(sMvNexusLogoTick+(NexusReducedMotion()?0:1))%128;
    NexusNavSelectionPalette(sMvNexusLogoTick);
    if((sMvNexusLogoTick&7)==0)NexusRenderLogo(MV_PARTY_LOGO_FIRST,gNexusDriveLogoFrames[sMvNexusLogoTick/8]);
    if(sNexusNavAsk)
    {
        if(JOY_NEW(A_BUTTON))
        {
            NexusTravel_Choose(MultiverseHud_GetMapSection(sNexusNavRegion,sNexusNavX,sNexusNavY));
            sNexusNavAsk=FALSE;PlaySE(SE_SELECT);MvClose();ScriptContext_SetupScript(EventScript_NexusTravel);return TRUE;
        }
        if(JOY_NEW(B_BUTTON|START_BUTTON)){sNexusNavAsk=FALSE;PlaySE(SE_SELECT);if(!NexusNavDraw())MvSystemFallback();}
        return FALSE;
    }
    if(JOY_NEW(START_BUTTON) && NexusNavCanTravel())
    {sNexusNavAsk=TRUE;PlaySE(SE_SELECT);if(!NexusNavDraw())MvSystemFallback();return FALSE;}
    if(JOY_NEW(B_BUTTON|START_BUTTON))
    {sMvNavPage=FALSE;MvSystemReturn();if(sMvActive&&JOY_NEW(START_BUTTON))sMvClosing=TRUE;return FALSE;}
    if(JOY_NEW(SELECT_BUTTON))
    {
        MvClose();ScriptContext_SetupScript(EventScript_RegionMap);return TRUE;
    }
    if(JOY_NEW(A_BUTTON) && JOY_HELD(L_BUTTON))
    {
        if(sNexusNavPositionValid){sNexusNavRegion=sNexusNavPlayerRegion;sNexusNavX=sNexusNavPlayerX;sNexusNavY=sNexusNavPlayerY;changed=TRUE;}
        else PlaySE(SE_FAILURE);
    }
    else if(JOY_NEW(A_BUTTON)){sNexusNavZoom=!sNexusNavZoom;changed=TRUE;}
    else if(JOY_NEW(L_BUTTON|R_BUTTON))
    {changed=NexusNavCycleRegion(JOY_NEW(L_BUTTON)!=0);if(!changed)PlaySE(SE_FAILURE);}
    else if(JOY_NEW(DPAD_LEFT)&&sNexusNavX){sNexusNavX--;changed=TRUE;}
    else if(JOY_NEW(DPAD_RIGHT)&&sNexusNavX+1<NEXUS_NAV_W){sNexusNavX++;changed=TRUE;}
    else if(JOY_NEW(DPAD_UP)&&sNexusNavY){sNexusNavY--;changed=TRUE;}
    else if(JOY_NEW(DPAD_DOWN)&&sNexusNavY+1<NEXUS_NAV_H){sNexusNavY++;changed=TRUE;}
    if(changed){PlaySE(SE_SELECT);if(!NexusNavDraw()){MvSystemFallback();return FALSE;}}
    // Reduced motion suppresses the sweep; cursor and logo honor their existing settings.
    if(NexusNavRadarStep(NexusReducedMotion()?0xFF:(sMvNexusLogoTick/7)%18))MvDrawMap();
    return FALSE;
}
