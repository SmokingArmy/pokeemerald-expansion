"""Tidehaven Gym and the friend from next door: tiles, map, trainers, scripts"""
import sys,os,re,json;sys.path[:0]=['/home/claude/w']
from gym import *
from coast_helpers import *
from gym import W,H
EN={}
for i,l in enumerate(re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)):EN.setdefault(l,i)
hi,hw=scene(True);lo,lw=scene(False)
# ---- exact colours: sort the tiles into palettes of 15
PALS=[[tuple(int(v) for v in c) for c in np.unique(np.concatenate([w.reshape(-1,3) for w in WAT]+[fall(0).reshape(-1,3)]),axis=0)]]
cells=[('h',x,y) for y in range(H) for x in range(W)]+[('l',x,y) for y in range(H) for x in range(W) if (hi[y*16:y*16+16,x*16:x*16+16]!=lo[y*16:y*16+16,x*16:x*16+16]).any()]
def parts(s,x,y):
    a,w=(hi,hw) if s=='h' else (lo,lw)
    for i in range(4):r=(slice(y*16+i//2*8,y*16+i//2*8+8),slice(x*16+i%2*8,x*16+i%2*8+8));yield i,a[r],w[r]
infall=lambda x,y,i:120<=x*16+i%2*8<152 and 8<=y*16+i//2*8<40
S_=set()
for c in cells:
    for i,q,w in parts(*c):
        if not w.all() and not infall(c[1],c[2],i):S_.add(frozenset(tuple(int(v) for v in t) for t in q[~w]))
for s in sorted(S_,key=len,reverse=True):
    b=[(len(s-set(p)),k) for k,p in enumerate(PALS) if len(set(p)|s)<=15]
    if b:k=min(b)[1];PALS[k]+=[c for c in s if c not in PALS[k]]
    else:PALS.append(list(s))
print('palettes',[len(p) for p in PALS]);assert len(PALS)<=13
def enc(q,m,p):
    z=np.zeros((8,8),np.uint8);L={c:i+1 for i,c in enumerate(PALS[p])}
    for yy,xx in np.argwhere(m):z[yy,xx]=L[tuple(int(v) for v in q[yy,xx])]
    return z
full=np.ones((8,8),bool);FR=[[enc(WAT[f][r*8:r*8+8,c*8:c*8+8],full,0) for r in range(4) for c in range(4)]+[enc(fall(f)[r*8:r*8+8,c*8:c*8+8],full,0) for r in range(4) for c in range(4)] for f in range(8)]
TS=[np.zeros((8,8),np.uint8)]+FR[0];seen={TS[0].tobytes():0}
def tl(q,m):
    s={tuple(int(v) for v in t) for t in q[m]};p=next(k for k,v in enumerate(PALS) if s<=set(v));z=enc(q,m,p)
    for f,v in((0,z),(1024,z[:,::-1]),(2048,z[::-1]),(3072,z[::-1,::-1])):
        if v.tobytes() in seen:return seen[v.tobytes()]|f|p<<12
    TS.append(z);seen[z.tobytes()]=len(TS)-1;return len(TS)-1|p<<12
M,A,IX={},[],{};PM=[]
walkH=FLOOR|set().union(*DOCK);walkL=FLOOR|set().union(*SAND);solid=set(WHEEL)|{(2,19),(14,19),(3,3),(13,3)}
def meta(s,x,y):
    e=[0]*12
    for i,q,w in parts(s,x,y):
        wt=1+(y*2+i//2)%4*4+(x*2+i%2)%4
        if infall(x,y,i):e[i]=17+(y*2+i//2-1)*4+(x*2+i%2-15)
        elif w.all():e[i]=wt
        elif w.any():e[i]=wt;e[4+i]=tl(q,~w)
        else:e[i]=tl(q,full)
    b=EN['MB_SOUTH_ARROW_WARP'] if y==20 and 7<=x<=9 else EN['MB_NORMAL'];k=(tuple(e),b)
    if k not in IX:IX[k]=len(PM);PM.append(e);A.append(b)
    return IX[k]
PM.append([0]*12);A.append(0);IX[(tuple([0]*12),0)]=0
g=np.zeros((H,W),int);LOW={}
for s,x,y in cells:
    m=meta(s,x,y)
    if s=='h':g[y,x]=m|(0 if (x,y) in walkH-solid else 1)<<10|3<<12
    else:LOW[x,y]=m
dk=tl(np.full((8,8,3),C('183850'),np.uint8),full);PM.append([dk]*4+[0]*8);A.append(0);CEIL=len(PM)-1|1<<10|3<<12
wtr=lambda x,y:[1+(y*2+i//2)%4*4+(x*2+i%2)%4 for i in range(4)]+[0]*8
BOR=[]
for y_ in(0,1):
    for x_ in(0,1):
        k=(tuple(wtr(x_,y_)),EN['MB_NORMAL'])
        if k not in IX:IX[k]=len(PM);PM.append(list(k[0]));A.append(k[1])
        BOR.append(IX[k]|1<<10|3<<12)
print('tiles',len(TS),'blocks',len(PM));assert len(TS)<=1008 and len(PM)<=512
OFF=2                                                  # dark rows above the wall; water all around the rest
def png(ts,path):
    n=len(ts);a=np.zeros(((n+15)//16*8,128),np.uint8)
    for i,t in enumerate(ts):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
    im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(path,bits=4)
def pals(q):
    os.makedirs(R+q+'/palettes',exist_ok=True)
    for k in range(16):p=[(0,0,0)]+(PALS[k] if k<len(PALS) else []);p+=[(0,0,0)]*(16-len(p));open(R+q+f'/palettes/{k:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in p))
q='data/tilesets/primary/tide_gym';pals(q);png(TS[:512],R+q+'/tiles.png');np.array(PM).astype('<u2').tofile(R+q+'/metatiles.bin');np.array(A).astype('<u2').tofile(R+q+'/metatile_attributes.bin')
os.makedirs(R+q+'/anim',exist_ok=True);z=np.array(FR).reshape(-1,64);(z[:,0::2]|z[:,1::2]<<4).astype(np.uint8).tofile(R+q+'/anim/water.bin')
q2='data/tilesets/secondary/tide_gym_b';pals(q2);png((TS[512:]+[np.zeros((8,8),np.uint8)]*16)[:max(16,-(-len(TS[512:])//16)*16)],R+q2+'/tiles.png');np.zeros(12,'<u2').tofile(R+q2+'/metatiles.bin');np.zeros(1,'<u2').tofile(R+q2+'/metatile_attributes.bin')
hd=open(R+'src/data/tilesets/headers.h').read();G=open(R+'src/data/tilesets/graphics.h').read();MT=open(R+'src/data/tilesets/metatiles.h').read()
for n,p,sec,cb in(('TideGym',q,'FALSE','InitTilesetAnim_TideGym'),('TideGymB',q2,'TRUE','NULL')):
    if f'gTileset_{n} =' in hd:continue
    hd=hd.replace('const struct Tileset gTileset_EvermereOutdoors =',f'const struct Tileset gTileset_{n} =\n{{\n    .isCompressed = FALSE,\n    .isSecondary = {sec},\n    .tiles = gTilesetTiles_{n},\n    .palettes = gTilesetPalettes_{n},\n    .metatiles = gMetatiles_{n},\n    .metatileAttributes = gMetatileAttributes_{n},\n    .callback = {cb},\n}};\n\nconst struct Tileset gTileset_EvermereOutdoors =')
    i=G.index('const u32 gTilesetTiles_EvermereOutdoors[]');G=G[:i]+f'const u32 gTilesetTiles_{n}[] = INCGFX_U32("{p}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{n}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("{p}/palettes/{k:02d}.pal", ".gbapal"),\n' for k in range(16))+'};\n\n'+G[i:]
    i=MT.index('const u16 gMetatiles_EvermereOutdoors[]');MT=MT[:i]+f'const u16 gMetatiles_{n}[] = INCBIN_U16("{p}/metatiles.bin");\nconst u16 gMetatileAttributes_{n}[] = INCBIN_U16("{p}/metatile_attributes.bin");\n'+MT[i:]
open(R+'src/data/tilesets/headers.h','w').write(hd);open(R+'src/data/tilesets/graphics.h','w').write(G);open(R+'src/data/tilesets/metatiles.h','w').write(MT)
ed('include/tileset_anims.h',('void InitTilesetAnim_GlimmerCave(void);','void InitTilesetAnim_GlimmerCave(void);\nvoid InitTilesetAnim_TideGym(void);'))
ed('src/tileset_anims.c',('void InitTilesetAnim_General(void)\n','''// Tidehaven Gym: the basin and the falls behind the leader. build_scripts/tgym/inst.py writes water.bin.
#define TIDE_GYM_TILES 32
static const u16 sTilesetAnims_TideGym[] = INCBIN_U16("data/tilesets/primary/tide_gym/anim/water.bin");

static void TilesetAnim_TideGym(u16 timer)
{
    if (timer % 12 == 0)
        AppendTilesetAnimToBuffer(sTilesetAnims_TideGym + (timer / 12) % 8 * TIDE_GYM_TILES * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(1)), TIDE_GYM_TILES * TILE_SIZE_4BPP);
}

void InitTilesetAnim_TideGym(void)
{
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = 192;
    sPrimaryTilesetAnimCallback = TilesetAnim_TideGym;
}

void InitTilesetAnim_General(void)
'''))
f=R+'data/layouts/layouts.json';j=json.load(open(f))
if not any(l.get('id')=='LAYOUT_TIDEHAVEN_GYM' for l in j['layouts']):j['layouts'].append(dict(id='LAYOUT_TIDEHAVEN_GYM',name='Tidehaven_Gym_Layout',width=W,height=H+OFF,primary_tileset='gTileset_TideGym',secondary_tileset='gTileset_TideGymB',border_filepath='data/layouts/Tidehaven_Gym/border.bin',blockdata_filepath='data/layouts/Tidehaven_Gym/map.bin',layout_version='emerald'));pass
next(l for l in j['layouts'] if l.get('id')=='LAYOUT_TIDEHAVEN_GYM')['height']=H+OFF;json.dump(j,open(f,'w'),indent=2)
os.makedirs(R+'data/layouts/Tidehaven_Gym',exist_ok=True);np.concatenate([np.full((OFF,W),CEIL),g]).astype('<u2').tofile(R+'data/layouts/Tidehaven_Gym/map.bin');np.array(BOR).astype('<u2').tofile(R+'data/layouts/Tidehaven_Gym/border.bin')
# ---- battle backgrounds
s=open(R+'src/data/battle_environment.h').read();m=re.search(r'    \[BATTLE_ENVIRONMENT_NEON_GYM\] =.*?\n    \},\n',s,re.S)[0]
if 'TIDE_GYM' not in s:
    t=m.replace('NEON_GYM','TIDE_GYM').replace('Neon Gym','Tide Gym').replace('NeonGym','TideGym').replace('MOVE_THUNDERBOLT','MOVE_HYDRO_PUMP').replace('TYPE_ELECTRIC','TYPE_WATER')+m.replace('NEON_GYM','GLIMMER_CAVE').replace('Neon Gym','Glimmer Cave').replace('NeonGym','GlimmerCave').replace('MOVE_THUNDERBOLT','MOVE_POWER_GEM').replace('TYPE_ELECTRIC','TYPE_ROCK').replace('MOVE_EFFECT_PARALYSIS','MOVE_EFFECT_FLINCH');open(R+'src/data/battle_environment.h','w').write(s.replace(m,m+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=open(R+f).read();b='\n'.join(l for l in s.split('\n') if 'NeonGym' in l);assert b in s;open(R+f,'w').write(s.replace(b,b+''.join('\n'+b.replace('NeonGym',a).replace('neon_gym',c) for a,c in(('TideGym','tide_gym'),('GlimmerCave','glimmer_cave')))))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_NEON_GYM,\n','    BATTLE_ENVIRONMENT_NEON_GYM,\n    BATTLE_ENVIRONMENT_TIDE_GYM,\n    BATTLE_ENVIRONMENT_GLIMMER_CAVE,\n'))
ed('src/battle_setup.c',('        return BATTLE_ENVIRONMENT_NEON_GYM;\n','        return BATTLE_ENVIRONMENT_NEON_GYM;\n    if (gMapHeader.mapLayoutId == LAYOUT_TIDEHAVEN_GYM)\n        return BATTLE_ENVIRONMENT_TIDE_GYM;\n    if (gMapHeader.mapLayoutId == LAYOUT_GLIMMER_CAVE)\n        return BATTLE_ENVIRONMENT_GLIMMER_CAVE;\n'))
ed('src/battle_bg.c',('gBattleEnvironment == BATTLE_ENVIRONMENT_NEON_GYM)','gBattleEnvironment == BATTLE_ENVIRONMENT_NEON_GYM || gBattleEnvironment == BATTLE_ENVIRONMENT_TIDE_GYM)'))
# ---- the leader's pictures
def dup(p,pairs):
    s=open(R+p).read()
    if 'TideLeader' in s or 'TIDE_LEADER' in s:return
    pairs=[b for a in pairs for b in([a] if a in s else [l+'\n' for l in a.split('\n') if l])]
    for a in pairs:assert a in s,(p,a);s=s.replace(a,a+a.replace('NeonLeader','TideLeader').replace('NEON_LEADER','TIDE_LEADER').replace('neon_leader','tide_leader'),1)
    open(R+p,'w').write(s)
def lines(p,pat):return ''.join(l+'\n' for l in open(R+p).read().split('\n') if re.search(pat,l))
def block(p,pat):return re.search(pat,open(R+p).read(),re.S)[0]
D='src/data/object_events/'
dup('include/constants/trainers.h',['    TRAINER_PIC_NEON_LEADER,\n']);dup('src/data/graphics/trainers.h',[lines('src/data/graphics/trainers.h',r'^const.*NeonLeader'),block('src/data/graphics/trainers.h',r'    \[TRAINER_PIC_NEON_LEADER\] =.*?\n    \},\n')])
s=open(R+'include/constants/event_objects.h').read()
if 'TIDE_LEADER' not in s:
    used={int(v,16) for v in re.findall(r'PAL_TAG_\w+\s+0x([0-9A-Fa-f]{4})',s)};tag=next(t for t in range(0x1A85,0x1B00) if t not in used);s=s.replace('    OBJ_EVENT_GFX_NEON_LEADER,\n','    OBJ_EVENT_GFX_NEON_LEADER,\n    OBJ_EVENT_GFX_TIDE_LEADER,\n').replace('#define OBJ_EVENT_PAL_TAG_NEON_LEADER 0x1A84\n','#define OBJ_EVENT_PAL_TAG_NEON_LEADER 0x1A84\n#define OBJ_EVENT_PAL_TAG_TIDE_LEADER 0x%X\n'%tag);assert s.count('TIDE_LEADER')==2;open(R+'include/constants/event_objects.h','w').write(s);print('tag',hex(tag))
dup(D+'object_event_graphics.h',[lines(D+'object_event_graphics.h','NeonLeader')]);dup(D+'object_event_graphics_info.h',[block(D+'object_event_graphics_info.h',r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_NeonLeader = \{.*?\n\};\n')]);dup(D+'object_event_pic_tables.h',[block(D+'object_event_pic_tables.h',r'static const struct SpriteFrameImage sPicTable_NeonLeader\[\] = \{.*?\};\n')])
dup(D+'object_event_graphics_info_pointers.h',[lines(D+'object_event_graphics_info_pointers.h',r'^extern.*NeonLeader'),lines(D+'object_event_graphics_info_pointers.h',r'\[OBJ_EVENT_GFX_NEON_LEADER')]);dup('src/event_object_movement.c',[lines('src/event_object_movement.c','NEON_LEADER')])
# ---- trainers
ed('include/constants/opponents.h',('#define TRAINER_DRESCO_JETT           858','''// Tidehaven Gym and the friend from next door, in the slots of places that cannot be reached
#define TRAINER_TIDE_FINLEY           TRAINER_IVAN
#define TRAINER_TIDE_MAREN            TRAINER_CLAUDE
#define TRAINER_TIDE_OTTO             TRAINER_HUEY
#define TRAINER_TIDE_LEADER           TRAINER_DARIAN
#define TRAINER_FRIEND_KAI_1          TRAINER_BRENDAN_ROUTE_103_MUDKIP
#define TRAINER_FRIEND_KAI_2          TRAINER_BRENDAN_ROUTE_110_MUDKIP
#define TRAINER_FRIEND_MIA_1          TRAINER_MAY_ROUTE_103_MUDKIP
#define TRAINER_FRIEND_MIA_2          TRAINER_MAY_ROUTE_110_MUDKIP

#define TRAINER_DRESCO_JETT           858'''))
def tr(name,cl,pic,gd,mu,iv,ai,L):
    o=f'Name: {name}\nClass: {cl}\nPic: {pic}\nGender: {gd}\nMusic: {mu}\nDouble Battle: No\nAI: {ai}\n'
    for sp,lv,it,mv in L:o+=f'\n{sp}{" @ "+it if it else ""}\nLevel: {lv}\nIVs: '+' / '.join(f'{iv} {q}' for q in('HP','Atk','Def','SpA','SpD','Spe'))+'\n'+''.join(f'- {m}\n' for m in mv)
    return o
B_='Check Bad Move / Try To Faint';F1=[('Skitwren',15,'',()),('Thistlop',15,'',()),('Riolu',17,'Oran Berry',())];F2=[('Skitwren',20,'',()),('Thistlop',20,'',()),('Growlithe',21,'',()),('Riolu',23,'Sitrus Berry',())]
NEW=dict(IVAN=tr('FINLEY','Swimmer M','Swimmer M','Male','Swimmer',10,B_,[('Tentacool',18,'',()),('Buizel',18,'',())]),CLAUDE=tr('MAREN','Swimmer F','Swimmer F','Female','Female',10,B_,[('Shellos',18,'',()),('Goldeen',19,'',())]),HUEY=tr('OTTO','Sailor','Sailor','Male','Male',10,B_,[('Wingull',18,'',()),('Krabby',19,'',()),('Driftray',20,'',())]),
 DARIAN=tr('DELMAR','Leader','Tide Leader','Male','Intense',16,B_+' / Check Viability',[('Krabby',20,'',('Bubble Beam','Vise Grip','Mud Shot','Harden')),('Azumarill',21,'',('Aqua Jet','Rollout','Defense Curl','Tail Whip')),('Gyarados',23,'Sitrus Berry',('Water Pulse','Bite','Twister','Leer'))]),
 BRENDAN_ROUTE_103_MUDKIP=tr('KAI','Rival','Brendan','Male','Male',10,B_,F1),MAY_ROUTE_103_MUDKIP=tr('MIA','Rival','May','Female','Female',10,B_,F1),BRENDAN_ROUTE_110_MUDKIP=tr('KAI','Rival','Brendan','Male','Male',14,B_,F2),MAY_ROUTE_110_MUDKIP=tr('MIA','Rival','May','Female','Female',14,B_,F2))
f=R+'src/data/trainers.party';s=open(f).read()
for k,v in NEW.items():s,c=re.subn(r'(=== TRAINER_'+k+r' ===\n).*?(?=\n=== )',lambda m:m[1]+v,s,count=1,flags=re.S);assert c==1,k
open(f,'w').write(s)
ed('src/strings.c',('gText_ExpandedPlaceholder_Brendan[] = _("BRENDAN")','gText_ExpandedPlaceholder_Brendan[] = _("KAI")'),('gText_ExpandedPlaceholder_May[] = _("MAY")','gText_ExpandedPlaceholder_May[] = _("MIA")'))
ed('include/constants/flags.h',('#define FLAG_UNUSED_0x1E0                    0x1E0 // Unused Flag','#define FLAG_TIDE_TM_RECEIVED                0x1E0'),('#define FLAG_UNUSED_0x0E9                    0xE9 // Unused Flag','#define FLAG_ITEM_TIDE_GYM_MYSTIC_WATER      0xE9'))
ed('include/constants/vars.h',('#define VAR_UNUSED_0x40A1                                0x40A1 // Unused var','#define VAR_FRIEND_STATE                                 0x40A1 // 0 not met on the road, 1 battled on Route 103, 2 waits outside the Tidehaven Gym, 3 talked there, 4 battled there'))
# ---- the gym's script
st=lambda D_,walk:''.join(f'\tsetmetatile {x}, {y+OFF}, {D_[x,y]}, {"FALSE" if (x,y) in walk-solid else "TRUE"}\n' for x,y in sorted(LOW,key=lambda q:(q[1],q[0])))
HI_={k:int(g[k[1],k[0]])&1023 for k in LOW}
sc=f'''Tidehaven_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, TideGym_OnLoad
	.byte 0

@ VAR_TEMP_9: 0 high water, the docks float; 1 low water, the sandbars lie dry
TideGym_OnLoad:
	call_if_eq VAR_TEMP_9, 1, TideGym_LowWater
	end

TideGym_LowWater:
{st(LOW,walkL)}	return

TideGym_HighWater:
{st(HI_,walkH)}	return

TideGym_Wheel::
	lockall
	goto_if_eq VAR_TEMP_9, 1, TideGym_WheelLow
	msgbox TideGym_AskLow_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TideGym_WheelEnd
	closemessage
	playse SE_VEND
	delay 20
	playse SE_M_WHIRLPOOL
	setvar VAR_TEMP_9, 1
	call TideGym_LowWater
	goto TideGym_WheelTurned

TideGym_WheelLow:
	msgbox TideGym_AskHigh_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TideGym_WheelEnd
	closemessage
	playse SE_VEND
	delay 20
	playse SE_M_WHIRLPOOL
	setvar VAR_TEMP_9, 0
	call TideGym_HighWater
TideGym_WheelTurned:
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 6
	setvar VAR_0x8007, 4
	special ShakeCamera
	special DrawWholeMapView
	waitstate
	waitse
TideGym_WheelEnd:
	releaseall
	end

'''+T('TideGym_AskLow_Text','The tide wheel. The water is high.\\p','Turn it and let the water out?$')+T('TideGym_AskHigh_Text','The tide wheel. The water is low.\\p','Turn it and let the water in?$')
def tb(n,a,b,c):return f'TideGym_{n}::\n\ttrainerbattle_single TRAINER_TIDE_{n.upper()}, TideGym_{n}_Hi, TideGym_{n}_Lose\n\tmsgbox TideGym_{n}_After, MSGBOX_AUTOCLOSE\n\tend\n\n'+T(f'TideGym_{n}_Hi',*a)+T(f'TideGym_{n}_Lose',*b)+T(f'TideGym_{n}_After',*c)
sc+=tb('Finley',('High water, low water, I swim\\n','through both!$',),('Glub!$',),('Low tide uncovers sand. High tide\\n','lifts wood. Look down before you\\l','turn a wheel.$'))
sc+=tb('Maren',('You kept your shoes dry this far?\\n',"Let's fix that!$"),("I'm all washed up!$",),('There is something shiny on the\\n','little rock south of here.\\p','I keep missing the right tide.$'))
sc+=tb('Otto',('Halt! Nobody sees the captain\\n','without a battle!$'),('Permission to pass…$',),('One more turn of the wheel and\\n','you can walk right up to him.$',))
sc+='''TideGym_Leader::
	lock
	faceplayer
	goto_if_set FLAG_BADGE03_GET, TideGym_Reward
	trainerbattle_single TRAINER_TIDE_LEADER, TideGym_Leader_Hi, TideGym_Leader_Lose, TideGym_Badge
	goto TideGym_Badge

TideGym_Badge:
	goto_if_set FLAG_BADGE03_GET, TideGym_Reward
	setflag FLAG_BADGE03_GET
	call_if_lt VAR_FRIEND_STATE, 2, TideGym_FriendWaits
	message TideGym_Badge_Text
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox TideGym_Gift_Text, MSGBOX_DEFAULT
TideGym_Reward:
	goto_if_set FLAG_TIDE_TM_RECEIVED, TideGym_LeaderAfter
	giveitem ITEM_TM_WATER_PULSE
	goto_if_eq VAR_RESULT, FALSE, TideGym_LeaderAfter
	setflag FLAG_TIDE_TM_RECEIVED
TideGym_LeaderAfter:
	msgbox TideGym_LeaderAfter_Text, MSGBOX_DEFAULT
	release
	end

TideGym_FriendWaits:
	setvar VAR_FRIEND_STATE, 2
	return

TideGym_Guide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE03_GET, TideGym_GuideWon
	msgbox TideGym_Guide_Text, MSGBOX_DEFAULT
	release
	end

TideGym_GuideWon:
	msgbox TideGym_GuideWon_Text, MSGBOX_DEFAULT
	release
	end

'''+T('TideGym_Leader_Hi','Welcome aboard! CAPTAIN DELMAR,\\n','back from the open sea.\\p','The tide does not care who you are.\\n','It comes, it goes, and only the\\l','patient ones cross.\\p',"You crossed. Now let's see if you\\n",'can stand in a storm!$')+T('TideGym_Leader_Lose','Ha! Swept clean off my own deck!$')+T('TideGym_Badge_Text','{PLAYER} received the TIDE BADGE!$')
sc+=T('TideGym_Gift_Text','DELMAR: You read the water well.\\n','Take this. WATER PULSE rolls out in\\l','rings and can leave a foe dizzy.$')+T('TideGym_LeaderAfter_Text','DELMAR: Out there I saw a light under\\n','the waves. It blinked, like a signal.\\p','The sea keeps its secrets. For now.$')
sc+=T('TideGym_Guide_Text','Welcome to the TIDEHAVEN GYM!\\p','Red wheels move the tide. High water\\n','lifts the docks, low water uncovers\\l','the sandbars.\\p','GRASS and ELECTRIC moves work\\n','wonders on WATER types!$')+T('TideGym_GuideWon_Text','The TIDE BADGE! I cheered so loud\\n','that a WINGULL answered.$')
Fc=lambda q:'FACE_'+q
m=mp('Tidehaven_Gym','MAP_TIDEHAVEN_GYM','LAYOUT_TIDEHAVEN_GYM','MUS_GYM','MAPSEC_TIDEHAVEN','MAP_TYPE_INDOOR',None,[O('TIDE_LEADER',8,3,'TideGym_Leader'),O('SWIMMER_M',3,11,'TideGym_Finley',tr=3),O('SWIMMER_F',13,13,'TideGym_Maren',Fc('UP'),tr=3),O('SAILOR',6,8,'TideGym_Otto',Fc('UP'),tr=1),O('REPORTER_M',5,19,'TideGym_Guide',Fc('RIGHT')),O('ITEM_BALL',14,15,'Common_EventScript_FindItem',rx=0,ry=0,flag='FLAG_ITEM_TIDE_GYM_MYSTIC_WATER',tid='ITEM_MYSTIC_WATER')],[W_(x,20,'MAP_TIDEHAVEN',8) for x in(7,8,9)] if 0 else [dict(x=x,y=20,elevation=0,dest_map='MAP_TIDEHAVEN',dest_warp_id='8') for x in(7,8,9)],[S(x,y,'TideGym_Wheel') for x,y in WHEEL])
for k in('object_events','warp_events','bg_events'):
    for o in m[k]:o['y']+=OFF
save([(m,sc)],'Tidehaven')
# ---- Tidehaven: the door opens, the friend waits outside
f=R+'data/maps/Tidehaven/map.json';m=json.load(open(f));m['bg_events']=[b for b in m['bg_events'] if b.get('script')!='Tidehaven_GymDoor']
if not any(w['dest_map']=='MAP_TIDEHAVEN_GYM' for w in m['warp_events']):assert len(m['warp_events'])==8;m['warp_events'].append(dict(x=45,y=16,elevation=0,dest_map='MAP_TIDEHAVEN_GYM',dest_warp_id='1'))
if not any(o['script']=='Tidehaven_Friend' for o in m['object_events']):m['object_events'].append(O('VAR_0',45,20,'Tidehaven_Friend','FACE_UP',flag='FLAG_TEMP_12',lid='LOCALID_TIDEHAVEN_FRIEND'))
m['coord_events']=[dict(type='trigger',x=x,y=y,elevation=3,var='VAR_FRIEND_STATE',var_value='2',script='Tidehaven_FriendScene') for x,y in((44,17),(44,18),(45,18),(46,18))]
json.dump(m,open(f,'w'),indent=2,ensure_ascii=False)
f=R+'data/maps/Tidehaven/scripts.inc';s=open(f).read()
s=re.sub(r'Tidehaven_GymDoor::.*?\$"\n\n','',s,flags=re.S)
GF='''	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
'''
if 'Tidehaven_FriendScene' not in s:
    s=s.replace('Tidehaven_MapScripts::\n\t.byte 0\n','''Tidehaven_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Tidehaven_OnTransition
	.byte 0

Tidehaven_OnTransition:
'''+GF+'''	setflag FLAG_TEMP_12
	call_if_eq VAR_FRIEND_STATE, 2, Tidehaven_FriendHere
	call_if_eq VAR_FRIEND_STATE, 3, Tidehaven_FriendHere
	end

Tidehaven_FriendHere:
	clearflag FLAG_TEMP_12
	return
''',1)
    s=re.sub(r'Tidehaven_GymGuide::.*?\$"\n\n',lambda _:'''Tidehaven_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE03_GET, Tidehaven_GymGuideWon
	msgbox Tidehaven_GymGuide_Text, MSGBOX_DEFAULT
	release
	end
Tidehaven_GymGuideWon:
	msgbox Tidehaven_GymGuideWon_Text, MSGBOX_DEFAULT
	release
	end

'''+T('Tidehaven_GymGuide_Text','CAPTAIN DELMAR is back in port, so\\n','the GYM is open!\\p','He loves WATER types. Bring\\n','something that likes WATER for lunch!$')+T('Tidehaven_GymGuideWon_Text','You beat the CAPTAIN? They will sing\\n','songs about you on the docks!$'),s,count=1,flags=re.S)
    s=s.rstrip()+'''

Tidehaven_FriendScene::
	lockall
	playse SE_PIN
	applymovement LOCALID_TIDEHAVEN_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	delay 20
	call Friend_FaceHappy
	msgbox Tidehaven_Friend_Badge, MSGBOX_DEFAULT
	call Friend_Face
	msgbox Tidehaven_Friend_Clue, MSGBOX_DEFAULT
	call Friend_FaceSet
	setvar VAR_FRIEND_STATE, 3
	goto Tidehaven_FriendAsk

Tidehaven_Friend::
	lock
	faceplayer
	call Friend_FaceSet
	msgbox Tidehaven_Friend_Again, MSGBOX_DEFAULT
Tidehaven_FriendAsk:
	msgbox Tidehaven_Friend_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Tidehaven_FriendLater
	closemessage
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, Tidehaven_FriendKai
	trainerbattle_earlyrival TRAINER_FRIEND_MIA_2, RIVAL_BATTLE_HEAL_AFTER, Friend_Lose2, Friend_Win2
	goto Tidehaven_FriendDone
Tidehaven_FriendKai:
	trainerbattle_earlyrival TRAINER_FRIEND_KAI_2, RIVAL_BATTLE_HEAL_AFTER, Friend_Lose2, Friend_Win2
Tidehaven_FriendDone:
	special HealPlayerParty
	setvar VAR_FRIEND_STATE, 4
	call Friend_FaceHappy
	msgbox Tidehaven_Friend_Bye, MSGBOX_DEFAULT
	hidemugshot
	giveitem ITEM_RARE_CANDY
	closemessage
	applymovement LOCALID_TIDEHAVEN_FRIEND, Tidehaven_FriendLeaves
	waitmovement 0
	removeobject LOCALID_TIDEHAVEN_FRIEND
	releaseall
	end

Tidehaven_FriendLater:
	msgbox Tidehaven_Friend_Later, MSGBOX_DEFAULT
	releaseall
	end

Tidehaven_FriendLeaves:
	walk_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

'''+T('Tidehaven_Friend_Badge','{PLAYER}! I heard the whole GYM\\n','cheering from out here.\\p','That is the TIDE BADGE, right?\\n','You did it!$')+T('Tidehaven_Friend_Clue','I went through the harbor log.\\n',"My dad's name is in it.\\p",'He boarded a ship here weeks ago.\\n','Where it was headed is smudged.\\p','So he was here. That is more than I\\n','knew yesterday.$')
    s+=T('Tidehaven_Friend_Again','I keep reading that page over and\\n','over. I need to clear my head.$')+T('Tidehaven_Friend_Ask','Battle me again? I trained all the\\n','way down the beach.$')+T('Tidehaven_Friend_Later','Okay. I will be right here, staring\\n','at the sea.$')+T('Friend_Lose2','Every time! How do you do that?$')+T('Friend_Win2','Ha! The beach training paid off!$')+T('Tidehaven_Friend_Bye','That was just what I needed.\\p',"I'll follow the coast and ask about\\n",'that ship. You go chase your BADGES.\\p','And take this. We will meet again\\n','down the road!$')
open(f,'w').write(s)
# ---- Route 103: first battle on the road to the beach
f=R+'data/maps/Route103Coast/map.json';m=json.load(open(f))
if not any(o['script']=='CoastRoute_Friend' for o in m['object_events']):m['object_events'].append(O('VAR_0',31,24,'CoastRoute_Friend','FACE_UP',flag='FLAG_TEMP_12',lid='LOCALID_ROUTE103_FRIEND'))
m['coord_events']=[dict(type='trigger',x=x,y=21,elevation=3,var='VAR_FRIEND_STATE',var_value='0',script=f'CoastRoute_Friend{x}') for x in range(28,34)]
json.dump(m,open(f,'w'),indent=2,ensure_ascii=False)
f=R+'data/maps/Route103Coast/scripts.inc';s=open(f).read()
if 'CoastRoute_Friend' not in s:
    s=s.replace('CoastRoute_OnTransition:\n','CoastRoute_OnTransition:\n'+GF+'	setflag FLAG_TEMP_12\n	call_if_eq VAR_FRIEND_STATE, 0, CoastRoute_FriendHere\n',1).replace('CoastRoute_LensHere:\n','CoastRoute_FriendHere:\n\tclearflag FLAG_TEMP_12\n\treturn\n\nCoastRoute_LensHere:\n',1)
    s=s.rstrip()+'\n\n'
    for x in range(28,34):s+=f'CoastRoute_Friend{x}::\n\tlockall\n\tplaybgm MUS_ENCOUNTER_MAY, FALSE\n\tplayse SE_PIN\n\tapplymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark\n\twaitmovement 0\n\tapplymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk{x}\n\tapplymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown\n\twaitmovement 0\n\tgoto CoastRoute_FriendTalk\n\nCoastRoute_FriendWalk{x}:\n'+''.join('\twalk_left\n' if x<31 else '\twalk_right\n' for _ in range(abs(x-31)))+'\twalk_up\n\twalk_up\n\tstep_end\n\n'
    s+='''CoastRoute_Friend::
	lock
	faceplayer
	goto CoastRoute_FriendTalk

CoastRoute_FriendTalk:
	call Friend_FaceHappy
	msgbox CoastRoute_Friend_Hi, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox CoastRoute_Friend_Team, MSGBOX_DEFAULT
	closemessage
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, CoastRoute_FriendKai
	trainerbattle_earlyrival TRAINER_FRIEND_MIA_1, RIVAL_BATTLE_HEAL_AFTER, Friend_Lose1, Friend_Win1
	goto CoastRoute_FriendDone
CoastRoute_FriendKai:
	trainerbattle_earlyrival TRAINER_FRIEND_KAI_1, RIVAL_BATTLE_HEAL_AFTER, Friend_Lose1, Friend_Win1
CoastRoute_FriendDone:
	special HealPlayerParty
	setvar VAR_FRIEND_STATE, 1
	call Friend_FaceSad
	msgbox CoastRoute_Friend_Dad, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox CoastRoute_Friend_Bye, MSGBOX_DEFAULT
	hidemugshot
	giveitem ITEM_SUPER_POTION, 3
	closemessage
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendLeaves
	waitmovement 0
	removeobject LOCALID_ROUTE103_FRIEND
	releaseall
	end

CoastRoute_FriendLeaves:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

@ Your friend from next door is the other hero: a girl if you are a boy, a boy if you are a girl
Friend_SetGirl::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_RIVAL_MAY_NORMAL
	return

Friend_SetBoy::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_RIVAL_BRENDAN_NORMAL
	return

'''
    for n,e in(('Face','NEUTRAL'),('FaceHappy','HAPPY'),('FaceSet','DETERMINED'),('FaceSad','SAD')):s+=f'Friend_{n}::\n\tcheckplayergender\n\tcall_if_eq VAR_RESULT, MALE, Friend_{n}Girl\n\tcall_if_eq VAR_RESULT, FEMALE, Friend_{n}Boy\n\treturn\n\nFriend_{n}Girl:\n\tmugshot MUGSHOT_GIRL, MUGSHOT_{e}\n\treturn\n\nFriend_{n}Boy:\n\tmugshot MUGSHOT_BOY, MUGSHOT_{e}\n\treturn\n\n'
    s+=T('CoastRoute_Friend_Hi','{PLAYER}! I knew you would come down\\n','this road sooner or later.\\p',"Look at you, out on a real journey.\\n",'And with a partner like that!$')+T('CoastRoute_Friend_Team','I didn\'t sit around either.\\n','I caught a team of my own.\\p','Come on. Neighbors first, trainers\\n','second. Show me what you\'ve got!$')
    s+=T('Friend_Lose1','Wow… you really got strong!$')+T('Friend_Win1','I won? Don\'t tell your MOM!$')
    s+=T('CoastRoute_Friend_Dad','I am not only here to train.\\p','My dad works along this coast. He was\\n','supposed to call days ago.\\p','He always calls.$')+T('CoastRoute_Friend_Bye','So I am asking around in TIDEHAVEN.\\n','Someone there must have seen him.\\p','Your team is all patched up. And\\n','take these, for the road.$')
    open(f,'w').write(s)
print('installed')
