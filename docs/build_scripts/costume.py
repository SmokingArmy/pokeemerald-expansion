"""Adds the outfit system. usage: costume.py <repo>"""
import sys,os,re,shutil
sys.path.insert(0,'/home/claude/w')
from act import build,PAL
import numpy as np
from PIL import Image
R=sys.argv[1];J=lambda *a:os.path.join(R,*a)
def rd(p):return open(J(p),newline='').read()
def wr(p,s):
    os.makedirs(os.path.dirname(J(p)),exist_ok=True);open(J(p),'w',newline='').write(s)
assert 'NexusCape' not in rd('src/data/object_events/object_event_graphics.h')
def once(t,a,b):
    assert t.count(a)==1,(t.count(a),a);return t.replace(a,b)
jasc=lambda p:'JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in p)
def png(p,a,pal):
    os.makedirs(os.path.dirname(J(p)),exist_ok=True)
    im=Image.fromarray(a.astype(np.uint8),'P');im.putpalette(sum(map(list,pal),[]));im.save(J(p),bits=4)
for g in PAL: wr(f'graphics/object_events/palettes/nexus_cape_{g}.pal',jasc(PAL[g]))
sheets=build();NM=dict(normal='Normal',machbike='MachBike',surfing='Surfing',fieldmove='FieldMove',fishing='Fishing')
g='';
for k,f in sheets.items():
    png(f'graphics/object_events/pics/people/costumes/nexus_cape_{k}.png',np.concatenate(f,1),PAL['male'])
    g+=f'const u32 gObjectEventPic_NexusCape{NM[k]}[] = INCGFX_U32("graphics/object_events/pics/people/costumes/nexus_cape_{k}.png", ".4bpp", "-mwidth 4 -mheight 4");\n'
for x,y in (('Male','male'),('Female','female')): g+=f'const u16 gObjectEventPal_NexusCape{x}[] = INCGFX_U16("graphics/object_events/palettes/nexus_cape_{y}.pal", ".gbapal");\n'
S='src/data/object_events/object_event_'
wr(S+'graphics.h','// Alternate player outfits (see src/outfit_menu.c)\n'+g+rd(S+'graphics.h'))
t=rd(S+'pic_tables.h');add='// Alternate player outfits\n'
for k,n in NM.items():
    m=re.search(r'static const struct SpriteFrameImage sPicTable_MultiverseBrendan'+n+r'\[\] = \{.*?\};\n',t,re.S).group(0)
    add+=m.replace('MultiverseBrendan'+n,'NexusCape'+n)+'\n'
wr(S+'pic_tables.h',add+t)
t=rd(S+'graphics_info.h');add='';
for s,(b,x) in enumerate((('Brendan','Male'),('May','Female'))):
    for k,n in NM.items():
        m=re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_'+b+n+r' = \{.*?\n\};\n',t,re.S).group(0)
        m=m.replace('gObjectEventGraphicsInfo_'+b+n,f'gObjectEventGraphicsInfo_NexusCape{x}{n}')
        m=re.sub(r'\.paletteTag = \w+',f'.paletteTag = OBJ_EVENT_PAL_TAG_NEXUS_CAPE_{x.upper()}',m)
        m,c=re.subn(r'\.images = \w+',f'.images = sPicTable_NexusCape{n}',m);assert c==1
        add+=m+'\n'
wr(S+'graphics_info.h',once(t,'#if IS_FRLG\n','// Alternate player outfits\n'+add+'#if IS_FRLG\n'))
U=dict(Normal='NORMAL',MachBike='MACH_BIKE',Surfing='SURFING',FieldMove='FIELD_MOVE',Fishing='FISHING')
t=rd('include/constants/event_objects.h')
en='''// Alternate player outfits. Kept after the dynamic ids so that no existing id (or saved id) shifts.
#define OBJ_EVENT_GFX_OUTFITS_START (OBJ_EVENT_GFX_VAR_F + 1)
'''
i=0
for x in('MALE','FEMALE'):
    for n in U.values(): en+=f'#define OBJ_EVENT_GFX_NEXUS_CAPE_{x}_{n} (OBJ_EVENT_GFX_OUTFITS_START + {i})\n';i+=1
en+=f'#define NUM_OBJ_EVENT_GFX_OUTFITS {i}\n\n'
t=once(t,"// Don't use (1u << 15) to avoid conflict",en+"// Don't use (1u << 15) to avoid conflict")
t=once(t,'#define OBJ_EVENT_PAL_TAG_WHITE ','#define OBJ_EVENT_PAL_TAG_NEXUS_CAPE_MALE   0x1A80\n#define OBJ_EVENT_PAL_TAG_NEXUS_CAPE_FEMALE 0x1A81\n#define OBJ_EVENT_PAL_TAG_WHITE ')
wr('include/constants/event_objects.h',t)
t=rd('src/event_object_movement.c')
t=once(t,'    {sVanillaReactionPalette, ','    {gObjectEventPal_NexusCapeMale,         OBJ_EVENT_PAL_TAG_NEXUS_CAPE_MALE},\n    {gObjectEventPal_NexusCapeFemale,       OBJ_EVENT_PAL_TAG_NEXUS_CAPE_FEMALE},\n    {sVanillaReactionPalette, ')
tbl='static const struct ObjectEventGraphicsInfo *const sOutfitGraphicsInfoPointers[NUM_OBJ_EVENT_GFX_OUTFITS] =\n{\n'
for x in('Male','Female'):
    for a,n in U.items(): tbl+=f'    [OBJ_EVENT_GFX_NEXUS_CAPE_{x.upper()}_{n} - OBJ_EVENT_GFX_OUTFITS_START] = &gObjectEventGraphicsInfo_NexusCape{x}{a},\n'
