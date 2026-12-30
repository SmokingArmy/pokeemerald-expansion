"""The valley's colours for battle backgrounds and for the tall grass that rustles around your feet"""
import colorsys,re
R='/home/claude/repo/'
def shift(c,k=1):
    r,g,b=[v/255 for v in c];h,l,s=colorsys.rgb_to_hls(r,g,b)
    if s>.08 and .24<h<.5:h=h-.36+.215 if h>.3 else .2;h=min(max(h,.185),.27);s=min(1,s*1.35+.05);l=min(.95,l*1.03)
    return [min(248,round(v*255/8)*8) for v in colorsys.hls_to_rgb(h,l,s)]
def do(src,dst):
    L=open(R+src).read().replace('\r','').strip().split('\n');P=[tuple(map(int,q.split())) for q in L[3:]];open(R+dst,'w',newline='').write('\r\n'.join(L[:3]+['%d %d %d'%tuple(shift(c)) for c in P])+'\r\n')
B='graphics/battle_environment/'
for d in('evermere_meadow','evermere_lake'):
    for n in('palette','evening','night'):do(B+f'{d}/{n}.pal',B+f'{d}/valley_{n}.pal')
do('graphics/field_effects/palettes/general_1.pal','graphics/field_effects/palettes/valley_grass.pal')
s=open(R+'src/data/graphics/battle_environment.h').read()
if 'ValleyDay' not in s:
    a='const u16 gBattleEnvironmentPalette_EvermereLakeNight[]';l=next(q for q in s.split('\n') if q.startswith(a));add='';ext=''
    for d,D in(('evermere_meadow','Valley'),('evermere_lake','ValleyLake')):
        for n,N in(('palette','Day'),('evening','Evening'),('night','Night')):add+=f'\nconst u16 gBattleEnvironmentPalette_{D}{N}[] = INCGFX_U16("{B}{d}/valley_{n}.pal", ".gbapal");';ext+=f'extern const u16 gBattleEnvironmentPalette_{D}{N}[];\n'
    open(R+'src/data/graphics/battle_environment.h','w').write(s.replace(l,l+add));g=open(R+'include/graphics.h').read();k='extern const u16 gBattleEnvironmentPalette_EvermereLakeNight[];\n';assert k in g;open(R+'include/graphics.h','w').write(g.replace(k,k+ext))
    e=open(R+'src/data/battle_environment.h').read();i=e.index('    [BATTLE_ENVIRONMENT_EVERMERE] =');j=e.index('    [BATTLE_ENVIRONMENT_EVERMERE_LAKE_NIGHT] =');j=e.index('\n    },\n',j)+len('\n    },\n');b=e[i:j]
    v=b.replace('EVERMERE','VALLEY').replace('_("Evermere")','_("Valley")')
    out=''
    for blk in re.split(r'(?=    \[BATTLE_ENVIRONMENT_VALLEY)',v):
        m=re.match(r'    \[BATTLE_ENVIRONMENT_VALLEY(_LAKE)?(_EVENING|_NIGHT)?\]',blk)
        if m:p='gBattleEnvironmentPalette_Valley'+('Lake' if m[1] else '')+{None:'Day','_EVENING':'Evening','_NIGHT':'Night'}[m[2]];blk=re.sub(r'\.palette = \w+',f'.palette = {p}',blk)
        out+=blk
    open(R+'src/data/battle_environment.h','w').write(e[:j]+'\n'+out.strip('\n')+'\n'+e[j:])
    c=open(R+'include/constants/battle.h').read();k='    BATTLE_ENVIRONMENT_EVERMERE_LAKE_NIGHT,\n';open(R+'include/constants/battle.h','w').write(c.replace(k,k+''.join(f'    BATTLE_ENVIRONMENT_VALLEY{x},\n' for x in('','_EVENING','_NIGHT','_LAKE','_LAKE_EVENING','_LAKE_NIGHT'))))
    s=open(R+'src/battle_setup.c').read();i=s.index('    // Evermere, Bellin and the routes around them');j=s.index('    if (MetatileBehavior_IsTallGrass(tileBehavior))',i);b=s[i:j]
    v=b[b.index('    if ('):].replace(b[b.index('    if ('):b.index('\n',b.index('    if ('))],'    if (IsValleyGrassAt(x))').replace('BATTLE_ENVIRONMENT_EVERMERE','BATTLE_ENVIRONMENT_VALLEY')
    s=s[:i]+'    // The farm country behind the river has grass of its own\n'+v+s[i:]
    k=s.rindex('\n\n',0,s.index('BATTLE_ENVIRONMENT_CORRUPTED'));k=s.rfind('\nenum BattleEnvironments ',0,s.index('BATTLE_ENVIRONMENT_CORRUPTED')) if '\nenum BattleEnvironments ' in s[:s.index('BATTLE_ENVIRONMENT_CORRUPTED')] else s.rfind('\nu8 BattleSetup_GetEnvironmentId',0,s.index('BATTLE_ENVIRONMENT_CORRUPTED'));assert k>0
    s=s[:k]+'\n// Willowmere, and the river road from the middle of the bridge on\nbool32 IsValleyGrassAt(s32 x)\n{\n    return gMapHeader.regionMapSectionId == MAPSEC_WILLOWMERE\n        || (gMapHeader.mapLayoutId == LAYOUT_RIVER_ROAD && x - MAP_OFFSET >= 30);\n}\n'+s[k:];open(R+'src/battle_setup.c','w').write(s)
    h=open(R+'include/battle_setup.h').read();h=h.replace('#endif // GUARD_BATTLE_SETUP_H','bool32 IsValleyGrassAt(s32 x);\n\n#endif // GUARD_BATTLE_SETUP_H');assert 'IsValleyGrassAt' in h;open(R+'include/battle_setup.h','w').write(h)
