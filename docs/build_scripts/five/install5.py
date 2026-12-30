import sys;sys.path[:0]=['/home/claude/w/five','/home/claude/w/cubi']
from art import *
import re,os,wave,glob
R_='/home/claude/repo/'
ALL=[(i,s,NAMES[i][s]) for i in range(5) for s in range(3)];N=[n for _,_,n in ALL]
def wpal(p,path):open(path,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in p))
def save(a,p,path,bits=4):
    i=Image.fromarray(a.astype(np.uint8),'P');i.putpalette([int(v) for c in p for v in c]);i.save(path,bits=bits)
IP=[[tuple(map(int,l.split())) for l in open(R_+f'graphics/pokemon/icon_palettes/pal{k}.pal').read().split('\n')[3:19]] for k in range(8)]
IC={0:(7,{'ink':1,'b':2,'bh':3,'bl':2,'r':4,'rh':5,'rl':4,'o':5,'oh':6,'ol':5,'t':5,'w':10,'ro':1}),1:(7,{'ink':1,'b':2,'bh':3,'bl':1,'g':5,'gl':4,'w':6,'wl':5,'wd':5,'wo':4,'e':9}),
2:(7,{'ink':1,'q':11,'b':11,'bl':11,'bh':12,'n':12,'nl':11,'nh':13,'m':9,'ml':15,'y':6,'yl':5,'mo':11,'yo':1}),3:(6,{'ink':1,'k2':2,'s':6,'l':12,'v':10,'p':11,'d':12,'c':6,'u':9,'y':13,'yl':14,'c2':12,'pl':12,'so':9}),
4:(7,{'ink':1,'n':1,'n2':2,'y':6,'yh':10,'yl':5,'yd':4,'w':10,'wl':9,'g':3,'gd':3,'c':15,'co':8})}
def art():
    A,W=pickle.load(open('/home/claude/w/five/art.pkl','rb'))
    for i,s,n in ALL:
        d=G+n.lower();os.makedirs(d,exist_ok=True);f,g,b=A[i,s];p=pal16(i)
        save(np.concatenate([f,g]),p,d+'/anim_front.png');save(b,p,d+'/back.png');save(W[i,s],p,d+'/overworld.png')
        for a in('normal','overworld_normal'):wpal(p,f'{d}/{a}.pal')
        for a in('shiny','overworld_shiny'):wpal(shiny(i),f'{d}/{a}.pal')
        k,m=IC[i];t=np.zeros(32,int);nm=list(CAN[i])
        for a,v in m.items():t[nm.index(a)+1]=v
        if i==4:t[nm.index('wl')+1]=3 if 0 else 10
        save(t[np.concatenate([W[i,s][:,:32],W[i,s][:,32:64]])],IP[k],d+'/icon.png')
        z=np.zeros((16,16),int)
        if i==0:
            for cx in(4,11):z[8:13,cx-1:cx+3]=1;z[5:7,cx-2:cx]=1;z[4:6,cx+1:cx+2]=1;z[5:7,cx+3:cx+4]=1
        else:
            yy,xx=np.mgrid[0:16,0:16];rr=np.hypot(xx-7.5,yy-7.5);z[(rr<6)&(rr>3.4-s*.6)]=1
        q=Image.new('P',(16,16));q.putpalette([255,255,255,0,0,0]);q.putdata([int(v) for v in z.ravel()]);q.save(d+'/footprint.png',bits=1)
