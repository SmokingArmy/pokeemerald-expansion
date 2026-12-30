import sys;sys.path[:0]=['/home/claude/w/cform','/home/claude/w/cosmicforms']
from back import *
import re,os,wave,glob
R_='/home/claude/repo/';O=pickle.load(open('/home/claude/w/cform/ow.pkl','rb'))
NM=dict(bird=('Skitwren','Novawren'),shroom=('Capclaw','Nebclaw'),gecko=('Gecurl','Starcurl'),hare=('Thistlop','Voidlop'),rock=('Cairnlet','Riftcairn'),ray=('Driftray','Astroray'))
ALL=[(n,v,NM[n]['nc'.index(v)]) for n in N for v in 'nc'];NN=[a[2] for a in ALL]
def wpal(p,path):open(path,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in p))
def save_(a,p,path,bits=4):
    i=Image.fromarray(a.astype(np.uint8));i.putpalette([int(v) for c in p for v in c]);i.save(path,bits=bits)
IP=[[tuple(map(int,l.split())) for l in open(R_+f'graphics/pokemon/icon_palettes/pal{k}.pal').read().split('\n')[3:19]] for k in range(8)]
import colorsys
NS=dict(bird=lambda h,s,v:(.55,min(1,s*1.5+.12),v),shroom=lambda h,s,v:((h+.58)%1 if s>.4 and (h<.06 or h>.95) else h,s,v),gecko=lambda h,s,v:(.09 if .12<h<.36 else h,min(1,s*1.15),min(1,v*1.12)),hare=lambda h,s,v:(.60,s*.42,min(1,v*1.12)),rock=lambda h,s,v:(.45 if s>.3 and v>.6 else .97,s if s>.3 else s*1.3+.08,v),ray=lambda h,s,v:(.93 if s>.3 else h,s*.72,min(1,v*1.12)))
def nshiny(p,n):                                       # shiny of the ordinary form: its own colours, light and shade kept
    o=[]
    for c in p:
        h,s,v=colorsys.rgb_to_hsv(*[x/255 for x in c])
        if v<.2 or (s<.14 and v>.9):o.append(tuple(int(x) for x in c));continue
        o.append(tuple(int(x*255)//8*8 for x in colorsys.hsv_to_rgb(*NS[n](h,s,v))))
    return np.array(o)
SHP={k:(nshiny(P[k],k[0]) if k[1]=='n' else shiny(P[k],k[0])) for k in P}
def frame2(z,n,v):
    l,k=nd.label(z>0,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;main=l==s.argmax();o=np.zeros_like(z);b=np.where(main,z,0)
    if n in('rock','ray'):o[1:]=b[:-1] if not b[63].any() else 0;o=o if o.any() else b
    else:                                              # breathes: everything above the hip sinks by a pixel
        ys=np.nonzero(b.any(1))[0];c=ys[0]+int((ys[-1]-ys[0])*.72);o=b.copy();o[ys[0]+1:c+1]=b[ys[0]:c];o[ys[0]]=0
    for i in range(1,k+1):
        if i==s.argmax():continue
        m=l==i;yy,xx=np.nonzero(m);d=-1 if i%2 else -2
        if yy.min()+d<0:d=1
        q=o[yy+d,xx]==0;o[(yy+d)[q],xx[q]]=z[yy[q],xx[q]]
    return o
ICB={}
def icon(n,v):
    a=O[n,v];f=a[:,128:192];p=np.vstack([[0,0,0],P[n,v]]).astype(float);cnt=np.bincount(f.ravel(),minlength=16)[1:].astype(float);w=np.array([1.4,2,1.4]);best=None
    for k in(7,0,1,2,3,4,5,6):
        q=np.array(IP[k],float);d=((p[1:,None]-q[None,1:])**2*w).sum(2);e=(d.min(1)**.5*cnt).sum()
        if best is None or e<best[0]:best=(e,k,np.r_[0,d.argmin(1)+1])
    ICB[n,v]=best[1];z=best[2][f];return np.vstack([z[:,:32],z[:,32:]]),IP[best[1]],best[1]
def art():
    for n,v,nm in ALL:
        d=R_+'graphics/pokemon/'+nm.lower();os.makedirs(d,exist_ok=True);p=[(160,203,140)]+[tuple(c) for c in P[n,v]];sp=[(160,203,140)]+[tuple(c) for c in SHP[n,v]];z=F[n,v]
        save_(np.vstack([z,frame2(z,n,v)]),p,d+'/anim_front.png');save_(B[n,v],p,d+'/back.png');save_(O[n,v],p,d+'/overworld.png')
        for a in('normal','overworld_normal'):wpal(p,f'{d}/{a}.pal')
        for a in('shiny','overworld_shiny'):wpal(sp,f'{d}/{a}.pal')
        i,q,k=icon(n,v);save_(i,q,d+'/icon.png')
        t=np.zeros((16,16),int);i=N.index(n)
        for y,l in enumerate([("...#..#..#","....#.#.#.",".....###..","......#...","......#..."),(".##....##.","..#....#..",".##....##.","..#....#.."),("..#.#.#...","...###....","..#####...","...###...."),("...##.....","...##.....","..####....","..####...."),("....#.....","...###....","..#####...","...###....","....#....."),("....#.....","..##.##...","#########.","...###....")][i]):
            for x,c in enumerate(l):t[5+y,3+x]=c=='#'
        q=Image.new('P',(16,16));q.putpalette([255,255,255,0,0,0]);q.putdata([int(a) for a in t.ravel()]);q.save(d+'/footprint.png',bits=1)
CRY=dict(bird=('taillow','pidgey',1.35),shroom=('paras','nosepass',1.1),gecko=('treecko','paras',1.25),hare=('buneary','minun',.95),rock=('geodude','nosepass',1.15),ray=('mantyke','swablu',1.0))
def cries():
    D=R_+'sound/direct_sound_samples/cries/'
    def rd(m):w=wave.open(D+m+'.wav');return (np.frombuffer(w.readframes(w.getnframes()),np.uint8).astype(float)-128)/128,w.getframerate()
    for n,v,nm in ALL:
        m1,m2,sp=CRY[n];cos=v=='c';a,ra=rd(m1);b,rb=rd(m2);sp*=.86 if cos else 1;T=min(1.5,max(.35,min(len(a)/ra/sp,len(b)/rb/sp*1.2)))+(.22 if cos else 0);t=np.arange(int(T*13379))/13379
        g=lambda s,r,k:np.interp(t*r*k,np.arange(len(s)),s,right=0);x=.7*g(a,ra,sp)+.4*g(b,rb,sp*1.02)
        if cos:                                        # the same voice through a crack in space: ring tone and an echo
            f={'bird':520,'shroom':180,'gecko':340,'hare':440,'rock':120,'ray':260}[n];x=.6*x+.5*x*np.sin(2*np.pi*f*t*(1+.25*t));e=int(.11*13379);y=x.copy();y[e:]+=.45*x[:-e];y[2*e:]+=.2*x[:-2*e];x=y
        x*=np.minimum(1,np.minimum(t/.008,(t[-1]-t)/.1));x=x/np.abs(x).max()*.9;w=wave.open(D+nm.lower()+'.wav','wb');w.setparams((1,1,13379,0,'NONE',''));w.writeframes((x*127+128).round().clip(0,255).astype(np.uint8).tobytes());w.close()
X=lambda *st,**k:dict(st=st,**k)      # HP Atk Def Spe SpA SpD
D={'Skitwren':X(60,65,50,95,55,55,h=3,w=18,cat='Skip Bird',a=('KEEN_EYE','EARLY_BIRD'),ty='TYPE_NORMAL, TYPE_FLYING',ev='Speed',bc='BROWN',eg='FLYING',te='Pigeot' if 0 else 'Pidgeot',tr='FOOT',d=('It hops everywhere and only flies when it','is late. Farmers know spring is here when','they hear its little feet on the roof.')),
'Novawren':X(65,70,55,110,95,60,h=3,w=11,cat='Rift Bird',a=('TINTED_LENS',),ty='TYPE_COSMIC, TYPE_FLYING',ev='Speed',bc='PURPLE',eg='FLYING',te='Pidgeot',tr='FOOT',d=('A Skitwren that flew through a rift. Half','of its wing is still on the other side,','and stars shine through the gap.')),
'Capclaw':X(75,80,95,30,55,70,h=4,w=160,cat='Cap Crab',a=('EFFECT_SPORE','SHELL_ARMOR'),ty='TYPE_BUG, TYPE_GRASS',ev='Defense',bc='RED',eg='BUG',te='Parasect',tr='FOOT',d=('Moss grows on its cap because it sits','still for days. If you lean on one, it','quietly walks away with your lunch.')),
'Nebclaw':X(80,85,105,35,85,80,h=4,w=130,cat='Nebula Crab',a=('POISON_TOUCH',),ty='TYPE_COSMIC, TYPE_BUG',ev='Defense',bc='PURPLE',eg='BUG',te='Parasect',tr='FOOT',d=('A small nebula turns inside its broken','cap. The missing pieces never fall. They','follow it like a flock.')),
'Gecurl':X(55,70,60,80,75,60,h=5,w=42,cat='Curl Tail',a=('CHLOROPHYLL','LIMBER'),ty='TYPE_GRASS',ev='SpAttack',bc='GREEN',eg='MONSTER' if 0 else 'FIELD',te='Sceptile',tr='FOOT',d=('It sleeps hanging from a branch by its','curled tail. The tighter the curl, the','deeper the dream.')),
'Starcurl':X(60,80,65,95,95,65,h=6,w=36,cat='Star Tail',a=('REGENERATOR',),ty='TYPE_COSMIC, TYPE_GRASS',ev='SpAttack',bc='BLUE',eg='FIELD',te='Sceptile',tr='FOOT',d=('Crystals broke through its back when the','rift touched it. Its tail curls around a','spot in space nobody can see.')),
'Thistlop':X(80,70,60,85,50,65,h=7,w=120,cat='Burr Hare',a=('FLUFFY','RUN_AWAY'),ty='TYPE_NORMAL',ev='HP',bc='BROWN',eg='FIELD',te='Lopunny',tr='FOOT',d=('Seeds stick to its fur and it plants a','new meadow wherever it naps. It shares','its warm collar with lost chicks.')),
'Voidlop':X(85,75,65,95,90,75,h=8,w=90,cat='Hollow Hare',a=('MAGIC_GUARD',),ty='TYPE_COSMIC, TYPE_NORMAL',ev='SpAttack',bc='BLACK',eg='FIELD',te='Lopunny',tr='FOOT',d=('One ear hears our world. The other has','come apart and listens to a different','one. It nods at voices only it can hear.')),
'Cairnlet':X(65,85,105,30,45,70,h=6,w=640,cat='Stacked',a=('STURDY','SOLID_ROCK'),ty='TYPE_ROCK, TYPE_GROUND',ev='Defense',bc='GRAY',eg='MINERAL',te='Golem',tr='NONE',d=('Hikers stack stones to mark a safe path.','Now and then one of the piles opens its','eyes and leads the way.')),
'Riftcairn':X(70,85,115,40,100,80,h=7,w=410,cat='Orbit Stone',a=('SOLID_ROCK',),ty='TYPE_COSMIC, TYPE_ROCK',ev='SpAttack',bc='PURPLE',eg='MINERAL',te='Golem',tr='NONE',d=('Its stones circle a tiny whirlpool of','light. Compasses spin near it, yet it','still knows the way home.')),
'Driftray':X(75,55,65,80,75,80,h=9,w=85,cat='Drift Ray',a=('WATER_ABSORB','SWIFT_SWIM'),ty='TYPE_WATER, TYPE_FLYING',ev='SpDefense',bc='BLUE',eg='WATER_1',te='Mantine',tr='NONE',d=('It swims so smoothly that it forgets to','stop at the surface. Lake children wave','when one glides past.')),
'Astroray':X(80,60,70,95,105,85,h=10,w=60,cat='Star Ray',a=('LEVITATE',),ty='TYPE_COSMIC, TYPE_WATER',ev='SpAttack',bc='PURPLE',eg='WATER_1',te='Mantine',tr='NONE',d=('It took the space between worlds for a','deeper lake. The torn wing is made of','light and leaves sparks behind.'))}
LV={'bird':[(1,'PECK'),(1,'GROWL'),(5,'QUICK_ATTACK'),(9,'SAND_ATTACK'),(13,'WING_ATTACK'),(17,'AGILITY'),(22,'AERIAL_ACE'),(27,'DOUBLE_TEAM'),(33,'AIR_SLASH'),(39,'FEATHER_DANCE'),(45,'BRAVE_BIRD')],
'shroom':[(1,'SCRATCH'),(1,'HARDEN'),(5,'ABSORB'),(9,'BUG_BITE'),(13,'STUN_SPORE'),(17,'MEGA_DRAIN'),(22,'X_SCISSOR'),(27,'PROTECT'),(33,'GIGA_DRAIN'),(39,'SPORE'),(45,'LEECH_LIFE')],
'gecko':[(1,'POUND'),(1,'LEER'),(5,'ABSORB'),(9,'QUICK_ATTACK'),(13,'MEGA_DRAIN'),(17,'RAZOR_LEAF'),(22,'SLAM'),(27,'SYNTHESIS'),(33,'ENERGY_BALL'),(39,'LEAF_BLADE'),(45,'LEAF_STORM')],
'hare':[(1,'POUND'),(1,'DEFENSE_CURL'),(5,'QUICK_ATTACK'),(9,'BABY_DOLL_EYES'),(13,'DOUBLE_KICK'),(17,'HEADBUTT'),(22,'CHARM'),(27,'TAKE_DOWN'),(33,'WISH'),(39,'BODY_SLAM'),(45,'DOUBLE_EDGE')],
'rock':[(1,'TACKLE'),(1,'HARDEN'),(5,'ROCK_THROW'),(9,'MUD_SLAP'),(13,'ROLLOUT'),(17,'ROCK_TOMB'),(22,'IRON_DEFENSE'),(27,'BULLDOZE'),(33,'ROCK_SLIDE'),(39,'STEALTH_ROCK'),(45,'EARTHQUAKE')],
'ray':[(1,'WATER_GUN'),(1,'SUPERSONIC'),(5,'GUST'),(9,'BUBBLE_BEAM'),(13,'WING_ATTACK'),(17,'WATER_PULSE'),(22,'CONFUSE_RAY'),(27,'AQUA_RING'),(33,'AIR_SLASH'),(39,'SURF'),(45,'HYDRO_PUMP')]}
def learn(n,v):
    L=list(LV[n])
    if v=='c':                                          # the rift adds its own moves, and what each one became good at
        x={'bird':'SWIFT','shroom':'NIGHT_SHADE','gecko':'POWER_GEM','hare':'MOONLIGHT','rock':'ANCIENT_POWER','ray':'AURORA_BEAM'}[n];k={17:(17,x),27:(27,'COSMIC_VEIL' if n in('shroom','rock') else 'COSMIC_POWER'),39:(39,'RIFT_PULSE')};L=[k.get(a,(a,m)) for a,m in L];L[2]=(5,'NEBULA_SPARK') if 0 else L[2];L.insert(4,(11,'NEBULA_SPARK'))
    return L
def ed(p,f):
    s=open(R_+p).read();t=f(s);assert t!=s,p;open(R_+p,'w').write(t)
def after(a,b):
    def f(s):assert s.count(a)==1,(a,s.count(a));return s.replace(a,a+b)
    return f
def main():
    ed('include/constants/species.h',after('    SPECIES_VOLTARIS,\n',''.join(f'    SPECIES_{n.upper()},\n' for n in NN)));L=NN[-1].upper()
    ed('include/constants/pokedex.h',lambda s:s.replace('    NATIONAL_DEX_VOLTARIS,\n','    NATIONAL_DEX_VOLTARIS,\n'+''.join(f'    NATIONAL_DEX_{n.upper()},\n' for n in NN)).replace('NATIONAL_DEX_COUNT  NATIONAL_DEX_VOLTARIS',f'NATIONAL_DEX_COUNT  NATIONAL_DEX_{L}').replace('    F(VOLTARIS)\n','    F(VOLTARIS) \\\n'+' \\\n'.join(f'    F({n.upper()})' for n in NN)+'\n').replace('(HOENN_DEX_VOLTARIS + 1)',f'(HOENN_DEX_{L} + 1)'))
    ed('include/constants/cries.h',after('    CRY_VOLTARIS,\n',''.join(f'    CRY_{n.upper()},\n' for n in NN)))
    ed('sound/cry_tables.inc',lambda s:s.replace('\tcry Cry_Voltaris\n','\tcry Cry_Voltaris\n'+''.join(f'\tcry Cry_{n}\n' for n in NN)).replace('\tcry_reverse Cry_Voltaris\n','\tcry_reverse Cry_Voltaris\n'+''.join(f'\tcry_reverse Cry_{n}\n' for n in NN)))
    c=lambda n:f'\t.align 2\nCry_{n}::\n.if TESTING == FALSE\n\t.incbin "sound/direct_sound_samples/cries/{n.lower()}.bin"\n.endif\n'
    ed('sound/direct_sound_data.inc',after(c('Voltaris'),''.join(map(c,NN))));HW={}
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
        for n in NN:a=put(a,n,lambda m:m<n.upper());b=put(b,n,lambda m:m in HW and HW[m][1]<=D[n]['w']);h=put(h,n,lambda m:m in HW and HW[m][0]<=D[n]['h']);HW[n.upper()]=(D[n]['h'],D[n]['w'])
        return a+'const u16 gPokedexOrder_Weight[]'+b+'const u16 gPokedexOrder_Height[]'+h
    ed('src/data/pokemon/pokedex_orders.h',orders)
    def gfx(s):
        i=s.index('    const u32 gMonFrontPic_Voltaris[]');m=re.search(r'gShinyOverworldPalette_Voltaris.*\n(\s*#endif.*\n)*',s[i:]);j=i+m.end();b=s[i:j].rstrip('\n')+'\n\n';return s[:j]+('' if s[:j].endswith('\n\n') else '\n')+''.join(b.replace('Voltaris',n).replace('voltaris',n.lower()) for n in NN)+s[j:]
    ed('src/data/graphics/pokemon.h',gfx)
    p='static const struct SpriteFrameImage sPicTable_Voltaris[] = {\n    overworld_ascending_frames(gObjectEventPic_Voltaris, 4, 4),\n};\n'
    ed('src/data/object_events/object_event_pic_tables_followers.h',after(p,''.join(p.replace('Voltaris',n) for n in NN)))
    p='src/data/pokemon/multiverse_learnsets.h';s=open(R_+p).read().rstrip('\n')+'\n'
    for n,v,nm in ALL:s+=f'\nstatic const struct LevelUpMove s{nm}LevelUpLearnset[] = {{\n'+''.join(f'    LEVEL_UP_MOVE({a}, MOVE_{m}),\n' for a,m in learn(n,v))+'    LEVEL_UP_END\n};\n'
    open(R_+p,'w').write(s)
    AN=dict(bird=('ANIM_V_JUMPS_SMALL','BACK_ANIM_H_SLIDE'),shroom=('ANIM_H_SLIDE_SLOW','BACK_ANIM_H_VIBRATE'),gecko=('ANIM_V_SQUISH_AND_BOUNCE','BACK_ANIM_H_SLIDE'),hare=('ANIM_V_JUMPS_SMALL','BACK_ANIM_V_STRETCH'),rock=('ANIM_RISING_WOBBLE','BACK_ANIM_V_STRETCH'),ray=('ANIM_CIRCULAR_STRETCH' if 0 else 'ANIM_RISING_WOBBLE','BACK_ANIM_H_SLIDE'))
    def fam(s):
        i=s.index('    [SPECIES_VOLTARIS] =');j=s.index('    [SPECIES_NEXSPARK] =');b=s[i:j];o=''
        for n,v,nm in ALL:
            q=D[nm];t=b.replace('Voltaris',nm).replace('VOLTARIS',nm.upper());rx=lambda a,r:re.sub(a,lambda m:r,t)
            for kk,x in zip(('HP','Attack','Defense','Speed','SpAttack','SpDefense'),q['st']):t=re.sub(rf'\.base{kk} = \d+',f'.base{kk} = {x}',t)
            t=rx(r'\.types = .*',f".types = MON_TYPES({q['ty']}),");t=rx(r'\.catchRate = \d+',f".catchRate = {190 if v=='n' else 75}");t=rx(r'\.expYield = \d+',f".expYield = {110 if v=='n' else 155}");t=rx(r'\.evYield_\w+ = \d',f".evYield_{q['ev']} = {1 if v=='n' else 2}")
            t=rx(r'\.genderRatio = .*','.genderRatio = MON_GENDERLESS,' if n=='rock' else '.genderRatio = PERCENT_FEMALE(50),');t=rx(r'EGG_GROUP_\w+','EGG_GROUP_'+q['eg']);a=list(q['a'])+['NONE']*3;t=rx(r'\.abilities = .*',f".abilities = {{ ABILITY_{a[0]}, ABILITY_{a[1]}, ABILITY_NONE }},")
            t=rx(r'BODY_COLOR_\w+','BODY_COLOR_'+q['bc']);t=rx(r'\.categoryName = .*',f'.categoryName = _("{q["cat"]}"),');t=rx(r'\.height = \d+',f'.height = {q["h"]}');t=rx(r'\.weight = \d+',f'.weight = {q["w"]}')
            t=re.sub(r'\.description = COMPOUND_STRING\(.*?\),\n',lambda m:'.description = COMPOUND_STRING(\n            "'+'\\n"\n            "'.join(q['d'])+'"),\n',t,flags=re.S)
            t=rx(r'\.frontAnimId = \w+','.frontAnimId = '+AN[n][0]);t=rx(r'\.backAnimId = \w+','.backAnimId = '+AN[n][1]);t=rx(r'\.iconPalIndex = \d',f'.iconPalIndex = {ICB[n,v]}');t=rx(r'\.teachableLearnset = \w+',f'.teachableLearnset = s{q["te"]}TeachableLearnset')
            fl=n in('rock','ray');t=rx(r'        \.enemyMonElevation = \d+,\n','        .enemyMonElevation = 7,\n' if fl else '');t=rx(r'TRACKS_\w+','TRACKS_'+q['tr']);t=re.sub(r'SHADOW\(.*?\)\n','SHADOW(0, %d, SHADOW_SIZE_%s)\n'%((14,'M') if fl else (2,'S' if n=='bird' else 'M')),t);o+=t
        return s[:j]+o+s[j:]
    ed('src/data/pokemon/species_info/multiverse_families.h',fam)
if __name__=='__main__':
    art();cries()
    if 'art' not in sys.argv:main()
    Z=2;W=Image.new('RGB',(64*Z*6+20,12*66*Z),(160,203,140))
    for i,(n,v,nm) in enumerate(ALL):
        f=np.array(Image.open(R_+f'graphics/pokemon/{nm.lower()}/anim_front.png'));ic=Image.open(R_+f'graphics/pokemon/{nm.lower()}/icon.png')
        for j,(z,p) in enumerate(((f[:64],P[n,v]),(f[64:],P[n,v]),(B[n,v],P[n,v]),(f[:64],SHP[n,v]),(B[n,v],SHP[n,v]))):
            a=np.full((64,64,3),(160,203,140),np.uint8);a[z>0]=np.asarray(p)[z[z>0]-1];W.paste(Image.fromarray(a).resize((64*Z,64*Z),0),(j*64*Z,i*66*Z))
        a=np.array(ic);p=np.array(ic.getpalette()[:48]).reshape(-1,3);r=np.full(a.shape+(3,),(160,203,140),np.uint8);r[a>0]=p[a[a>0]];W.paste(Image.fromarray(r).resize((64,128),0),(5*64*Z+30,i*66*Z))
    W.crop((0,0,W.width,6*66*Z)).save('/tmp/fr/in1.png');W.crop((0,6*66*Z,W.width,W.height)).save('/tmp/fr/in2.png')
