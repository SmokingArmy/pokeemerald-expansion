"""Emberline Gym: tiles, map, leader pictures, trainers, script (private: holds dialogue)"""
import sys,os,re,json;sys.path[:0]=['/home/claude/w']
from gym import *
from coast_helpers import *
from gym import W,H
EN={}
for i,l in enumerate(re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)):EN.setdefault(l,i)
hi,hw=scene(0);lo,lw=scene(1)
# ---- tiles that move come first: lava 1-16, belts N S W E four each
RUN=dict(L=1,N=17,S=21,W=25,E=29)
bl=[q.reshape(-1,3) for f in FR for k,q in f.items()]
def pack(arrs):return [tuple(int(v) for v in c) for c in np.unique(np.concatenate(arrs),axis=0)]
PALS=[pack([f['L'].reshape(-1,3) for f in FR]),pack([f[d].reshape(-1,3) for f in FR for d in 'NSWE'])]
diff=[(x,y) for y in range(H) for x in range(W) if (hi[y*16:y*16+16,x*16:x*16+16]!=lo[y*16:y*16+16,x*16:x*16+16]).any() or (hw[y*16:y*16+16,x*16:x*16+16]!=lw[y*16:y*16+16,x*16:x*16+16]).any()]
cells=[('h',x,y) for y in range(H) for x in range(W)]+[('l',x,y) for x,y in diff]
def parts(s,x,y):
    a,w=(hi,hw) if s=='h' else (lo,lw)
    for i in range(4):r=(slice(y*16+i//2*8,y*16+i//2*8+8),slice(x*16+i%2*8,x*16+i%2*8+8));yield i,a[r],w[r]
S_=set()
for c in cells:
    for i,q,w in parts(*c):
        z=w=='.'
        if z.any():S_.add(frozenset(tuple(int(v) for v in t) for t in q[z]))
for s in sorted(S_,key=len,reverse=True):
    assert len(s)<=15,len(s)
    b=[(len(s-set(p)),k) for k,p in enumerate(PALS) if len(set(p)|s)<=15]
    if b:k=min(b)[1];PALS[k]+=[c for c in s if c not in PALS[k]]
    else:PALS.append(list(s))
print('palettes',[len(p) for p in PALS]);assert len(PALS)<=13
def enc(q,m,p):
    z=np.zeros((8,8),np.uint8);L={c:i+1 for i,c in enumerate(PALS[p])}
    for yy,xx in np.argwhere(m):z[yy,xx]=L[tuple(int(v) for v in q[yy,xx])]
    return z
full=np.ones((8,8),bool)
AN=[[enc(f['L'][r*8:r*8+8,c*8:c*8+8],full,0) for r in range(4) for c in range(4)]+[enc(f[d][r*8:r*8+8,c*8:c*8+8],full,1) for d in 'NSWE' for r in range(2) for c in range(2)] for f in FR]
TS=[np.zeros((8,8),np.uint8)]+AN[0];seen={TS[0].tobytes():0}
def tl(q,m):
    s={tuple(int(v) for v in t) for t in q[m]};p=next(k for k,v in enumerate(PALS) if s<=set(v));z=enc(q,m,p)
    for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
        if v.tobytes() in seen:return seen[v.tobytes()]|f|p<<12
    TS.append(z);seen[z.tobytes()]=len(TS)-1;return len(TS)-1|p<<12
A,IX=[],{};PM=[]
FM=dict(N='MB_WALK_NORTH',S='MB_WALK_SOUTH',W='MB_WALK_WEST',E='MB_WALK_EAST')
def meta(s,x,y):
    e=[0]*12
    for i,q,w in parts(s,x,y):
        k=[v for v in np.unique(w) if v!='.'];assert len(k)<=1,(s,x,y,i,k)
        if k:
            k=k[0];e[i]=(1+(y*2+i//2)%4*4+(x*2+i%2)%4) if k=='L' else (RUN[k]+i)|1<<12
            if (w=='.').any():e[4+i]=tl(q,w=='.')
        else:e[i]=tl(q,full)
    b='MB_NORMAL'
    if (x,y) in BC:b=FM[BC[x,y] if s=='h' else OPP[BC[x,y]]]
    if y==H-1 and 8<=x<=10:b='MB_SOUTH_ARROW_WARP'
    k=(tuple(e),EN[b])
    if k not in IX:IX[k]=len(PM);PM.append(e);A.append(EN[b])
    return IX[k]
PM.append([0]*12);A.append(0);IX[(tuple([0]*12),0)]=0
g=np.zeros((H,W),int);LOW={}
walk=FLOOR|set(BC);solid=set(LEVER)|{(x,y) for x0,y0 in((52,404),(228,404),(18,292),(262,292)) for x in range(x0//16,(x0+22)//16+1) for y in((y0+6)//16,)}
for s,x,y in cells:
    m=meta(s,x,y)
    if s=='h':g[y,x]=m|(0 if (x,y) in walk-solid else 1)<<10|3<<12
    else:LOW[x,y]=(m,(x,y) in walk-solid)
print('solid',sorted(solid))
dk=tl(np.full((8,8,3),C('301c24'),np.uint8),full);PM.append([dk]*4+[0]*8);A.append(0);CEIL=len(PM)-1|1<<10|3<<12
BOR=[]
for y_ in(0,1):
    for x_ in(0,1):
        k=(tuple([1+((y_+1)*2+i//2)%4*4+(x_*2+i%2)%4 for i in range(4)]+[0]*8),EN['MB_NORMAL'])
        if k not in IX:IX[k]=len(PM);PM.append(list(k[0]));A.append(k[1])
        BOR.append(IX[k]|1<<10|3<<12)
print('tiles',len(TS),'blocks',len(PM),'changing',len(LOW));assert len(TS)<=1008 and len(PM)<=512
OFF=1
def png(ts,path):
    n=len(ts);a=np.zeros(((n+15)//16*8,128),np.uint8)
    for i,t in enumerate(ts):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
    im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(path,bits=4)
def pals(q):
    os.makedirs(R+q+'/palettes',exist_ok=True)
    for k in range(16):p=[(0,0,0)]+(PALS[k] if k<len(PALS) else []);p+=[(0,0,0)]*(16-len(p));open(R+q+f'/palettes/{k:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in p))
q='data/tilesets/primary/ember_gym';pals(q);png(TS[:512],R+q+'/tiles.png');np.array(PM).astype('<u2').tofile(R+q+'/metatiles.bin');np.array(A).astype('<u2').tofile(R+q+'/metatile_attributes.bin')
os.makedirs(R+q+'/anim',exist_ok=True);
for n_,r_ in(('lava',slice(0,16)),('belts',slice(16,32))):z=np.array([f[r_] for f in AN]).reshape(-1,64);(z[:,0::2]|z[:,1::2]<<4).astype(np.uint8).tofile(R+q+f'/anim/{n_}.bin')

q2='data/tilesets/secondary/ember_gym_b';pals(q2);png((TS[512:]+[np.zeros((8,8),np.uint8)]*16)[:max(16,-(-len(TS[512:])//16)*16)],R+q2+'/tiles.png');np.zeros(12,'<u2').tofile(R+q2+'/metatiles.bin');np.zeros(1,'<u2').tofile(R+q2+'/metatile_attributes.bin')
hd=open(R+'src/data/tilesets/headers.h').read();G=open(R+'src/data/tilesets/graphics.h').read();MT=open(R+'src/data/tilesets/metatiles.h').read()
for n,p,sec,cb in(('EmberGym',q,'FALSE','InitTilesetAnim_EmberGym'),('EmberGymB',q2,'TRUE','NULL')):
    if f'gTileset_{n} =' in hd:continue
    hd=hd.replace('const struct Tileset gTileset_EvermereOutdoors =',f'const struct Tileset gTileset_{n} =\n{{\n    .isCompressed = FALSE,\n    .isSecondary = {sec},\n    .tiles = gTilesetTiles_{n},\n    .palettes = gTilesetPalettes_{n},\n    .metatiles = gMetatiles_{n},\n    .metatileAttributes = gMetatileAttributes_{n},\n    .callback = {cb},\n}};\n\nconst struct Tileset gTileset_EvermereOutdoors =')
    i=G.index('const u32 gTilesetTiles_EvermereOutdoors[]');G=G[:i]+f'const u32 gTilesetTiles_{n}[] = INCGFX_U32("{p}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{n}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("{p}/palettes/{k:02d}.pal", ".gbapal"),\n' for k in range(16))+'};\n\n'+G[i:]
    i=MT.index('const u16 gMetatiles_EvermereOutdoors[]');MT=MT[:i]+f'const u16 gMetatiles_{n}[] = INCBIN_U16("{p}/metatiles.bin");\nconst u16 gMetatileAttributes_{n}[] = INCBIN_U16("{p}/metatile_attributes.bin");\n'+MT[i:]
open(R+'src/data/tilesets/headers.h','w').write(hd);open(R+'src/data/tilesets/graphics.h','w').write(G);open(R+'src/data/tilesets/metatiles.h','w').write(MT)
ed('include/tileset_anims.h',('void InitTilesetAnim_TideGym(void);','void InitTilesetAnim_TideGym(void);\nvoid InitTilesetAnim_EmberGym(void);'))
ed('src/tileset_anims.c',('void InitTilesetAnim_General(void)\n','''// Emberline Gym: the lava and the conveyor belts. build_scripts/fgym writes the .bin files.
#define EMBER_GYM_TILES 16 // of each
static const u16 sTilesetAnims_EmberGymLava[] = INCBIN_U16("data/tilesets/primary/ember_gym/anim/lava.bin");
static const u16 sTilesetAnims_EmberGymBelts[] = INCBIN_U16("data/tilesets/primary/ember_gym/anim/belts.bin");

static void TilesetAnim_EmberGym(u16 timer)
{
    if (timer % 16 == 1)
        AppendTilesetAnimToBuffer(sTilesetAnims_EmberGymLava + (timer / 16) % 8 * EMBER_GYM_TILES * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(1)), EMBER_GYM_TILES * TILE_SIZE_4BPP);
    if (timer % 4 == 0)
        AppendTilesetAnimToBuffer(sTilesetAnims_EmberGymBelts + (timer / 4) % 8 * EMBER_GYM_TILES * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(1 + EMBER_GYM_TILES)), EMBER_GYM_TILES * TILE_SIZE_4BPP);
}

void InitTilesetAnim_EmberGym(void)
{
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = 128;
    sPrimaryTilesetAnimCallback = TilesetAnim_EmberGym;
}

void InitTilesetAnim_General(void)
'''))
f=R+'data/layouts/layouts.json';j=json.load(open(f))
if not any(l.get('id')=='LAYOUT_EMBERLINE_GYM' for l in j['layouts']):j['layouts'].append(dict(id='LAYOUT_EMBERLINE_GYM',name='Emberline_Gym_Layout',width=W,height=H+OFF,primary_tileset='gTileset_EmberGym',secondary_tileset='gTileset_EmberGymB',border_filepath='data/layouts/Emberline_Gym/border.bin',blockdata_filepath='data/layouts/Emberline_Gym/map.bin',layout_version='emerald'));pass
next(l for l in j['layouts'] if l.get('id')=='LAYOUT_EMBERLINE_GYM')['height']=H+OFF;json.dump(j,open(f,'w'),indent=2)
os.makedirs(R+'data/layouts/Emberline_Gym',exist_ok=True);np.concatenate([np.full((OFF,W),CEIL),g]).astype('<u2').tofile(R+'data/layouts/Emberline_Gym/map.bin');np.array(BOR).astype('<u2').tofile(R+'data/layouts/Emberline_Gym/border.bin')
# ---- battle backgrounds
s=open(R+'src/data/battle_environment.h').read();m=re.search(r'    \[BATTLE_ENVIRONMENT_NEON_GYM\] =.*?\n    \},\n',s,re.S)[0]
if 'EMBER_GYM' not in s:
    t=m.replace('NEON_GYM','EMBER_GYM').replace('Neon Gym','Ember Gym').replace('NeonGym','EmberGym').replace('MOVE_THUNDERBOLT','MOVE_LAVA_PLUME').replace('TYPE_ELECTRIC','TYPE_FIRE');open(R+'src/data/battle_environment.h','w').write(s.replace(m,m+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=open(R+f).read();b='\n'.join(l for l in s.split('\n') if 'NeonGym' in l);assert b in s;open(R+f,'w').write(s.replace(b,b+''.join('\n'+b.replace('NeonGym',a).replace('neon_gym',c) for a,c in(('EmberGym','ember_gym'),))))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_NEON_GYM,\n','    BATTLE_ENVIRONMENT_NEON_GYM,\n    BATTLE_ENVIRONMENT_EMBER_GYM,\n'))
ed('src/battle_setup.c',('        return BATTLE_ENVIRONMENT_NEON_GYM;\n','        return BATTLE_ENVIRONMENT_NEON_GYM;\n    if (gMapHeader.mapLayoutId == LAYOUT_EMBERLINE_GYM)\n        return BATTLE_ENVIRONMENT_EMBER_GYM;\n'))
ed('src/battle_bg.c',('gBattleEnvironment == BATTLE_ENVIRONMENT_BLOOM_GYM)','gBattleEnvironment == BATTLE_ENVIRONMENT_BLOOM_GYM || gBattleEnvironment == BATTLE_ENVIRONMENT_EMBER_GYM)'))
# ---- the leader's pictures
def dup(p,pairs):
    s=open(R+p).read()
    if 'EmberLeader' in s or 'EMBER_LEADER' in s:return
    pairs=[b for a in pairs for b in([a] if a in s else [l+'\n' for l in a.split('\n') if l])]
    for a in pairs:assert a in s,(p,a);s=s.replace(a,a+a.replace('NeonLeader','EmberLeader').replace('NEON_LEADER','EMBER_LEADER').replace('neon_leader','ember_leader'),1)
    open(R+p,'w').write(s)
def lines(p,pat):return ''.join(l+'\n' for l in open(R+p).read().split('\n') if re.search(pat,l))
def block(p,pat):return re.search(pat,open(R+p).read(),re.S)[0]
D='src/data/object_events/'
dup('include/constants/trainers.h',['    TRAINER_PIC_NEON_LEADER,\n']);dup('src/data/graphics/trainers.h',[lines('src/data/graphics/trainers.h',r'^const.*NeonLeader'),block('src/data/graphics/trainers.h',r'    \[TRAINER_PIC_NEON_LEADER\] =.*?\n    \},\n')])
s=open(R+'include/constants/event_objects.h').read()
if 'EMBER_LEADER' not in s:
    used={int(v,16) for v in re.findall(r'PAL_TAG_\w+\s+0x([0-9A-Fa-f]{4})',s)};tag=next(t for t in range(0x1A85,0x1B00) if t not in used);s=s.replace('    OBJ_EVENT_GFX_NEON_LEADER,\n','    OBJ_EVENT_GFX_NEON_LEADER,\n    OBJ_EVENT_GFX_EMBER_LEADER,\n').replace('#define OBJ_EVENT_PAL_TAG_NEON_LEADER 0x1A84\n','#define OBJ_EVENT_PAL_TAG_NEON_LEADER 0x1A84\n#define OBJ_EVENT_PAL_TAG_EMBER_LEADER 0x%X\n'%tag);assert s.count('EMBER_LEADER')==2;open(R+'include/constants/event_objects.h','w').write(s);print('tag',hex(tag))
dup(D+'object_event_graphics.h',[lines(D+'object_event_graphics.h','NeonLeader')]);dup(D+'object_event_graphics_info.h',[block(D+'object_event_graphics_info.h',r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_NeonLeader = \{.*?\n\};\n')]);dup(D+'object_event_pic_tables.h',[block(D+'object_event_pic_tables.h',r'static const struct SpriteFrameImage sPicTable_NeonLeader\[\] = \{.*?\};\n')])
dup(D+'object_event_graphics_info_pointers.h',[lines(D+'object_event_graphics_info_pointers.h',r'^extern.*NeonLeader'),lines(D+'object_event_graphics_info_pointers.h',r'\[OBJ_EVENT_GFX_NEON_LEADER')]);dup('src/event_object_movement.c',[lines('src/event_object_movement.c','NEON_LEADER')])