CRY={'Kindrake':('charmander','shuppet',1.12,0,.2),'Pyremane':('houndoom','charmeleon',1.05,0,.3),'Dracinder':('salamence','charizard',.9,90,.3),
'Abyssion':('duskull','misdreavus',1.3,300,.4),'Tidevoid':('absol','misdreavus',1.05,210,.4),'Nerolith':('absol','dusclops',.8,150,.45),
'Murklume':('shuppet','misdreavus',1.45,420,.3),'Mourilume':('banette','misdreavus',1.15,300,.3),'Requilume':('banette','dusclops',.85,200,.4),
'Loomi':('ralts','chimecho',1.3,600,.25),'Synarel':('kirlia','chimecho',1.1,480,.25),'Noovara':('gardevoir','chimecho',.88,330,.3),
'Fizli':('voltorb','magnemite',1.4,700,.4),'Arcore':('magnemite','electrode',1.1,520,.4),'Voltaris':('magneton','zapdos',.88,360,.35)}
def cries():
    D=R_+'sound/direct_sound_samples/cries/'
    def rd(m):w=wave.open(D+m+'.wav');return (np.frombuffer(w.readframes(w.getnframes()),np.uint8).astype(float)-128)/128,w.getframerate()
    for n,(m1,m2,sp,rg,gl) in CRY.items():
        a,ra=rd(m1);b,rb=rd(m2);T=min(1.7,max(.35,min(len(a)/ra/sp,len(b)/rb/sp*1.2)));t=np.arange(int(T*13379))/13379
        g=lambda s,r,k:np.interp(t*r*k,np.arange(len(s)),s,right=0)
        x=.65*g(a,ra,sp)+.45*g(b,rb,sp*1.02)
        if rg:x=x*(1-gl)+gl*x*np.sin(2*np.pi*rg*t*(1+.3*t/t[-1]))
        x*=np.minimum(1,np.minimum(t/.008,(t[-1]-t)/.1));x=x/np.abs(x).max()*.92
        w=wave.open(D+n.lower()+'.wav','wb');w.setparams((1,1,13379,0,'NONE',''));w.writeframes((x*127+128).round().clip(0,255).astype(np.uint8).tobytes());w.close()
