"""The palace of the LEAGUE, engine side"""
import sys,json,re,os,pickle;sys.path[:0]=['/home/claude/w/pal','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap,faces
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def need(s,a,b,n=1):assert a in s,a;return s if b in s else s.replace(a,b,n)
RM=[('lobby','Lobby'),('stone','Stone'),('dojo','Dojo'),('books','Books'),('stage','Stage'),('garden','Garden')]
ZZ={m:pickle.load(open(f'/home/claude/w/pal/{m}.pkl','rb')) for m,_ in RM};low=lambda z,x,y:int(z['g'][y,x])&0x3FF
for m,n in RM:picmap.write(ZZ[m],'Palace'+n,'palace_'+m,'LAYOUT_PALACE_'+n.upper())
D='src/data/object_events/'
for k,n in enumerate(faces.WHO):
    N=n.capitalize();(a,p),(b,q)=faces.make(n);faces.save(a,p,R+f'graphics/trainers/front_pics/{n.lower()}.png');faces.save(b,q,R+f'graphics/object_events/pics/people/multiverse_test/{n.lower()}.png');open(R+f'graphics/object_events/palettes/{n.lower()}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in q))
    s=rd('src/data/graphics/trainers.h')
    if '_'+N+'[]' not in s:
        l='\n'.join(x for x in s.split('\n') if '_Sevrin[]' in x);s=need(s,l,l+'\n'+l.replace('Sevrin',N).replace('sevrin',n.lower()));i=s.index('    [TRAINER_PIC_SEVRIN] =');j=s.index('    },\n',i)+7;s=s[:j]+s[i:j].replace('SEVRIN',n).replace('Sevrin',N)+s[j:];wr('src/data/graphics/trainers.h',s)
    ed('include/constants/trainers.h',('    TRAINER_PIC_COUNT,\n',f'    TRAINER_PIC_{n},\n    TRAINER_PIC_COUNT,\n')) if f'TRAINER_PIC_{n},' not in rd('include/constants/trainers.h') else 0
    s=rd('include/constants/event_objects.h')
    if f'OBJ_EVENT_GFX_{n},' not in s:s=need(s,'    OBJ_EVENT_GFX_SEVRIN,\n',f'    OBJ_EVENT_GFX_SEVRIN,\n    OBJ_EVENT_GFX_{n},\n');s=need(s,'#define OBJ_EVENT_PAL_TAG_SEVRIN 0x1abc\n',f'#define OBJ_EVENT_PAL_TAG_SEVRIN 0x1abc\n#define OBJ_EVENT_PAL_TAG_{n} 0x{0x1abd+k:x}\n');wr('include/constants/event_objects.h',s)
    s=rd(D+'object_event_graphics.h')
    if f'gObjectEventPic_{N}[]' not in s:wr(D+'object_event_graphics.h',s.rstrip()+f'\n\nconst u32 gObjectEventPic_{N}[] = INCGFX_U32("graphics/object_events/pics/people/multiverse_test/{n.lower()}.png", ".4bpp", "-mwidth 4 -mheight 4");\nconst u16 gObjectEventPal_{N}[] = INCGFX_U16("graphics/object_events/palettes/{n.lower()}.pal", ".gbapal");\n')
    s=rd(D+'object_event_pic_tables.h');a_='static const struct SpriteFrameImage sPicTable_Sevrin[] = {\n    overworld_ascending_frames(gObjectEventPic_Sevrin, 4, 4),\n};\n'
    if f'sPicTable_{N}[]' not in s:wr(D+'object_event_pic_tables.h',need(s,a_,a_+a_.replace('Sevrin',N)))
    s=rd(D+'object_event_graphics_info.h')
    if f'Info_{N} ' not in s:i=s.index('const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Sevrin');j=s.index('};\n',i)+3;wr(D+'object_event_graphics_info.h',s[:j]+s[i:j].replace('Sevrin',N).replace('SEVRIN',n)+s[j:])
    s=rd(D+'object_event_graphics_info_pointers.h')
    if f'Info_{N};' not in s:s=need(s,'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Sevrin;\n',f'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Sevrin;\nextern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_{N};\n');s=need(s,'    [OBJ_EVENT_GFX_SEVRIN] = &gObjectEventGraphicsInfo_Sevrin,\n',f'    [OBJ_EVENT_GFX_SEVRIN] = &gObjectEventGraphicsInfo_Sevrin,\n    [OBJ_EVENT_GFX_{n}] = &gObjectEventGraphicsInfo_{N},\n');wr(D+'object_event_graphics_info_pointers.h',s)
    s=rd('src/event_object_movement.c')
    if f'gObjectEventPal_{N},' not in s:wr('src/event_object_movement.c',need(s,'    {gObjectEventPal_Sevrin, OBJ_EVENT_PAL_TAG_SEVRIN},\n',f'    {{gObjectEventPal_Sevrin, OBJ_EVENT_PAL_TAG_SEVRIN}},\n    {{gObjectEventPal_{N}, OBJ_EVENT_PAL_TAG_{n}}},\n'))
def env_(NAME,Camel,folder,move,typ):
    s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_STILLWORLD\] =.*?\n    \},\n',s,re.S)[0]
    if f'ENVIRONMENT_{NAME}]' in s:return
    t=m.replace('ENVIRONMENT_STILLWORLD]',f'ENVIRONMENT_{NAME}]').replace('(Stillworld)',f'({Camel})').replace('Palette_Stillworld','Palette_'+Camel).replace('_("Stillworld")',f'_("{Camel}")').replace('MOVE_POWER_GEM',move).replace('TYPE_ROCK',typ);wr('src/data/battle_environment.h',s.replace(m,m+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if '_Stillworld[' in l);assert b in s,f;wr(f,s.replace(b,b+'\n'+b.replace('_Stillworld[',f'_{Camel}[').replace('/stillworld/',f'/{folder}/')))
    ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_STILLWORLD,\n',f'    BATTLE_ENVIRONMENT_STILLWORLD,\n    BATTLE_ENVIRONMENT_{NAME},\n'))
for (m,n),mv,ty in zip(RM[1:],('MOVE_EARTH_POWER','MOVE_AURA_SPHERE','MOVE_SHADOW_BALL','MOVE_MOONBLAST','MOVE_ENERGY_BALL'),('TYPE_GROUND','TYPE_FIGHTING','TYPE_GHOST','TYPE_FAIRY','TYPE_GRASS')):
    env_('PALACE_'+n.upper(),'Palace'+n,'pal_'+m,mv,ty)
    s=rd('src/battle_setup.c');t=f'    if (gMapHeader.mapLayoutId == LAYOUT_PALACE_{n.upper()})\n        return BATTLE_ENVIRONMENT_PALACE_{n.upper()};\n'
    if t not in s:wr('src/battle_setup.c',need(s,'    if (gMapHeader.mapLayoutId == LAYOUT_CHAMPION_HALLS)\n',t+'    if (gMapHeader.mapLayoutId == LAYOUT_CHAMPION_HALLS)\n'))
# ---- candles in the library, moving lights on the stage
s=rd('src/multiverse_ambient.c')
if 'UpdatePalace' not in s:
    s=need(s,'static void UpdateHighlands(void)\n{','''// ---- the palace of the LEAGUE: candles in the library, two lights that wander over the stage

static void SpriteCB_StageLight(struct Sprite *sprite)
{
    u32 t = sAmbientClock + sprite->data[0] * 160;

    sprite->x2 = Sin((t * 2 / 3) & 0xFF, 74);
    sprite->y2 = Sin((t + 40) & 0xFF, 26);
}

static void UpdatePalace(void)
{
    static const u8 sCandles[][2] = {{5, 5}, {11, 5}, {5, 14}, {11, 14}};
    static const struct OamData sOam16 = {.shape = SPRITE_SHAPE(16x16), .size = SPRITE_SIZE(16x16), .priority = 1};
    static const struct OamData sOamLight = {.objMode = ST_OAM_OBJ_BLEND, .shape = SPRITE_SHAPE(64x64), .size = SPRITE_SIZE(64x64), .priority = 2};
    struct Sprite *sprite;
    u32 i, k, palette;
    s32 x, y;

    if (sAmbientClock % 8 != 3)
        return;
    if (gMapHeader.mapLayoutId == LAYOUT_PALACE_STAGE)
    {
        if (CountSprites(SpriteCB_StageLight) != 0 || !HasRoom(2, 0) || !LoadGfx(sSearchlight_Gfx, sizeof(sSearchlight_Gfx), TAG_SEARCHLIGHT))
            return;
        palette = LoadPal(sSearchlight_Pal, TAG_LIGHT_PAL);
        GetMapSpot(136, 160, &x, &y, 0);
        for (i = 0; i < 2 && palette != 0xFF; i++)
        {
            sprite = CreateAmbientSprite(&sOamLight, TAG_SEARCHLIGHT, palette, SpriteCB_StageLight, x, y, 200);
            if (sprite != NULL)
                sprite->data[0] = i;
        }
        return;
    }
    if (!LoadGfx(sTorchFlame_Gfx, sizeof(sTorchFlame_Gfx), TAG_TORCH_FLAME) || (palette = LoadPal(sTorchFlame_Pal, TAG_TORCH_FLAME)) == 0xFF)
        return;
    for (i = 0; i < ARRAY_COUNT(sCandles); i++)
    {
        bool32 shown = FALSE;

        for (k = 0; k < MAX_SPRITES; k++)
            shown |= gSprites[k].inUse && gSprites[k].callback == SpriteCB_TorchFlame && gSprites[k].data[2] == i;
        if (shown || !HasRoom(1, 0) || !GetMapSpot(sCandles[i][0] * 16 + 8, sCandles[i][1] * 16 - 16, &x, &y, 16))
            continue;
        sprite = CreateAmbientSprite(&sOam16, TAG_TORCH_FLAME, palette, SpriteCB_TorchFlame, x, y, 1);
        if (sprite != NULL)
        {
            sprite->data[1] = i;
            sprite->data[2] = i;
        }
    }
}

static void UpdateHighlands(void)
{''')
    s=need(s,'    else if (gMapHeader.mapLayoutId == LAYOUT_CHAMPION_HALLS)\n','    else if (gMapHeader.mapLayoutId == LAYOUT_PALACE_BOOKS || gMapHeader.mapLayoutId == LAYOUT_PALACE_STAGE)\n        UpdatePalace();\n    else if (gMapHeader.mapLayoutId == LAYOUT_CHAMPION_HALLS)\n');wr('src/multiverse_ambient.c',s)
s=rd('include/constants/vars.h');s=re.sub(r'#define VAR_ROUTE123_STATE( +)(0x\w+).*',r'#define VAR_LEAGUE_RUN                                   \2 // how many of the LEAGUE were beaten since the lobby (5: the CHAMPION)',s);s=s.replace('2 lit the great bowl, 3.. in the palace','2 lit the great bowl, 10 CHAMPION, 11 outside with the friend, 12 the credits have run');assert 'VAR_LEAGUE_RUN' in s and '12 the credits' in s;wr('include/constants/vars.h',s)
# ---- the credits begin with this game
s=rd('src/data/credits.h')
if 'MULTIVERSE' not in s:
    s=need(s,'_("POKéMON EMERALD VERSION");','_("POKéMON MULTIVERSE");')
    s=need(s,'static const u8 sCreditsText_Director[]                       = _("Director");\n','static const u8 sCreditsText_Director[]                       = _("Director");\n'+''.join(f'static const u8 sCreditsText_Mv{i}[] = _("{t}");\n' for i,t in enumerate(('A game by','SmokingArmy','Worlds, story and new creatures','for everyone who looks up at night','Built on','pret: pokeemerald','RHH: pokeemerald-expansion','Resources','Team Aqua’s Asset Repo','Coffee Cup','and the tile artists of DeviantArt','A fan game. Not for sale.','The original game was made by'))))
    a='static const struct CreditsEntry sCreditsEntry_Director                         = {12,  TRUE, sCreditsText_Director};\n';s=need(s,a,a+''.join(f'static const struct CreditsEntry sCreditsEntry_Mv{i} = {{{x}, {"TRUE" if h else "FALSE"}, sCreditsText_Mv{i}}};\n' for i,(x,h) in enumerate(((11,1),(9,0),(1,1),(0,0),(12,1),(7,0),(3,0),(11,1),(5,0),(10,0),(0,0),(3,0),(2,1)))))
    pg=lambda n,*e:f'    [{n}] = {{\n'+''.join('        '+('_' if q is None else f'&sCreditsEntry_Mv{q}')+',\n' for q in e)+'    },\n'
    for n in('MV_1','MV_2','MV_3','MV_4','MV_5'):s=need(s,'    PAGE_DIRECTOR,\n',f'    PAGE_{n},\n    PAGE_DIRECTOR,\n') if f'PAGE_{n},' not in s else s
    s=need(s,'    [PAGE_DIRECTOR] = {\n',pg('PAGE_MV_1',None,0,1,None,None)+pg('PAGE_MV_2',None,2,3,None,None)+pg('PAGE_MV_3',None,4,5,6,None)+pg('PAGE_MV_4',7,8,9,10,None)+pg('PAGE_MV_5',None,11,None,12,None)+'    [PAGE_DIRECTOR] = {\n');wr('src/data/credits.h',s)
