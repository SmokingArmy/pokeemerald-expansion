"""Dragon Gym, engine side: the old dragon that changes its bed when a drum calls"""
import sys,json,re,os,pickle;sys.path[:0]=['/home/claude/w/dragym','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap,prev
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def need(s,a,b,n=1):assert a in s,a;return s if b in s else s.replace(a,b,n)
ZT=pickle.load(open('/home/claude/w/dragym/tower.pkl','rb'));ZC=pickle.load(open('/home/claude/w/crown/crown.pkl','rb'));LV=json.load(open('/home/claude/w/dragym/level.json'))
picmap.write(ZT,'CrownGym','crown_gym','LAYOUT_CROWN_GYM','InitTilesetAnim_CrownGym')
s=rd('src/data/valley_border.h');s=re.sub(r'static const u16 sValleyBorder_CrownGym\[.*\n','',s);wr('src/data/valley_border.h',s+'static const u16 sValleyBorder_CrownGym[32] = {%s};\n'%', '.join('0x%X'%v for v in ZT['SK']))
s=rd('src/tileset_anims.c')
if 'CrownGym' not in s:
    s=s.replace('extern const u32 gTilesetTiles_Aerie[];\n','extern const u32 gTilesetTiles_Aerie[];\nextern const u32 gTilesetTiles_CrownGym[];\n')
    s=s.replace('// end of the valley\n','''
static void TilesetAnim_CrownGym(u16 timer)
{
    AnimateValley(gTilesetTiles_CrownGym);
}

void InitTilesetAnim_CrownGym(void)
{
    InitTilesetAnim_MirrorPlain();
    sPrimaryTilesetAnimCallback = TilesetAnim_CrownGym;
}
// end of the valley
''');wr('src/tileset_anims.c',s)
ed('include/tileset_anims.h',('void InitTilesetAnim_Aerie(void);','void InitTilesetAnim_Aerie(void);\nvoid InitTilesetAnim_CrownGym(void);'))
s=rd('src/windward.c')
if 'CROWN_GYM' not in s:s=need(s,'    else if (gMapHeader.mapLayoutId == LAYOUT_CROWNREACH)\n','    else if (gMapHeader.mapLayoutId == LAYOUT_CROWN_GYM)\n        border = sValleyBorder_CrownGym;\n    else if (gMapHeader.mapLayoutId == LAYOUT_CROWNREACH)\n');wr('src/windward.c',s)
ed('src/summit.c',('gMapHeader.mapLayoutId == LAYOUT_CROWNREACH;','gMapHeader.mapLayoutId == LAYOUT_CROWNREACH\n        || gMapHeader.mapLayoutId == LAYOUT_CROWN_GYM;'))
# ---- the dragon
g=ZT['g'];PC=ZT['PIECE'];ORD=['NS','EW','NE','ES','SW','NW','HN','HE','HS','HW','TN','TE','TS','TW'];low=lambda x,y:int(g[y,x])&0x3FF
t='// Written by docs/build_scripts/dragym: the beds of the old dragon (tail first, in squares of 2x2) and what it looks like\n#define DRAGON_FIRST_BED %d\n\n'%LV['s0']
t+='static const u8 sBeds[][15][2] =\n{\n'+''.join('    {'+', '.join('{%d, %d}'%tuple(q) for q in p)+'},\n' for p in LV['B'])+'};\n\nstatic const u8 sBedLength[] = {'+', '.join(str(len(p)) for p in LV['B'])+'};\n\n'
t+='static const u16 sDragonPieces[][4] =\n{\n'+''.join('    {'+', '.join('0x%X'%low(PC[n][0]+i%2,PC[n][1]+i//2) for i in range(4))+'}, // '+n+'\n' for n in ORD)+'};\n'
wr('src/data/dragon_gym.h',t)
wr('src/dragon_gym.c','''// The Dragon Gym of Crownreach: red decks in a dark tower, and an old dragon that lies between them.
// People walk over its back. Every drum calls it to another bed. VAR_TEMP_9 holds the bed, counted from the first one.
#include "global.h"
#include "event_data.h"
#include "event_scripts.h"
#include "field_camera.h"
#include "fieldmap.h"
#include "random.h"
#include "script.h"
#include "sound.h"
#include "task.h"
#include "constants/songs.h"
#include "constants/vars.h"

#include "data/dragon_gym.h"

enum { NORTH_, EAST_, SOUTH_, WEST_ };
enum { PIECE_STRAIGHT = 0, PIECE_CORNER = 2, PIECE_HEAD = 6, PIECE_TAIL = 10 };

static u32 GetBed(void)
{
    return (VarGet(VAR_TEMP_9) + DRAGON_FIRST_BED) % ARRAY_COUNT(sBeds);
}

static u32 GetDirection(const u8 *from, const u8 *to)
{
    if (to[1] < from[1])
        return NORTH_;
    if (to[0] > from[0])
        return EAST_;
    if (to[1] > from[1])
        return SOUTH_;
    return WEST_;
}

// Which piece lies on square i when the dragon reaches from square 'tail' to square 'head' of its bed?
static u32 GetPiece(u32 bed, u32 i, u32 tail, u32 head)
{
    u32 back, front;

    if (i == head)
        return PIECE_HEAD + (i == 0 ? GetDirection(sBeds[bed][0], sBeds[bed][1]) : GetDirection(sBeds[bed][i - 1], sBeds[bed][i]));
    front = GetDirection(sBeds[bed][i], sBeds[bed][i + 1]);
    if (i == tail)
        return PIECE_TAIL + front;
    back = GetDirection(sBeds[bed][i], sBeds[bed][i - 1]);
    if ((back + 2) % 4 == front)
        return PIECE_STRAIGHT + front % 2;
    if (back > front)
    {
        u32 swap = back;

        back = front;
        front = swap;
    }
    return PIECE_CORNER + (back == NORTH_ && front == WEST_ ? 3 : back);
}

static const u8 sOutside[] = {2, 0, 1, 3}; // where it bends, one quarter of the square is empty

static void SetSquare(u32 bed, u32 i, s32 piece, bool32 draw)
{
    for (u32 k = 0; k < 4; k++)
    {
        s32 x = sBeds[bed][i][0] * 2 + k % 2, y = sBeds[bed][i][1] * 2 + k / 2;
        u32 block;
        bool32 beside = piece >= PIECE_CORNER && piece < PIECE_HEAD && k == sOutside[piece - PIECE_CORNER];

        if (piece < 0) // nothing but the dark again
            block = gMapHeader.mapLayout->map[x + y * gMapHeader.mapLayout->width] | MAPGRID_IMPASSABLE;
        else
            block = sDragonPieces[piece][k] | (3 << MAPGRID_ELEVATION_SHIFT) | (piece >= PIECE_HEAD || beside ? MAPGRID_IMPASSABLE : 0);
        MapGridSetMetatileEntryAt(x + MAP_OFFSET, y + MAP_OFFSET, block);
        if (draw)
            CurrentMapDrawMetatileAt(x + MAP_OFFSET, y + MAP_OFFSET);
    }
}

// callnative
void DragonGym_Draw(void)
{
    u32 bed = GetBed();

    for (u32 i = 0; i < sBedLength[bed]; i++)
        SetSquare(bed, i, GetPiece(bed, i, 0, sBedLength[bed] - 1), FALSE);
}

#define tBed   data[0]
#define tNext  data[1]
#define tStep  data[2]
#define tTimer data[3]

// First it slips off its old bed, tail last; then it comes up out of the dark, head first
static void Task_DragonMoves(u8 taskId)
{
    s16 *data = gTasks[taskId].data;
    u32 bed = tBed, length;

    SetCameraPanning(0, tTimer % 4 < 2);
    if (++tTimer % (tNext >= 0 ? 2 : 4) != 0)
        return;
    length = sBedLength[bed];
    if (tNext >= 0) // away
    {
        if (tStep < length)
        {
            SetSquare(bed, tStep, -1, TRUE);
            tStep++;
            if (tStep < length - 1)
                SetSquare(bed, tStep, PIECE_TAIL + GetDirection(sBeds[bed][tStep], sBeds[bed][tStep + 1]), TRUE);
        }
        else if (++tStep > length + 6)
        {
            tBed = tNext;
            tNext = -1;
            tStep = 0;
            PlaySE(SE_M_DRAGON_RAGE);
        }
        return;
    }
    if (tStep < length)
    {
        SetSquare(bed, tStep, GetPiece(bed, tStep, 0, tStep), TRUE);
        if (tStep > 0)
            SetSquare(bed, tStep - 1, GetPiece(bed, tStep - 1, 0, tStep), TRUE);
        tStep++;
        return;
    }
    SetCameraPanning(0, 0);
    InstallCameraPanAheadCallback();
    DestroyTask(taskId);
    ScriptContext_Enable();
}

// special, then waitstate: VAR_0x8004 = the bed the drum calls it to. VAR_RESULT: FALSE if it lies there already
void DragonGym_Call(void)
{
    u32 bed = GetBed(), next = gSpecialVar_0x8004;
    u8 taskId;

    gSpecialVar_Result = bed != next;
    taskId = CreateTask(Task_DragonMoves, 80);
    gTasks[taskId].tBed = bed;
    gTasks[taskId].tNext = next;
    if (bed == next) // it only lifts its head and sighs
    {
        gTasks[taskId].tNext = -1;
        gTasks[taskId].tStep = sBedLength[bed];
    }
    SetCameraPanningCallback(NULL);
    VarSet(VAR_TEMP_9, (next + ARRAY_COUNT(sBeds) - DRAGON_FIRST_BED) % ARRAY_COUNT(sBeds));
}
''')
f='data/specials.inc';s=rd(f)
if 'DragonGym_Call' not in s:i=s.rindex('\tdef_special ');j=s.index('\n',i)+1;wr(f,s[:j]+'\tdef_special DragonGym_Call\n'+s[j:])
# ---- paper lanterns, rising through the tower
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
LP=[(0,255,0)]+[C(c) for c in('fff0a8','f8c058','f08840','c04828','702020','c08828','f8f8d8')];a=np.zeros((16,16),int);Y,X=np.mgrid[0:16,0:16]
w=np.interp(np.arange(16),[1,2,5,9,11,12],[3,4.4,5.6,5.6,4.4,3]);m=(np.abs(X-7.5)<=w[:,None])&(Y>=1)&(Y<=12);a[m]=3;a[m&(np.abs(X-7.5)<3.4)]=2;a[m&(np.abs(X-7.5)<1.6)&(Y>3)&(Y<11)]=1;a[m&(Y%3==0)&(np.abs(X-7.5)>=1.6)]=4;e=m&~(np.roll(m,1,1)&np.roll(m,-1,1));a[e]=5;a[1,5:11]=6;a[12,5:11]=6;a[13:16,7]=4;a[13:15,8]=3
i=Image.fromarray(a.astype(np.uint8),'P');i.putpalette([v for c in (LP+[(0,0,0)]*16)[:16] for v in c]);i.save(R+'graphics/field_effects/pics/ambient/paper_lantern.png',bits=4)
open(R+'graphics/field_effects/pics/ambient/paper_lantern.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in (LP+[(0,0,0)]*16)[:16]))
s=rd('src/multiverse_ambient.c')
if 'PaperLantern' not in s:
    s=need(s,'static void UpdateSummitland(void)\n{','''// ---- paper lanterns in the Dragon Gym

#define TAG_LANTERN 0x5351

static const u32 sPaperLantern_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/paper_lantern.png", ".4bpp");
static const u16 sPaperLantern_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/paper_lantern.pal", ".gbapal");
static const struct OamData sOam_Lantern = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};

// data[0]: frames, data[1]: phase, data[2]: frames per pixel
static void SpriteCB_PaperLantern(struct Sprite *sprite)
{
    if (++sprite->data[0] % sprite->data[2] == 0)
        sprite->y--;
    sprite->x2 = Sin((sprite->data[0] + sprite->data[1]) & 0xFF, 5);
    sprite->invisible = ArePlayerFieldControlsLocked() && ScreenY(sprite) > 100;
    if (ScreenY(sprite) < -12 || ScreenY(sprite) > DISPLAY_HEIGHT + 60 || ScreenX(sprite) < -40 || ScreenX(sprite) > DISPLAY_WIDTH + 40)
        DestroySprite(sprite);
}

static void UpdatePaperLanterns(void)
{
    u32 palette;
    struct Sprite *sprite;

    if (sAmbientClock % 80 != 7 || CountSprites(SpriteCB_PaperLantern) >= 4 || !HasRoom(2, 0) || !LoadGfx(sPaperLantern_Gfx, sizeof(sPaperLantern_Gfx), TAG_LANTERN))
        return;
    palette = LoadPal(sPaperLantern_Pal, TAG_LANTERN);
    if (palette == 0xFF)
        return;
    sprite = CreateAmbientSprite(&sOam_Lantern, TAG_LANTERN, palette, SpriteCB_PaperLantern, Random() % DISPLAY_WIDTH, DISPLAY_HEIGHT + 12, 1);
    if (sprite != NULL)
    {
        sprite->data[1] = Random() & 0xFF;
        sprite->data[2] = 2 + Random() % 2;
    }
}

static void UpdateSummitland(void)
{''').replace('''        UpdateRollingStones();
    else
''','''        UpdateRollingStones();
    else if (gMapHeader.mapLayoutId == LAYOUT_CROWN_GYM)
        UpdatePaperLanterns();
    else
''');assert '        UpdatePaperLanterns();' in s;wr('src/multiverse_ambient.c',s)
# ---- battle background
s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_STAR_GYM\] =.*?\n    \},\n',s,re.S)[0]
if 'DRAGON_GYM' not in s:
    t=m.replace('STAR_GYM','DRAGON_GYM').replace('Observatory','Dragon Gym').replace('StarGym','DragonGym').replace('MOVE_PSYCHIC','MOVE_DRAGON_PULSE').replace('TYPE_PSYCHIC','TYPE_DRAGON');wr('src/data/battle_environment.h',s.replace(m,m+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if 'StarGym' in l);assert b in s;wr(f,s.replace(b,b+'\n'+b.replace('StarGym','DragonGym').replace('star_gym','dragon_gym')))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_STAR_GYM,\n','    BATTLE_ENVIRONMENT_STAR_GYM,\n    BATTLE_ENVIRONMENT_DRAGON_GYM,\n'))
ed('src/battle_setup.c',('    if (InSummitland())\n','    if (gMapHeader.mapLayoutId == LAYOUT_CROWN_GYM)\n        return BATTLE_ENVIRONMENT_DRAGON_GYM;\n    if (InSummitland())\n'))
ed('src/battle_bg.c',('gBattleEnvironment == BATTLE_ENVIRONMENT_STAR_GYM','gBattleEnvironment == BATTLE_ENVIRONMENT_STAR_GYM || gBattleEnvironment == BATTLE_ENVIRONMENT_DRAGON_GYM'))
# ---- the LEADER's pictures
def dup(p,pairs):
    s=rd(p)
    if 'DragonLeader' in s or 'DRAGON_LEADER' in s:return
    pairs=[b for a in pairs for b in([a] if a in s else [l+'\n' for l in a.split('\n') if l])]
    for a in pairs:assert a in s,(p,a);s=s.replace(a,a+a.replace('SkyLeader','DragonLeader').replace('SKY_LEADER','DRAGON_LEADER').replace('sky_leader','dragon_leader'),1)
    wr(p,s)
def lines(p,pat):return ''.join(l+'\n' for l in rd(p).split('\n') if re.search(pat,l))
def block(p,pat):return re.search(pat,rd(p),re.S)[0]
D='src/data/object_events/'
dup('include/constants/trainers.h',['    TRAINER_PIC_SKY_LEADER,\n']);dup('src/data/graphics/trainers.h',[lines('src/data/graphics/trainers.h',r'^const.*SkyLeader'),block('src/data/graphics/trainers.h',r'    \[TRAINER_PIC_SKY_LEADER\] =.*?\n    \},\n')])
s=rd('include/constants/event_objects.h')
if 'DRAGON_LEADER' not in s:
    used={int(x,16) for x in re.findall(r'PAL_TAG_\w+\s+0x([0-9A-Fa-f]{4})',s)};tag=next(t for t in range(0x1A85,0x1B00) if t not in used);l=re.search(r'#define OBJ_EVENT_PAL_TAG_SKY_LEADER.*\n',s)[0]
    s=s.replace('    OBJ_EVENT_GFX_SKY_LEADER,\n','    OBJ_EVENT_GFX_SKY_LEADER,\n    OBJ_EVENT_GFX_DRAGON_LEADER,\n').replace(l,l+'#define OBJ_EVENT_PAL_TAG_DRAGON_LEADER 0x%X\n'%tag);assert s.count('DRAGON_LEADER')==2;wr('include/constants/event_objects.h',s)
dup(D+'object_event_graphics.h',[lines(D+'object_event_graphics.h','SkyLeader')]);dup(D+'object_event_graphics_info.h',[block(D+'object_event_graphics_info.h',r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_SkyLeader = \{.*?\n\};\n')]);dup(D+'object_event_pic_tables.h',[block(D+'object_event_pic_tables.h',r'static const struct SpriteFrameImage sPicTable_SkyLeader\[\] = \{.*?\};\n')])
dup(D+'object_event_graphics_info_pointers.h',[lines(D+'object_event_graphics_info_pointers.h',r'^extern.*SkyLeader'),lines(D+'object_event_graphics_info_pointers.h',r'\[OBJ_EVENT_GFX_SKY_LEADER')]);dup('src/event_object_movement.c',[lines('src/event_object_movement.c','SKY_LEADER')])
def recol(src,dst,ch):
    i=Image.open(R+src);p=i.getpalette()[:48]
    for k,v in ch.items():p[k*3:k*3+3]=C(v)
    a=np.array(i);o=Image.fromarray(a,'P');o.putpalette(p);o.save(R+dst,bits=4);return [tuple(p[k*3:k*3+3]) for k in range(16)]
recol('graphics/trainers/front_pics/expert_f.png','graphics/trainers/front_pics/dragon_leader.png',{6:'48b088',7:'207058',12:'f8d060',13:'c08020'})
q=recol('graphics/object_events/pics/people/frontier_brains/spenser.png','graphics/object_events/pics/people/multiverse_test/dragon_leader.png',{9:'e0a830',4:'207058'})
open(R+'graphics/object_events/palettes/dragon_leader.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in q))
# ---- badge: a scale of the old dragon
from PIL import ImageDraw
p=R+'graphics/trainer_card/badges.png';im=Image.open(p);a=np.array(im);_p=im.getpalette();assert not np.isin(a[:,:112],(13,14)).any();_p[39:45]=[*C('30a068'),*C('88e8a8')];im.putpalette(_p);PL=np.array(im.getpalette()[:48]).reshape(-1,3).astype(int);nr=lambda h:int(np.abs(PL[1:]-np.array(C(h))).sum(1).argmin())+1
def shield(k):return [(3+k*.7,2+k),(12-k*.7,2+k),(13-k,7),(10.5-k*.6,11-k*.3),(7.5,14-k*1.3),(4.5+k*.6,11-k*.3),(2+k,7)]
i=Image.new('L',(16,16));d=ImageDraw.Draw(i);d.polygon(shield(0),fill=nr('000000'));d.polygon(shield(1),fill=13);d.polygon([(4,3),(7,3),(7,11),(4,8)],fill=14);d.line([(7,3),(7,12)],fill=nr('f8f8f8'));d.line([(4,4),(6,3)],fill=nr('f8f8f8'));d.line([(9,6),(11,6)],fill=nr('f8d848'));d.line([(9,9),(10,9)],fill=nr('f8d848'))
a[:,112:128]=np.array(i);o_=Image.fromarray(a,'P');o_.putpalette(im.getpalette());o_.save(p,bits=4)
# ---- vars and flags
s=rd('include/constants/vars.h');s=s.replace('before the gate of Crownreach, 2 rang the bell','before the gate of Crownreach, 2 beat the LEADER');assert '2 beat the LEADER' in s;wr('include/constants/vars.h',s)
free=open('/home/claude/w/free_flags.txt').read().split()[17:]
s=rd('include/constants/flags.h')
if 'FLAG_DRAGYM_TM' not in s:i=s.rindex('#endif');wr('include/constants/flags.h',s[:i]+'// The Dragon Gym\n'+''.join(f'#define FLAG_{k:<24}{v}\n' for k,v in zip(('MISSION_DRAGYM_ACTIVE','MISSION_DRAGYM_DONE','DRAGYM_TM','ITEM_DRAGYM'),free))+'\n'+s[i:])