#          HP Atk Def Spe SpA SpD
D5={
'Kindrake':dict(st=(45,60,45,60,50,45),h=6,w=95,cat='Ember Crest',a='FLAME_BODY',ty='TYPE_FIRE',ev=('Attack',1),evo=(18,'PYREMANE'),d=('The flame on its tail grows when it is','proud. It curls around warm rocks and','sleeps until noon.')),
'Pyremane':dict(st=(60,82,60,82,72,60),h=12,w=380,cat='Flame Mane',a='FLAME_BODY',ty='TYPE_FIRE',ev=('Attack',2),evo=(38,'DRACINDER'),d=('Its red mane stands up before a fight.','Rivals stare at each other for hours','until one mane falls flat.')),
'Dracinder':dict(st=(80,112,80,102,96,76),h=18,w=960,cat='Cinder Wing',a='INTIMIDATE',ty='TYPE_FIRE, TYPE_DRAGON',ev=('Attack',3),evo=None,d=('It glides over volcanoes at night. Hikers','mistake its glowing crest for a falling','star.')),
'Abyssion':dict(st=(45,40,45,55,65,55),h=4,w=20,cat='Rift Spirit',a='LEVITATE',ty='TYPE_DARK, TYPE_COSMIC',ev=('SpAttack',1),evo=(24,'TIDEVOID'),d=('It drifts between worlds and lost its','way home. Its rings hum to find others','of its kind.')),
'Tidevoid':dict(st=(62,55,62,76,90,75),h=10,w=140,cat='Rift Spirit',a='LEVITATE',ty='TYPE_DARK, TYPE_COSMIC',ev=('SpAttack',2),evo=(42,'NEROLITH'),d=('The rings on its body open and close like','eyes. Each one is said to look into a','different world.')),
'Nerolith':dict(st=(85,75,85,96,125,94),h=19,w=520,cat='Void Tide',a='LEVITATE',ty='TYPE_DARK, TYPE_COSMIC',ev=('SpAttack',3),evo=None,d=('Where its tail sweeps, colors fade for a','while. It guards rifts so that nobody','falls in.')),
'Murklume':dict(st=(45,35,50,50,65,65),h=5,w=8,cat='Little Hood',a='VEILSHIFT',ty='TYPE_GHOST, TYPE_FAIRY',ev=('SpDefense',1),evo=(22,'MOURILUME'),d=('It hides in old coats and peeks out with','bright eyes. It follows lost children','until they are home.')),
'Mourilume':dict(st=(62,45,72,66,90,90),h=11,w=60,cat='Lantern Hood',a='VEILSHIFT',ty='TYPE_GHOST, TYPE_FAIRY',ev=('SpDefense',2),evo=(40,'REQUILUME'),d=('Its glow shows the way through fog. No','one has ever seen the face beneath the','hood.')),
'Requilume':dict(st=(80,60,95,75,115,120),h=17,w=310,cat='Moon Warden',a='VEILSHIFT',ty='TYPE_GHOST, TYPE_FAIRY',ev=('SpDefense',3),evo=None,d=('The two moons behind it never set. It','leads tired souls to a quiet place and','then returns alone.')),
'Loomi':dict(st=(45,30,40,60,75,55),h=4,w=30,cat='Dreamling',a='MINDWAKE',ty='TYPE_PSYCHIC',ev=('SpAttack',1),evo=(20,'SYNAREL'),d=('It was born from a dream someone forgot.','The jewel on its brow blinks when a','person nearby is sleeping.')),
'Synarel':dict(st=(60,42,56,80,100,75),h=9,w=120,cat='Dream Petal',a='MINDWAKE',ty='TYPE_PSYCHIC',ev=('SpAttack',2),evo=(38,'NOOVARA'),d=('Its four petals catch thoughts like sails','catch wind. A calm mind makes it fly','higher.')),
'Noovara':dict(st=(78,55,75,102,130,95),h=16,w=280,cat='Dream Crown',a='MINDWAKE',ty='TYPE_PSYCHIC, TYPE_FAIRY',ev=('SpAttack',3),evo=None,d=('Whoever stands under its halo sees one','dream come true for a moment. It never','says which one.')),
'Fizli':dict(st=(40,45,60,70,60,45),h=3,w=70,cat='Tiny Orbit',a='OVERCHARGE_CORE',ty='TYPE_ELECTRIC',ev=('Speed',1),evo=(20,'ARCORE'),d=('Its ring spins faster when it is happy.','People use it to charge their radios,','which tickles it.')),
'Arcore':dict(st=(58,62,85,92,85,60),h=9,w=420,cat='Orbit Core',a='OVERCHARGE_CORE',ty='TYPE_ELECTRIC',ev=('Speed',2),evo=(40,'VOLTARIS'),d=('Six plates float around its core and never','touch. Lightning jumps between them all','day long.')),
'Voltaris':dict(st=(75,80,105,120,115,75),h=17,w=890,cat='Storm Bloom',a='OVERCHARGE_CORE',ty='TYPE_ELECTRIC, TYPE_STEEL',ev=('Speed',3),evo=None,d=('Its plates have opened into wings. When it','lands on a tower, the whole city lights','up.')),
}
SIG=['CREST_FLARE','VOID_CURRENT','HUSH_VEIL','DREAM_PULSE','ARC_ORBIT']
def learn(i,s):
    B=[[(1,'SCRATCH'),(1,'LEER'),(6,'EMBER'),(10,'BITE'),(14,'FLAME_WHEEL'),(19,'DRAGON_BREATH'),(24,'CREST_FLARE'),(30,'SLASH'),(36,'DRAGON_CLAW'),(42,'FIRE_FANG'),(48,'DRAGON_DANCE'),(54,'FLARE_BLITZ')],
       [(1,'ASTONISH'),(1,'CONFUSE_RAY'),(7,'SWIFT'),(12,'BITE'),(16,'NEBULA_SPARK'),(21,'FEINT_ATTACK'),(26,'VOID_CURRENT'),(32,'RECOVER'),(38,'RIFT_PULSE'),(45,'NASTY_PLOT'),(52,'DARK_PULSE'),(58,'MOONBLAST')],
       [(1,'ASTONISH'),(1,'DISARMING_VOICE'),(7,'CONFUSE_RAY'),(11,'WILL_O_WISP'),(15,'HUSH_VEIL'),(20,'HEX'),(25,'DRAINING_KISS'),(31,'SHADOW_BALL'),(37,'DAZZLING_GLEAM'),(44,'WISH'),(50,'MOONBLAST'),(56,'DESTINY_BOND')],
       [(1,'CONFUSION'),(1,'GROWL'),(6,'HYPNOSIS'),(11,'DISARMING_VOICE'),(15,'PSYBEAM'),(21,'DREAM_PULSE'),(26,'CALM_MIND'),(32,'DAZZLING_GLEAM'),(38,'DREAM_EATER'),(44,'PSYCHIC'),(50,'MOONBLAST'),(56,'HEALING_WISH')],
       [(1,'THUNDER_SHOCK'),(1,'TACKLE'),(6,'THUNDER_WAVE'),(10,'METAL_SOUND'),(14,'SPARK'),(20,'CHARGE'),(25,'ARC_ORBIT'),(31,'IRON_DEFENSE'),(37,'FLASH_CANNON'),(43,'THUNDERBOLT'),(49,'AGILITY'),(55,'ZAP_CANNON')]][i]
    B=[(l+(0 if l<18 else s*2 if s<2 else 4),m) for l,m in B]
    on=[None,['FLAME_WHEEL','DRAGON_CLAW'],['FEINT_ATTACK','DARK_PULSE'],['HEX','SHADOW_BALL'],['PSYBEAM','DAZZLING_GLEAM'],['SPARK','FLASH_CANNON']][i+1][s-1] if s else None
    return ([(0,on)] if on else [])+B
