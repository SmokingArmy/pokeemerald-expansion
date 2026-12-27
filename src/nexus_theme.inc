// Shared Nexus theme engine. Settings stored in one audited unused native save var.
#define NEXUS_DISPLAY_VAR VAR_UNUSED_0x40F7
#define NEXUS_DISPLAY_MAGIC 0xA800
#define NEXUS_DISPLAY_DEFAULT (NEXUS_DISPLAY_MAGIC | (2u << 6))
EWRAM_DATA static u16 sNexusDisplay = 0; // Loaded by NexusDisplayRead before rendering.
EWRAM_DATA static bool8 sNexusDisplayPage = FALSE;
EWRAM_DATA static u8 sNexusDisplayCursor = 0;
// RGB555 accents; index zero preserves the original theme colors.
static const u16 sNexusAccents[8] = {
    RGB(0,26,31), RGB(31,7,21), RGB(20,9,31), RGB(23,25,28),
    RGB(31,5,8), RGB(3,29,15), RGB(31,23,4), RGB(12,23,31)
};
// Core has independent color choices, with Original at index zero.
static const u8 sNexusCoreAccent[8] = {0,0,1,2,4,5,6,7};
static u8 NexusThemeId(void) {return sNexusDisplay & 7;}
static u8 NexusCoreId(void) {return (sNexusDisplay >> 3) & 7;}
static u8 NexusGlassId(void) {return (sNexusDisplay >> 6) & 3;}
static bool8 NexusHighContrast(void) {return (sNexusDisplay & (1<<8)) != 0;}
static bool8 NexusLinkedGlow(void) {return (sNexusDisplay & (1<<9)) != 0;}
static bool8 NexusReducedMotion(void) {return (sNexusDisplay & (1<<10)) != 0;}
static void NexusDisplayRead(void)
{
    u16 value=VarGet(NEXUS_DISPLAY_VAR);
    sNexusDisplay=(value & 0xF800)==NEXUS_DISPLAY_MAGIC?value:NEXUS_DISPLAY_DEFAULT;
}
static void NexusDisplayWrite(void) {VarSet(NEXUS_DISPLAY_VAR,sNexusDisplay);}
static u8 NexusGlassAlpha(void)
{
    static const u8 alphas[]={8,11,13,15};
    return alphas[NexusGlassId()];
}
static u16 NexusTint(u16 color,u8 theme)
{
    u8 r=color&31,g=(color>>5)&31,b=(color>>10)&31;
    u8 v=max(r,max(g,b)),lo=min(r,min(g,b)),sat=v-lo;
    u16 accent=sNexusAccents[theme];
    if(!theme) return color;
    if(theme==3) return RGB(v*3/4,v*4/5,v*9/10);
    return RGB(lo+sat*(accent&31)/31,lo+sat*((accent>>5)&31)/31,lo+sat*((accent>>10)&31)/31);
}
static void NexusUiPalette(u16 *colors)
{
    u8 i,theme=NexusThemeId();
    for(i=0;i<16;i++) colors[i]=NexusTint(colors[i],theme);
    if(theme==3) {colors[8]=RGB(2,2,3);colors[13]=RGB(0,0,1);}
    if(theme || NexusHighContrast())
    {
        u16 a=sNexusAccents[theme];
        colors[1]=RGB(19+(a&31)*12/31,19+((a>>5)&31)*12/31,19+((a>>10)&31)*12/31);
        colors[3]=RGB(12+(a&31)*16/31,12+((a>>5)&31)*16/31,12+((a>>10)&31)*16/31);
    }
    if(NexusHighContrast()) {colors[1]=RGB(31,31,31);colors[3]=RGB(27,29,31);colors[12]=RGB(0,0,0);}
    // Index 15 is dedicated to supporting text; not used by existing tile art.
    colors[15]=NexusHighContrast()?RGB(31,31,31):0x77FF; // clock ivory; never theme-tinted
}
// Submenu-only semantic colors. Do not use these roles in core or original portraits.
static void NexusOverlayPalette(u16 *colors)
{
    NexusUiPalette(colors);
    // Reserve stable readable text roles, independent of selected rim and theme.
    colors[15]=NexusHighContrast()?RGB(31,31,31):0x77FF;
    colors[14]=colors[15];
    colors[10]=0x375F; // clock gold for section labels
    colors[12]=0x0820; // opaque dark shadow, even in high contrast
}
static void NexusLoadOverlayPalette(void)
{
    ALIGNED(4) u16 colors[16];
    MvCopy16(gMultiverseMenuFramePalette,colors,32);
    NexusOverlayPalette(colors);
    LoadPalette(colors,13*16,32);
}
// Bank 15 is already reserved, backed up and restored by MvOpen/MvClose.
// Never touch bank 14: species and form portraits may be using it.
static void NexusSelectionPalette(u8 tick)
{
    ALIGNED(4) u16 colors[16];
    u8 p=(tick>>2)&31, phase=p<16?p:31-p;
    if(NexusReducedMotion()) phase=8;
    MvCopy16(gMultiverseMenuFramePalette,colors,32);
    NexusOverlayPalette(colors);
    if(!NexusHighContrast())
    {
        colors[1]=NexusTint(RGB(6,25+phase/3,31),NexusThemeId());
        colors[3]=NexusTint(RGB(1,20+phase/3,29),NexusThemeId());
    }
    colors[4]=NexusTint(RGB(0,22+phase/2,31),NexusThemeId());
    colors[5]=NexusTint(RGB(1,15+phase/2,24+phase/3),NexusThemeId());
    colors[9]=NexusTint(RGB(0,22+phase/2,30),NexusThemeId());
    colors[8]=NexusTint(RGB(2,8,14),NexusThemeId());
    colors[13]=NexusTint(RGB(1,5,9),NexusThemeId());
    LoadPalette(colors,15*16,32);
}
// Inclusive tile rectangle. Call only on UI tiles, never a portrait or logo.
static void NexusSelectTiles(u8 left,u8 top,u8 right,u8 bottom)
{
    u8 x,y;
    for(y=top;y<=bottom;y++) for(x=left;x<=right;x++)
        if((sMvMap[y*32+x]&0xF000)==0xD000)
            sMvMap[y*32+x]=(sMvMap[y*32+x]&0x0FFF)|0xF000;
}
// Only for known UI row rectangles, never a portrait or badge bank.
static void NexusMoveRowHighlight(u8 left,u8 right,u8 oldTop,u8 oldBottom,u8 newTop,u8 newBottom)
{
    u8 x,y;
    for(y=oldTop;y<=oldBottom;y++)for(x=left;x<=right;x++)
    {
        u16 *entry=&sMvMap[y*32+x];
        if((*entry&0xF000)==0xF000)*entry=(*entry&0x0FFF)|0xD000;
    }
    NexusSelectTiles(left,newTop,right,newBottom);
}
static u16 NexusCoreTint(u16 color)
{
    u8 c=NexusCoreId();
    if(c==1)
    {
        u8 r=color&31,g=(color>>5)&31,b=(color>>10)&31;
        u8 v=max(r,max(g,b)),lo=min(r,min(g,b));
        return RGB(lo,lo+(v-lo)*26/31,v);
    }
    return NexusTint(color,sNexusCoreAccent[c]);
}
static u16 NexusGlowColor(u16 color)
{
    u8 theme=NexusThemeId();
    if(NexusLinkedGlow()) return NexusCoreId()?NexusCoreTint(color):color;
    return NexusTint(color,theme);
}
// Power profiles use 0..16 fixed point. The code has its own accent,
// independent of the glass fill and the original core color.
static u16 NexusPowerScale(u16 color,u8 power)
{
    return RGB(((color&31)*power+8)/16,(((color>>5)&31)*power+8)/16,(((color>>10)&31)*power+8)/16);
}
static u16 NexusPowerMix(u16 a,u16 b,u8 power)
{
    return RGB(((a&31)*(16-power)+(b&31)*power+8)/16,
               (((a>>5)&31)*(16-power)+((b>>5)&31)*power+8)/16,
               (((a>>10)&31)*(16-power)+((b>>10)&31)*power+8)/16);
}
static void NexusPowerUi(u16 *colors,u8 power)
{
    u8 i;
    for(i=1;i<16;i++)
        if(i!=8 && i!=12 && i!=13) colors[i]=NexusPowerScale(colors[i],power);
}
static void NexusMainPalettes(u8 phase,u8 ambient,u8 power,u8 corePower,u8 codePower)
{
    ALIGNED(4) u16 ui[16],core[16];
    u8 i;
    MvCopy16(gMultiverseMenuFramePalette,ui,32);NexusUiPalette(ui);
    ui[9]=NexusGlowColor(RGB(2+ambient/4,17+ambient/2,23+ambient/2));
    ui[14]=NexusGlowColor(RGB(3+ambient/5,10+ambient/2,17+ambient/2));
    // Physical trim stays ahead of the dark interior.
    ui[1]=NexusTint(RGB(12,26,29),NexusThemeId());
    ui[3]=NexusTint(RGB(4,20,24),NexusThemeId());
    if(NexusHighContrast()){ui[1]=RGB(27,30,31);ui[3]=RGB(16,25,30);}
    // Unused by immutable non-core radial art and selection masks.
    // Keep semantic health independent of the selected interface theme.
    ui[6]=RGB(7,29,13);ui[7]=RGB(31,22,4);ui[10]=RGB(31,7,8);
    // Matrix detail is projected inside the existing glass panel, not onto the field.
    ui[12]=NexusPowerMix(ui[8],NexusTint(RGB(6,29,31),NexusThemeId()),codePower);
    // Build the ordinary palette from its undimmed source. Keep the glass fill
    // and matrix level independent of the rim power.
    ALIGNED(4) u16 ordinary[16];
    MvCopy16(ui,ordinary,32);NexusPowerUi(ordinary,power);
    LoadPalette(ordinary,13*16,32);
    // The selected bank has an independent electric pulse and chase highlight.
    ui[4]=NexusTint(RGB(19+phase/2,31,31),NexusThemeId());
    // Selection-only glow: white-cyan rim, violet inner light, dark outer falloff.
    // The core bank below retains its own indices 6, 7 and 10.
    ui[6]=NexusTint(RGB(31,31,31),NexusThemeId());
    ui[10]=NexusHighContrast()?RGB(31,31,31):RGB(19+phase/3,7+phase/3,30);
    ui[7]=NexusTint(RGB(2,13+phase/4,20+phase/4),NexusThemeId());
    MvCopy16(ui,ordinary,32);NexusPowerUi(ordinary,power);
    LoadPalette(ordinary,14*16,32);
    // Core tile compartment has a separate palette, with interface fills and
    // selection/glow indices kept identical to the adjacent radial tiles.
    MvCopy16(ui,core,32);
    for(i=1;i<16;i++) if(i==3||i==6||i==7||i==10)
        core[i]=NexusCoreTint(gMultiverseMenuFramePalette[i]);
    core[13]=NexusCoreTint(gMultiverseMenuFramePalette[1]);
    core[15]=NexusCoreTint(gMultiverseMenuFramePalette[2]);
    // Index 12 in the central compartment is part of the original orb,
    // never the HUD code. Scale that compartment with its own ignition curve.
    core[12]=NexusTint(gMultiverseMenuFramePalette[12],NexusThemeId());
    for(i=1;i<16;i++) if(i!=8)
    {
        if(i==3 || i==5 || i==6 || i==7 || i==10 || i==12 || i==13 || i==15)
        {
            core[i]=NexusPowerScale(core[i],min(16,corePower));
            if(corePower>16)core[i]=NexusPowerMix(core[i],RGB(31,31,31),(corePower-16)*2);
        }
        else core[i]=NexusPowerScale(core[i],power);
    }
    LoadPalette(core,15*16,32);
}

