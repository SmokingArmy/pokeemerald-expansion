from route import *
import json,re,os,sys
import totile as TT;from totile import Meta,install,addmap,EN,F
_s=open('/home/claude/w/gx/inst.py').read();exec(_s[_s.index('def convertL'):_s.index('for y in range(0,H*16,8):')])
_n=open('/home/claude/w/nb/inst.py').read();exec(_n[_n.index('def tidy'):_n.index('squeeze(1010)')]);exec(_n[_n.index('def squeeze_t'):_n.index('squeeze_t(1000)')])
RP='/home/claude/repo/';C=lambda x,y:(slice(y*16,y*16+16),slice(x*16,x*16+16))
# ---- pad with sky; the switched-on bridge cells ride along in extra rows below the map
OX,OY,XR,YB=6,5,6,4;W0,H0=W,H;MH=H+OY+YB;onl=sorted(LON);W=W0+OX+XR;xr=-(-len(onl)//W);H=MH+xr
def grow(im):return np.pad(im,((OY*16,(YB+xr)*16),(OX*16,XR*16),(0,0)))
L0,L1,L2=map(grow,(L0,L1,L2));sh=lambda c:(c[0]+OX,c[1]+OY)
for y in range(MH):
    for x in range(W):
        if OX<=x<OX+W0 and OY<=y<OY+H0:continue
        L0[C(x,y)]=c4(sky(x-OX,y-OY))
        if not L1[C(x,y)][...,3].any():stars(L1,x-OX,y-OY) if 0 else None
        q=skycell(x-OX,y-OY)
        if not L1[C(x,y)][...,3].any() and q.min()==q.max() and q.max()<3 and hsh(x,y,8)<(.2,.34,.4)[q.max()]:
            r_=hsh(x,y,9);put(L1,STAR[0 if r_<.4 else 1 if r_<.52 else 2],x*16+8*int(hsh(x,y,10)*2),y*16+8*int(hsh(x,y,11)*2))
ONC={}
for i,c in enumerate(onl):p=(i%W,MH+i//W);ONC[sh(c)]=p;L0[C(*p)]=LON[c]
for y in range(MH,H):
    for x in range(W):
        if not L0[C(x,y)][...,3].any():L0[C(x,y)]=c4(np.zeros((16,16,3),np.uint8)+np.array(SKYC[0]))
tidy();squeeze(1012);squeeze_t(1000)
def flat():
    o=L0.copy()
    for l in(L1,L2):m=l[...,3]>0;o[m]=l[m]
    return Image.fromarray(o[...,:3])
T,pal,ent,asg,idx=convertL({'a':L0,'b':L1,'c':L2})
o=np.zeros((H*16,W*16,3),int)
for n in 'abc':
    for y in range(H*2):
        for x in range(W*2):
            v=int(ent[n][y,x])
            if v:t=F[(v>>10)&3](T[(v&1023)-1]);m=t>0;o[y*8:y*8+8,x*8:x*8+8][m]=pal[v>>12][t][m]
hw=Image.fromarray((o*8+(o>>2)).astype(np.uint8));hw.save('hw.png');hw.save('/tmp/fr/route_hw.png')
d=np.abs(np.array(hw).astype(int)-np.array(flat()).astype(int)).max(2);print('pixels visibly off',int((d>40).sum()))
wk={sh(c) for c in walk};gr={sh(c) for c in grass};M=Meta()
def mid(x,y,q=None):
    X,Y=q or (x,y);w=[int(ent[n][Y*2+j,X*2+i]) for n in 'abc' for j in(0,1) for i in(0,1)];b='MB_INDOOR_ENCOUNTER' if (x,y) in gr and not q else 'MB_NORMAL';k=(tuple(w),b)
    if k not in M.k:M.k[k]=len(M.m);M.m.append(w);M.b.append(EN.index(b))
    return M.k[k]
g=np.array([[mid(x,y) for x in range(W)] for y in range(MH)]);on={c:mid(*c,q=p) for c,p in ONC.items()};print('metatiles',len(M.m));assert len(M.m)<=1024
colour={sh(c):LDK[c][0] for c in LON}
blk=np.array([[g[y,x]|((3<<12) if (x,y) in wk else (1<<10)) for x in range(W)] for y in range(MH)])
for c in on:
    if colour[c]==0:blk[c[1],c[0]]=on[c]|(3<<12)      # pink starts on
void=next((x,y) for y in range(MH) for x in range(W) if (L0[C(x,y)][...,:3]==SKYC[0]).all() and L0[C(x,y)][...,3].all() and not L1[C(x,y)][...,3].any() and not L2[C(x,y)][...,3].any());bd=int(g[void[1],void[0]]|1<<10)
# ---- can it be solved, and can you ever get stuck?
from collections import deque
KF={sh((x,y+1)):i for i,(x,y) in enumerate(KONS)};S0=(sh(PORT['A0']),0);dist={S0:0};q=deque([S0])
def nb_(u):
    (x,y),k=u
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        c=(x+a,y+b)
        if (c in wk) if c not in colour else colour[c]==k:yield (c,k)
    if (x,y) in KF:yield ((x,y),1-k)
rev={}
while q:
    u=q.popleft()
    for v in nb_(u):
        rev.setdefault(v,[]).append(u)
        if v not in dist:dist[v]=dist[u]+1;q.append(v)
goal=[(sh(GATE[0]),k) for k in(0,1) if (sh(GATE[0]),k) in dist];ok=set(goal);q=deque(goal)
while q:
    for w_ in rev.get(q.popleft(),[]):
        if w_ not in ok:ok.add(w_);q.append(w_)
print('A island',sorted((c[0]-OX,c[1]-OY) for c,_ in dist if c[1]-OY>=48 and c[0]-OX<22 and c in wk and _==0 and c not in gr)[-24:]) if len(sys.argv)>1 else 0
print('steps to gate',min(dist[x] for x in goal),'stuck states',len(set(dist)-ok),'unreached walk',len(wk-{c for c,_ in dist}),{b:sh(b) in {c for c,_ in dist} for b in BOXES})
if len(sys.argv)>1:sys.exit()
install(('CorruptedWorld','CorruptedWorldSky'),('primary/corrupted_world','secondary/corrupted_world_sky'),T,pal,M)
p=RP+'src/data/region_map/region_map_sections.json';j=json.load(open(p))
if not any(q_['id']=='MAPSEC_CORRUPTED_WORLD' for q_ in j['map_sections']):j['map_sections'].append({'id':'MAPSEC_CORRUPTED_WORLD','name':'CORRUPTED WORLD'});json.dump(j,open(p,'w'),indent=2)
p=RP+'include/constants/flags.h';t=open(p).read()
for a,b in((0x20,'FLAG_CORRUPTED_BLUE_BRIDGES'),(0x21,'FLAG_ITEM_CORRUPTED_WORLD_1'),(0x22,'FLAG_ITEM_CORRUPTED_WORLD_2'),(0x23,'FLAG_ITEM_CORRUPTED_WORLD_3'),(0x24,'FLAG_ITEM_CORRUPTED_WORLD_4')):t=re.sub(r'#define FLAG_UNUSED_0x%03X .*'%a,'#define %s 0x%X'%(b,a),t)
open(p,'w').write(t)
sg=lambda c,s:dict(type='sign',x=sh(c)[0],y=sh(c)[1],elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_ANY',script=s)
tr=lambda c,s:dict(type='trigger',x=sh(c)[0],y=sh(c)[1],elevation=0,var='VAR_TEMP_7',var_value='0',script=s)
IT=['ITEM_HYPER_POTION','ITEM_DUSK_STONE','ITEM_ULTRA_BALL','ITEM_RARE_CANDY']
O=[dict(graphics_id='OBJ_EVENT_GFX_ITEM_BALL',x=sh(c)[0],y=sh(c)[1],elevation=3,movement_type='MOVEMENT_TYPE_LOOK_AROUND',movement_range_x=1,movement_range_y=1,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id=it,script='Common_EventScript_FindItem',flag=f'FLAG_ITEM_CORRUPTED_WORLD_{i+1}') for i,(c,it) in enumerate(zip(BOXES,IT))]
addmap('CorruptedWorld','LAYOUT_CORRUPTED_WORLD','MAP_CORRUPTED_WORLD',blk,bd,('CorruptedWorld','CorruptedWorldSky'),'PetalburgCity',object_events=O,coord_events=[tr(c,'CorruptedWorld_Gate') for c in GATE],bg_events=[sg(SIGNA,'CorruptedWorld_Sign'),sg(SIGNE,'CorruptedWorld_GateSign')]+[sg(c,'CorruptedWorld_Console') for c in KONS],region_map_section='MAPSEC_CORRUPTED_WORLD',show_map_name=True,map_type='MAP_TYPE_ROUTE',weather='WEATHER_NONE',music='MUS_RG_MT_MOON' if 'MUS_RG_MT_MOON' in open(RP+'include/constants/songs.h').read() else 'MUS_ABANDONED_SHIP',allow_running=True,allow_cycling=True,allow_escaping=False,requires_flash=False)
def setter(label,blue):
    s=f'{label}:\n'
    for c in sorted(on,key=lambda c:(c[1],c[0])):
        up=colour[c]==blue;s+=f'\tsetmetatile {c[0]}, {c[1]}, {on[c] if up else g[c[1],c[0]]}, {"FALSE" if up else "TRUE"}\n'
    return s+'\treturn\n\n'
open(RP+'data/maps/CorruptedWorld/scripts.inc','w').write('''CorruptedWorld_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, CorruptedWorld_OnLoad
	.byte 0

CorruptedWorld_OnLoad:
	call_if_set FLAG_CORRUPTED_BLUE_BRIDGES, CorruptedWorld_BlueOn
	end

@ One colour of light bridge is up at a time. Every console flips them.
CorruptedWorld_Console::
	lockall
	playse SE_PC_LOGIN
	delay 20
	goto_if_set FLAG_CORRUPTED_BLUE_BRIDGES, CorruptedWorld_ToPink
	setflag FLAG_CORRUPTED_BLUE_BRIDGES
	call CorruptedWorld_BlueOn
	special DrawWholeMapView
	playse SE_M_CHARGE
	delay 30
	msgbox CorruptedWorld_TextBlue, MSGBOX_DEFAULT
	releaseall
	end
CorruptedWorld_ToPink:
	clearflag FLAG_CORRUPTED_BLUE_BRIDGES
	call CorruptedWorld_PinkOn
	special DrawWholeMapView
	playse SE_M_CHARGE
	delay 30
	msgbox CorruptedWorld_TextPink, MSGBOX_DEFAULT
	releaseall
	end

CorruptedWorld_Sign::
	msgbox CorruptedWorld_TextSign, MSGBOX_SIGN
	end

CorruptedWorld_GateSign::
	msgbox CorruptedWorld_TextGateSign, MSGBOX_SIGN
	end

@ The villain's planet is behind this gate. It opens later in the story.
CorruptedWorld_Gate::
	lockall
	msgbox CorruptedWorld_TextGate, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, CorruptedWorld_StepBack
	waitmovement LOCALID_PLAYER
	releaseall
	end
CorruptedWorld_StepBack:
	walk_down
	step_end

CorruptedWorld_TextBlue:
	.string "The blue bridges light up.\\n"
	.string "The pink ones go dark.$"
CorruptedWorld_TextPink:
	.string "The pink bridges light up.\\n"
	.string "The blue ones go dark.$"
CorruptedWorld_TextSign:
	.string "The light bridges run on one line.\\n"
	.string "Blue or pink. Never both.$"
CorruptedWorld_TextGateSign:
	.string "The screen flickers. One word is left:\\n"
	.string "“HIS.”$"
CorruptedWorld_TextGate:
	.string "The gate won't open.\\n"
	.string "Something on the other side is awake…$"

'''+setter('CorruptedWorld_BlueOn',1)+setter('CorruptedWorld_PinkOn',0))
p=RP+'src/data/wild_encounters.json';t=open(p).read();j=json.loads(t)
for gr_ in j['wild_encounter_groups']:
    if any(e.get('map')=='MAP_GALAXY_ROUTE' for e in gr_['encounters']):
        gr_['encounters']=[e for e in gr_['encounters'] if e.get('map')!='MAP_CORRUPTED_WORLD']
        sp=['HAUNTER','MISDREAVUS','DUSCLOPS','ELGYEM','HAUNTER','MISDREAVUS','SABLEYE','SABLEYE','DUSCLOPS','LUNATONE','ABSOL','ABSOL'];gr_['encounters'].append({'map':'MAP_CORRUPTED_WORLD','base_label':'gCorruptedWorld','land_mons':{'encounter_rate':15,'mons':[{'min_level':38+i//4,'max_level':40+i//4,'species':'SPECIES_'+s_} for i,s_ in enumerate(sp)]}})
json.dump(j,open(p,'w'),indent=2);open(p,'a').write('\n')
A=sh(PORT['A0'])
p=RP+'data/scripts/debug.inc';t=open(p).read()
if 'GoCorruptedWorld' not in t:t+='\nDebug_EventScript_GoCorruptedWorld::\n\tclosemessage\n\tclearflag FLAG_CORRUPTED_BLUE_BRIDGES\n\twarp MAP_CORRUPTED_WORLD, 0, 0\n\twaitstate\n\tend\n\nDebug_EventScript_OmnexionAwakening::\n\tgoto EventScript_OmnexionAwakeningTrigger\n'
t=re.sub(r'warp MAP_CORRUPTED_WORLD, \d+, \d+',f'warp MAP_CORRUPTED_WORLD, {A[0]}, {A[1]}',t);open(p,'w').write(t)
p=RP+'src/debug.c';t=open(p).read()
if 'GoCorruptedWorld' not in t:
    l=next(l for l in t.split('\n') if 'Go: Nebulane Base' in l);t=t.replace(l,l+'\n    { COMPOUND_STRING("Go: Corrupted World"), DebugAction_ExecuteScript, Debug_EventScript_GoCorruptedWorld },\n    { COMPOUND_STRING("Luminex awakens"), DebugAction_ExecuteScript, Debug_EventScript_OmnexionAwakening },').replace('COMPOUND_STRING("Script 1")','COMPOUND_STRING("Battle: Omnexion")')
    q_=next(l for l in t.split('\n') if 'extern' in l and 'Debug_EventScript_Script_8' in l) if 'extern const u8 Debug_EventScript_Script_8' in t else None
    if q_:t=t.replace(q_,q_+'\nextern const u8 Debug_EventScript_GoCorruptedWorld[];\nextern const u8 Debug_EventScript_OmnexionAwakening[];',1)
    open(p,'w').write(t)
json.dump(dict(A=A,K=[sh((x,y+1)) for x,y in KONS],G=[sh(c) for c in GATE],walk=sorted(map(list,wk)),colour=[[*c,v] for c,v in colour.items()],W=W,H=MH,box=[sh(b) for b in BOXES]),open('cw.json','w'))
