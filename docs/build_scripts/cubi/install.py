import sys,re;sys.path.insert(0,'/home/claude/w/cubi')
from back import *
from make import save,GREEN
import os
R='/home/claude/repo/';N=['Cubilume','Cubivault','Cubiverse']
def ed(p,f):
    s=open(R+p).read();t=f(s);assert t!=s,p;open(R+p,'w').write(t)
def after(a,b):
    def f(s):assert s.count(a)==1,(a,s.count(a));return s.replace(a,a+b)
    return f
ed('include/constants/species.h',after('    SPECIES_LUMINEX,\n',''.join(f'    SPECIES_{n.upper()},\n' for n in N)))
ed('include/constants/pokedex.h',lambda s:s.replace('    NATIONAL_DEX_LUMINEX,\n','    NATIONAL_DEX_LUMINEX,\n'+''.join(f'    NATIONAL_DEX_{n.upper()},\n' for n in N)).replace('NATIONAL_DEX_COUNT  NATIONAL_DEX_LUMINEX','NATIONAL_DEX_COUNT  NATIONAL_DEX_CUBIVERSE'))
ed('include/constants/cries.h',after('    CRY_LUMINEX,\n',''.join(f'    CRY_{n.upper()},\n' for n in N)))
ed('sound/cry_tables.inc',lambda s:s.replace('\tcry Cry_Luminex\n','\tcry Cry_Luminex\n'+''.join(f'\tcry Cry_{n}\n' for n in N)).replace('\tcry_reverse Cry_Luminex\n','\tcry_reverse Cry_Luminex\n'+''.join(f'\tcry_reverse Cry_{n}\n' for n in N)))
c=lambda n:f'\t.align 2\nCry_{n}::\n.if TESTING == FALSE\n\t.incbin "sound/direct_sound_samples/cries/{n.lower()}.bin"\n.endif\n'
ed('sound/direct_sound_data.inc',after(c('Luminex'),''.join(map(c,N))))
def orders(s):
    a,b=s.split('const u16 gPokedexOrder_Weight[]');b,h=b.split('const u16 gPokedexOrder_Height[]')
    def i(t,k,n,before=0):
        q=f'    NATIONAL_DEX_{k},\n';assert t.count(q)==1,k;w=f'    NATIONAL_DEX_{n},\n';return t.replace(q,w+q if before else q+w)
    a=i(a,'CUBCHOO','CUBILUME');a=i(a,'CUBILUME','CUBIVAULT');a=i(a,'CUBIVAULT','CUBIVERSE')
    b=i(b,'ARON','CUBILUME');b=i(b,'CRYOGONAL','CUBIVAULT',1);b=i(b,'GOLEM','CUBIVERSE',1)
    h=i(h,'NEXSPARK','CUBILUME');h=i(h,'CRYOGONAL','CUBIVAULT');h=i(h,'VERDASTRA','CUBIVERSE')
    return a+'const u16 gPokedexOrder_Weight[]'+b+'const u16 gPokedexOrder_Height[]'+h
ed('src/data/pokemon/pokedex_orders.h',orders)
def gfx(s):
    i=s.index('    const u32 gMonFrontPic_Verdastra[]');j=s.index('    const u32 gMonFrontPic_Nexspark[]');b=s[i:j]
    return s[:j]+''.join(b.replace('Verdastra',n).replace('verdastra',n.lower()) for n in N)+s[j:]
ed('src/data/graphics/pokemon.h',gfx)
p='static const struct SpriteFrameImage sPicTable_Verdastra[] = {\n    overworld_ascending_frames(gObjectEventPic_Verdastra, 4, 4),\n};\n'
ed('src/data/object_events/object_event_pic_tables_followers.h',after(p,''.join(p.replace('Verdastra',n) for n in N)))
L=dict(Cubilume=[(1,'TACKLE'),(1,'HARDEN'),(5,'ROCK_THROW'),(9,'CUBE_BARRAGE'),(13,'CONFUSION'),(17,'METAL_CLAW'),(21,'IRON_DEFENSE'),(25,'ANCIENT_POWER'),(30,'GYRO_BALL'),(35,'NEBULA_SPARK'),(40,'IRON_HEAD'),(46,'COSMIC_POWER')],
 Cubivault=[(0,'IRON_HEAD'),(1,'TACKLE'),(1,'HARDEN'),(1,'ROCK_THROW'),(9,'CUBE_BARRAGE'),(13,'CONFUSION'),(17,'METAL_CLAW'),(21,'IRON_DEFENSE'),(25,'ANCIENT_POWER'),(32,'GYRO_BALL'),(38,'NEBULA_SPARK'),(44,'COSMIC_POWER'),(50,'POWER_GEM')],
 Cubiverse=[(0,'RIFT_PULSE'),(1,'TACKLE'),(1,'HARDEN'),(1,'IRON_HEAD'),(9,'CUBE_BARRAGE'),(13,'CONFUSION'),(17,'METAL_CLAW'),(21,'IRON_DEFENSE'),(25,'ANCIENT_POWER'),(32,'GYRO_BALL'),(38,'NEBULA_SPARK'),(46,'COSMIC_POWER'),(52,'POWER_GEM'),(58,'METEOR_MASH'),(66,'STONE_EDGE')])
