import re,wave,numpy as np
N=('nexling','nexion');C=str.capitalize
def sub(p,a,b,n=1):
    s=open(p).read();assert a in s,(p,a);open(p,'w').write(s.replace(a,b,n))
s=open('sound/direct_sound_data.inc').read();m=re.search(r'\t\.align 2\nCry_Verdastra::\n.*?\.endif\n',s,re.S);blk=m[0];s=s[:m.end()]+''.join(blk.replace('Verdastra',C(n)).replace('verdastra',n) for n in N)+s[m.end():];open('sound/direct_sound_data.inc','w').write(s);print(blk)
# graphics block
p='src/data/graphics/pokemon.h';s=open(p).read();i=s.index('    const u32 gMonFrontPic_Cindrite[]');j=s.index('    const u32 gMonFrontPic_Cinderoid[]');b=s[i:j];k=s.index('    const u32 gMonFrontPic_Omnexion[]')
s=s[:k]+''.join(b.replace('Cindrite',C(n)).replace('cindrite',n) for n in N)+s[k:];open(p,'w').write(s)
sub('src/data/object_events/object_event_pic_tables_followers.h','static const struct SpriteFrameImage sPicTable_Omnexion[]',''.join(f'static const struct SpriteFrameImage sPicTable_{C(n)}[] = {{\n    overworld_ascending_frames(gObjectEventPic_{C(n)}, 4, 4),\n}};\n' for n in N)+'static const struct SpriteFrameImage sPicTable_Omnexion[]')
# species
D={'nexling':dict(st=(50,40,45,60,65,50),exp=70,ev=1,h=6,w=65,cat='Star Seed',txt=('A piece of Omnexion that fell to Earth.','The ring on its brow glows brighter','whenever a rift opens nearby.'),evo='.evolutions = EVOLUTION({EVO_LEVEL, 30, SPECIES_NEXION}),',sc=(480,18),y=5,sh='SHADOW(-4, 6, SHADOW_SIZE_S)',an='ANIM_V_SQUISH_AND_BOUNCE'),
   'nexion':dict(st=(78,65,70,95,110,82),exp=175,ev=2,h=14,w=580,cat='Orbit',txt=('The planet on its tail is real. It keeps','a tiny world safe there until it grows','strong enough to guard a bigger one.'),evo='.evolutions = EVOLUTION({EVO_LEVEL, 55, SPECIES_OMNEXION}),',sc=(290,4),y=0,sh='SHADOW(-4, 11, SHADOW_SIZE_M)',an='ANIM_V_STRETCH')}
p='src/data/pokemon/species_info/multiverse_families.h';s=open(p).read();i=s.index('    [SPECIES_CINDEROID] =');j=s.index('    [SPECIES_OBSIDINOVA] =');T=s[i:j];out=''
for n in N:
    d=D[n];t=T.replace('Cinderoid',C(n)).replace('CINDEROID',n.upper())
    for f,v in zip(('HP','Attack','Defense','Speed','SpAttack','SpDefense'),d['st']):t=re.sub(rf'\.base{f} = \d+',f'.base{f} = {v}',t)
    R=[(r'TYPE_FIRE, TYPE_ROCK','TYPE_DARK, TYPE_PSYCHIC'),(r'catchRate = \d+','catchRate = 3'),(r'expYield = \d+',f'expYield = {d["exp"]}'),(r'evYield_SpAttack = \d',f'evYield_SpAttack = {d["ev"]}'),(r'\.genderRatio = [^\n]+','.genderRatio = MON_GENDERLESS,'),(r'eggCycles = \d+','eggCycles = 120'),(r'friendship = \w+','friendship = 0'),(r'GROWTH_\w+','GROWTH_SLOW'),(r'EGG_GROUP_MINERAL','EGG_GROUP_NO_EGGS_DISCOVERED'),(r'ABILITY_BLAZE','ABILITY_MULTIVERSAL_CORE'),(r'categoryName = _\("[^"]+"\)',f'categoryName = _("{d["cat"]}")'),(r'\.height = \d+',f'.height = {d["h"]}'),(r'\.weight = \d+',f'.weight = {d["w"]}'),(r'COMPOUND_STRING\(.*?"\),','COMPOUND_STRING(\n            '+'\n            '.join('"%s%s"'%(l,'\\\\n' if q<2 else '') for q,l in enumerate(d['txt']))+'),'),(r'pokemonScale = \d+',f'pokemonScale = {d["sc"][0]}'),(r'pokemonOffset = \d+',f'pokemonOffset = {d["sc"][1]}'),(r'frontPicYOffset = \d+',f'frontPicYOffset = {d["y"]}'),(r'iconPalIndex = \d','iconPalIndex = 6'),(r'SHADOW\([^)]*\)',d['sh']),(r'\.frontAnimId = \w+','.frontAnimId = '+d['an']),(r'sMagmortarTeachableLearnset','sOmnexionTeachableLearnset'),(r'\.evolutions = [^\n]+',d['evo'])]
    for a,b in R:
        t,c=re.subn(a,b,t,flags=re.S);assert c,(n,a)
    out+=t
