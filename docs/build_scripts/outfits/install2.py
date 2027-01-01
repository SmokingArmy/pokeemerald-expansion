"""Battle pictures and mugshot clothes of the costumes -> repo"""
import pickle,numpy as np,os
from PIL import Image
os.chdir('/home/claude/repo');W='/home/claude/w/outfits/'
bat=pickle.load(open(W+'battle.pkl','rb'));mug=pickle.load(open(W+'mug.pkl','rb'));helm,hp=pickle.load(open(W+'helm.pkl','rb'))
G='graphics/trainers/outfits/';M='graphics/mugshots/outfits/';os.makedirs(G,exist_ok=True);os.makedirs(M,exist_ok=True)
N={'cape':'NexusCape','casual':'Everyday','rift':'RiftRunner','star':'StarWalker','frost':'FrostNova','agent':'DarkAgent'};L={'cape':'nexus_cape','casual':'everyday','rift':'rift_runner','star':'star_walker','frost':'frost_nova','agent':'dark_agent'}
E={'cape':'OUTFIT_NEXUS_CAPE','casual':'OUTFIT_EVERYDAY','rift':'OUTFIT_RIFT_RUNNER','star':'OUTFIT_STAR_WALKER','frost':'OUTFIT_FROST_NOVA','agent':'OUTFIT_DARK_AGENT'}
def png(a,p,f):
    i=Image.fromarray(np.array(a).astype(np.uint8));i.putpalette([int(v) for c in p for v in c]);i.save(f,bits=4)
def pal(p,f):open(f,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in p))
H=['// Made by docs/build_scripts/outfits/install2.py\n'];T=[];MT=[]
for g,gg in(('male','Male'),('female','Female')):
    pool={bytes(64):0};tl=[np.zeros((8,8),np.uint8)];mp=[]
    for n in N:
        f,b,q=bat[n,g];q=np.array(q);q[0]=(120,168,200);png(f,q,G+f'{L[n]}_{g}.png');pal(q,G+f'{L[n]}_{g}.pal')
        H.append(f'static const u32 sFront_{N[n]}{gg}[] = INCGFX_U32("{G}{L[n]}_{g}.png", ".4bpp.smol");\nstatic const u16 sPal_{N[n]}{gg}[] = INCGFX_U16("{G}{L[n]}_{g}.pal", ".gbapal");\n')
        off=len(mp)
        for a in b:
            for y in range(0,64,8):
                for x in range(0,64,8):
                    t=a[y:y+8,x:x+8].astype(np.uint8);k=t.tobytes()
                    if k not in pool:pool[k]=len(tl);tl.append(t)
                    mp.append(pool[k])
        T.append((E[n],g,f'''{{.front = sFront_{N[n]}{gg}, .palette = sPal_{N[n]}{gg}, .back = overworld_tiled_frames(sBack_{N[n]}{gg}, 8, 8)}}'''))
        H.append(f'static const struct TiledFrames sBack_{N[n]}{gg} = {{sBackTiles_{gg}, &sBackMap_{gg}[{off}]}};\n')
    while len(tl)%16:tl.append(tl[0])
    png(np.concatenate([np.concatenate(tl[i:i+16],1) for i in range(0,len(tl),16)]),bat['casual',g][2],G+f'back_tiles_{g}.png');open(G+f'back_{g}.bin','wb').write(np.array(mp,'<u2').tobytes())
    H.insert(1,f'static const u32 sBackTiles_{gg}[] = INCGFX_U32("{G}back_tiles_{g}.png", ".4bpp");\nstatic const u16 sBackMap_{gg}[] = INCBIN_U16("{G}back_{g}.bin");\n')
    face=np.array(Image.open(f'graphics/mugshots/{"boy" if g=="male" else "girl"}_neutral.png'))
    for n in N:
        if n=='cape':
            pal(hp[g],M+f'{L[n]}_{g}.pal')
            if g=='male':png(helm,hp[g],M+'nexus_cape.png');H.append(f'static const u32 sMug_NexusCape[] = INCGFX_U32("{M}nexus_cape.png", ".4bpp");\n')
            MT.append((E[n],g,f'{{sMug_NexusCape, sMugPal_{N[n]}{gg}, 0}}'))
        else:
            a,p=mug[n,'boy' if g=='male' else 'girl'];d=np.where((a!=face)|((a==5)&(np.arange(64)[:,None]>=40)&(g=='female')),a,0)
            assert not d[:40].any(),(n,g);png(d[40:],p,M+f'{L[n]}_{g}.png');pal(p,M+f'{L[n]}_{g}.pal')
            H.append(f'static const u32 sMug_{N[n]}{gg}[] = INCGFX_U32("{M}{L[n]}_{g}.png", ".4bpp");\n');MT.append((E[n],g,f'{{sMug_{N[n]}{gg}, sMugPal_{N[n]}{gg}, 5}}'))
        H.append(f'static const u16 sMugPal_{N[n]}{gg}[] = INCGFX_U16("{M}{L[n]}_{g}.pal", ".gbapal");\n')
S=lambda l:''.join(f'    [{e}][{"MALE" if g=="male" else "FEMALE"}] = {v},\n' for e,g,v in l)
H.append('\nstatic const struct OutfitBattlePics sBattlePics[OUTFIT_COUNT][GENDER_COUNT] =\n{\n'+S(T)+'};\n\n// the clothes and the first tile row they cover; 0 inside them shows the face below\nstatic const struct OutfitMugshot sOutfitMugshots[OUTFIT_COUNT][GENDER_COUNT] =\n{\n'+S(MT)+'};\n')
open('src/data/graphics/outfit_pics.h','w').write(''.join(H))