t=once(t,'const struct ObjectEventGraphicsInfo *GetObjectEventGraphicsInfo(u16 graphicsId)\n{\n',tbl+'};\n\nconst struct ObjectEventGraphicsInfo *GetObjectEventGraphicsInfo(u16 graphicsId)\n{\n    if (graphicsId >= OBJ_EVENT_GFX_OUTFITS_START && graphicsId < OBJ_EVENT_GFX_OUTFITS_START + NUM_OBJ_EVENT_GFX_OUTFITS)\n        return sOutfitGraphicsInfoPointers[graphicsId - OBJ_EVENT_GFX_OUTFITS_START];\n\n')
wr('src/event_object_movement.c',t)
# player avatar
t=rd('src/field_player_avatar.c')
t=once(t,'#include "constants/songs.h"\n','#include "constants/songs.h"\n#include "outfit_menu.h"\n')
t=once(t,'    return GetPlayerAvatarGraphicsIdByStateIdAndGender(state, gPlayerAvatar.gender);\n','    return ApplyPlayerOutfit(GetPlayerAvatarGraphicsIdByStateIdAndGender(state, gPlayerAvatar.gender));\n')
t=once(t,'    case OBJ_EVENT_GFX_GREEN_VS_SEEKER_BIKE:\n        return FEMALE;','    case OBJ_EVENT_GFX_GREEN_VS_SEEKER_BIKE:\n'+''.join(f'    case OBJ_EVENT_GFX_NEXUS_CAPE_FEMALE_{n}:\n' for n in U.values())+'        return FEMALE;')
t=once(t,'''    u8 i;

    for (i = 0; i < ARRAY_COUNT(sPlayerAvatarGfxToStateFlag[0]); i++)
    {
        if (sPlayerAvatarGfxToStateFlag[gender][i].graphicsId == graphicsId)''','''    u8 i;

    graphicsId = RemovePlayerOutfit(graphicsId);
    for (i = 0; i < ARRAY_COUNT(sPlayerAvatarGfxToStateFlag[0]); i++)
    {
        if (sPlayerAvatarGfxToStateFlag[gender][i].graphicsId == graphicsId)''')
