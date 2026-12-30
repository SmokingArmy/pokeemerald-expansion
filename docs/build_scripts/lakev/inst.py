import json,re,os,numpy as np
from PIL import Image
R='/home/claude/repo/';z=np.load('final.npz')
def ed(p,*subs):
    s=open(R+p).read()
    for a,b in subs:
        if b in s:continue
        assert s.count(a)>=1,(p,a);s=s.replace(a,b,1)
    open(R+p,'w').write(s)
n='EvermereVillage';q='data/tilesets/secondary/evermere_village';E_='data/tilesets/secondary/evermere_town';os.makedirs(R+q+'/palettes',exist_ok=True)
T=z['T'];a=np.zeros(((len(T)+15)//16*8,128),np.uint8)
for i,t in enumerate(T):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(R+q+'/tiles.png',bits=4);z['SM'].astype('<u2').tofile(R+q+'/metatiles.bin');z['SA'].astype('<u2').tofile(R+q+'/metatile_attributes.bin')
for k in range(16):
    t='JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for c in z['PAL']) if k==12 else open(R+E_+f'/palettes/{k:02d}.pal',newline='').read().replace('\r\n','\n').replace('\n','\r\n');open(R+q+f'/palettes/{k:02d}.pal','w',newline='').write(t)
if os.path.exists(R+E_+'/palettes/10.pla'):open(R+q+'/palettes/10.pla','w').write(open(R+E_+'/palettes/10.pla').read())
P=z['PAL'];lit=[i for i in range(1,16) if P[i][2]>P[i][0]+50 and P[i][2]>150];print('lit',lit,[P[i] for i in lit]);open(R+q+'/palettes/12.pla','w').write('# colours that turn into lit windows at night\n'+'\n'.join(map(str,lit))+'\n')
H=open(R+'src/data/tilesets/headers.h').read();G=open(R+'src/data/tilesets/graphics.h').read();M=open(R+'src/data/tilesets/metatiles.h').read()
if f'gTileset_{n} =' not in H:
    b=re.search(r'const struct Tileset gTileset_EvermereTown =\n\{.*?\n\};\n',H,re.S)[0];H=H.replace(b,b+'\n'+b.replace('EvermereTown',n))
    b=re.search(r'const u32 gTilesetTiles_EvermereTown\[\].*?\n\};\n',G,re.S)[0];G=G.replace(b,b+b.replace('EvermereTown',n).replace('evermere_town','evermere_village'))
    b=''.join(l+'\n' for l in M.split('\n') if '_EvermereTown[' in l);M=M.replace(b,b+b.replace('EvermereTown',n).replace('evermere_town','evermere_village'))
    open(R+'src/data/tilesets/headers.h','w').write(H);open(R+'src/data/tilesets/graphics.h','w').write(G);open(R+'src/data/tilesets/metatiles.h','w').write(M)
s=open(R+'src/field_door.c').read()
if n not in s:
    s=s.replace('extern const struct Tileset gTileset_EvermereTown;','extern const struct Tileset gTileset_EvermereTown;\nextern const struct Tileset gTileset_EvermereVillage;')
    L=[l for l in s.split('\n') if 'gTileset_EvermereTown,' in l and '703' not in l];s=s.replace(L[0],'\n'.join(l.replace('EvermereTown','EvermereVillage') for l in L)+'\n'+L[0]);open(R+'src/field_door.c','w').write(s)
ed('src/tileset_anims.c',('extern const struct Tileset gTileset_EvermereTown;','extern const struct Tileset gTileset_EvermereTown;\nextern const struct Tileset gTileset_EvermereVillage;'),('     || gMapHeader.mapLayout->secondaryTileset != &gTileset_EvermereTown','     || (gMapHeader.mapLayout->secondaryTileset != &gTileset_EvermereTown && gMapHeader.mapLayout->secondaryTileset != &gTileset_EvermereVillage)'))
f=R+'data/layouts/layouts.json';j=json.load(open(f));l=next(x for x in j['layouts'] if x.get('id')=='LAYOUT_LITTLEROOT_TOWN');l['secondary_tileset']='gTileset_EvermereVillage';json.dump(j,open(f,'w'),indent=2);z['d'].astype('<u2').tofile(R+l['blockdata_filepath'])
# ---------------- people and Pokemon of the lake
f=R+'data/maps/LittlerootTown/map.json';m=json.load(open(f))
def O(g,x,y,s,mv='FACE_DOWN',rx=1,ry=1,flag='0',el=3):return dict(graphics_id='OBJ_EVENT_GFX_'+g,x=x,y=y,elevation=el,movement_type='MOVEMENT_TYPE_'+mv,movement_range_x=rx,movement_range_y=ry,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id='0',script=s,flag=flag)
m['object_events']=[o for o in m['object_events'] if not o['script'].startswith('Lake_')]
m['object_events']+=[O('FISHERMAN',23,44,'Lake_Fisher','FACE_DOWN'),O('EXPERT_F',15,44,'Lake_Keeper','LOOK_AROUND'),O('LITTLE_BOY',19,43,'Lake_Kid','FACE_DOWN'),
 O('SPECIES(DUCKLETT)',11,24,'Lake_Duck','WANDER_LEFT_AND_RIGHT',2,0,el=1),O('SPECIES(LOTAD)',50,28,'Lake_Duck','WANDER_LEFT_AND_RIGHT',1,0,el=1),O('SPECIES(DUCKLETT)',36,43,'Lake_Duck','WANDER_LEFT_AND_RIGHT',2,0,el=1),O('SPECIES(SWANNA)',9,34,'Lake_Duck','WANDER_LEFT_AND_RIGHT',1,0,el=1)]
for b in m['bg_events']:
    if b.get('script')=='Multiverse_DoorLocked' and b['x']==33:b['x']=34
json.dump(m,open(f,'w'),indent=2,ensure_ascii=False)
ed('include/constants/vars.h',('#define VAR_UNUSED_0x409B                                0x409B // Unused Var','#define VAR_LAKE_DERBY                                   0x409B // Evermere fishing: how many fish the fisherman has seen'))
T_=lambda n,*l:f'{n}:\n'+''.join(f'\t.string "{x}"\n' for x in l)+'\n'
talk=lambda n,*l:f'{n}::\n\tmsgbox {n}_Text, MSGBOX_NPC\n\tend\n\n'+T_(n+'_Text',*l)
c='@ ---- life on the lake\n'+talk('Lake_Keeper',"I live on the water, dear.\\n","No stairs, no neighbors, no rent!\\p","The DUCKLETT visit every morning.$")+talk('Lake_Kid',"One day I'll row all the way\\n","to the sea!\\p","…After lunch.$")
c+='''Lake_Duck::
	end

Lake_Fisher::
	lock
	faceplayer
	goto_if_unset FLAG_SYS_POKEMON_GET, Lake_FisherEarly
	call_if_unset FLAG_RECEIVED_OLD_ROD, Lake_FisherRod
	switch VAR_LAKE_DERBY
	case 0, Lake_Ask1
	case 1, Lake_Ask2
	case 2, Lake_Ask3
	msgbox Lake_Fisher_Done, MSGBOX_DEFAULT
	release
	end
Lake_FisherEarly:
	msgbox Lake_Fisher_Early, MSGBOX_DEFAULT
	release
	end
Lake_FisherRod:
	msgbox Lake_Fisher_Rod, MSGBOX_DEFAULT
	giveitem ITEM_OLD_ROD
	setflag FLAG_RECEIVED_OLD_ROD
	return

'''
for i,(sp,it,q,t1) in enumerate((('MAGIKARP','ITEM_POKE_BALL',5,"Catch a MAGIKARP right here and\\nbring it to me in your party!$"),('GOLDEEN','ITEM_NET_BALL',5,"Next, a GOLDEEN. Prettiest fish\\nin the whole lake!$"),('DRIFTRAY','ITEM_WATER_STONE',1,"Last one: DRIFTRAY. It swims here\\nfrom who knows where.\\pYou may need a better ROD for it.$"))):
    c+=f'''Lake_Ask{i+1}:
	checkspecies SPECIES_{sp}
	goto_if_eq VAR_RESULT, TRUE, Lake_Show{i+1}
	msgbox Lake_Ask{i+1}_Text, MSGBOX_DEFAULT
	release
	end
Lake_Show{i+1}:
	msgbox Lake_Show{i+1}_Text, MSGBOX_DEFAULT
	giveitem {it}, {q}
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setvar VAR_LAKE_DERBY, {i+1}
	release
	end

'''+f'Lake_Ask{i+1}_Text:\n\t.string "{t1}"\n\n'+T_(f'Lake_Show{i+1}_Text',f"Ho! That's a fine {sp}!\\n",'You earned this.$')
c+=T_('Lake_Fisher_Early','Morning! The lake is quiet today.\\n','Come back when you have a POKéMON.$')+T_('Lake_Fisher_Rod','You have the look of a fisher!\\n','Here, my first ROD. Still works!$')+T_('Lake_Fisher_Done',"You've caught everything I dream of.\\n",'You are the LAKE CHAMPION!$')
f=R+'data/maps/LittlerootTown/scripts.inc';s=open(f).read().split('@ ---- life on the lake')[0].rstrip()+'\n\n'+c;open(f,'w').write(s)
f=R+'src/data/wild_encounters.json';w=json.load(open(f));mm=lambda l:[dict(min_level=a,max_level=b,species='SPECIES_'+s) for s,a,b in l]
for g in w['wild_encounter_groups']:
    if any(e.get('map')=='MAP_EVERMERE_LAKESIDE' for e in g['encounters']):
        k=next(e for e in g['encounters'] if e.get('map')=='MAP_EVERMERE_LAKESIDE')
        g['encounters']=[e for e in g['encounters'] if e.get('map')!='MAP_LITTLEROOT_TOWN']+[dict(map='MAP_LITTLEROOT_TOWN',base_label='gLittlerootTown',water_mons=k['water_mons'],fishing_mons=dict(encounter_rate=k['fishing_mons']['encounter_rate'],mons=mm([('MAGIKARP',5,8),('GOLDEEN',5,8),('GOLDEEN',10,15),('POLIWAG',10,15),('DRIFTRAY',12,15),('GOLDEEN',20,25),('POLIWAG',20,25),('DRIFTRAY',20,25),('CORPHISH',25,30),('GYARADOS',28,32)])))]
json.dump(w,open(f,'w'),indent=2,ensure_ascii=False)
print('ok')