p='src/data/pokemon/multiverse_learnsets.h';s=open(R+p).read().rstrip('\n')+'\n'
for n in N:s+=f'\nstatic const struct LevelUpMove s{n}LevelUpLearnset[] = {{\n'+''.join(f'    LEVEL_UP_MOVE({a}, MOVE_{m}),\n' for a,m in L[n])+'    LEVEL_UP_END\n};\n'
open(R+p,'w').write(s)
D=dict(Cubilume=dict(st=(50,60,80,30,50,65),ev='Defense = 1',cr=45,xp=67,h=6,w=600,cat='Crystal Cube',ic=6,off=2,d=('It drinks the energy that leaks out of','rifts. The two cubes beside it copy every','move it makes.'),evo='    .evolutions = EVOLUTION({EVO_LEVEL, 26, SPECIES_CUBIVAULT}),\n'),
 Cubivault=dict(st=(65,85,110,40,65,85),ev='Defense = 2',cr=45,xp=158,h=11,w=1300,cat='Vault Cube',ic=6,off=2,d=('Four cubes guard it on every side. It locks','the energy it finds inside its crystal and','never lets anyone take it.'),evo='    .evolutions = EVOLUTION({EVO_LEVEL, 42, SPECIES_CUBIVERSE}),\n'),
 Cubiverse=dict(st=(80,115,130,45,85,100),ev='Defense = 3',cr=45,xp=270,h=19,w=2900,cat='World Cube',ic=0,off=3,d=('Its six cubes are said to be tiny worlds.','It keeps them all in balance, and grows','furious when one is disturbed.'),evo=''))
def fam(s):
    i=s.index('    [SPECIES_VERDASTRA] =');j=s.index('    [SPECIES_NEXSPARK] =');b=s[i:j];o=''
    for n in N:
        q=D[n];t=b.replace('Verdastra',n).replace('VERDASTRA',n.upper())
        for k,v in zip(('HP','Attack','Defense','Speed','SpAttack','SpDefense'),q['st']):t=re.sub(rf'\.base{k} = \d+',f'.base{k} = {v}',t)
        t=re.sub(r'\.types = .*',".types = MON_TYPES(TYPE_STEEL, TYPE_COSMIC),",t);t=re.sub(r'\.catchRate = \d+',f'.catchRate = {q["cr"]}',t);t=re.sub(r'\.expYield = \d+',f'.expYield = {q["xp"]}',t);t=re.sub(r'\.evYield_\w+ = \d',f'.evYield_{q["ev"]}',t)
        t=re.sub(r'\.genderRatio = .*','.genderRatio = MON_GENDERLESS,',t);t=re.sub(r'EGG_GROUP_GRASS','EGG_GROUP_MINERAL',t);t=re.sub(r'\.growthRate = .*','.growthRate = GROWTH_SLOW,',t)
        t=re.sub(r'\.abilities = .*','.abilities = { ABILITY_ORBIT_GUARD, ABILITY_NONE, ABILITY_NONE },',t);t=re.sub(r'BODY_COLOR_\w+','BODY_COLOR_PURPLE',t);t=re.sub(r'\.categoryName = .*',f'.categoryName = _("{q["cat"]}"),',t)
        t=re.sub(r'\.height = \d+',f'.height = {q["h"]}',t);t=re.sub(r'\.weight = \d+',f'.weight = {q["w"]}',t);t=re.sub(r'\.description = COMPOUND_STRING\(.*?\),\n','.description = COMPOUND_STRING(\n            "'+'\\\\n"\n            "'.join(q['d'])+'"),\n',t,flags=re.S)
        t=t.replace('ANIM_H_SLIDE_SLOW','ANIM_V_SLIDE_SLOW' if 0 else 'ANIM_FLOATING_FIXED' if 0 else 'ANIM_RISING_WOBBLE').replace('BACK_ANIM_CONCAVE_ARC_SMALL','BACK_ANIM_V_SHAKE_LOW' if 0 else 'BACK_ANIM_V_STRETCH')
        t=t.replace('.iconPalIndex = 7',f'.iconPalIndex = {q["ic"]}').replace('.frontPicYOffset = 0,',f'.frontPicYOffset = {q["off"]},\n        .enemyMonElevation = {8 if n!="Cubiverse" else 6},').replace('TRACKS_FOOT','TRACKS_NONE').replace('sRoseradeTeachable','sMetagrossTeachable')
        t=re.sub(r'SHADOW\(.*?\)\n','SHADOW(0, %d, SHADOW_SIZE_%s)\n'%({'Cubilume':(12,'M'),'Cubivault':(12,'M'),'Cubiverse':(12,'L')}[n]),t)
        k=t.rindex('    },');t=t[:k]+(('    '+q['evo']) if q['evo'] else '')+t[k:]
        o+=t
    return s[:j]+o+s[j:]
