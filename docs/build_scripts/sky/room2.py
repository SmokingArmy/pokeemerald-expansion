import re,os
os.chdir('/home/claude/repo')
p='src/trainer_slide.c';s=open(p).read()
if 'sFrontierTrainerSlides' in s:
    a=s.index("// Partner trainers must be added as TRAINER_PARTNER");b=s.index("#define TRAINER_RED_TEST")
    s=s[:a]+"""// Nobody in Multiverse speaks up in the middle of a battle yet. The full tables, one row for every trainer
// and difficulty, took 363 KB of empty space; this list only needs rows for trainers that have lines.
struct TrainerSlides
{
    u16 trainerId;
    const u8 *const *slides; // [TRAINER_SLIDE_COUNT]
};

static const u8 *const sNoSlides[TRAINER_SLIDE_COUNT] = {0};

static const struct TrainerSlides sTrainerSlides[] =
{
    {TRAINER_NONE, sNoSlides},
};

"""+s[b:]
    s=s.replace("""    if (gBattleTypeFlags & BATTLE_TYPE_FRONTIER)
        return sFrontierTrainerSlides[difficulty][trainerId];
    else
        return sTrainerSlides[difficulty][trainerId];
""","""    if (!(gBattleTypeFlags & BATTLE_TYPE_FRONTIER))
    {
        for (u32 i = 0; i < ARRAY_COUNT(sTrainerSlides); i++)
        {
            if (sTrainerSlides[i].trainerId == trainerId)
                return sTrainerSlides[i].slides;
        }
    }
    return sNoSlides;
""");open(p,'w').write(s)
for t in('BellinOutdoors','BellinTown'):
    p='src/data/tilesets/headers.h';s=open(p).read();s=re.sub(r'const struct Tileset gTileset_%s =\n\{.*?\n\};\n\n?'%t,'',s,flags=re.S);open(p,'w').write(s)
    p='src/data/tilesets/metatiles.h';s=open(p).read();s=re.sub(r'const u16 gMetatile(s|Attributes)_%s\[\].*\n'%t,'',s);open(p,'w').write(s)
    p='src/data/tilesets/graphics.h';s=open(p).read();s=re.sub(r'const u32 gTilesetTiles_%s\[\].*?\n\};\n'%t,'',s,flags=re.S);open(p,'w').write(s)
