import re
MV=[('METEOR_SPARK','MeteorSpark','Meteor Spark','meteor_spark',["Hurls a tiny meteor that","may leave a burn."],50,'FIRE',100,20,dict(moveEffect='MOVE_EFFECT_BURN',chance=20)),
('NOVA_BURST','NovaBurst','Nova Burst','nova_burst',["Blasts the foe like a dying","star. It may cause a burn."],110,'FIRE',90,5,dict(moveEffect='MOVE_EFFECT_BURN',chance=30)),
('MOON_SPLASH','MoonSplash','Moon Splash','moon_splash',["A crescent of cold water. It","may lower the foe's Speed."],50,'WATER',100,20,dict(moveEffect='MOVE_EFFECT_STAT_MINUS',speed=1,chance=30)),
('LUNAR_TIDE','LunarTide','Lunar Tide','lunar_tide',["The moon pulls up a tide. It","may lower the foe's Attack."],100,'WATER',95,5,dict(moveEffect='MOVE_EFFECT_STAT_MINUS',attack=1,chance=30)),
('STAR_SEED','StarSeed','Star Seed','star_seed',["A star seed sprouts on the","foe. May lower its Sp. Def."],50,'GRASS',100,20,dict(moveEffect='MOVE_EFFECT_STAT_MINUS',spDef=1,chance=30)),
('ASTRAL_BLOOM','AstralBloom','Astral Bloom','astral_bloom',["A flower of light opens. It","may raise the user's Sp. Def."],100,'GRASS',95,5,dict(moveEffect='MOVE_EFFECT_STAT_PLUS',self='TRUE',spDef=1,chance=30))]
def sub(p,a,b,c=1):
    s=open(p).read();assert a in s,(p,a);open(p,'w').write(s.replace(a,b,c))
p='src/battle_anim_multiverse.c';sub(p,'@GFX@','\n'.join(f'MULTIVERSE_ANIM_GFX({m[1]}, "{m[3]}")' for m in MV))
sub('include/constants/moves.h','    MOVE_WORLDLINE_BREAK,\n','    MOVE_WORLDLINE_BREAK,\n'+''.join(f'    MOVE_{m[0]},\n' for m in MV))
sub('include/battle_anim_scripts.h','extern const u8 gBattleAnimMove_EclipseNova[];\n','extern const u8 gBattleAnimMove_EclipseNova[];\n'+''.join(f'extern const u8 gBattleAnimMove_{m[1]}[];\n' for m in MV))
o=''
for c,g,n,f,d,pw,t,ac,pp,ad in MV:
    o+=f'''
    [MOVE_{c}] =
    {{
        .name = COMPOUND_STRING("{n}"),
        .description = COMPOUND_STRING(
            "{d[0]}\\n"
            "{d[1]}"),
        .effect = EFFECT_HIT,
        .power = {pw},
        .type = TYPE_{t},
        .accuracy = {ac},
        .pp = {pp},
        .target = TARGET_SELECTED,
        .priority = 0,
        .category = DAMAGE_CATEGORY_SPECIAL,
        .additionalEffects = ADDITIONAL_EFFECTS({{
'''+''.join(f'            .{k} = {v},\n' for k,v in ad.items())+f'''        }}),
        .contestEffect = CONTEST_EFFECT_HIGHLY_APPEALING,
        .contestCategory = CONTEST_CATEGORY_BEAUTY,
        .contestComboStarterId = 0,
        .contestComboMoves = {{0}},
        .battleAnimScript = gBattleAnimMove_{g},
        .validApprenticeMove = TRUE,
    }},
'''
s=open('src/data/moves_info.h').read();a='        .battleAnimScript = gBattleAnimMove_WorldlineBreak,\n        .validApprenticeMove = TRUE,\n    },\n';assert a in s;open('src/data/moves_info.h','w').write(s.replace(a,a+o,1))
SND=[('SE_M_ROCK_THROW','SE_M_FLAME_WHEEL','SE_M_FIRE_PUNCH'),('SE_M_CHARGE','SE_M_SACRED_FIRE2','SE_M_EXPLOSION'),('SE_M_BUBBLE','SE_M_WHIRLPOOL','SE_M_CRABHAMMER'),('SE_M_MOONLIGHT',None,'SE_M_SURF'),('SE_M_MORNING_SUN','SE_M_SWIFT','SE_M_GRASSWHISTLE'),('SE_M_COSMIC_POWER','SE_M_PETAL_DANCE','SE_M_SOLAR_BEAM')]
a='';
for i,(m,(s1,s2,s3)) in enumerate(zip(MV,SND)):
    big=i%2;moon=i==3
    a+=f'\ngBattleAnimMove_{m[1]}::\n'
    if big:a+='    fadetobg BG_COSMIC\n    waitbgfadeout\n    createvisualtask AnimTask_StartSlidingBg, 5, 256, 0, 1, -1\n    waitbgfadein\n'
    a+=f'    createvisualtask AnimTask_MultiverseMove, 2, {i}\n    playsewithpan {s1}, SOUND_PAN_ATTACKER\n'
    if moon:a+='    delay 58\n'
    else:a+=f'    delay 38\n    playsewithpan {s2}, SOUND_PAN_ATTACKER\n    delay 26\n'
    a+=f'    playsewithpan {s3}, SOUND_PAN_TARGET\n    createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, {4 if big else 2}, 0, {30 if big else 16}, 1\n'
    if i==1:a+='    delay 18\n    playsewithpan SE_M_SELF_DESTRUCT, SOUND_PAN_TARGET\n    createvisualtask AnimTask_HorizontalShake, 5, ANIM_PLAYER_RIGHT, 4, 24\n'
    a+='    waitforvisualfinish\n'
    if big:a+='    restorebg\n    waitbgfadeout\n    setarg 7, 0xFFFF\n    waitbgfadein\n'
    a+='    end\n'
s=open('data/battle_anim_scripts.s').read();k=s.index('gBattleAnimMove_WorldlineBreak::');e=s.index('    end\n',k)+8;open('data/battle_anim_scripts.s','w').write(s[:e]+a+s[e:])
# learnsets
p='src/data/pokemon/multiverse_learnsets.h';s=open(p).read()
for i,e in enumerate(('Cindrite Cinderoid Obsidinova','Dewlune Tidalune Abyslune','Astrobud Florastra Verdastra')):
    for k,n in enumerate(e.split()):
        h=f's{n}LevelUpLearnset[] = {{\n';q=s.index(h);z=s.index('};',q);b=s[q:z]
        L=re.findall(r'LEVEL_UP_MOVE\((\d+), (\w+)\)',b);L=[(int(l),m) for l,m in L]+[(9,'MOVE_'+MV[2*i][0])]+([(0,'MOVE_'+MV[2*i+1][0]),(1,'MOVE_'+MV[2*i+1][0])] if k==2 else [])
        L=sorted(enumerate(L),key=lambda t:(t[1][0],t[0]));s=s[:q]+h+''.join(f'    LEVEL_UP_MOVE({l}, {m}),\n' for _,(l,m) in L)+'    LEVEL_UP_END\n'+s[z:]
open(p,'w').write(s)
