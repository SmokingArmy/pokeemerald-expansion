import re,subprocess,os,glob
M=[('nexling','nexspark'),('nexion','luminex')]
fl=subprocess.run("grep -rliE 'nexling|nexion' src include sound data MULTIVERSE_CREDITS.md --include=*.h --include=*.c --include=*.inc --include=*.md | grep -v omnexion",shell=True,capture_output=True,text=True).stdout.split();print(fl)
fl+=['src/data/pokemon/omnexion_learnsets.h'] if 0 else []
for f in fl:
    s=open(f).read();o=s
    for a,b in M:
        s=re.sub(r'(?<![A-Za-z])'+a+r'(?![a-z])',b,s);s=re.sub(r'(?<![a-z])'+a.capitalize()+r'(?![a-z])',b.capitalize(),s);s=re.sub(r'(?<![A-Z])'+a.upper()+r'(?![A-Z])',b.upper(),s)
        s=re.sub(r'(?<=[a-z])'+a.capitalize()+'LevelUp',b.capitalize()+'LevelUp',s)
    if s!=o:open(f,'w').write(s)
for a,b in M:
    if os.path.exists(f'sound/direct_sound_samples/cries/{a}.wav'):os.rename(f'sound/direct_sound_samples/cries/{a}.wav',f'sound/direct_sound_samples/cries/{b}.wav')
    for e in glob.glob(f'sound/direct_sound_samples/cries/{a}.bin'):os.remove(e)
    subprocess.run(['rm','-rf',f'graphics/pokemon/{a}'])
def sub(p,a,b,n=1):
    s=open(p).read();assert a in s,(p,a);open(p,'w').write(s.replace(a,b,n))
p='src/data/pokemon/species_info/multiverse_families.h';s=open(p).read()
i=s.index('[SPECIES_NEXSPARK] =');j=s.index('[SPECIES_LUMINEX] =');A,B,D=s[:i],s[i:j],s[j:]
B=B.replace('EVO_LEVEL, 30','EVO_LEVEL, 16').replace('_("Star Seed")','_("Cosmic Cub")').replace('SHADOW(-4, 6, SHADOW_SIZE_S)','SHADOW(0, 6, SHADOW_SIZE_M)');B=re.sub(r'frontPicYOffset = \d+','frontPicYOffset = 6',B)
D=D.replace('EVO_LEVEL, 55','EVO_LEVEL, 36').replace('_("Orbit")','_("Nebula")').replace('SIZE_32x32','SIZE_64x64').replace('SHADOW(-4, 11, SHADOW_SIZE_M)','SHADOW(-3, 10, SHADOW_SIZE_L)')
open(p,'w').write(A+B+D)
p='src/data/graphics/pokemon.h';s=open(p).read();s=re.sub(r'(gObjectEventPic_Luminex\[\] = INCGFX_COMP\([^\n]*)-mwidth 4 -mheight 4',r'\1-mwidth 8 -mheight 8',s);open(p,'w').write(s)
sub('src/data/object_events/object_event_pic_tables_followers.h','gObjectEventPic_Luminex, 4, 4','gObjectEventPic_Luminex, 8, 8')
p='src/data/pokemon/multiverse_learnsets.h';s=open(p).read();i=s.index('static const struct LevelUpMove sNexspark')
L={'Nexspark':[(1,'CONFUSION'),(1,'TAIL_WHIP'),(4,'QUICK_ATTACK'),(8,'SWIFT'),(12,'BITE'),(18,'PSYBEAM'),(23,'CALM_MIND'),(28,'ASSURANCE'),(33,'RECOVER'),(40,'PSYCHIC')],
   'Luminex':[(0,'PSYBEAM'),(1,'CONFUSION'),(1,'TAIL_WHIP'),(1,'QUICK_ATTACK'),(1,'PSYBEAM'),(8,'SWIFT'),(12,'BITE'),(20,'CALM_MIND'),(25,'ASSURANCE'),(30,'RECOVER'),(34,'PSYCHIC'),(42,'DARK_PULSE'),(50,'COSMIC_POWER'),(58,'AURA_SPHERE')]}
s=s[:i]+'\n'.join(f'static const struct LevelUpMove s{n}LevelUpLearnset[] = {{\n'+''.join(f'    LEVEL_UP_MOVE({a}, MOVE_{b}),\n' for a,b in l)+'    LEVEL_UP_END\n};\n' for n,l in L.items());open(p,'w').write(s)
s=open('src/data/pokemon/species_info.h').read().replace('ANIM_FRAMES(ANIMCMD_FRAME(0, 8), ANIMCMD_FRAME(1, 18), ANIMCMD_FRAME(0, 10), ANIMCMD_FRAME(1, 18), ANIMCMD_FRAME(0, 6),)','ANIM_FRAMES(ANIMCMD_FRAME(1, 24), ANIMCMD_FRAME(0, 1),)');open('src/data/pokemon/species_info.h','w').write(s)
# alphabetical order again
p='src/data/pokemon/pokedex_orders.h';A=re.split(r'(?=const u16 gPokedexOrder_)',open(p).read())
for q,a in enumerate(A):
    if 'Alphabetical' in a[:60]:
        for n in('NEXSPARK','LUMINEX'):
            a=a.replace(f'    NATIONAL_DEX_{n},\n','',1);K=a.split('\n');i=next(i for i,l in enumerate(K) if (m:=re.match(r'\s+NATIONAL_DEX_(\w+),',l)) and m[1]>n and m[1]!='NONE');K.insert(i,f'    NATIONAL_DEX_{n},');a='\n'.join(K)
        A[q]=a
open(p,'w').write(''.join(A))
p='src/multiverse_effects.c';sub(p,'{.first = 8, .count = 2, .speed = 3','{.first = 9, .count = 3, .speed = 3')
sub(p,'#define GLOW_MAX 6','// His younger forms keep their colours in another order\nstatic const struct GlowRamp sGlowRamp_YoungOmnexion = {.first = 8, .count = 4, .speed = 3, .strength = 12};\n\n#define GLOW_MAX 6')
sub(p,'        bool32 still = ','        if (gBattleMons[battler].species == SPECIES_NEXSPARK || gBattleMons[battler].species == SPECIES_LUMINEX)\n            ramp = &sGlowRamp_YoungOmnexion;\n        bool32 still = ')
import numpy as np
from PIL import Image
pal=[int(v) for l in open('graphics/pokemon/omnexion/overworld_normal.pal').read().replace('\r','').split('\n')[3:19] for v in l.split()]
for k in('ground','air'):
    f=f'graphics/field_effects/pics/multiverse/star_{k}.png';a=np.array(Image.open(f));b=a.copy()
    for u,v in{14:9,15:10,10:12,13:15,12:14}.items():b[a==u]=v
    im=Image.fromarray(b);im.putpalette(pal);im.save(f,bits=4)