ed('src/data/pokemon/species_info/multiverse_families.h',fam)
# ability
ed('include/constants/abilities.h',after('    ABILITY_MULTIVERSAL_CORE = 320,\n','    ABILITY_ORBIT_GUARD = 321,\n'))
ed('src/data/abilities.h',lambda s:s[:s.rindex('};')]+'    [ABILITY_ORBIT_GUARD] =\n    {\n        .name = _("Orbit Guard"),\n        .description = COMPOUND_STRING("Cubes soften hits at full HP."),\n        .aiRating = 7,\n        .breakable = TRUE,\n    },\n'+s[s.rindex('};'):])
ed('src/battle_util.c',lambda s:s.replace('            recordAbility = TRUE;\n        }\n        break;\n    case ABILITY_FILTER:\n    case ABILITY_SOLID_ROCK:','            recordAbility = TRUE;\n        }\n        break;\n    case ABILITY_ORBIT_GUARD: // The Cubi line: floating cubes take a third of the hit\n        if (IsBattlerAtMaxHp(ctx->battlerDef))\n        {\n            modifier = UQ_4_12(0.67);\n            recordAbility = TRUE;\n        }\n        break;\n    case ABILITY_FILTER:\n    case ABILITY_SOLID_ROCK:',1))
# move
ed('include/constants/moves.h',after('    MOVE_NEBULA_SPARK,\n','    MOVE_CUBE_BARRAGE,\n'))
ed('include/battle_anim_scripts.h',after('extern const u8 gBattleAnimMove_NebulaSpark[];\n','extern const u8 gBattleAnimMove_CubeBarrage[];\n'))
ed('src/data/moves_info.h',lambda s:s.replace('    [MOVE_ASTRAL_BLOOM] =\n','''    [MOVE_CUBE_BARRAGE] =
    {
        .name = COMPOUND_STRING("Cube Barrage"),
        .description = COMPOUND_STRING(
            "Fires every cube around the\\n"
            "user. More cubes, more hits."),
        .effect = EFFECT_HIT,
        .power = 20,
        .type = TYPE_COSMIC,
        .accuracy = 95,
        .pp = 15,
        .target = TARGET_SELECTED,
        .priority = 0,
        .category = DAMAGE_CATEGORY_PHYSICAL,
        .multiHit = TRUE, // GetCubeBarrageHits
        .contestEffect = CONTEST_EFFECT_HIGHLY_APPEALING,
        .contestCategory = CONTEST_CATEGORY_TOUGH,
        .contestComboStarterId = 0,
        .contestComboMoves = {0},
        .battleAnimScript = gBattleAnimMove_CubeBarrage,
        .validApprenticeMove = TRUE,
    },

    [MOVE_ASTRAL_BLOOM] =
''',1))
ed('src/battle_move_resolution.c',lambda s:s.replace('''            gMultiHitCounter = GetMoveSpeciesPowerOverride_NumOfHits(cv->move);
        }
''','''            gMultiHitCounter = GetMoveSpeciesPowerOverride_NumOfHits(cv->move);
        }
        else if (cv->move == MOVE_CUBE_BARRAGE)
        {
            gMultiHitCounter = GetCubeBarrageHits(gBattleMons[cv->battlerAtk].species);
        }
''',1))
ed('src/battle_ai_util.c',lambda s:s.replace('''        else if (ctx->abilities[ctx->battlerAtk] == ABILITY_SKILL_LINK)
        {
            median *= 5;''','''        else if (ctx->move == MOVE_CUBE_BARRAGE)
        {
            u32 hits = GetCubeBarrageHits(gBattleMons[ctx->battlerAtk].species);
            median *= hits;
            minimum *= hits;
            maximum *= hits;
            random *= hits;
        }
        else if (ctx->abilities[ctx->battlerAtk] == ABILITY_SKILL_LINK)
        {
            median *= 5;''',1).replace('ability == ABILITY_SHADOW_SHIELD)','ability == ABILITY_SHADOW_SHIELD || ability == ABILITY_ORBIT_GUARD)',1))
