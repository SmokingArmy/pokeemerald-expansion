"""The engine half of the four-shade world: people, text box, battle colours, chip music, one new Pokemon line"""
import sys,re,os,wave;sys.path[:0]=['/home/claude/w/blue','/home/claude/w']
import numpy as np
from PIL import Image
import people as PP
from gb import FLOWER
from coast_helpers import ed,R
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
GB=PP.GBP
def jasc(p,c):open(R+p,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in t) for t in (list(c)+[(0,0,0)]*16)[:16]))
def save(a,pal,p):i=Image.fromarray(a.astype(np.uint8),'P');i.putpalette([int(v) for c in (list(pal)+[(0,0,0)]*16)[:16] for v in c]);i.save(R+p,bits=4)
os.makedirs(R+'graphics/object_events/pics/people/blue',exist_ok=True);os.makedirs(R+'graphics/object_events/palettes/blue',exist_ok=True)
lum=lambda c:np.array(c,float)@np.array([.3,.59,.11])
def shades(rgb,t=(200,130,62)):l=lum(rgb);return np.where(l>=t[0],0,np.where(l>=t[1],1,np.where(l>=t[2],2,3)))
THINGS=[]
for n in PP.VAR:
    save(np.hstack(PP.sheet(PP.VAR[n][0])),PP.pal(n,0),f'graphics/object_events/pics/people/blue/{n}.png');jasc(f'graphics/object_events/palettes/blue/{n}.pal',PP.pal(n,0));jasc(f'graphics/object_events/palettes/blue/{n}_color.pal',PP.pal(n,1));THINGS.append((n,16))
GP=[(0,255,0)]+GB
# Pokemon of this world: their walking pictures in four shades, and their real colours for later
def mon(n):
    i=Image.open(R+f'graphics/pokemon/{n}/overworld.png');a=np.array(i);p=np.array([[int(v) for v in l.split()] for l in rd(f'graphics/pokemon/{n}/overworld_normal.pal').split('\n')[3:19]]);return a,p
