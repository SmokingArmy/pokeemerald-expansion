import re
R='/home/claude/repo/';NEW=(('MOUNTAIN_ROAD','Mountain Road','MountainRoad','mountain_road','MOVE_ROCK_SLIDE','TYPE_ROCK'),('CRYSTAL_CAVERN','Crystal Cavern','CrystalCavern','crystal_cavern','MOVE_POWER_GEM','TYPE_ROCK'),('EMBERLINE','Emberline','Emberline','emberline','MOVE_LAVA_PLUME','TYPE_FIRE'),('NEON_STREET','Neon Street','NeonStreet','neon_street','MOVE_THUNDERBOLT','TYPE_ELECTRIC'))
p='src/data/battle_environment.h';s=open(R+p).read()
if 'BATTLE_ENVIRONMENT_NEON_STREET' not in s:
    m=re.search(r'    \[BATTLE_ENVIRONMENT_TIDE_GYM\] =.*?\n    \},\n',s,re.S)[0];o=''
    for a,b,c,d,mv,ty in NEW:
        t=m.replace('TIDE_GYM',a).replace('Tide Gym',b).replace('TideGym',c).replace('MOVE_HYDRO_PUMP',mv).replace('TYPE_WATER',ty);o+=t
        if a=='MOUNTAIN_ROAD':
            for x in('EVENING','NIGHT'):o+=t.replace('MOUNTAIN_ROAD]',f'MOUNTAIN_ROAD_{x}]').replace('gBattleEnvironmentPalette_MountainRoad','gBattleEnvironmentPalette_MountainRoad'+x.title())
    open(R+p,'w').write(s.replace(m,m+o))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=open(R+f).read();b='\n'.join(l for l in s.split('\n') if 'TideGym' in l);assert b in s,f;o=''
        for a,_,c,d,*_ in NEW:
            o+='\n'+b.replace('TideGym',c).replace('tide_gym',d)
            if a=='MOUNTAIN_ROAD':
                l=next(l for l in b.split('\n') if 'Palette_' in l).replace('TideGym',c).replace('tide_gym',d)
                for x in('Evening','Night'):o+='\n'+l.replace('MountainRoad','MountainRoad'+x).replace('palette.pal',x.lower()+'.pal')
        open(R+f,'w').write(s.replace(b,b+o))
    f='include/constants/battle.h';s=open(R+f).read();open(R+f,'w').write(s.replace('    BATTLE_ENVIRONMENT_COUNT,\n',''.join(f'    BATTLE_ENVIRONMENT_{x},\n' for x in('MOUNTAIN_ROAD','MOUNTAIN_ROAD_EVENING','MOUNTAIN_ROAD_NIGHT','CRYSTAL_CAVERN','EMBERLINE','NEON_STREET'))+'    BATTLE_ENVIRONMENT_COUNT,\n',1))
    f='src/battle_setup.c';s=open(R+f).read()
    s=s.replace('        return BATTLE_ENVIRONMENT_DRESCO_STREET;\n','''        return BATTLE_ENVIRONMENT_DRESCO_STREET;
    if (gMapHeader.mapLayoutId == LAYOUT_CRYSTAL_CAVERN)
        return BATTLE_ENVIRONMENT_CRYSTAL_CAVERN;
    if (gMapHeader.regionMapSectionId == MAPSEC_EMBERLINE)
        return BATTLE_ENVIRONMENT_EMBERLINE;
    if (gMapHeader.mapLayoutId == LAYOUT_NEON_CITY)
        return BATTLE_ENVIRONMENT_NEON_STREET;
''',1).replace('''    // The farm country behind the river has grass of its own
''','''    // The mountain road: sand and rock, except in the grass and on the water
    if (gMapHeader.mapLayoutId == LAYOUT_MOUNTAIN_ROAD && !MetatileBehavior_IsTallGrass(tileBehavior)
     && !MetatileBehavior_IsSurfableWaterOrUnderwater(tileBehavior) && !TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_SURFING))
    {
        if (gTimeOfDay == TIME_EVENING || (gTimeOfDay == TIME_NIGHT
         && gTimeBlend.startBlend.blendColor != gTimeBlend.endBlend.blendColor && gTimeBlend.weight > 128))
            return BATTLE_ENVIRONMENT_MOUNTAIN_ROAD_EVENING;
        return gTimeOfDay == TIME_NIGHT ? BATTLE_ENVIRONMENT_MOUNTAIN_ROAD_NIGHT : BATTLE_ENVIRONMENT_MOUNTAIN_ROAD;
    }

    // The farm country behind the river has grass of its own
''',1);open(R+f,'w').write(s)