ed('include/battle_util.h',lambda s:s[:s.rindex('#endif')]+'u32 GetCubeBarrageHits(u32 species);\n\n'+s[s.rindex('#endif'):])
s=open(R+'src/battle_util.c').read();open(R+'src/battle_util.c','w').write(s.rstrip('\n')+'''

// Cube Barrage hits once for every cube that floats around the user
u32 GetCubeBarrageHits(u32 species)
{
    switch (species)
    {
    case SPECIES_CUBIVERSE:
        return 6;
    case SPECIES_CUBIVAULT:
        return 4;
    default:
        return 2;
    }
}
''')
# the cube of each species, cut from its own battle sprite, and where the cubes float
sl={}
os.makedirs(R+'graphics/battle_anims/multiverse',exist_ok=True)
for n in N:
    a,pal=load(n);m,k=comps(a>0);big=np.bincount(m.ravel())[1:].argmax()+1;q=[]
    for i in range(1,k+1):
        if i==big:continue
        y,x=np.where(m==i);q.append((int(round((x.min()+x.max()+1)/2))-32,int(round((y.min()+y.max()+1)/2))-32,i))
    q.sort(key=lambda t:(t[1]//8,t[0]));q=q[::2]+q[1::2];sl[n]=[t[:2] for t in q]
    y,x=np.where(m==q[0][2]);t=np.zeros((16,16),np.uint8);c=np.where(m==q[0][2],a,0)[y.min():y.max()+1,x.min():x.max()+1];print(n,c.shape,sl[n]);oy,ox=(16-c.shape[0])//2,(16-c.shape[1])//2;t[oy:oy+c.shape[0],ox:ox+c.shape[1]]=c
    save(t,[GREEN]+[tuple(int(v) for v in c) for c in pal[1:]],R+f'graphics/battle_anims/multiverse/cube_{n.lower()}.png')
def anim(s):
    s=s.rstrip('\n')+'''

// Cube Barrage: every hit throws one of the cubes that float around the user. It keeps the user's own colours.
#define TAG_CUBE    55192
#define CUBE_AIM    10
#define CUBE_FLIGHT 12

'''+''.join(f'static const u8 s{n}Cube[] = INCGFX_U8("graphics/battle_anims/multiverse/cube_{n.lower()}.png", ".4bpp");\n' for n in N)+''.join(f'static const s8 s{n}CubeSpots[][2] = {{'+', '.join('{%d, %d}'%t for t in sl[n])+'};\n' for n in N)+'''
static const union AffineAnimCmd sAffineAnim_CubeSpin[] =
{
    AFFINEANIMCMD_FRAME(0, 0, 0, CUBE_AIM),
    AFFINEANIMCMD_FRAME(0, 0, 21, 1),
    AFFINEANIMCMD_JUMP(1),
};

static const union AffineAnimCmd *const sAffineAnims_Cube[] = {sAffineAnim_CubeSpin};

#define sTime   data[0]
#define sStartX data[1]
#define sStartY data[2]
#define sTaskId data[3]

static void SpriteCB_ThrownCube(struct Sprite *sprite)
{
    s32 tx = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_X_2);
    s32 ty = GetBattlerSpriteCoord(gBattleAnimTarget, BATTLER_COORD_Y_PIC_OFFSET);
    s32 t = ++sprite->sTime;

    if (t <= CUBE_AIM) // Draw back before the throw
    {
        sprite->x = sprite->sStartX + (IsOnPlayerSide(gBattleAnimAttacker) ? -t : t) / 2;
        sprite->y = sprite->sStartY - t / 2;
        return;
    }
    t -= CUBE_AIM;
    if (t > CUBE_FLIGHT)
    {
        u32 taskId = sprite->sTaskId;

        FreeOamMatrix(sprite->oam.matrixNum);
        DestroySprite(sprite);
        FreeSpriteTilesByTag(TAG_CUBE);
        DestroyAnimVisualTask(taskId);
        return;
    }
    sprite->x = sprite->sStartX + (tx - sprite->sStartX) * t / CUBE_FLIGHT;
    sprite->y = sprite->sStartY - CUBE_AIM / 2 + (ty - sprite->sStartY + CUBE_AIM / 2) * t / CUBE_FLIGHT - 40 * t * (CUBE_FLIGHT - t) / (CUBE_FLIGHT * CUBE_FLIGHT);
}

static const struct SpriteTemplate sCubeTemplate =
{
    .tileTag = TAG_CUBE,
    .paletteTag = TAG_NONE,
    .oam = &gOamData_AffineDouble_ObjNormal_16x16,
    .anims = gDummySpriteAnimTable,
    .affineAnims = sAffineAnims_Cube,
    .callback = SpriteCB_ThrownCube,
};

static void AnimTask_WaitForCube(u8 taskId)
{
}

void AnimTask_CubeBarrage(u8 taskId)
{
    struct SpriteSheet sheet = {sCubilumeCube, 4 * TILE_SIZE_4BPP, TAG_CUBE};
    const s8 (*spots)[2] = sCubilumeCubeSpots;
    u32 count = ARRAY_COUNT(sCubilumeCubeSpots), spot, id;

    switch (gBattleMons[gBattleAnimAttacker].species)
    {
    case SPECIES_CUBIVAULT:
        sheet.data = sCubivaultCube;
        spots = sCubivaultCubeSpots;
        count = ARRAY_COUNT(sCubivaultCubeSpots);
        break;
    case SPECIES_CUBIVERSE:
        sheet.data = sCubiverseCube;
        spots = sCubiverseCubeSpots;
        count = ARRAY_COUNT(sCubiverseCubeSpots);
        break;
    }
    spot = gAnimMoveTurn % count;
    LoadSpriteSheet(&sheet);
    if (GetSpriteTileStartByTag(TAG_CUBE) != 0xFFFF)
    {
        id = CreateSprite(&sCubeTemplate,
                          GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_X_2) + spots[spot][0],
                          GetBattlerSpriteCoord(gBattleAnimAttacker, BATTLER_COORD_Y_PIC_OFFSET) + spots[spot][1], 0);
        if (id < MAX_SPRITES)
        {
            gSprites[id].sStartX = gSprites[id].x;
            gSprites[id].sStartY = gSprites[id].y;
            gSprites[id].sTaskId = taskId;
            gSprites[id].oam.paletteNum = gSprites[gBattlerSpriteIds[gBattleAnimAttacker]].oam.paletteNum;
            gTasks[taskId].func = AnimTask_WaitForCube;
            return;
        }
        FreeSpriteTilesByTag(TAG_CUBE);
    }
    DestroyAnimVisualTask(taskId);
}

#undef sTime
#undef sStartX
#undef sStartY
#undef sTaskId
'''
    return s.replace('#include "constants/battle_anim.h"\n','#include "constants/battle_anim.h"\n#include "constants/species.h"\n',1)
ed('src/battle_anim_multiverse.c',anim)
ed('data/battle_anim_scripts.s',lambda s:s.replace('gBattleAnimMove_MeteorSpark::\n','''gBattleAnimMove_CubeBarrage::
	playsewithpan SE_M_CONFUSE_RAY, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_CubeBarrage, 2
	delay 10
	playsewithpan SE_M_ROCK_THROW, SOUND_PAN_ATTACKER
	delay 11
	create_basic_hitsplat_sprite ANIM_TARGET, 3, x=0, y=0, relative_to=ANIM_TARGET, animation=1
	playsewithpan SE_M_VITAL_THROW2, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon, 2, ANIM_TARGET, 3, 0, 5, 1
	waitforvisualfinish
	end

gBattleAnimMove_MeteorSpark::
''',1))