for n in('cubone','marowak','snorlax','gastly'):
    a,p=mon(n);fr=[a[:,k*32:k*32+32] for k in range(a.shape[1]//32)]
    # follower sheets: down, down2, up, up2, side, side2
    q=[fr[0],fr[2],fr[4],fr[0],fr[1],fr[2],fr[3],fr[4],fr[5]] if len(fr)>=6 else [fr[0]]*9
    save(np.hstack(q),p,f'graphics/object_events/pics/people/blue/{n}.png');g=[(0,255,0)]+[GB[k] for k in shades(p[1:])];jasc(f'graphics/object_events/palettes/blue/{n}.pal',g);jasc(f'graphics/object_events/palettes/blue/{n}_color.pal',p);THINGS.append((n,32))
# the ghost: drawn here
def ghost(sz):
    yy,xx=np.mgrid[0:sz,0:sz];c=sz/2-.5;s=sz/64;z=np.zeros((sz,sz),int)
    body=((xx-c)/(22*s))**2+((yy-26*s)/(21*s))**2<1;low=(abs(xx-c)<22*s)&(yy>=26*s)&(yy<50*s+4*s*np.sin((xx-c)/s*.55));b=body|low
    arm=(((xx-9*s)/(7*s))**2+((yy-34*s)/(5*s))**2<1)|(((xx-(sz-1-9*s))/(7*s))**2+((yy-34*s)/(5*s))**2<1);b|=arm
    z[b]=2;d=(xx-c)*.6+(yy-26*s);z[b&(d<-10*s)]=1;z[b&(d>14*s)&((xx+yy)%2==0)]=3;z[b&(d>24*s)]=3
    e=b&~(np.roll(b,1,0)&np.roll(b,-1,0)&np.roll(b,1,1)&np.roll(b,-1,1));z[e]=4
    if sz>=64:e2=b&(np.roll(e,1,0)|np.roll(e,-1,0)|np.roll(e,1,1)|np.roll(e,-1,1));z[e2&(d>0)]=4
    for sx in(-1,1):
        ex=c+sx*9*s;m=((xx-ex)/(5.5*s))**2+((yy-24*s-sx*(xx-ex)*-.35)/(6.5*s))**2<1;z[m]=4;m2=((xx-ex)/(2.4*s))**2+((yy-24*s)/(2.6*s))**2<1;z[m2]=1
    m=(abs(xx-c)<9*s)&(abs(yy-39*s-((xx-c)/(9*s))**2*-3*s)<3*s);z[m]=4;t=m&(((xx-c)/s//3)%2==0)&(yy<39*s);z[t]=1
    return z
g=ghost(32);u=np.zeros_like(g);u[:-1]=g[1:];save(np.hstack([g,g,g,g,u,g,u,g,u]),GP,'graphics/object_events/pics/people/blue/ghost.png');jasc('graphics/object_events/palettes/blue/ghost.pal',GP);jasc('graphics/object_events/palettes/blue/ghost_color.pal',GP);THINGS.append(('ghost',32))
save(ghost(64),[(0,255,0)]+GB,'graphics/trainers/front_pics/blue_ghost.png')
# the flower that remembers its colour
def fl(big=1):
    z=np.zeros((16,16),int);A='''................
......3333......
.....3rrrr3.....
...333rppr333...
..3rrr3pp3rrr3..
..3rppryyrppr3..
..3rppryyrppr3..
..3rrr3pp3rrr3..
...333rppr333...
.....3rrrr3.....
......3333......
..33...33...33..
.3gg3..33.3gg3..
..3Gg3333gG3....
...33.33.33.....
......33........'''.split()
    for y,l in enumerate(A):
        for x,c in enumerate(l):z[y,x]='.3rpygG'.index(c)
    return z
f=fl();save(np.hstack([f]*9),GP,'graphics/object_events/pics/people/blue/flower.png')
jasc('graphics/object_events/palettes/blue/flower.pal',[(0,255,0),GB[3],GB[1],GB[0],GB[2],GB[1],GB[2]]);jasc('graphics/object_events/palettes/blue/flower_color.pal',[(0,255,0),(72,16,56),(232,48,112),(255,160,200),(255,232,96),(120,216,88),(48,144,64)]);THINGS.append(('flower',16))
# ---- register them
H='include/constants/event_objects.h';OB='src/data/object_events/object_event_';s=rd(H)
if 'BLUE_KID' not in s:
    s=s.replace('    NUM_OBJ_EVENT_GFX,\n',''.join(f'    OBJ_EVENT_GFX_BLUE_{n.upper()},\n' for n,_ in THINGS)+'    OBJ_EVENT_GFX_BLUE_BLOOM,\n    NUM_OBJ_EVENT_GFX,\n',1)
    s=s.replace('#define OBJ_EVENT_PAL_TAG_KANTO_RED 0x1A8F\n','#define OBJ_EVENT_PAL_TAG_KANTO_RED 0x1A8F\n// The four-shade world. The same order as in src/blue_world.c\n'+''.join(f'#define OBJ_EVENT_PAL_TAG_BLUE_{n.upper()} 0x{0x1AA0+i:X}\n' for i,(n,_) in enumerate(THINGS))+f'#define OBJ_EVENT_PAL_TAG_BLUE_BLOOM 0x{0x1AA0+len(THINGS):X}\n',1);wr(H,s)
    P=lambda n:''.join(w.capitalize() for w in n.split('_'))
    def after(f,mark,t):s=rd(f);assert mark in s,(f,mark);wr(f,s.replace(mark,mark+t,1))
    after(OB+'graphics.h',re.search(r'const u16 gObjectEventPal_KantoRed.*\n',rd(OB+'graphics.h'))[0],''.join(f'const u32 gObjectEventPic_Blue{P(n)}[] = INCGFX_U32("graphics/object_events/pics/people/blue/{n}.png", ".4bpp", "-mwidth {z//8} -mheight {z//8}");\nconst u16 gObjectEventPal_Blue{P(n)}[] = INCGFX_U16("graphics/object_events/palettes/blue/{n}.pal", ".gbapal");\n' for n,z in THINGS))
    after(OB+'pic_tables.h',re.search(r'static const struct SpriteFrameImage sPicTable_KantoRed\[\] = \{\n.*\n\};\n',rd(OB+'pic_tables.h'))[0],''.join(f'static const struct SpriteFrameImage sPicTable_Blue{P(n)}[] = {{\n    overworld_ascending_frames(gObjectEventPic_Blue{P(n)}, {z//8}, {z//8}),\n}};\n' for n,z in THINGS))
    src=re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KantoRed = \{.*?\n\};\n',rd(OB+'graphics_info.h'),re.S)[0]
    def inf(n,z,pt=None):
        t=src.replace('_KantoRed',f'_Blue{P(n)}').replace('PAL_TAG_KANTO_RED','PAL_TAG_BLUE_'+(pt or n).upper())
        if z==16:t=t.replace('.size = 512','.size = 128').replace('.width = 32','.width = 16').replace('.height = 32','.height = 16').replace('32x32','16x16').replace('SHADOW_SIZE_M','SHADOW_SIZE_S')
        if n in('flower','bloom'):t=t.replace('.inanimate = FALSE','.inanimate = TRUE')
        if n=='bloom':t=t.replace('sPicTable_BlueBloom','sPicTable_BlueFlower')
        return t
    after(OB+'graphics_info.h',src,''.join(inf(n,z) for n,z in THINGS)+inf('bloom',16))
    N2=[n for n,_ in THINGS]+['bloom']
    after(OB+'graphics_info_pointers.h','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_KantoRed;\n',''.join(f'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Blue{P(n)};\n' for n in N2))
    m=re.search(r'    \[OBJ_EVENT_GFX_KANTO_RED\].*\n',rd(OB+'graphics_info_pointers.h'))[0];after(OB+'graphics_info_pointers.h',m,''.join(f'    [OBJ_EVENT_GFX_BLUE_{n.upper()}] = &gObjectEventGraphicsInfo_Blue{P(n)},\n' for n in N2))
    m=re.search(r'    \{gObjectEventPal_KantoRed, .*\n',rd('src/event_object_movement.c'))[0];after('src/event_object_movement.c',m,''.join(f'    {{gObjectEventPal_Blue{P(n)}, OBJ_EVENT_PAL_TAG_BLUE_{n.upper()}}},\n' for n,_ in THINGS)+'    {gBlueBloomPalette, OBJ_EVENT_PAL_TAG_BLUE_BLOOM},\n')
    ed('src/event_object_movement.c',('#include "constants/event_objects.h"\n','#include "constants/event_objects.h"\n#include "blue_world.h"\n'),('    if (IsPlayerPalette(sObjectEventSpritePalettes[index].tag))','    if (BlueWorld_GetColorPalette(sObjectEventSpritePalettes[index].tag) != NULL)\n        return BlueWorld_GetColorPalette(sObjectEventSpritePalettes[index].tag);\n    if (IsPlayerPalette(sObjectEventSpritePalettes[index].tag))'))
names=[n for n,_ in THINGS]
wr('include/blue_world.h','''#ifndef GUARD_BLUE_WORLD_H
#define GUARD_BLUE_WORLD_H

extern const u16 gBlueBloomPalette[];

bool32 InBlueWorld(void);
const u16 *BlueWorld_GetColorPalette(u16 tag);
const u16 *BlueWorld_Shades(const u16 *palette, u16 *buffer, u32 count);
const u16 *BlueWorld_BattlePalette(const u16 *palette, u16 *buffer, bool32 enemy);
void BlueWorld_BlankBattleBg(void);
bool32 BlueWorld_LoadMessageBox(u32 bg, u16 tile, u8 paletteOffset);
bool32 BlueWorld_LoadWindow(u32 bg, u16 tile, u8 paletteOffset);

#endif // GUARD_BLUE_WORLD_H
''')
wr('src/blue_world.c','''#include "global.h"
#include "battle.h"
#include "bg.h"
#include "blue_world.h"
#include "event_data.h"
#include "main.h"
#include "overworld.h"
#include "palette.h"
#include "constants/event_objects.h"
#include "constants/map_groups.h"
#include "constants/rgb.h"
#include "constants/vars.h"

// The world with four shades: everything there is drawn in the colours of the first handheld,
// only the player, the Pokemon of the player and the Nexus Device keep theirs.

#define BLUE_IN_COLOR 6 // VAR_BLUE_STATE: from here on the colours have come to that world

static const u16 sShades[] = {RGB(28, 31, 26), RGB(17, 24, 14), RGB(6, 13, 10), RGB(1, 3, 4)};
static const u32 sBox_Gfx[] = INCGFX_U32("graphics/text_window/blue_message.png", ".4bpp");
static const u32 sWindow_Gfx[] = INCGFX_U32("graphics/text_window/blue_window.png", ".4bpp");
static const u16 sBox_Pal[] = INCGFX_U16("graphics/text_window/blue_message.png", ".gbapal");
const u16 gBlueBloomPalette[] = INCGFX_U16("graphics/object_events/palettes/blue/flower_color.pal", ".gbapal");

// The same order as OBJ_EVENT_PAL_TAG_BLUE_BOY and so on
static const u16 sColors[][16] =
{
'''+''.join(f'    INCGFX_U16("graphics/object_events/palettes/blue/{n}_color.pal", ".gbapal"),\n' for n in names)+'''};

bool32 InBlueWorld(void)
{
    return gSaveBlock1Ptr->location.mapGroup == MAP_GROUP(MAP_BLUE_TOWN);
}

const u16 *BlueWorld_GetColorPalette(u16 tag)
{
    if (tag < OBJ_EVENT_PAL_TAG_BLUE_BOY || tag >= OBJ_EVENT_PAL_TAG_BLUE_BOY + ARRAY_COUNT(sColors) || VarGet(VAR_BLUE_STATE) < BLUE_IN_COLOR)
        return NULL;
    return sColors[tag - OBJ_EVENT_PAL_TAG_BLUE_BOY];
}

const u16 *BlueWorld_Shades(const u16 *palette, u16 *buffer, u32 count)
{
    for (u32 i = 0; i < count; i++)
    {
        u32 light = GET_R(palette[i]) * 77 + GET_G(palette[i]) * 151 + GET_B(palette[i]) * 28;

        light /= 256;
        buffer[i] = sShades[light >= 24 ? 0 : light >= 15 ? 1 : light >= 7 ? 2 : 3];
    }
    return buffer;
}

const u16 *BlueWorld_BattlePalette(const u16 *palette, u16 *buffer, bool32 enemy)
{
    if (!enemy || !InBlueWorld())
        return palette;
    return BlueWorld_Shades(palette, buffer, 16);
}

// Battles there happen on an empty screen
void BlueWorld_BlankBattleBg(void)
{
    if (InBlueWorld())
        FillPalette(sShades[0], BG_PLTT_ID(2), 3 * PLTT_SIZE_4BPP);
}

static bool32 InTheField(void)
{
    return InBlueWorld() && !gMain.inBattle && gMain.callback2 == CB2_Overworld;
}

bool32 BlueWorld_LoadMessageBox(u32 bg, u16 tile, u8 paletteOffset)
{
    if (!InTheField())
        return FALSE;
    LoadBgTiles(bg, sBox_Gfx, 0x1C0, tile);
    LoadPalette(sBox_Pal, paletteOffset, PLTT_SIZE_4BPP);
    return TRUE;
}

bool32 BlueWorld_LoadWindow(u32 bg, u16 tile, u8 paletteOffset)
{
    if (!InTheField())
        return FALSE;
    LoadBgTiles(bg, sWindow_Gfx, 0x120, tile);
    LoadPalette(sBox_Pal, paletteOffset, PLTT_SIZE_4BPP);
    return TRUE;
}
''')
# ---- the box: a plain double line, little balls in the corners
WP=[(0,255,0),GB[0],GB[3],GB[1],GB[2],GB[3],GB[1],GB[0],GB[2]]+[GB[3]]*7     # 1 paper, 2 ink, 3 the soft shadow of the letters
CORNER=['..2222..','.211112.','21122112','21222212','21222212','21122112','.211112.','..2222..'];HZ=['11111111','22222222','11111111','11111111','22222222','11111111','11111111','11111111'];VT=['12112111']*8
t=lambda L:np.array([[0 if c=='.' else int(c) for c in l] for l in L]);Z=np.zeros((8,8),int);one=np.ones((8,8),int)
c=t(CORNER);h=t(HZ);v=t(VT);cr=c[:,::-1];vr=v[:,::-1]
T=[Z,c,Z,h,h,h,cr,v,Z,one,vr,Z,Z,Z];a=np.zeros((16,56),int)
for i,q in enumerate(T):a[i//7*8:i//7*8+8,i%7*8:i%7*8+8]=q
save(a,WP,'graphics/text_window/blue_message.png')
a=np.zeros((24,24),int)
for i,q in enumerate([c,h,cr,v,one,vr,c[::-1],h[::-1],cr[::-1]]):a[i//3*8:i//3*8+8,i%3*8:i%3*8+8]=q
save(a,WP,'graphics/text_window/blue_window.png')
ed('src/text_window.c',('void LoadMessageBoxGfx(u8 windowId, u16 destOffset, u8 palOffset)\n{\n','void LoadMessageBoxGfx(u8 windowId, u16 destOffset, u8 palOffset)\n{\n    if (BlueWorld_LoadMessageBox(GetWindowAttribute(windowId, WINDOW_BG), destOffset, palOffset))\n        return;\n'),('void LoadWindowGfx(u8 windowId, u8 frameId, u16 destOffset, u8 palOffset)\n{\n','void LoadWindowGfx(u8 windowId, u8 frameId, u16 destOffset, u8 palOffset)\n{\n    if (BlueWorld_LoadWindow(GetWindowAttribute(windowId, WINDOW_BG), destOffset, palOffset))\n        return;\n'),('#include "global.h"\n','#include "global.h"\n#include "blue_world.h"\n'))
ed('src/nexus_dialogue.c',('    return (gMain.callback2 == CB2_Overworld || gMain.callback2 == CB2_OverworldBasic)\n','    return !InBlueWorld() && (gMain.callback2 == CB2_Overworld || gMain.callback2 == CB2_OverworldBasic)\n'),('#include "text_window.h"\n','#include "text_window.h"\n#include "blue_world.h"\n'))
# ---- battles
s=rd('src/battle_gfx_sfx_util.c')
if 'blue_world.h' not in s:
    s=s.replace('#include "global.h"\n','#include "global.h"\n#include "blue_world.h"\n',1)
    a='''    LoadPalette(paletteData, paletteOffset, PLTT_SIZE_4BPP);
    LoadPalette(paletteData, BG_PLTT_ID(8) + BG_PLTT_ID(battler), PLTT_SIZE_4BPP);
''';i=s.index(a);assert s.count(a)>=1;s=s[:i]+'''    u16 shades[16];
    paletteData = BlueWorld_BattlePalette(paletteData, shades, !IsOnPlayerSide(battler));
'''+s[i:]
    a='''    paletteData = GetMonSpritePalFromSpeciesAndPersonality(targetSpecies, isShiny, personalityValue);
    LoadPalette(paletteData, paletteOffset, PLTT_SIZE_4BPP);
''';assert a in s;s=s.replace(a,a.replace('    LoadPalette(','    u16 shades[16];\n    paletteData = BlueWorld_BattlePalette(paletteData, shades, !IsOnPlayerSide(battlerAtk));\n    LoadPalette('),1)
    a='    LoadSpritePaletteWithTag(GetTrainerFrontPicPalette(trainerPicId), GetTrainerPicTag(trainerPicId, TRUE));\n';assert a in s;s=s.replace(a,'    u16 shades[16];\n    LoadSpritePaletteWithTag(BlueWorld_BattlePalette(GetTrainerFrontPicPalette(trainerPicId), shades, TRUE), GetTrainerPicTag(trainerPicId, TRUE));\n',1);wr('src/battle_gfx_sfx_util.c',s)
s=rd('src/battle_bg.c')
if 'BlueWorld' not in s:
    s=s.replace('#include "global.h"\n','#include "global.h"\n#include "blue_world.h"\n',1)
    a='            LoadPalette(tinted, BG_PLTT_ID(2), sizeof(tinted));\n    }\n';assert a in s;s=s.replace(a,a+'    BlueWorld_BlankBattleBg();\n',1)
    a='        LoadPalette(gBattleEnvironmentInfo[GetBattleEnvironmentOverride()].palette, BG_PLTT_ID(2), 3 * PLTT_SIZE_4BPP);\n';assert a in s;s=s.replace(a,a+'        BlueWorld_BlankBattleBg();\n',1);wr('src/battle_bg.c',s)
# ---- trainer class and picture
ed('include/constants/trainers.h',('    TRAINER_PIC_STAR_LEADER,\n','    TRAINER_PIC_STAR_LEADER,\n    TRAINER_PIC_BLUE_GHOST,\n'),('    TRAINER_CLASS_PAINTER_FRLG,\n','    TRAINER_CLASS_PAINTER_FRLG,\n    TRAINER_CLASS_TOWER,\n'))
ed('src/battle_main.c',('    [TRAINER_CLASS_CHANNELER_FRLG] =       { _("CHANNELER"), 8 },\n','    [TRAINER_CLASS_CHANNELER_FRLG] =       { _("CHANNELER"), 8 },\n    [TRAINER_CLASS_TOWER] =                { _("TOWER"), 1 },\n'))
s=rd('src/data/graphics/trainers.h')
if 'BlueGhost' not in s:
    for rx in(r'const u32 gTrainerFrontPic_StarLeader.*\nconst u16 gTrainerPalette_StarLeader.*\n',r'    \[TRAINER_PIC_STAR_LEADER\] =\n    \{\n.*?\n    \},\n'):m=re.search(rx,s,re.S if 'PIC_STAR' in rx else 0)[0];s=s.replace(m,m+m.replace('StarLeader','BlueGhost').replace('STAR_LEADER','BLUE_GHOST').replace('star_leader','blue_ghost'),1)
    wr('src/data/graphics/trainers.h',s)
# ---- music: three voices and a hiss, written for this place
NN={n:i for i,n in enumerate('C C# D D# E F F# G G# A A# B'.split())}
def key(n):m=re.match(r'([A-G]#?)(\d)',n);return NN[m[1]]+12*(int(m[2])+1)
def track(lab,voice,vol,notes,tempo=None,gate=.8,pan=0):
    D=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,28,30,32,36,40,42,44,48,52,54,56,60,64,66,68,72,76,78,80,84,88,90,92,96]
    o=f'{lab}:\n\t.byte KEYSH, 0\n'+(f'\t.byte TEMPO, {tempo//2}\n' if tempo else '')+f'\t.byte VOICE, {voice}, VOL, {vol}, PAN, c_v{pan:+d}\n{lab}Loop:\n'
    for n,l in notes:
        if n!='-':g=max(d for d in D if d<=max(1,l*gate));o+=f'\t.byte N{g:02d}, {key(n)}, 100\n'
        while l>0:w=max(d for d in D if d<=l);o+=f'\t.byte W{w:02d}\n';l-=w
    return o+f'\t.byte GOTO\n\t.4byte {lab}Loop\n\t.byte FINE\n\t.align 2\n'
def seq(t,l):
    o=[]
    for w in t.split():
        if ':' in w:n,k=w.split(':');o.append((n,int(float(k)*24)))
        else:o.append((w,l))
    return o
E=12
A1='A4 E5 C5 E5 G#4 E5 C5 E5 A4 F5 C5 F5 G4 E5 B4 E5 F4 C5 A4 C5 F#4 D#5 A4 D#5 E4 B4 G#4 D5 F5 E5 D#5 E5 '
A2='A4 E5 C5 E5 G#4 E5 C5 E5 G4 D#5 A#4 D#5 F#4 D5 A4 D5 F4 C5 G#4 C5 E4 C5 A4 C5 B3 F4 G#4 D5 E4 G#4 B4 E5 '
tl=seq(A1*2+A2+A1,E);tc=seq('-:16 C6:2 B5:2 A5:2 G#5:2 A5:3 C6:1 B5:4 E5:2 D#5:2 D5:2 D#5:1 F5:1 E5:4 D5:2 B4:2 -:16',24);tb=seq(('A2 G#2 F2 E2 D2 D#2 E2 E2 '*2+'A2 G#2 G2 F#2 F2 E2 E2 E2 '+'A2 G#2 F2 E2 D2 D#2 E2 E2 '),48)
wl=seq('-:1 E5:.5 F5:.5 E5:1 B4:1 -:4 -:1 D#5:.5 E5:.5 D#5:1 A4:1 -:4 -:1 G5:.5 F#5:.5 F5:1 C5:1 -:2 B4:1 A#4:1 A4:2 G#4:2 -:4',24);wc=seq('A4:.5 -:3.5 A#4:.5 -:3.5 '*4,24);wb=seq('A2:4 A#2:4 A2:4 G#2:4 F2:4 F#2:4 E2:4 E2:4',24)
cl=seq('A4 C#5 E5 A5 E5 C#5 E5 C#5 F#4 A4 C#5 F#5 C#5 A4 C#5 A4 D4 F#4 A4 D5 A4 F#4 A4 F#4 E4 G#4 B4 E5 D5 B4 G#4 B4 '*4,E)
cc=seq('E5:1.5 F#5:.5 A5:1 E5:1 C#5:3 E5:1 F#5:1.5 E5:.5 D5:1 F#5:1 E5:3 -:1 A5:1.5 G#5:.5 F#5:1 E5:1 C#5:2 E5:2 D5:1 C#5:1 B4:1 G#4:1 A4:3 -:1 '*2,24);cb=seq('A2:1 E3:1 A2:1 E3:1 F#2:1 C#3:1 F#2:1 C#3:1 D3:1 A2:1 D3:1 A2:1 E2:1 B2:1 E3:1 G#2:1 '*4,24)
hs=lambda p,n:seq(p*n,E)
V='''	.align 2
BlueChipVoices: @ two pulses, a wave, noise
	.byte 1, 60, 0, 0
	.4byte 2
	.byte 0, 3, 7, 2
	.byte 2, 60, 0, 0
	.4byte 1
	.byte 0, 2, 5, 2
	.byte 3, 60, 0, 0
	.4byte ProgrammableWaveData_3
	.byte 0, 7, 15, 1
	.byte 4, 60, 0, 0
	.4byte 0
	.byte 0, 1, 0, 0
	.byte 1, 60, 0, 0
	.4byte 2
	.byte 0, 1, 4, 1
	.align 2
'''
def song(n,L):return ''.join(L)+f'{n}::\n\t.byte {len(L)}, 0, 10, 0\n\t.4byte BlueChipVoices, '+', '.join(re.match(r'\w+',x)[0] for x in L)+'\n\t.align 2\n\n'
S_=V+song('mus_blue_town',[track('BlueTown0',1,90,tl,104,.7,-20),track('BlueTown1',0,64,tc,None,.95,20),track('BlueTown2',2,110,tb,None,.9),track('BlueTown3',3,30,hs('- - C5 - - - C5 C5 ',16))])
S_+=song('mus_blue_tower',[track('BlueTower0',1,84,wl,84,.9,-20),track('BlueTower1',4,50,wc,None,.9,24),track('BlueTower2',2,110,wb,None,.95)])
S_+=song('mus_blue_color',[track('BlueColor0',1,78,cl,132,.6,-20),track('BlueColor1',0,84,cc,None,.85,16),track('BlueColor2',2,110,cb,None,.7),track('BlueColor3',3,44,hs('- - C5 - - - C5 - - - C5 - - C5 C5 - ',8))])
for l in(tl,tc,tb,wl,wb,wc,cl,cc,cb):print(sum(q for _,q in l)/96,end=' ')
wr('sound/blue_songs.inc','	.include "sound/MPlayDef.s"\n'+S_)
ed('data/sound_data.s',('	.include "sound/omnexion_songs.inc"\n','	.include "sound/omnexion_songs.inc"\n	.include "sound/blue_songs.inc"\n'))
ed('sound/song_table.inc',('	song mus_multiverse_opening, MUSIC_PLAYER_BGM, 0\n','	song mus_multiverse_opening, MUSIC_PLAYER_BGM, 0\n	song mus_blue_town, MUSIC_PLAYER_BGM, 0\n	song mus_blue_tower, MUSIC_PLAYER_BGM, 0\n	song mus_blue_color, MUSIC_PLAYER_BGM, 0\n'))
ed('include/constants/songs.h',('#define MUS_MULTIVERSE_OPENING 617\n','#define MUS_MULTIVERSE_OPENING 617\n#define MUS_BLUE_TOWN 618 // the four-shade world\n#define MUS_BLUE_TOWER 619\n#define MUS_BLUE_COLOR 620\n'))
# ---- Dotbone and Dotowak: they kept their four shades
IP=None
for a,b in(('cubone','dotbone'),('marowak','dotowak')):
    d=R+'graphics/pokemon/'+b;os.makedirs(d,exist_ok=True);src=R+'graphics/pokemon/'+a
    for f in('anim_front','back','overworld'):
        i=Image.open(f'{src}/{f}.png');i.save(f'{d}/{f}.png',bits=4)
    open(d+'/footprint.png','wb').write(open(src+'/footprint.png','rb').read())
    for f in('normal','shiny','overworld_normal','overworld_shiny'):
        q=np.array([[int(v) for v in l.split()] for l in open(f'{src}/{f.replace("shiny","normal")}.pal').read().split('\n')[3:19]]);r=np.sort(lum(q[1:]));k=shades(q[1:],(r[11],r[7],r[3]))
        G2=GB if 'shiny' not in f else [(248,248,248),(168,168,168),(88,88,96),(16,16,24)]
        jasc(f'graphics/pokemon/{b}/{f}.pal',[tuple(q[0])]+[G2[z] for z in k])
    ic=Image.open(f'{src}/icon.png');z=np.array(ic);pi=np.array(ic.getpalette()[:48]).reshape(-1,3);best=None
    for n in range(6):
        p=f'graphics/pokemon/icon_palettes/pal{n}.pal'
        if not os.path.exists(R+p):continue
        q=np.array([[int(v) for v in l.split()] for l in rd(p).split('\n')[3:19]],float);D=((q[None,1:]-np.array(GB,float)[:,None])**2).sum(2);e=D.min(1).sum()
        if best is None or e<best[0]:best=(e,n,D.argmin(1)+1,q)
    sh=shades(pi);w=np.where(z>0,best[2][sh][z],0);save(w,best[3],f'graphics/pokemon/{b}/icon.png');IP=best[1];print(b,'icon palette',IP)
s=rd('include/constants/species.h')
if 'DOTBONE' not in s:
    wr('include/constants/species.h',s.replace('    SPECIES_QUASARC,\n','    SPECIES_QUASARC,\n    SPECIES_DOTBONE,\n    SPECIES_DOTOWAK,\n'))
    g=rd('src/data/graphics/pokemon.h');g0=rd('src/data/pokemon/species_info/gen_1_families.h');mv='src/data/pokemon/species_info/multiverse_families.h';m=rd(mv);add=''
    lines=re.findall(r'^.*(?:Eclume|eclume).*\n',g,re.M);blk=''.join(l.replace('Eclume',n).replace('eclume',n.lower()) for n in('Dotbone','Dotowak') for l in lines);last=re.findall(r'^.*(?:Quasarc|quasarc).*\n',g,re.M)[-1];print(blk[:900]);wr('src/data/graphics/pokemon.h',g.replace(last,last+blk,1))
    for A,B_ in(('CUBONE','DOTBONE'),('MAROWAK','DOTOWAK')):
        i=g0.index(f'    [SPECIES_{A}] =');j=g0.index('\n    },\n',i)+8;t=g0[i:j];a,b=A.capitalize(),B_.capitalize()
        lv=re.search(r'\.levelUpLearnset = (\w+)',t)[1];te=re.search(r'\.teachableLearnset = (\w+)',t)[1];eg=re.search(r'\.eggMoveLearnset = (\w+)',t)
        t=re.sub(r'(gMon\w+_|FOOTPRINT\(|OverworldPalette_|gObjectEvent\w+_|sPicTable_|gShiny\w+_)'+a+r'\b',lambda q:q[1]+b,t).replace(f'[SPECIES_{A}]',f'[SPECIES_{B_}]').replace(f'_("{a}")',f'_("{b}")').replace('SPECIES_MAROWAK}','SPECIES_DOTOWAK}');t=re.sub(r'\.iconPalIndex = .*',f'.iconPalIndex = {IP},',t);t=t.replace('SPECIES_MAROWAK_ALOLA','SPECIES_DOTOWAK')
        t=re.sub(r'\.categoryName = .*','.categoryName = _("Four Shade"),',t)
        ds=('It walked out of a world that has only\\\\n"\n            "four shades and never took on a fifth.\\\\n"\n            "Other POKéMON stare at it. It stares\\\\n"\n            "right back.' if A=='CUBONE' else 'It throws its bone in a straight line of\\\\n"\n            "squares. It cannot see the colour red,\\\\n"\n            "or any other, and says it does not miss\\\\n"\n            "them.')
        t=re.sub(r'\.description = COMPOUND_STRING\(.*?"\),','.description = COMPOUND_STRING(\n            "'+ds+'"),',t,count=1,flags=re.S);add+='\n'+t;print(re.findall(r'.*(?:Cubone|Marowak|CUBONE|MAROWAK).*',t))
    k=m.rindex('    },')+7;wr(mv,m[:k]+add+m[k:])
