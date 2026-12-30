import re,sys,os
_s=open('/home/claude/w/gx/inst.py').read()
from sp import *
import sp
sys.argv=['x']
import numpy as np
exec(open('bb.py').read().split("w,h=512,112")[0])
RP='/home/claude/repo/'
hdr='';ext='';info='';en=''
C=dict(orbit='SpaceOrbit',asteroids='SpaceAsteroids',nebula='SpaceNebula',blackhole='SpaceBlackHole');E=dict(orbit='SPACE_ORBIT',asteroids='SPACE_ASTEROIDS',nebula='SPACE_NEBULA',blackhole='SPACE_BLACK_HOLE');NM=dict(orbit='Planet Orbit',asteroids='Asteroid Belt',nebula='Nebula',blackhole='Black Hole')
for n in C:
    a,b=sp.pair(n);im=np.clip(np.hstack([a,b[:,::-1]]),0,248).astype(np.uint8);im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    lim=508
    while True:
        T_,P_,ent,_,_=convertL({'a':im},40,K=3)
        if len(T_)+1<=511:break
        lim=len(T_)+1-512+6;blk=im[...,:3].reshape(14,8,64,8,3).swapaxes(1,2).reshape(-1,192).astype(int);u,inv,cnt=np.unique(blk,axis=0,return_inverse=True,return_counts=True);inv=inv.ravel()
        D=((u[:,None].astype(np.float32)-u[None])**2).sum(2) if len(u)<1200 else None;np.fill_diagonal(D,1e12);D*=cnt[:,None];alive=np.ones(len(u),bool);to=np.arange(len(u))
        for _ in range(lim):
            c_=np.where(alive[:,None]&alive[None],D,1e15);i,j=np.unravel_index(c_.argmin(),c_.shape);to[to==i]=j;alive[i]=False
        im[...,:3]=u[to[inv]].reshape(14,64,8,8,3).swapaxes(1,2).reshape(112,512,3);print('  trimmed',lim)
    T_,P_,ent,_,_=convertL({'a':im},40,K=3);k=len(T_)+1;print(n,'tiles',k);assert k<=511;Image.fromarray(im[:,:240,:3]).resize((960,448),0).save(f'/mnt/user-data/outputs/space_arena_{n}.png')
    d=RP+f'graphics/battle_environment/space_{n}/';os.makedirs(d,exist_ok=True);TT.png([np.zeros((8,8),np.uint8)]+list(T_),d+'tiles.png')
    m=np.zeros((64,32),'<u2');e=ent['a']+0;e=np.where(e>0,(e&0xFFF)|(((e>>12)+2)<<12),0)
    m[0:14]=e[:14,:32];m[32:46]=e[:14,32:];m[14:32]=e[0,0];m[46:64]=e[0,0];m.tofile(d+'map.bin')
    open(d+'palette.pal','w',newline='').write('JASC-PAL\r\n0100\r\n48\r\n'+''.join('%d %d %d\r\n'%tuple(int(v)*8 for v in c) for q in range(3) for c in P_[q]))
    TT.png([np.zeros((8,8),np.uint8)]*16,d+'anim_tiles.png');np.zeros(1024,'<u2').tofile(d+'anim_map.bin')
    c=C[n];g=f'graphics/battle_environment/space_{n}/'
    hdr+=f'\nconst u32 gBattleEnvironmentTiles_{c}[] = INCGFX_U32("{g}tiles.png", ".4bpp.smol");\nconst u16 gBattleEnvironmentPalette_{c}[] = INCGFX_U16("{g}palette.pal", ".gbapal");\nconst u32 gBattleEnvironmentTilemap_{c}[] = INCGFX_U32("{g}map.bin", ".smolTM");\nconst u32 gBattleEnvironmentAnimTiles_{c}[] = INCGFX_U32("{g}anim_tiles.png", ".4bpp.smol");\nconst u32 gBattleEnvironmentAnimTilemap_{c}[] = INCGFX_U32("{g}anim_map.bin", ".smolTM");\n'
    ext+=f'extern const u32 gBattleEnvironmentTiles_{c}[];\nextern const u16 gBattleEnvironmentPalette_{c}[];\nextern const u32 gBattleEnvironmentTilemap_{c}[];\nextern const u32 gBattleEnvironmentAnimTiles_{c}[];\nextern const u32 gBattleEnvironmentAnimTilemap_{c}[];\n'
    info+=f'''
    [BATTLE_ENVIRONMENT_{E[n]}] =
    {{
        .name = _("{NM[n]}"),
        .naturePower = MOVE_DRACO_METEOR,
        .secretPowerAnimation = gBattleAnimMove_Swift,
        .secretPowerEffect = MOVE_EFFECT_FLINCH,
        .camouflageType = TYPE_DRAGON,
        .camouflageBlend = DEFAULT_CAMOUFLAGE_BLEND,
        .entry = ENVIRONMENT_ENTRY({c}),
        .background = ENVIRONMENT_BACKGROUND({c}),
        .palette = gBattleEnvironmentPalette_{c},
        .battleIntroSlide = BUILDING_BATTLE_INTRO_SLIDE,
    }},
'''
    en+=f'    BATTLE_ENVIRONMENT_{E[n]},\n'
p=RP+'src/data/graphics/battle_environment.h';t=open(p).read()
if '_SpaceOrbit' not in t:open(p,'w').write(t.rstrip()+'\n\n// Space battle arenas\n'+hdr)
p=RP+'include/graphics.h';t=open(p).read()
if '_SpaceOrbit' not in t:open(p,'w').write(t.replace('extern const u32 gBattleEnvironmentTiles_Cave[];',ext+'extern const u32 gBattleEnvironmentTiles_Cave[];',1))
p=RP+'src/data/battle_environment.h';t=open(p).read()
if '_SPACE_ORBIT' not in t:i=t.index('    [BATTLE_ENVIRONMENT_ULTRA_SPACE]');open(p,'w').write(t[:i]+info.lstrip('\n')+'\n'+t[i:])
p=RP+'include/constants/battle.h';t=open(p).read()
if '_SPACE_ORBIT' not in t:open(p,'w').write(t.replace('    BATTLE_ENVIRONMENT_COUNT,',en+'    BATTLE_ENVIRONMENT_COUNT,',1))