f=R+'src/field_effect_helpers.c';s=open(f).read()
if 'SetGrassColors' not in s:
    s=s.replace('u32 FldEff_TallGrass(void)\n','''// Where the grass has other colours, the blades around your feet have them too
#define TAG_VALLEY_GRASS 0x1A7F
static const u16 sValleyGrassPalette[] = INCGFX_U16("graphics/field_effects/palettes/valley_grass.pal", ".gbapal");

static void SetGrassColors(struct Sprite *sprite, s32 x)
{
    static const struct SpritePalette palette = {sValleyGrassPalette, TAG_VALLEY_GRASS};
    u32 slot;

    if (!IsValleyGrassAt(x))
        return;
    slot = IndexOfSpritePaletteTag(TAG_VALLEY_GRASS);
    if (slot == 0xFF)
    {
        slot = LoadSpritePalette(&palette);
        if (slot == 0xFF)
            return;
        UpdateSpritePaletteWithWeather(slot, FALSE);
    }
    sprite->oam.paletteNum = slot;
}

u32 FldEff_TallGrass(void)
''',1)
    s=s.replace('        sprite->sCurrentMap = gFieldEffectArguments[6];\n\n        if (gFieldEffectArguments[7])\n            SeekSpriteAnim(sprite, 4); // Skip to end of anim\n    }\n    return 0;\n}\n\nvoid UpdateTallGrass','        sprite->sCurrentMap = gFieldEffectArguments[6];\n        SetGrassColors(sprite, gFieldEffectArguments[0]);\n\n        if (gFieldEffectArguments[7])\n            SeekSpriteAnim(sprite, 4); // Skip to end of anim\n    }\n    return 0;\n}\n\nvoid UpdateTallGrass',1)
    s=s.replace('u32 FldEff_JumpTallGrass(void)\n{\n    u8 spriteId;\n','u32 FldEff_JumpTallGrass(void)\n{\n    u8 spriteId;\n    s32 mapX = gFieldEffectArguments[0];\n',1).replace('        sprite->sJumpFldEff = FLDEFF_JUMP_TALL_GRASS;\n','        sprite->sJumpFldEff = FLDEFF_JUMP_TALL_GRASS;\n        SetGrassColors(sprite, mapX);\n',1);assert s.count('SetGrassColors(')==3
    if '"battle_setup.h"' not in s:s=s.replace('#include "global.h"\n','#include "global.h"\n#include "battle_setup.h"\n',1)
    open(f,'w').write(s)
print('valley ok')