// Core palette remapping is baked into the 24 existing frame arrays.
// Only the opening/closing projection mask needs runtime pixel work.
#include "../graphics/multiverse/start_menu/projection_core_masks.inc"
static u8 NexusCoreProjectionLevel(u8 step)
{
    if(!step)return 0;
    if(step<9)return 1;
    return min(7,(step-4)/2);
}
static u8 NexusCoreProjectionMask(u8 tile,u8 row)
{
    u8 level=NexusCoreProjectionLevel(sMvTransition);
    if(!level)return 0;
    return level>=7?0xFF:sNxCoreProjectionMasks[level-1][tile][row];
}
static void NexusCoreTile(u8 frame,u8 tile,u8 *out)
{
    u8 y,x;
    const u8 *src=&gMultiverseCoreFrames[frame][tile*32];
    if(NexusCoreProjectionLevel(sMvTransition)>=7)
    {
        MvCopyFast(src,out,32);
        return;
    }
    for(y=0;y<8;y++)
    {
        u8 c=NexusCoreProjectionMask(tile,y);
        for(x=0;x<4;x++)
        {
            u8 keep=(c&(1<<(x*2))?15:0)|(c&(1<<(x*2+1))?240:0);
            out[y*4+x]=src[y*4+x]&keep;
        }
    }
}
static void NexusUploadCore(u8 frame)
{
    u8 i;
    ALIGNED(4) u8 tile[32];
    if(NexusCoreProjectionLevel(sMvTransition)>=7)
    {
        if(sNxRenderHeld)
            MvCopyFast(gMultiverseCoreFrames[frame],(void *)(BG_CHAR_ADDR(2)+MV_CORE_FIRST*32),MV_CORE_BYTES);
        else
        {
            MvCopyFast(gMultiverseCoreFrames[frame],sMvSystemGlassScratch,MV_CORE_BYTES);
            sNxCoreDirty=TRUE;
        }
        return;
    }
    for(i=0;i<MV_CORE_BYTES/32;i++)
    {
        NexusCoreTile(frame,i,tile);
        NexusRenderCoreTile(i,tile);
    }
}
// Normal overworld maps are 4bpp with palettes 0..12. Reject active field
// layers referencing bank 15 instead of overwriting a special field effect.
// The overlay borrows BG banks 13–15 and the first MV_TILE_BYTES of
// character block 2. Refuse incompatible layouts rather than corrupting a
// custom map, bitmap/affine display, or field tile palettes.
static bool8 NexusBgMapSafe(const volatile u16 *map,u8 charBase)
{
    u16 i;
    for(i=0;i<1024;i++)
    {
        u16 entry=map[i];
        u32 addr=(u32)charBase*0x4000+(entry&0x3FF)*32u;
        if((entry>>12)>=13 || (addr>=0x8000 && addr<0x8000+MV_TILE_BYTES)) return FALSE;
    }
    return TRUE;
}
static bool8 NexusCoreBankSafe(void)
{
    u8 bg;
    if((GetGpuReg(REG_OFFSET_DISPCNT)&7)!=DISPCNT_MODE_0) { sNexusReject=20; return FALSE; }
    for(bg=1;bg<=3;bg++)
    {
        u8 charBase,mapBase;
        const volatile u16 *map;
        const u16 *buffer;
        if(!(GetGpuReg(REG_OFFSET_DISPCNT)&(DISPCNT_BG0_ON<<bg))) continue;
        if(GetBgAttribute(bg,BG_ATTR_SCREENSIZE)!=0 || GetBgAttribute(bg,BG_ATTR_PALETTEMODE)!=0) { sNexusReject=20+bg; return FALSE; }
        charBase=GetBgAttribute(bg,BG_ATTR_CHARBASEINDEX);
        mapBase=GetBgAttribute(bg,BG_ATTR_MAPBASEINDEX);
        if(mapBase==31 || ((u32)mapBase*0x800>=0x8000 && (u32)mapBase*0x800<0x8000+MV_TILE_BYTES)) { sNexusReject=24+bg; return FALSE; }
        map=(const volatile u16 *)BG_SCREEN_ADDR(mapBase);
        if(!NexusBgMapSafe(map,charBase)) { sNexusReject=28+bg; return FALSE; }
        buffer=GetBgTilemapBuffer(bg);
        if(buffer && !NexusBgMapSafe(buffer,charBase)) { sNexusReject=32+bg; return FALSE; }
    }
    return TRUE;
}
