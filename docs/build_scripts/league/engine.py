"""Victory Road and the LEAGUE's square, engine side: a torch that burns down while you walk, seven bowls, the great flame"""
import sys,json,re,os,pickle;sys.path[:0]=['/home/claude/w/league','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def need(s,a,b,n=1):assert a in s,a;return s if b in s else s.replace(a,b,n)
C=lambda h:tuple(int(h[i:i+2],16)//8*8 for i in(0,2,4))
def pic(a,pal,n):
    P=(list(pal)+[(0,0,0)]*16)[:16];i=Image.fromarray(np.asarray(a).astype(np.uint8),'P');i.putpalette([v for c in P for v in c]);D='graphics/field_effects/pics/ambient/';i.save(R+D+n+'.png',bits=4)
    open(R+D+n+'.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in P))
ZV=pickle.load(open('/home/claude/w/league/cave.pkl','rb'));ZL=pickle.load(open('/home/claude/w/league/plaza.pkl','rb'))
raw_=lambda z,x,y:int(z['g'][y,x]);low=lambda z,x,y:raw_(z,x,y)&0x3FF
picmap.write(ZV,'ChampionHalls','champion_halls','LAYOUT_CHAMPION_HALLS');picmap.write(ZL,'LeagueSquare','league_square','LAYOUT_LEAGUE_SQUARE','InitTilesetAnim_LeagueSquare')
s=rd('src/data/valley_border.h');s=re.sub(r'static const u16 sValleyBorder_League\[.*\n','',s);wr('src/data/valley_border.h',s+'static const u16 sValleyBorder_League[32] = {%s};\n'%', '.join('0x%X'%v for v in ZL['SK']))
s=rd('src/tileset_anims.c')
if 'LeagueSquare' not in s:
    s=s.replace('extern const u32 gTilesetTiles_Aerie[];\n','extern const u32 gTilesetTiles_Aerie[];\nextern const u32 gTilesetTiles_LeagueSquare[];\n').replace('// end of the valley\n','''
static void TilesetAnim_LeagueSquare(u16 timer)
{
    if (timer % 16 == 0) // the clouds are in no hurry
        sValleyDrift++;
    AnimateValley(gTilesetTiles_LeagueSquare);
}

void InitTilesetAnim_LeagueSquare(void)
{
    InitTilesetAnim_MirrorPlain();
    sPrimaryTilesetAnimCallback = TilesetAnim_LeagueSquare;
}
// end of the valley
''');wr('src/tileset_anims.c',s)
ed('include/tileset_anims.h',('void InitTilesetAnim_Aerie(void);','void InitTilesetAnim_Aerie(void);\nvoid InitTilesetAnim_LeagueSquare(void);'))
s=rd('src/windward.c')
if 'LEAGUE_SQUARE' not in s:
    s=need(s,' || gMapHeader.mapLayoutId == LAYOUT_STILLWORLD;',' || gMapHeader.mapLayoutId == LAYOUT_STILLWORLD || gMapHeader.mapLayoutId == LAYOUT_LEAGUE_SQUARE;');s=need(s,'    else if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n','    else if (gMapHeader.mapLayoutId == LAYOUT_LEAGUE_SQUARE)\n        border = sValleyBorder_League;\n    else if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n');wr('src/windward.c',s)
ed('src/overworld.c',('    case MAPSEC_CORRUPTED_WORLD:\n    case MAPSEC_STILLWORLD:\n','    case MAPSEC_LEAGUE: // always the last light of the day\n    case MAPSEC_CORRUPTED_WORLD:\n    case MAPSEC_STILLWORLD:\n'))
# ---- pictures: flames
FP=[(0,255,0)]+[C(c) for c in('a82818','e85020','f89030','f8d048','fff8c0')]
def flame(w,h,f,n=4,big=0):
    """tongues of fire: a wide foot, and tips that lick up one after the other"""
    Y,X=np.mgrid[0:h,0:w];a=np.zeros((h,w),int);ph=f/n*2*np.pi;t=1-(Y+.5)/h
    T=((0,.40,1.0,0),(-.20,.26,.66,1.9),(.21,.25,.72,3.7),(-.31,.16,.44,.8),(.32,.16,.40,2.6)) if big else ((0,.5,1.0,0),(-.16,.3,.6,2.2),(.17,.3,.55,4.1))
    F=np.zeros((h,w))-9
    for off,wd,tall,p in T:
        ht=tall*(.86+.14*np.sin(ph+p));u=t/ht;cx=(w-1)/2+off*w*(1-.35*u)+np.sin(ph+p+u*3.4)*u*w*.07
        prof=np.where(u<.22,.62+1.72*np.clip(u,0,1),np.clip(1-(u-.22)/.78,0,1)**.72)*wd*w*.5;F=np.maximum(F,np.where((u<1)&(prof>.3),(prof-np.abs(X-cx))/(wd*w*.5),-9))
    for k,c in ((1,0),(2,.17),(3,.38),(4,.6),(5,.8)):a[(F>c)&(t<(1,1,.95,.8,.6,.42)[k])]=k
    for i in range(4 if big else 1):                       # sparks
        z=(f+i)%4;y_=int(h*(.30-.07*z)-(i%2)*h*.04);x_=int(w*(.5+.3*np.sin(i*2.1+1)+.02*z))
        if 0<=y_<h and 0<=x_<w and a[y_,x_]==0:a[y_,x_]=4;
    return a
pic(np.concatenate([flame(16,16,f) for f in range(4)]),FP,'torch_flame');pic(np.concatenate([flame(64,64,f,big=1) for f in range(4)]),FP,'great_flame')
a=np.zeros((8,24),int);Y,X=np.mgrid[0:8,0:8];r=np.hypot(X-3.5,Y-3.5)
for k,(o,i) in enumerate(((1,2),(3,4),(5,6))):a[:,k*8:k*8+8][r<2.6]=o;a[:,k*8:k*8+8][r<1.3]=i
pic(a,[(0,255,0)]+[C(c) for c in('f05080','ffd0e0','f8b830','fff8c0','48b8f0','d8f8ff')],'firework')
s=rd('src/data/torch.h') if os.path.exists(R+'src/data/torch.h') else ''
BR=[(8,42),(36,42),(5,27),(39,26),(7,10),(36,10),(22,7)]
wr('src/data/torch.h','// Written by docs/build_scripts/league: the seven bowls of Victory Road, and what one looks like when it burns\nstatic const u8 sBowls[][2] = {%s};\n\n#define BOWL_BURNS_TOP 0x%X\n#define BOWL_BURNS     0x%X\n#define ETERNAL_FLAME_X 22\n#define ETERNAL_FLAME_Y 56\n'%(', '.join('{%d, %d}'%b for b in BR),raw_(ZV,0,59),raw_(ZV,0,60)))
s=rd('src/multiverse_ambient.c')
if 'UpdateTorch' not in s:
    s=need(s,'static void UpdateHighlands(void)\n{','''// ---- Victory Road: it is dark, and the torch burns down with every step. The square of the LEAGUE: the great flame

#define TAG_TORCH_FLAME 0x5358
#define TAG_GREAT_FLAME 0x5359
#define TAG_FIREWORK    0x535A
#define TORCH_FULL      44

static const u32 sTorchFlame_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/torch_flame.png", ".4bpp");
static const u32 sGreatFlame_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/great_flame.png", ".4bpp");
static const u16 sTorchFlame_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/torch_flame.pal", ".gbapal");
static const u32 sFirework_Gfx[] = INCGFX_U32("graphics/field_effects/pics/ambient/firework.png", ".4bpp", "-mwidth 1 -mheight 1");
static const u16 sFirework_Pal[] = INCGFX_U16("graphics/field_effects/pics/ambient/firework.pal", ".gbapal");

#include "data/torch.h"

static EWRAM_DATA u16 sTorchSpot = 0; // the last square the player stood on

static u32 GetTorchLight(void)
{
    u32 left = VarGet(VAR_TORCH);

    return left == 0 ? 7 : left <= 6 ? 6 : left <= 12 ? 5 : left <= 20 ? 4 : left <= 28 ? 3 : left <= 36 ? 2 : 1;
}

// callnative, when the map is entered
void Torch_Enter(void)
{
    sTorchSpot = 0xFFFF;
    SetFlashLevel(GetTorchLight());
}

// callnative
void Torch_Fill(void)
{
    VarSet(VAR_TORCH, TORCH_FULL);
}

// callnative. VAR_RESULT: how many bowls burn
void Torch_CountBowls(void)
{
    gSpecialVar_Result = 0;
    for (u32 i = 0; i < ARRAY_COUNT(sBowls); i++)
        gSpecialVar_Result += FlagGet(FLAG_VICTORY_BOWL_1 + i) != 0;
}

// callnative: the bowls that burn get their fire on the map
void Torch_DrawBowls(void)
{
    for (u32 i = 0; i < ARRAY_COUNT(sBowls); i++)
    {
        u16 *block = &gBackupMapLayout.map[(sBowls[i][1] + MAP_OFFSET) * gBackupMapLayout.width + sBowls[i][0] + MAP_OFFSET];

        if (!FlagGet(FLAG_VICTORY_BOWL_1 + i))
            continue;
        block[0] = BOWL_BURNS;
        block[-gBackupMapLayout.width] = BOWL_BURNS_TOP;
    }
}

// data[0]: 0 on a bowl, 1 in the player's hand
static void SpriteCB_TorchFlame(struct Sprite *sprite)
{
    sprite->oam.tileNum = sprite->sBase + ((sAmbientClock / 7 + sprite->data[1]) & 3) * 4;
    if (sprite->data[0])
    {
        struct Sprite *player = &gSprites[gPlayerAvatar.spriteId];
        u32 facing = GetPlayerFacingDirection();

        sprite->x = player->x + player->x2 + (facing == DIR_WEST ? -7 : facing == DIR_NORTH ? 9 : facing == DIR_EAST ? 7 : -9);
        sprite->y = player->y + player->y2 - 7;
        sprite->subpriority = facing == DIR_NORTH ? player->subpriority + 1 : 0;
        sprite->invisible = VarGet(VAR_TORCH) == 0 || (VarGet(VAR_TORCH) <= 6 && sAmbientClock % 16 < 5) || player->invisible;
    }
    else if (ScreenX(sprite) < -24 || ScreenX(sprite) > DISPLAY_WIDTH + 24 || ScreenY(sprite) < -24 || ScreenY(sprite) > DISPLAY_HEIGHT + 24)
    {
        DestroySprite(sprite);
    }
}

static void UpdateTorch(void)
{
    static const struct OamData sOam16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 2};
    u32 i, k, palette, spot = gSaveBlock1Ptr->pos.x | gSaveBlock1Ptr->pos.y << 8, left = VarGet(VAR_TORCH);
    struct Sprite *sprite;
    s32 x, y;

    if (spot != sTorchSpot)
    {
        if (sTorchSpot != 0xFFFF && left != 0)
        {
            VarSet(VAR_TORCH, left - 1);
            if (left == 7)
                PlaySE(SE_M_EMBER);
            if (left == 1)
                PlaySE(SE_M_SAND_ATTACK);
        }
        sTorchSpot = spot;
    }
    if (GetFlashLevel() != GetTorchLight())
    {
        SetFlashLevel(GetTorchLight());
        CpuFill32(0, gScanlineEffectRegBuffers, sizeof(gScanlineEffectRegBuffers)); // the edge of the bigger circle
        WriteFlashScanlineEffectBuffer(GetTorchLight());
    }
    if (sAmbientClock % 8 != 3 || !LoadGfx(sTorchFlame_Gfx, sizeof(sTorchFlame_Gfx), TAG_TORCH_FLAME) || !HasRoom(3, 0))
        return;
    palette = LoadPal(sTorchFlame_Pal, TAG_TORCH_FLAME);
    if (palette == 0xFF)
        return;
    for (i = 0; i <= ARRAY_COUNT(sBowls) + 1; i++) // the bowls, the eternal flame, the torch
    {
        bool32 shown = FALSE, hand = i == ARRAY_COUNT(sBowls) + 1;

        if (i < ARRAY_COUNT(sBowls) && !FlagGet(FLAG_VICTORY_BOWL_1 + i))
            continue;
        for (k = 0; k < MAX_SPRITES; k++)
            shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_TorchFlame && gSprites[k].data[2] == i;
        if (shown)
            continue;
        if (hand)
            GetMapSpot(0, 0, &x, &y, 0);
        else if (!GetMapSpot((i < ARRAY_COUNT(sBowls) ? sBowls[i][0] : ETERNAL_FLAME_X) * 16 + 8, (i < ARRAY_COUNT(sBowls) ? sBowls[i][1] : ETERNAL_FLAME_Y) * 16 - 19, &x, &y, 20))
            continue;
        sprite = CreateAmbientSprite(&sOam16, TAG_TORCH_FLAME, palette, SpriteCB_TorchFlame, x, y, 1);
        if (sprite == NULL)
            return;
        sprite->data[0] = hand;
        sprite->data[1] = i;
        sprite->data[2] = i;
        if (hand)
            sprite->coordOffsetEnabled = gSprites[gPlayerAvatar.spriteId].coordOffsetEnabled;
    }
}

#define GREAT_BOWL_X 392
#define GREAT_BOWL_Y 390

static void SpriteCB_GreatFlame(struct Sprite *sprite)
{
    sprite->oam.tileNum = sprite->sBase + (sAmbientClock / 6 & 3) * 64;
    if (ScreenX(sprite) < -60 || ScreenX(sprite) > DISPLAY_WIDTH + 60 || ScreenY(sprite) < -60 || ScreenY(sprite) > DISPLAY_HEIGHT + 60)
        DestroySprite(sprite);
}

// data[0]: frames, data[1]: which way, data[2]: how fast
static void SpriteCB_Firework(struct Sprite *sprite)
{
    s32 t = ++sprite->data[0], far = sprite->data[2] * (64 - (64 - min(t, 64)) * (64 - min(t, 64)) / 64) / 32;

    sprite->x2 = Cos(sprite->data[1], far);
    sprite->y2 = Sin(sprite->data[1], far) + t * t / 160;
    sprite->invisible = (t > 34 && t % 4 < 2) || (ArePlayerFieldControlsLocked() && ScreenY(sprite) > 100);
    if (t > 54)
        DestroySprite(sprite);
}

static void UpdateLeagueSquare(void)
{
    static const struct OamData sOam64 = {.shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 1};
    static const struct OamData sOam8 = {.shape = SPRITE_SHAPE(8x8), .size = SPRITE_SIZE(8x8), .priority = 0};
    struct Sprite *sprite;
    u32 palette, i, colour;
    s32 x, y;

    LoadPal(sTorchFlame_Pal, TAG_TORCH_FLAME); // before the crowd takes all the colours
    LoadPal(sFirework_Pal, TAG_FIREWORK);
    UpdateLeaves();
    if (VarGet(VAR_LEAGUE_STATE) < 2)
        return;
    if (sAmbientClock % 8 == 3 && CountSprites(SpriteCB_GreatFlame) == 0 && GetMapSpot(GREAT_BOWL_X, GREAT_BOWL_Y, &x, &y, 40) && LoadGfx(sGreatFlame_Gfx, sizeof(sGreatFlame_Gfx), TAG_GREAT_FLAME))
    {
        palette = LoadPal(sTorchFlame_Pal, TAG_TORCH_FLAME);
        if (palette != 0xFF)
            CreateAmbientSprite(&sOam64, TAG_GREAT_FLAME, palette, SpriteCB_GreatFlame, x, y, 2);
    }
    if (sAmbientClock % 96 == 40 && HasRoom(12, 0) && LoadGfx(sFirework_Gfx, sizeof(sFirework_Gfx), TAG_FIREWORK))
    {
        palette = LoadPal(sFirework_Pal, TAG_FIREWORK);
        if (palette == 0xFF)
            return;
        x = 30 + Random() % (DISPLAY_WIDTH - 60);
        y = 16 + Random() % 30;
        colour = Random() % 3;
        for (i = 0; i < 12; i++)
        {
            sprite = CreateAmbientSprite(&sOam8, TAG_FIREWORK, palette, SpriteCB_Firework, x, y, 0);
            if (sprite == NULL)
                return;
            sprite->oam.tileNum += (colour + i % 2) % 3;
            sprite->data[1] = i * 256 / 12;
            sprite->data[2] = i % 2 ? 15 : 9;
        }
    }
}

static void UpdateHighlands(void)
{''')
    s=need(s,'    else if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n        UpdateStillworld();\n','    else if (gMapHeader.mapLayoutId == LAYOUT_CHAMPION_HALLS)\n        UpdateTorch();\n    else if (gMapHeader.mapLayoutId == LAYOUT_LEAGUE_SQUARE)\n        UpdateLeagueSquare();\n    else if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n        UpdateStillworld();\n')
    s=need(s,'    case MAPSEC_STILLWORLD: // nothing flies here until','    case MAPSEC_VICTORY_ROAD:\n        return;\n    case MAPSEC_STILLWORLD: // nothing flies here until')
    s=need(s,'&& gMapHeader.mapLayoutId != LAYOUT_CROWNREACH) || ScreenY(sprite)','&& gMapHeader.mapLayoutId != LAYOUT_CROWNREACH && gMapHeader.mapLayoutId != LAYOUT_LEAGUE_SQUARE) || ScreenY(sprite)')
    s=need(s,'#include "fieldmap.h"\n','#include "fieldmap.h"\n#include "scanline_effect.h"\n')
    wr('src/multiverse_ambient.c',s)
ed('src/battle_setup.c',('    if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n        return BATTLE_ENVIRONMENT_STILLWORLD;\n','    if (gMapHeader.mapLayoutId == LAYOUT_CHAMPION_HALLS)\n        return BATTLE_ENVIRONMENT_CHAMPION_HALLS;\n    if (gMapHeader.mapLayoutId == LAYOUT_LEAGUE_SQUARE)\n        return BATTLE_ENVIRONMENT_LEAGUE_SQUARE;\n    if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n        return BATTLE_ENVIRONMENT_STILLWORLD;\n'))
def env_(NAME,Camel,folder,move,typ):
    s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_STILLWORLD\] =.*?\n    \},\n',s,re.S)[0]
    if f'ENVIRONMENT_{NAME}]' in s:return
    t=m.replace('ENVIRONMENT_STILLWORLD]',f'ENVIRONMENT_{NAME}]').replace('(Stillworld)',f'({Camel})').replace('Palette_Stillworld','Palette_'+Camel).replace('_("Stillworld")',f'_("{Camel}")').replace('MOVE_POWER_GEM',move).replace('TYPE_ROCK',typ);wr('src/data/battle_environment.h',s.replace(m,m+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if '_Stillworld[' in l);assert b in s,f;wr(f,s.replace(b,b+'\n'+b.replace('_Stillworld[',f'_{Camel}[').replace('/stillworld/',f'/{folder}/')))
    ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_STILLWORLD,\n',f'    BATTLE_ENVIRONMENT_STILLWORLD,\n    BATTLE_ENVIRONMENT_{NAME},\n'))
env_('CHAMPION_HALLS','ChampionHalls','champion_halls','MOVE_POWER_GEM','TYPE_ROCK');env_('LEAGUE_SQUARE','LeagueSquare','league_square','MOVE_ENERGY_BALL','TYPE_GRASS')
s=rd('include/constants/vars.h');s=re.sub(r'#define VAR_ROUTE125_STATE( +)(0x\w+).*',r'#define VAR_TORCH                                        \2 // steps until the torch is out (Victory Road)',s);s=re.sub(r'#define VAR_ROUTE124_STATE( +)(0x\w+).*',r'#define VAR_LEAGUE_STATE                                 \2 // 0 not there yet, 1 beat the friend on the square, 2 lit the great bowl, 3.. in the palace',s);assert 'VAR_TORCH ' in s and 'VAR_LEAGUE_STATE' in s;wr('include/constants/vars.h',s)
free=open('/home/claude/w/free_flags.txt').read().split()[35:]
s=rd('include/constants/flags.h')
if 'FLAG_VICTORY_BOWL_1' not in s:
    ids={}
    def num(f):
        m=re.search(r'#define '+f+r'\s+\((\w+) \+ (0x\w+)\)',s);return (int(m[2],16),m[1]) if m else (-1,'')
    fl=sorted([f for f in free if num(f)[0]>=0],key=lambda f:num(f)[::-1]);run=next(fl[i:i+7] for i in range(len(fl)-7) if all(num(fl[i+k])==(num(fl[i])[0]+k,num(fl[i])[1]) for k in range(7)));rest=[f for f in free if f not in run]
    i=s.rindex('#endif');wr('include/constants/flags.h',s[:i]+'// Victory Road and the LEAGUE\n'+''.join(f'#define FLAG_{k:<24}{v}\n' for k,v in list(zip([f'VICTORY_BOWL_{k}' for k in range(1,8)],run))+list(zip(('ITEM_VICTORY_1','ITEM_VICTORY_2','ITEM_VICTORY_3','MISSION_LEAGUE_ACTIVE','MISSION_LEAGUE_DONE'),rest)))+'\n'+s[i:]);open('/home/claude/w/league/used_flags.txt','w').write('\n'.join(run+rest[:5]))
f=R+'src/data/region_map/region_map_sections.json';j=json.load(open(f))
if not any(e['id']=='MAPSEC_LEAGUE' for e in j['map_sections']):j['map_sections'].append(dict(id='MAPSEC_LEAGUE',name='THE LEAGUE'))
json.dump(j,open(f,'w'),indent=2,ensure_ascii=False)

j=json.load(open(R+'src/data/heal_locations.json'))
if not any(h['id']=='HEAL_LOCATION_VICTORY_ROAD' for h in j['heal_locations']):j['heal_locations'].append(dict(id='HEAL_LOCATION_VICTORY_ROAD',map='MAP_CHAMPION_HALLS',x=22,y=28,respawn_map='MAP_CHAMPION_HALLS',respawn_npc='LOCALID_VIC_HEALER',respawn_x=21,respawn_y=28));json.dump(j,open(R+'src/data/heal_locations.json','w'),indent=2)