t=once(t,'            return sPlayerAvatarGfxToStateFlag[gPlayerAvatar.gender][i].graphicsId;','            return ApplyPlayerOutfit(sPlayerAvatarGfxToStateFlag[gPlayerAvatar.gender][i].graphicsId);')
t=once(t,'playerObjEventTemplate.graphicsId = GetPlayerAvatarGraphicsIdByStateIdAndGender(PLAYER_AVATAR_STATE_NORMAL, gender);','playerObjEventTemplate.graphicsId = ApplyPlayerOutfit(GetPlayerAvatarGraphicsIdByStateIdAndGender(PLAYER_AVATAR_STATE_NORMAL, gender));')
wr('src/field_player_avatar.c',t)
# item
t=rd('include/constants/items.h');t=once(t,'    ITEM_MULTIVERSE_BALL = 874,\n','    ITEM_MULTIVERSE_BALL = 874,\n    ITEM_OUTFIT_BOX = 875,\n');wr('include/constants/items.h',t)
t=rd('src/data/graphics/items.h').rstrip('\n');wr('src/data/graphics/items.h',t+'\n\nconst u32 gItemIcon_OutfitBox[] = INCGFX_U32("graphics/items/icons/outfit_box.png", ".4bpp.smol");\nconst u16 gItemIconPalette_OutfitBox[] = INCGFX_U16("graphics/items/icon_palettes/outfit_box.pal", ".gbapal");\n')
t=rd('src/data/items.h');a='    [ITEM_COIN_CASE] =\n'
t=once(t,a,'''    [ITEM_OUTFIT_BOX] =
    {
        .name = ITEM_NAME("Outfit Box"),
        .price = 0,
        .description = COMPOUND_STRING(
            "A box that holds\\n"
            "outfits. Use it to\\n"
            "change your look."),
        .importance = 1,
        .pocket = POCKET_KEY_ITEMS,
        .type = ITEM_USE_BAG_MENU,
        .fieldUseFunc = ItemUseOutOfBattle_OutfitBox,
        .iconPic = gItemIcon_OutfitBox,
        .iconPalette = gItemIconPalette_OutfitBox,
    },

'''+a);wr('src/data/items.h',t)
t=rd('include/item_use.h');a='void ItemUseOutOfBattle_PokeblockCase(u8 taskId);\n';t=once(t,a,a+'void ItemUseOutOfBattle_OutfitBox(u8 taskId);\n');wr('include/item_use.h',t)
t=rd('src/item_use.c');a='void ItemUseOutOfBattle_PokemonBoxLink(u8 taskId)\n'
t=once(t,a,'''static void CB2_OpenOutfitBoxFromBag(void)
{
    OpenOutfitMenu(CB2_ReturnToBagMenuPocket);
}

static void Task_OpenRegisteredOutfitBox(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        CleanupOverworldWindowsAndTilemaps();
        OpenOutfitMenu(CB2_ReturnToField);
        DestroyTask(taskId);
    }
}

void ItemUseOutOfBattle_OutfitBox(u8 taskId)
{
    if (MenuHelpers_IsLinkActive() == TRUE)
    {
        DisplayDadsAdviceCannotUseItemMessage(taskId, gTasks[taskId].tUsingRegisteredKeyItem);
    }
    else if (gTasks[taskId].tUsingRegisteredKeyItem != TRUE)
    {
        gBagMenu->newScreenCallback = CB2_OpenOutfitBoxFromBag;
        Task_FadeAndCloseBagMenu(taskId);
    }
    else
    {
        gFieldCallback = FieldCB_ReturnToFieldNoScript;
        FadeScreen(FADE_TO_BLACK, 0);
        gTasks[taskId].func = Task_OpenRegisteredOutfitBox;
    }
}

'''+a)
t=once(t,'#include "overworld.h"\n','#include "outfit_menu.h"\n#include "overworld.h"\n');wr('src/item_use.c',t)
# give the box on new and existing saves
t=rd('src/new_game.c');t=once(t,'    WarpToInitialBedroom();\n    if (IS_FRLG)','    WarpToInitialBedroom();\n    GiveOutfitBoxIfMissing();\n    if (IS_FRLG)');t=once(t,'#include "constants/items.h"\n','#include "constants/items.h"\n#include "outfit_menu.h"\n');wr('src/new_game.c',t)
t=rd('src/overworld.c');i=t.index('void CB2_ContinueSavedGame(void)\n');j=t.index('    InitMatchCallCounters();\n',i);t=t[:j]+'    GiveOutfitBoxIfMissing(); // saves made before the outfit system\n'+t[j:]
t=once(t,'#include "overworld.h"\n','#include "outfit_menu.h"\n#include "overworld.h"\n');wr('src/overworld.c',t)
# menu graphics: layout by mudskip (Team Aqua's Asset Repo), recoloured for Multiverse
Q='/home/claude/taar/out/graphics/'
m=Image.open(Q+'outfit_menu/main.png');a=np.array(m)
for n in [62]+list(range(64,92)):
    y,x=n//12*8,n%12*8;b=a[y:y+8,x:x+8];b[b==1]=15
NP=[(8,10,26),(240,250,255),(96,220,235),(52,150,180),(34,92,128),(24,60,96),(16,34,62),(20,60,92),(14,26,50),(10,18,40),(4,6,16),(14,22,48),(28,30,70),(70,28,96),(40,208,224),(16,24,44)]
png('graphics/outfit_menu/main.png',a,NP)
c=np.array(Image.open(Q+'outfit_menu/cursor.png'));png('graphics/outfit_menu/cursor.png',c,[(0,0,0),(255,255,255),(248,88,200)]+[(40,208,224)]*13)
c=np.array(Image.open(Q+'outfit_menu/indicator.png'));png('graphics/outfit_menu/indicator.png',c,[(0,0,0),(208,56,160),(248,88,200),(255,255,255)]+[(0,0,0)]*12)
for f in('main.bin','scroll.bin'): shutil.copyfile(Q+'outfit_menu/'+f,J('graphics/outfit_menu',f))
im=Image.open(Q+'items/icons/outfit_box.png');b=np.array(im);p=[tuple(im.getpalette()[i*3:i*3+3]) for i in range(16)]
import colorsys
def rc(c):
    h,s,v=colorsys.rgb_to_hsv(*[x/255 for x in c])
    if s<.35 or v<.25:return c
    if .09<h<.2 or (h>.05 and v>.95 and s<.5): return (round(248*v),round(120*v),round(210*v))
    return tuple(round(x*255) for x in colorsys.hsv_to_rgb(.52,min(1,s*1.1),v*.85))
png('graphics/items/icons/outfit_box.png',b,[p[0]]+[rc(c) for c in p[1:]])
wr('graphics/items/icon_palettes/outfit_box.pal',jasc([p[0]]+[rc(c) for c in p[1:]]))
for s,d in(('outfit_menu.c','src/outfit_menu.c'),('outfit_menu.h','include/outfit_menu.h')): shutil.copyfile('/home/claude/w/'+s,J(d))
t=rd('include/graphics.h');t=once(t,'extern const u32 gItemIcon_CoinCase[];\n','extern const u32 gItemIcon_CoinCase[];\nextern const u32 gItemIcon_OutfitBox[];\nextern const u16 gItemIconPalette_OutfitBox[];\n');wr('include/graphics.h',t)
print('ok')