def ed(p,f):
    s=open(R_+p).read();t=f(s);assert t!=s,p;open(R_+p,'w').write(t)
def after(a,b):
    def f(s):assert s.count(a)==1,(a,s.count(a));return s.replace(a,a+b)
    return f
def main():
    art();cries()
    ed('include/constants/species.h',after('    SPECIES_CUBIVERSE,\n',''.join(f'    SPECIES_{n.upper()},\n' for n in N)))
    L=N[-1].upper()
    ed('include/constants/pokedex.h',lambda s:s.replace('    NATIONAL_DEX_CUBIVERSE,\n','    NATIONAL_DEX_CUBIVERSE,\n'+''.join(f'    NATIONAL_DEX_{n.upper()},\n' for n in N)).replace('NATIONAL_DEX_COUNT  NATIONAL_DEX_CUBIVERSE',f'NATIONAL_DEX_COUNT  NATIONAL_DEX_{L}').replace('    F(CUBIVERSE)\n','    F(CUBIVERSE) \\\n'+' \\\n'.join(f'    F({n.upper()})' for n in N)+'\n').replace('(HOENN_DEX_CUBIVERSE + 1)',f'(HOENN_DEX_{L} + 1)'))
    ed('include/constants/cries.h',after('    CRY_CUBIVERSE,\n',''.join(f'    CRY_{n.upper()},\n' for n in N)))
    ed('sound/cry_tables.inc',lambda s:s.replace('\tcry Cry_Cubiverse\n','\tcry Cry_Cubiverse\n'+''.join(f'\tcry Cry_{n}\n' for n in N)).replace('\tcry_reverse Cry_Cubiverse\n','\tcry_reverse Cry_Cubiverse\n'+''.join(f'\tcry_reverse Cry_{n}\n' for n in N)))
    c=lambda n:f'\t.align 2\nCry_{n}::\n.if TESTING == FALSE\n\t.incbin "sound/direct_sound_samples/cries/{n.lower()}.bin"\n.endif\n'
    ed('sound/direct_sound_data.inc',after(c('Cubiverse'),''.join(map(c,N))))
    # dex orders from the real sizes
    HW={}
    for f in glob.glob(R_+'src/data/pokemon/species_info/*.h')+[R_+'src/data/pokemon/species_info.h']:
        for b in re.split(r'\n\s*\[SPECIES_',open(f).read())[1:]:
            a=re.search(r'\.natDexNum = NATIONAL_DEX_(\w+)',b);h=re.search(r'\.height = (\d+)',b);w=re.search(r'\.weight = (\d+)',b)
            if a and h and w and a[1] not in HW:HW[a[1]]=(int(h[1]),int(w[1]))
    def orders(s):
        a,b=s.split('const u16 gPokedexOrder_Weight[]');b,h=b.split('const u16 gPokedexOrder_Height[]')
        def put(t,n,key):
            ls=t.split('\n');at=None
            for k,l in enumerate(ls):
                m=re.match(r'    NATIONAL_DEX_(\w+),',l)
                if m and m[1]!='NONE' and key(m[1]):at=k
            ls.insert(at+1,f'    NATIONAL_DEX_{n.upper()},');return '\n'.join(ls)
        for n in N:
            a=put(a,n,lambda m:m<n.upper());b=put(b,n,lambda m:HW.get(m,(0,0))[1]<=D5[n]['w'] and m in HW);h=put(h,n,lambda m:HW.get(m,(0,0))[0]<=D5[n]['h'] and m in HW);HW[n.upper()]=(D5[n]['h'],D5[n]['w'])
        return a+'const u16 gPokedexOrder_Weight[]'+b+'const u16 gPokedexOrder_Height[]'+h
    ed('src/data/pokemon/pokedex_orders.h',orders)
    def gfx(s):
        i=s.index('    const u32 gMonFrontPic_Verdastra[]');j=s.index('    const u32 gMonFrontPic_Nexspark[]')
        j2=s.index('    const u32 gMonFrontPic_Cubilume[]') if s.index('    const u32 gMonFrontPic_Cubilume[]')<j else j
        b=s[i:j2];return s[:j]+''.join(b.replace('Verdastra',n).replace('verdastra',n.lower()) for n in N)+s[j:]
    ed('src/data/graphics/pokemon.h',gfx)
    p='static const struct SpriteFrameImage sPicTable_Verdastra[] = {\n    overworld_ascending_frames(gObjectEventPic_Verdastra, 4, 4),\n};\n'
    ed('src/data/object_events/object_event_pic_tables_followers.h',after(p,''.join(p.replace('Verdastra',n) for n in N)))
    p='src/data/pokemon/multiverse_learnsets.h';s=open(R_+p).read().rstrip('\n')+'\n'
    for i,k,n in ALL:s+=f'\nstatic const struct LevelUpMove s{n}LevelUpLearnset[] = {{\n'+''.join(f'    LEVEL_UP_MOVE({a}, MOVE_{m}),\n' for a,m in learn(i,k))+'    LEVEL_UP_END\n};\n'
    open(R_+p,'w').write(s)
    TE=['Charizard','Umbreon','Gengar','Gardevoir','Magnezone'];BC=['RED','YELLOW','GREEN','PINK','YELLOW'];EG=['DRAGON','AMORPHOUS','AMORPHOUS','FAIRY','MINERAL']
    AN=[('ANIM_V_SQUISH_AND_BOUNCE','BACK_ANIM_SHAKE_GLOW_RED'),('ANIM_RISING_WOBBLE','BACK_ANIM_V_STRETCH'),('ANIM_RISING_WOBBLE','BACK_ANIM_V_STRETCH'),('ANIM_V_STRETCH','BACK_ANIM_V_STRETCH'),('ANIM_H_VIBRATE','BACK_ANIM_SHAKE_FLASH_YELLOW')]
    def fam(s):
        i=s.index('    [SPECIES_VERDASTRA] =');j=s.index('    [SPECIES_NEXSPARK] =');j2=min(j,s.index('    [SPECIES_CUBILUME] ='));b=s[i:j2];o=''
        for f,k,n in ALL:
            q=D5[n];t=b.replace('Verdastra',n).replace('VERDASTRA',n.upper());rx=lambda a,r:re.sub(a,lambda m:r,t)
            for kk,v in zip(('HP','Attack','Defense','Speed','SpAttack','SpDefense'),q['st']):t=re.sub(rf'\.base{kk} = \d+',f'.base{kk} = {v}',t)
            t=rx(r'\.types = .*',f".types = MON_TYPES({q['ty']}),");t=rx(r'\.catchRate = \d+',f'.catchRate = {(120,60,30)[k]}');t=rx(r'\.expYield = \d+',f'.expYield = {(64,150,255)[k]}');t=rx(r'\.evYield_\w+ = \d',f'.evYield_{q["ev"][0]} = {q["ev"][1]}')
            t=rx(r'\.genderRatio = .*','.genderRatio = MON_GENDERLESS,' if f in(1,4) else '.genderRatio = PERCENT_FEMALE(50),');t=rx(r'EGG_GROUP_GRASS','EGG_GROUP_'+EG[f]);t=rx(r'\.abilities = .*',f'.abilities = {{ ABILITY_{q["a"]}, ABILITY_NONE, ABILITY_NONE }},')
            t=rx(r'BODY_COLOR_\w+','BODY_COLOR_'+BC[f]);t=rx(r'\.categoryName = .*',f'.categoryName = _("{q["cat"]}"),');t=rx(r'\.height = \d+',f'.height = {q["h"]}');t=rx(r'\.weight = \d+',f'.weight = {q["w"]}')
            t=re.sub(r'\.description = COMPOUND_STRING\(.*?\),\n',lambda m:'.description = COMPOUND_STRING(\n            "'+'\\n"\n            "'.join(q['d'])+'"),\n',t,flags=re.S)
            t=t.replace('ANIM_H_SLIDE_SLOW',AN[f][0]).replace('BACK_ANIM_CONCAVE_ARC_SMALL',AN[f][1]).replace('.iconPalIndex = 7',f'.iconPalIndex = {IC[f][0]}').replace('sRoseradeTeachable',f's{TE[f]}Teachable')
            if f:t=t.replace('.frontPicYOffset = 0,',f'.frontPicYOffset = 0,\n        .enemyMonElevation = {(10,8,4)[k]},').replace('TRACKS_FOOT','TRACKS_NONE')
            t=re.sub(r'SHADOW\(.*?\)\n','SHADOW(%d, %d, SHADOW_SIZE_%s)\n'%(0,(3,8,12)[k] if f==0 else 14,'SML'[k]),t)
            if q['evo']:z=t.rindex('    },');t=t[:z]+f'        .evolutions = EVOLUTION({{EVO_LEVEL, {q["evo"][0]}, SPECIES_{q["evo"][1]}}}),\n'+t[z:]
            o+=t
        return s[:j]+o+s[j:]
    ed('src/data/pokemon/species_info/multiverse_families.h',fam)
    # abilities
    ed('include/constants/abilities.h',after('    ABILITY_ORBIT_GUARD = 321,\n','    ABILITY_MINDWAKE = 322,\n    ABILITY_VEILSHIFT = 323,\n    ABILITY_OVERCHARGE_CORE = 324,\n'))
    ab=lambda k,n,d,r,x='':f'    [ABILITY_{k}] =\n    {{\n        .name = _("{n}"),\n        .description = COMPOUND_STRING("{d}"),\n        .aiRating = {r},\n{x}    }},\n'
    ed('src/data/abilities.h',lambda s:s[:s.rindex('};')]+ab('MINDWAKE','Mindwake','Raises Sp. Atk on entry.',7)+ab('VEILSHIFT','Veilshift','Softens the first hit it takes.',5,'        .breakable = TRUE,\n')+ab('OVERCHARGE_CORE','Overcharge Core','Electricity makes it faster.',6,'        .breakable = TRUE,\n')+s[s.rindex('};'):])
    ed('src/battle_util.c',lambda s:s.replace('        case ABILITY_INTREPID_SWORD:\n','''        case ABILITY_MINDWAKE:
            if (shouldAbilityTrigger && CompareStat(battler, STAT_SPATK, MAX_STAT_STAGE, CMP_LESS_THAN, gLastUsedAbility))
            {
                gEffectBattler = gBattlerAbility = battler;
                SetStatChange(battler, STAT_SPATK, 1);
                BattleScriptCall(BattleScript_AbilityStatChange);
                effect++;
            }
            break;
        case ABILITY_INTREPID_SWORD:
''',1).replace('    case ABILITY_MOTOR_DRIVE:\n','    case ABILITY_MOTOR_DRIVE:\n    case ABILITY_OVERCHARGE_CORE:\n',1).replace('    case ABILITY_ORBIT_GUARD: // The Cubi','''    case ABILITY_VEILSHIFT: // The first damaging hit after it enters battle
        if (!gBattleMons[ctx->battlerDef].volatiles.veilshiftUsed)
        {
            modifier = UQ_4_12(0.75);
            recordAbility = TRUE;
        }
        break;
    case ABILITY_ORBIT_GUARD: // The Cubi''',1))
    ed('src/battle_ai_main.c',lambda s:s.replace('            case ABILITY_MOTOR_DRIVE:\n','            case ABILITY_MOTOR_DRIVE:\n            case ABILITY_OVERCHARGE_CORE:\n',1))
    ed('src/battle_ai_switch.c',lambda s:s.replace('absorbingTypeAbilities[numAbsorbingAbilities++] = ABILITY_MOTOR_DRIVE;','absorbingTypeAbilities[numAbsorbingAbilities++] = ABILITY_MOTOR_DRIVE;\n        absorbingTypeAbilities[numAbsorbingAbilities++] = ABILITY_OVERCHARGE_CORE;',1))
    ed('include/constants/battle.h',lambda s:s.replace('speedSwapped,                  (u32, 1))\n','speedSwapped,                  (u32, 1)) \\\n    F(VOLATILE_VEILSHIFT_USED,              veilshiftUsed,                 (u32, 1))\n',1))
    ed('src/battle_move_resolution.c',lambda s:s.replace('    GetBattlerPartyState(cv->battlerDef)->timesGotHit++;\n','    GetBattlerPartyState(cv->battlerDef)->timesGotHit++;\n    gBattleMons[cv->battlerDef].volatiles.veilshiftUsed = TRUE;\n',1))
    # moves
    ed('include/constants/moves.h',after('    MOVE_CUBE_BARRAGE,\n',''.join(f'    MOVE_{m},\n' for m in SIG)))
    T_=['CrestFlare','VoidCurrent','HushVeil','DreamPulse','ArcOrbit']
    ed('include/battle_anim_scripts.h',after('extern const u8 gBattleAnimMove_CubeBarrage[];\n',''.join(f'extern const u8 gBattleAnimMove_{t}[];\n' for t in T_)))
    def mv(k,t,n,d,ty,pw,ac,pp,cat,add,eff='EFFECT_HIT',tgt='TARGET_SELECTED',x=''):return f'''    [MOVE_{k}] =
    {{
        .name = COMPOUND_STRING("{n}"),
        .description = COMPOUND_STRING(
            "{d[0]}\\n"
            "{d[1]}"),
        .effect = {eff},
        .power = {pw},
        .type = TYPE_{ty},
        .accuracy = {ac},
        .pp = {pp},
        .target = {tgt},
        .priority = 0,
        .category = DAMAGE_CATEGORY_{cat},
{add}{x}        .contestEffect = CONTEST_EFFECT_HIGHLY_APPEALING,
        .contestCategory = CONTEST_CATEGORY_BEAUTY,
        .contestComboStarterId = 0,
        .contestComboMoves = {{0}},
        .battleAnimScript = gBattleAnimMove_{t},
        .validApprenticeMove = TRUE,
    }},

'''
    ae=lambda e,c,x='':f'        .additionalEffects = ADDITIONAL_EFFECTS({{\n            .moveEffect = {e},\n{x}            .chance = {c},\n        }}),\n'
    cp=re.search(r'    \[MOVE_COSMIC_POWER\] =\n.*?\n    \},\n',open(R_+'src/data/moves_info.h').read(),re.S)[0];print(cp)
    globals()['CP']=cp
    M=mv('CREST_FLARE',T_[0],'Crest Flare',('Throws the blaze of its crest.','It may raise the user\'s Attack.'),'FIRE',80,100,15,'PHYSICAL',ae('MOVE_EFFECT_STAT_PLUS',20,'            .self = TRUE,\n            .attack = 1,\n'))
    M+=mv('VOID_CURRENT',T_[1],'Void Current',('A dark current from a rift.','It may lower the foe\'s Speed.'),'DARK',80,100,15,'SPECIAL',ae('MOVE_EFFECT_STAT_MINUS',30,'            .speed = 1,\n'))
    M+=mv('DREAM_PULSE',T_[3],'Dream Pulse',('Waves of a waking dream. May','lower the foe\'s Sp. Def.'),'PSYCHIC',85,100,10,'SPECIAL',ae('MOVE_EFFECT_STAT_MINUS',20,'            .spDef = 1,\n'))
    M+=mv('ARC_ORBIT',T_[4],'Arc Orbit',('A charged core circles the','foe. It may cause paralysis.'),'ELECTRIC',80,100,15,'SPECIAL',ae('MOVE_EFFECT_PARALYSIS',30))
    h=cp.replace('MOVE_COSMIC_POWER','MOVE_HUSH_VEIL');h=re.sub(r'\.name = .*','.name = COMPOUND_STRING("Hush Veil"),',h);h=re.sub(r'\.description = COMPOUND_STRING\(.*?\),\n','.description = COMPOUND_STRING(\n            "A quiet veil that raises\\\\n"\n            "Defense and Sp. Def."),\n',h,count=1,flags=re.S);h=re.sub(r'\.type = .*','.type = TYPE_GHOST,',h);h=re.sub(r'gBattleAnimMove_\w+','gBattleAnimMove_HushVeil',h)
    ed('src/data/moves_info.h',lambda s:s.replace('    [MOVE_CUBE_BARRAGE] =\n',M+h+'\n    [MOVE_CUBE_BARRAGE] =\n',1))
    def anim(s):
        a=s.index('static const struct MultiverseMoveAnim sMultiverseMoveAnims[] =');inc='';row=''
        for t,f,arc in(('CrestFlare','crest_flare',18),('VoidCurrent','void_current',6),('DreamPulse','dream_pulse',10),('ArcOrbit','arc_orbit',24)):
            inc+=f'static const u8 s{t}_Charge[] = INCGFX_U8("graphics/battle_anims/multiverse/{f}_charge.png", ".4bpp");\nstatic const u8 s{t}_Burst[] = INCGFX_U8("graphics/battle_anims/multiverse/{f}_burst.png", ".4bpp");\nstatic const u16 s{t}_Pal[] = INCGFX_U16("graphics/battle_anims/multiverse/{f}_charge.png", ".gbapal");\n'
            row+=f'    {{s{t}_Charge, s{t}_Burst, s{t}_Pal, 10, TRUE, FALSE, {arc}}},\n'
        s=s[:a]+inc+'\n'+s[a:];z=s.index('};\n',s.index('sMultiverseMoveAnims[] ='));return s[:z]+row+s[z:]
    ed('src/battle_anim_multiverse.c',anim)
    def scr(t,k,rgb,s1,s2,s3):return f'''gBattleAnimMove_{t}::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 0, 9, {rgb}
	createvisualtask AnimTask_MultiverseMove, 2, {k}
	playsewithpan {s1}, SOUND_PAN_ATTACKER
	delay 38
	playsewithpan {s2}, SOUND_PAN_ATTACKER
	delay 26
	playsewithpan {s3}, SOUND_PAN_TARGET
	createvisualtask AnimTask_ShakeMon2, 2, ANIM_TARGET, 3, 0, 24, 1
	delay 34
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 1, 9, 0, {rgb}
	waitforvisualfinish
	end

'''
    X=scr('CrestFlare',6,'RGB(12, 2, 0)','SE_M_FLAME_WHEEL','SE_M_RAZOR_WIND','SE_M_SACRED_FIRE2')+scr('VoidCurrent',7,'RGB(1, 0, 4)','SE_M_CONFUSE_RAY','SE_M_GUST','SE_M_FAINT_ATTACK')+scr('DreamPulse',8,'RGB(11, 2, 15)','SE_M_HYPER_BEAM2' if 0 else 'SE_M_MORNING_SUN','SE_M_PSYBEAM','SE_M_SUPERSONIC')+scr('ArcOrbit',9,'RGB(2, 3, 9)','SE_M_CHARGE','SE_M_THUNDER_WAVE','SE_M_THUNDERBOLT')
    X+='''gBattleAnimMove_HushVeil::
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 0, 8, RGB(0, 6, 8)
	waitforvisualfinish
	playsewithpan SE_M_MOONLIGHT, SOUND_PAN_ATTACKER
	createvisualtask AnimTask_OmnexionEffect, 2, 2
	createvisualtask AnimTask_BlendColorCycle, 2, F_PAL_ATTACKER, 2, 3, 0, 9, RGB(13, 31, 26)
	waitforvisualfinish
	createvisualtask AnimTask_BlendBattleAnimPal, 10, F_PAL_BG, 2, 8, 0, RGB(0, 6, 8)
	waitforvisualfinish
	end

'''
    ed('data/battle_anim_scripts.s',lambda s:s.replace('gBattleAnimMove_CubeBarrage::\n',X+'gBattleAnimMove_CubeBarrage::\n',1))
if __name__=='__main__':main()