s=s.rstrip()+'\n\n'+out.rstrip()+'\n';open(p,'w').write(s)
L={'nexling':[(1,'CONFUSION'),(1,'TAIL_WHIP'),(5,'QUICK_ATTACK'),(10,'SWIFT'),(15,'BITE'),(20,'PSYBEAM'),(25,'CALM_MIND'),(33,'ASSURANCE'),(39,'RECOVER'),(46,'PSYCHIC')],
   'nexion':[(1,'CONFUSION'),(1,'TAIL_WHIP'),(1,'QUICK_ATTACK'),(1,'SWIFT'),(15,'BITE'),(20,'PSYBEAM'),(25,'CALM_MIND'),(32,'ASSURANCE'),(37,'RECOVER'),(42,'PSYCHIC'),(47,'DARK_PULSE'),(52,'COSMIC_POWER'),(60,'AURA_SPHERE')]}
open('src/data/pokemon/multiverse_learnsets.h','a').write(''.join(f'\nstatic const struct LevelUpMove s{C(n)}LevelUpLearnset[] = {{\n'+''.join(f'    LEVEL_UP_MOVE({a}, MOVE_{b}),\n' for a,b in l)+'    LEVEL_UP_END\n};\n' for n,l in L.items()))
sub('src/data/pokemon/omnexion_learnsets.h','LevelUpLearnset[] = {\n','LevelUpLearnset[] = {\n    LEVEL_UP_MOVE(0, MOVE_RIFT_PULSE),\n    LEVEL_UP_MOVE(1, MOVE_RIFT_PULSE),\n')
# omnexion battle frames like the others
s=open('src/data/pokemon/species_info.h').read();i=s.index('[SPECIES_OMNEXION] =');q=s[i:].replace('ANIM_FRAMES(ANIMCMD_FRAME(1, 24), ANIMCMD_FRAME(0, 1),)','ANIM_FRAMES(ANIMCMD_FRAME(0, 8), ANIMCMD_FRAME(1, 18), ANIMCMD_FRAME(0, 10), ANIMCMD_FRAME(1, 18), ANIMCMD_FRAME(0, 6),)',1);open('src/data/pokemon/species_info.h','w').write(s[:i]+q)
# dex orders
W={'nexling':(6.5,.6),'nexion':(58,1.4)};p='src/data/pokemon/pokedex_orders.h';A=re.split(r'(?=const u16 gPokedexOrder_)',open(p).read());o=[]
for a in A:
    for n in N:
        L=a.split('\n')
        if 'Alphabetical' in a[:60]:i=next(i for i,l in enumerate(L) if (m:=re.match(r'\s+NATIONAL_DEX_(\w+),',l)) and m[1]>n.upper() and m[1]!='NONE')
        elif 'Weight' in a[:60] or 'Height' in a[:60]:
            k=0 if 'Weight' in a[:60] else 1;pat=(r'/ ([\d.]+) ?kg',r'/ ([\d.]+) ?m')[k];i=next(j for j,l in enumerate(L) if (m:=re.search(pat,l)) and float(m[1])>W[n][k])
        else:continue
        L.insert(i,f'    NATIONAL_DEX_{n.upper()},');a='\n'.join(L)
    o.append(a)
open(p,'w').write(''.join(o))
# cries: younger, higher and shorter takes on Omnexion's own cry
w=wave.open('sound/direct_sound_samples/cries/omnexion.wav');x=np.frombuffer(w.readframes(-1),np.uint8).astype(float)-128
for n,r,d in(('nexling',1.75,.62),('nexion',1.3,.85)):
    t=np.arange(0,len(x)-1,r);y=np.interp(t,np.arange(len(x)),x);y=y[:int(len(y)*d)];f=int(len(y)*.18);y[-f:]*=np.linspace(1,0,f)**1.3;y*=100/np.abs(y).max();y=np.concatenate([y,np.zeros(16)]);v=wave.open(f'sound/direct_sound_samples/cries/{n}.wav','wb');v.setparams((1,1,13379,0,'NONE',''));v.writeframes((np.round(y)+128).astype(np.uint8).tobytes());v.close();print(n,len(y)/13379)
# trail and glow
p='src/multiverse_effects.c';sub(p,'    case SPECIES_OMNEXION:\n','    case SPECIES_NEXLING:\n    case SPECIES_NEXION:\n    case SPECIES_OMNEXION:\n');sub(p,'[TRAIL_STAR]  = {.first = 9, .count = 3, .speed = 3','[TRAIL_STAR]  = {.first = 8, .count = 2, .speed = 3')
from PIL import Image
G='graphics/';pal=[int(v) for l in open(G+'pokemon/omnexion/overworld_normal.pal').read().replace('\r','').split('\n')[3:19] for v in l.split()]
for k in('ground','air'):
    f=G+f'field_effects/pics/multiverse/star_{k}.png';a=np.array(Image.open(f));b=a.copy()
    for u,v in{9:14,10:15,12:10,15:13,14:12}.items():b[a==u]=v
    im=Image.fromarray(b);im.putpalette(pal);im.save(f,bits=4)
# reflections of big followers
p='src/event_object_movement.c';sub(p,'    s16 one = 1;\n\n    for (i = 0; i < height; i++)','    s16 one = 1;\n\n    // A big sprite would be mirrored on the grass next to the water: only at the water\'s edge, and only below its feet\n    if (info->height > 32)\n        width = height = 1;\n\n    for (i = 0; i < height; i++)')
