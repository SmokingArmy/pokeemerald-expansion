import json,re,os,copy
R='/home/claude/repo/'
from inst import ed
def T(n,*l):return f'{n}:\n'+''.join(f'\t.string "{x}"\n' for x in l)+'\n'
def O(g,x,y,s,mv='FACE_DOWN',rx=1,ry=1,flag='0',tr=0,lid=None,el=3,tid=None):
    d=dict(graphics_id='OBJ_EVENT_GFX_'+g,x=x,y=y,elevation=el,movement_type='MOVEMENT_TYPE_'+mv,movement_range_x=rx,movement_range_y=ry,trainer_type='TRAINER_TYPE_NORMAL' if tr else 'TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id=str(tid or tr),script=s,flag=flag)
    return dict(local_id=lid,**d) if lid else d
W=lambda x,y,m,i:dict(x=x,y=y,elevation=0,dest_map=m,dest_warp_id=str(i))
S=lambda x,y,s:dict(type='sign',x=x,y=y,elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_ANY',script=s)
HI=lambda x,y,i,f:dict(type='hidden_item',x=x,y=y,elevation=3,item=i,flag=f)
def mp(name,mid,lay,music,sec,typ,conn=None,obj=(),warps=(),bg=(),coord=(),show=False,weather='WEATHER_SUNNY'):
    out=typ!='MAP_TYPE_INDOOR'
    return dict(id=mid,name=name,layout=lay,music=music,region='REGION_HOENN',region_map_section=sec,requires_flash=False,weather=weather if out else 'WEATHER_NONE',map_type=typ,allow_cycling=out,allow_escaping=False,allow_running=True,show_map_name=show,battle_scene='MAP_BATTLE_SCENE_NORMAL',connections=conn,object_events=list(obj),warp_events=list(warps),coord_events=list(coord),bg_events=list(bg))
talk=lambda n,*l:f'{n}::\n\tmsgbox {n}_Text, MSGBOX_NPC\n\tend\n\n'+T(n+'_Text',*l)
sign=lambda n,*l:f'{n}::\n\tmsgbox {n}_Text, MSGBOX_SIGN\n\tend\n\n'+T(n+'_Text',*l)
B=R+'src/data/region_map/region_map_sections.json';j=json.load(open(B))
if not any(x['id']=='MAPSEC_TIDEHAVEN' for x in j['map_sections']):j['map_sections'].append(dict(id='MAPSEC_TIDEHAVEN',name='TIDEHAVEN'));json.dump(j,open(B,'w'),indent=2)
ed('include/constants/vars.h',('#define VAR_UNUSED_0x4091                                0x4091 // Unused Var','#define VAR_TIDEHAVEN_BEACON                             0x4091 // 0 not asked, 1 looking for the lens, 2 lens found, 3 lit again, 4 thanked'))
AL=[('LYLE','COAST_DALE'),('DAISY','COAST_WREN'),('EDMOND','COAST_BRAM'),('ANDREW','COAST_OLLIE'),('BILLY','COAST_FINN')]
ed('include/constants/opponents.h',('#define TRAINER_DRESCO_JETT           858','// Route 103, in the slots of routes that cannot be reached\n'+''.join(f'#define TRAINER_{b:<22}TRAINER_{a}\n' for a,b in AL)+'\n#define TRAINER_DRESCO_JETT           858'))
def tr(name,cl,g,mu,L,iv=8):return f'Name: {name}\nClass: {cl}\nPic: {cl}\nGender: {g}\nMusic: {mu}\nDouble Battle: No\nAI: Check Bad Move / Try To Faint\n'+''.join(f'\n{sp}\nLevel: {lv}\nIVs: '+' / '.join(f'{iv} {q}' for q in('HP','Atk','Def','SpA','SpD','Spe'))+'\n' for sp,lv in L)
N=dict(LYLE=tr('DALE','Youngster','Male','Male',[('Skitwren',14),('Growlithe',14)]),DAISY=tr('WREN','Lass','Female','Girl',[('Mareep',14),('Thistlop',15)]),EDMOND=tr('BRAM','Sailor','Male','Male',[('Machop',15),('Krabby',16)]),ANDREW=tr('OLLIE','Fisherman','Male','Male',[('Goldeen',14),('Magikarp',14),('Corphish',16)]),BILLY=tr('FINN','Camper','Male','Male',[('Buizel',17),('Driftray',17)],12))
f=R+'src/data/trainers.party';s=open(f).read()
for k,v in N.items():s,c=re.subn(r'(=== TRAINER_'+k+r' ===\n).*?(?=\n=== )',lambda m:m[1]+v,s,count=1,flags=re.S);assert c==1,k
open(f,'w').write(s)
# ---------------- Route 103
BAL=lambda x,y,i,f:O('ITEM_BALL',x,y,'Common_EventScript_FindItem',rx=0,ry=0,flag=f,tid=i)
BT=lambda x,y,b:O('BERRY_TREE',x,y,'BerryTreeScript','BERRY_TREE_GROWTH',0,0,tid=b)
ro=[O('YOUNGSTER',22,12,'CoastRoute_Dale','FACE_LEFT',tr=3),O('LASS',28,18,'CoastRoute_Wren','FACE_DOWN_AND_LEFT',tr=3),O('SAILOR',24,40,'CoastRoute_Bram','FACE_UP_AND_LEFT' if 0 else 'FACE_LEFT_AND_RIGHT',tr=3),O('FISHERMAN',21,48,'CoastRoute_Ollie','FACE_UP',tr=3),O('CAMPER',40,9,'CoastRoute_Finn','LOOK_AROUND',tr=4),
 O('TUBER_F',37,27,'CoastRoute_Tuber','LOOK_AROUND'),O('BEAUTY',36,33,'CoastRoute_Swimmer','WANDER_LEFT_AND_RIGHT'),O('HIKER',28,3,'CoastRoute_Hiker','FACE_LEFT'),
 O('MOVING_BOX',45,24,'CoastRoute_Lens',rx=0,ry=0,flag='FLAG_TEMP_11'),
 BAL(45,9,'ITEM_NET_BALL','FLAG_ITEM_ROUTE_104_POKE_BALL'),BAL(15,20,'ITEM_WATER_STONE' if 0 else 'ITEM_SOFT_SAND','FLAG_ITEM_ROUTE_104_PP_UP'),BAL(37,51,'ITEM_SUPER_POTION','FLAG_ITEM_ROUTE_104_POTION'),
 BT(23,33,'BERRY_TREE_ROUTE_104_ORAN_1'),BT(22,34,'BERRY_TREE_ROUTE_104_PECHA') if 0 else BT(21,33,'BERRY_TREE_ROUTE_104_PECHA')]
M1=mp('Route103Coast','MAP_ROUTE103_COAST','LAYOUT_ROUTE103_COAST','MUS_ROUTE104','MAPSEC_ROUTE_103','MAP_TYPE_ROUTE',[dict(map='MAP_EVERMERE_LAKESIDE',offset=8,direction='up'),dict(map='MAP_TIDEHAVEN',offset=0,direction='down')],ro,bg=[S(29,3,'CoastRoute_SignNorth'),S(26,28,'CoastRoute_SignBeach'),HI(42,25,'ITEM_PEARL','FLAG_HIDDEN_ITEM_ROUTE_104_HEART_SCALE'),HI(27,43 if 0 else 41,'ITEM_STARDUST','FLAG_HIDDEN_ITEM_ROUTE_104_POTION'),HI(47,54,'ITEM_BIG_PEARL','FLAG_HIDDEN_ITEM_ROUTE_104_SUPER_POTION'),HI(15,36,'ITEM_GREAT_BALL','FLAG_HIDDEN_ITEM_ROUTE_104_POKE_BALL')],show=True)
def tb(n,t,a,b,c):return f'CoastRoute_{n}::\n\ttrainerbattle_single {t}, CoastRoute_{n}_Hi, CoastRoute_{n}_Lose\n\tmsgbox CoastRoute_{n}_After, MSGBOX_AUTOCLOSE\n\tend\n\n'+T(f'CoastRoute_{n}_Hi',*a)+T(f'CoastRoute_{n}_Lose',*b)+T(f'CoastRoute_{n}_After',*c)
s1='''Route103Coast_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CoastRoute_OnTransition
	.byte 0

CoastRoute_OnTransition:
	setflag FLAG_TEMP_11
	call_if_eq VAR_TIDEHAVEN_BEACON, 1, CoastRoute_LensHere
	end

CoastRoute_LensHere:
	clearflag FLAG_TEMP_11
	return

CoastRoute_Lens::
	lockall
	msgbox CoastRoute_Lens_Text1, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message CoastRoute_Lens_Text2
	waitfanfare
	waitbuttonpress
	setvar VAR_TIDEHAVEN_BEACON, 2
	removeobject VAR_LAST_TALKED
	msgbox CoastRoute_Lens_Text3, MSGBOX_DEFAULT
	releaseall
	end

'''+T('CoastRoute_Lens_Text1','A crate, washed up on the sand.\\n','The label says TIDEHAVEN LIGHT.$')+T('CoastRoute_Lens_Text2','{PLAYER} found the lighthouse LENS!$')+T('CoastRoute_Lens_Text3','Not a scratch on it. The keeper\\n','in TIDEHAVEN needs this back.$')
s1+=tb('Dale','TRAINER_COAST_DALE',('Hey! You came down from the lake!\\n','Then you must be strong!$',),('Yep. Strong.$',),('This road goes all the way to the\\n','sea. You can smell the salt.$',))
s1+=tb('Wren','TRAINER_COAST_WREN',('I dared myself to battle the next\\n','person who walked by. Hi!$',),('A dare is a dare!$',),('MAREEP hates sand in its wool.\\n','I have to brush it every night.$',))
s1+=tb('Bram','TRAINER_COAST_BRAM',('Shore leave is boring, sailor!\\n','Give me a proper battle!$',),('Man overboard!$',),('My ship is stuck in port. No light\\n','at night, so nobody sails.$',))
s1+=tb('Ollie','TRAINER_COAST_OLLIE',("Shh! You're scaring the fish!\\n",'Now you owe me a battle!$'),('They all got away…$',),('The creek is good. The sea is\\n','better. Try both.$',))
s1+=tb('Finn','TRAINER_COAST_FINN',('You found my lookout! Nobody comes\\n','up here without a fight.$',),('The view is yours too, then.$',),('On a clear night you could see the\\n','TIDEHAVEN light from here.\\p','It has been dark all week.$'))
s1+=talk('CoastRoute_Tuber','I built a sandcastle with a moat!\\n','A KRABBY moved in.$')
s1+=talk('CoastRoute_Swimmer','Ride a hoverboard over the water\\n','and you can reach every rock.$')
s1+=talk('CoastRoute_Hiker','ROUTE 103 starts here. Woods first,\\n','then beach, then TIDEHAVEN.\\p','Take your time. It is a nice walk.$')
s1+=sign('CoastRoute_SignNorth','ROUTE 103\\n','{UP_ARROW} EVERMERE   {DOWN_ARROW} TIDEHAVEN$')+sign('CoastRoute_SignBeach','LONG BEACH\\n','Please take your trash home.$')
# ---------------- Tidehaven
D=dict(pc=(27,16),mart=(33,16),gym=(45,16),A=(14,17),B=(55,17),C=(15,30),D=(56,29),harbor=(44,31),light=(59,42))
IN=[('PokemonCenter','POKEMON_CENTER','LAYOUT_POKEMON_CENTER_1F','pc',[(7,8),(6,8)],'MUS_POKE_CENTER'),('Mart','MART','LAYOUT_MART','mart',[(3,7),(4,7)],'MUS_POKE_MART'),('House1','HOUSE1','LAYOUT_HOUSE1','A',[(3,8),(4,8)],'MUS_SLATEPORT'),('House2','HOUSE2','LAYOUT_HOUSE2','B',[(3,7),(4,7)],'MUS_SLATEPORT'),('House3','HOUSE3','LAYOUT_HOUSE3','C',[(3,7),(4,7)],'MUS_SLATEPORT'),('House4','HOUSE4','LAYOUT_HOUSE4','D',[(3,8),(4,8)],'MUS_SLATEPORT'),('HarborOffice','HARBOR_OFFICE','LAYOUT_SLATEPORT_CITY_STERNS_SHIPYARD_1F','harbor',[(2,14),(3,14)],'MUS_SLATEPORT'),('Lighthouse','LIGHTHOUSE','LAYOUT_ROUTE104_MR_BRINEYS_HOUSE','light',[(5,8),(6,8)],'MUS_SLATEPORT')]
warps=[W(*D[k],f'MAP_TIDEHAVEN_{m}',0) for _,m,_,k,_,_ in IN]
to=[O('SAILOR',26,39,'Tidehaven_Sailor','LOOK_AROUND'),O('FISHERMAN',25,45,'Tidehaven_Fisher','FACE_LEFT'),O('MAN_3',34,33,'Tidehaven_Loader','WANDER_LEFT_AND_RIGHT',2,1),O('WOMAN_2',28,22 if 0 else 21,'Tidehaven_Shopper','FACE_DOWN'),O('GIRL_3',35,24,'Tidehaven_Girl','FACE_LEFT'),O('LITTLE_BOY',30,30,'Tidehaven_Boy','WANDER_AROUND',2,1),O('EXPERT_M',37,30,'Tidehaven_OldMan','WANDER_LEFT_AND_RIGHT',2,1),O('POKEFAN_F',21,18,'Tidehaven_Welcome','FACE_DOWN'),O('BLACK_BELT',46,17,'Tidehaven_GymGuide','FACE_DOWN'),O('WINGULL',42,41,'Tidehaven_Wingull','LOOK_AROUND'),O('WINGULL',17,34,'Tidehaven_Wingull','WANDER_AROUND',2,1),O('BEAUTY',18,35,'Tidehaven_Swimmer','FACE_DOWN'),O('SAILOR',43,36,'Tidehaven_Dock','WANDER_LEFT_AND_RIGHT',2,0),O('WOMAN_5',51,19,'Tidehaven_Lady','WANDER_AROUND',2,1),O('MAN_5' if 0 else 'BOY_1',21,25,'Tidehaven_Runner','WANDER_UP_AND_DOWN',1,3)]
M2=mp('Tidehaven','MAP_TIDEHAVEN','LAYOUT_TIDEHAVEN','MUS_SLATEPORT','MAPSEC_TIDEHAVEN','MAP_TYPE_TOWN',[dict(map='MAP_ROUTE103_COAST',offset=0,direction='up')],to,warps,[S(19,17,'Tidehaven_SignTown'),S(39,17,'Tidehaven_SignGym'),S(*D['gym'],'Tidehaven_GymDoor'),S(25,24,'Tidehaven_StallFood'),S(26,24,'Tidehaven_StallFood'),S(27,24,'Tidehaven_StallFood'),S(25,28,'Tidehaven_StallShell'),S(26,28,'Tidehaven_StallShell'),S(27,28,'Tidehaven_StallShell'),HI(56,46,'ITEM_NUGGET','FLAG_HIDDEN_ITEM_ROUTE_104_ANTIDOTE')],show=True)
s2='Tidehaven_MapScripts::\n\t.byte 0\n\n'
s2+=talk('Tidehaven_Welcome','Welcome to TIDEHAVEN!\\n','Boats, fish and very loud birds.$')
s2+='''Tidehaven_Sailor::
	lock
	faceplayer
	goto_if_ge VAR_TIDEHAVEN_BEACON, 3, Tidehaven_SailorLit
	msgbox Tidehaven_SailorDark_Text, MSGBOX_DEFAULT
	release
	end
Tidehaven_SailorLit:
	msgbox Tidehaven_SailorLit_Text, MSGBOX_DEFAULT
	release
	end

'''+T('Tidehaven_SailorDark_Text','See that lighthouse? Not a flicker\\n','all week.\\p','No light, no sailing. Ask at the\\n','HARBOR OFFICE, they know more.$')+T('Tidehaven_SailorLit_Text','The light is back on!\\n','We leave with the morning tide.$')
s2+='''Tidehaven_Fisher::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_GOOD_ROD, Tidehaven_FisherAfter
	msgbox Tidehaven_Fisher_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Tidehaven_FisherNo
	msgbox Tidehaven_Fisher_Yes, MSGBOX_DEFAULT
	giveitem ITEM_GOOD_ROD
	setflag FLAG_RECEIVED_GOOD_ROD
Tidehaven_FisherAfter:
	msgbox Tidehaven_Fisher_After, MSGBOX_DEFAULT
	release
	end
Tidehaven_FisherNo:
	msgbox Tidehaven_Fisher_No, MSGBOX_DEFAULT
	release
	end

'''+T('Tidehaven_Fisher_Ask','Thirty years on this pier.\\n','Do you like to fish too?$')+T('Tidehaven_Fisher_Yes','Ha! I knew it. You stand like\\n','a fisher. Take this one.$')+T('Tidehaven_Fisher_After','Stand by the water, use the ROD,\\n','and wait. Waiting is the best part.$')+T('Tidehaven_Fisher_No','No? Then why are you on my pier?$')
s2+=talk('Tidehaven_Loader','These crates should be on a boat.\\n','Instead they are in my way.$')+talk('Tidehaven_Shopper','Fried CLAMPERL shells? No, no!\\n','Just the bread, please.$')+talk('Tidehaven_Girl','If you throw a coin in and wish for\\n','a VAPOREON, you get wet.\\p','I tried.$')+talk('Tidehaven_Boy','I\'m a KYOGRE! Fear my waves!\\n','…Splash.$')+talk('Tidehaven_OldMan','I built half the boats out there.\\p','The other half sank.$')
s2+=talk('Tidehaven_GymGuide','The GYM uses WATER types. The\\n','LEADER is out at sea right now.\\p','Come back later. Bring something\\n','that likes WATER for lunch!$')+talk('Tidehaven_Swimmer','Dark clouds never stay here long.\\n','The wind takes them out to sea.$')+talk('Tidehaven_Dock','That crane lifts a whole boat.\\n','I only push the button.$')+talk('Tidehaven_Lady','Sand in my shoes, sand in my bed,\\n','sand in my soup. I love it here.$')+talk('Tidehaven_Runner','From the pier to the woods and\\n','back! Ten times a day!$')
s2+='Tidehaven_Wingull::\n\tlock\n\tfaceplayer\n\twaitse\n\tplaymoncry SPECIES_WINGULL, CRY_MODE_NORMAL\n\tmsgbox Tidehaven_Wingull_Text, MSGBOX_DEFAULT\n\twaitmoncry\n\trelease\n\tend\n\n'+T('Tidehaven_Wingull_Text','WINGULL: Kaaaw!$')
s2+=sign('Tidehaven_SignTown','TIDEHAVEN\\n','Where every road meets the sea.$')+sign('Tidehaven_SignGym','TIDEHAVEN POKéMON GYM\\n','Make waves!$')+sign('Tidehaven_GymDoor','It is locked. A note says:\\n','“Gone sailing. Back soon!”$')
s2+='''Tidehaven_StallFood::
	lockall
	message gText_HowMayIServeYou
	waitmessage
	pokemart Tidehaven_FoodItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	releaseall
	end

	.align 2
Tidehaven_FoodItems:
	.2byte ITEM_FRESH_WATER
	.2byte ITEM_SODA_POP
	.2byte ITEM_LEMONADE
	.2byte ITEM_ORAN_BERRY
	pokemartlistend

Tidehaven_StallShell::
	lockall
	message gText_HowMayIServeYou
	waitmessage
	pokemart Tidehaven_ShellItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	releaseall
	end

	.align 2
Tidehaven_ShellItems:
	.2byte ITEM_HEART_SCALE
	.2byte ITEM_SHOAL_SHELL
	.2byte ITEM_DEEP_SEA_SCALE
	.2byte ITEM_DEEP_SEA_TOOTH
	pokemartlistend

'''
MAPS=[(M1,s1),(M2,s2)]
# ---------------- rooms
TX={}
TX['PokemonCenter']=([O('NURSE',7,2,'TideCenter_Nurse',lid='LOCALID_TIDEHAVEN_NURSE'),O('SAILOR',4,4,'TideCenter_Sailor','FACE_LEFT'),O('WOMAN_2',10,6,'TideCenter_Woman','WANDER_AROUND'),O('TUBER_M',3,7,'TideCenter_Boy','LOOK_AROUND')],'''Tidehaven_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, TideCenter_OnTransition
	.byte 0

TideCenter_OnTransition:
	setrespawn HEAL_LOCATION_TIDEHAVEN
	end

TideCenter_Nurse::
	setvar VAR_0x800B, LOCALID_TIDEHAVEN_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

'''+talk('TideCenter_Sailor','I get seasick. My POKéMON do not.\\n','I am here for me.$')+talk('TideCenter_Woman','Did you walk through the woods?\\n','The beach side has the best shells.$')+talk('TideCenter_Boy',"My SHELLOS is pink. My sister's\\n",'is blue. Mine is better.$'))
TX['Mart']=([O('MART_EMPLOYEE',1,3,'TideMart_Clerk','FACE_RIGHT'),O('FISHERMAN',5,5,'TideMart_Fisher','WANDER_AROUND'),O('GIRL_3',9,4,'TideMart_Girl')],'''Tidehaven_Mart_MapScripts::
	.byte 0

TideMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart TideMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
TideMart_Items:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

'''+talk('TideMart_Fisher','NET BALLS are great for WATER\\n','and BUG types. Trust a fisherman.$')+talk('TideMart_Girl','Mom sent me for salt.\\n','We live next to the SEA!$'))
TX['House1']=([O('EXPERT_F',6,4,'TideHouse1_Gran')],'Tidehaven_House1_MapScripts::\n\t.byte 0\n\n'+talk('TideHouse1_Gran','I\'ve watched that light from my\\n','window for sixty years.\\p','The nights are too dark without it.$'))
TX['House2']=([O('POKEFAN_M',4,4,'TideHouse2_Dad','FACE_RIGHT'),O('TWIN' if 0 else 'LITTLE_GIRL',7,4,'TideHouse2_Kid','WANDER_AROUND')],'''Tidehaven_House2_MapScripts::
	.byte 0

TideHouse2_Kid::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_CHESTO_BERRY_ROUTE_104, TideHouse2_KidAfter
	msgbox TideHouse2_Kid_Text, MSGBOX_DEFAULT
	giveitem ITEM_SHELL_BELL
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_CHESTO_BERRY_ROUTE_104
TideHouse2_KidAfter:
	msgbox TideHouse2_Kid_After, MSGBOX_DEFAULT
	release
	end

'''+T('TideHouse2_Kid_Text','I made this from shells!\\n','You can have it. I have eleven.$')+T('TideHouse2_Kid_After','It goes ding when you battle!$')+talk('TideHouse2_Dad','She fills the house with shells.\\n','I step on one every night.$'))
TX['House3']=([O('WOMAN_3',6,3,'TideHouse3_Woman','FACE_DOWN'),O('MAN_1',3,3,'TideHouse3_Man','FACE_RIGHT')],'Tidehaven_House3_MapScripts::\n\t.byte 0\n\n'+talk('TideHouse3_Woman','A trainer about your age came by.\\n','Asking everyone about their father.\\p','I hope they find him.$')+talk('TideHouse3_Man','The GYM LEADER lives on a boat.\\n','You have to wait for the wind.$'))
TX['House4']=([O('MAN_3',6,5,'TideHouse4_Man','FACE_LEFT'),O('BOY_2',2,3,'TideHouse4_Boy')],'Tidehaven_House4_MapScripts::\n\t.byte 0\n\n'+talk('TideHouse4_Man','Best house in town. The sea wakes\\n','me up and sings me to sleep.$')+talk('TideHouse4_Boy','I saw a huge shadow under the pier!\\n','Dad says it was a boat.\\p','Boats don\'t blink.$'))
TX['HarborOffice']=([O('MAN_1' if 0 else 'SAILOR',5,5,'TideHarbor_Master'),O('SCIENTIST_1',10,7,'TideHarbor_Engineer'),O('MAN_5' if 0 else 'BOY_1',18,8,'TideHarbor_Worker'),O('EXPERT_M',12,11,'TideHarbor_Builder')],'''Tidehaven_HarborOffice_MapScripts::
	.byte 0

TideHarbor_Master::
	lock
	faceplayer
	goto_if_eq VAR_TIDEHAVEN_BEACON, 4, TideHarbor_MasterAfter
	goto_if_eq VAR_TIDEHAVEN_BEACON, 3, TideHarbor_MasterThanks
	goto_if_eq VAR_TIDEHAVEN_BEACON, 2, TideHarbor_MasterFound
	goto_if_eq VAR_TIDEHAVEN_BEACON, 1, TideHarbor_MasterWait
	msgbox TideHarbor_Master_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TideHarbor_MasterNo
	setvar VAR_TIDEHAVEN_BEACON, 1
TideHarbor_MasterWait:
	msgbox TideHarbor_Master_Wait, MSGBOX_DEFAULT
	release
	end
TideHarbor_MasterNo:
	msgbox TideHarbor_Master_No, MSGBOX_DEFAULT
	release
	end
TideHarbor_MasterFound:
	msgbox TideHarbor_Master_Found, MSGBOX_DEFAULT
	release
	end
TideHarbor_MasterThanks:
	msgbox TideHarbor_Master_Thanks, MSGBOX_DEFAULT
	giveitem ITEM_DIVE_BALL, 5
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	addmoney 2000
	playse SE_SHOP
	setvar VAR_TIDEHAVEN_BEACON, 4
TideHarbor_MasterAfter:
	msgbox TideHarbor_Master_After, MSGBOX_DEFAULT
	release
	end

'''+T('TideHarbor_Master_Ask','I run this harbor, and it is stuck.\\p','The lighthouse went dark. Its new\\n','LENS fell off the supply boat.\\p','The tide must have carried it to the\\n','beach up north. Will you look?$')+T('TideHarbor_Master_Wait','Check the beach on ROUTE 103,\\n','close to the water.\\p','Then take the LENS to the keeper\\n','in the lighthouse.$')+T('TideHarbor_Master_No','I understand. The boats will wait.\\n','They are good at that now.$')+T('TideHarbor_Master_Found','You found it? In one piece?\\n','Quick, the keeper needs it!$')+T('TideHarbor_Master_Thanks','The light is on! Every captain in\\n','the harbor is cheering for you.\\p','This is from all of us.$')+T('TideHarbor_Master_After','The harbor is awake again,\\n','thanks to you.$')+talk('TideHarbor_Engineer','This hull is for speed. That one is\\n','for storms. I sleep in the third.$')+talk('TideHarbor_Worker','Funny thing. The old signal station\\n','up the coast hums at night.\\p','Nobody has worked there in years.$')+talk('TideHarbor_Builder','Measure twice, cut once.\\n','Or cut twice and build a raft.$'))
TX['Lighthouse']=([O('EXPERT_M',5,3,'TideLight_Keeper'),O('WINGULL',6,3,'TideLight_Bird')],'''Tidehaven_Lighthouse_MapScripts::
	.byte 0

TideLight_Keeper::
	lock
	faceplayer
	goto_if_ge VAR_TIDEHAVEN_BEACON, 3, TideLight_KeeperAfter
	goto_if_eq VAR_TIDEHAVEN_BEACON, 2, TideLight_KeeperFix
	msgbox TideLight_Keeper_Dark, MSGBOX_DEFAULT
	release
	end
TideLight_KeeperFix:
	msgbox TideLight_Keeper_Give, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_TRUCK_DOOR
	delay 40
	playse SE_PIN
	delay 40
	fadescreen FADE_FROM_BLACK
	setvar VAR_TIDEHAVEN_BEACON, 3
	msgbox TideLight_Keeper_Lit, MSGBOX_DEFAULT
	giveitem ITEM_MYSTIC_WATER
TideLight_KeeperAfter:
	msgbox TideLight_Keeper_After, MSGBOX_DEFAULT
	release
	end

TideLight_Bird::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_WINGULL, CRY_MODE_NORMAL
	msgbox Tidehaven_Wingull_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

'''+T('TideLight_Keeper_Dark','Forty years, never one dark night.\\n','Then the old LENS cracked.\\p','The new one is lost at sea. The\\n','HARBOR OFFICE is asking around.$')+T('TideLight_Keeper_Give','Is that… my LENS?! Hand it here!\\n','Mind the stairs. Wait right there!$')+T('TideLight_Keeper_Lit','She shines! Look at her shine!\\p','Take this. It washed up the same\\n','night the LENS broke.$')+T('TideLight_Keeper_After','Tell the HARBOR OFFICE they can\\n','sail tonight. Go on!$'))
for i,(n,m,lay,k,w,mus) in enumerate(IN):
    o,sc=TX[n];MAPS.append((mp('Tidehaven_'+n,'MAP_TIDEHAVEN_'+m,lay,mus,'MAPSEC_TIDEHAVEN','MAP_TYPE_INDOOR',None,o,[W(x,y,'MAP_TIDEHAVEN',i) for x,y in w]),sc))
q=[m for m,_ in MAPS if m['name']=='Tidehaven_PokemonCenter'][0];q['warp_events'].append(W(1,6,'MAP_TIDEHAVEN_POKEMON_CENTER_2F',0))
u=json.load(open(R+'data/maps/OldaleTown_PokemonCenter_2F/map.json'));u=json.loads(json.dumps(u).replace('OldaleTown','Tidehaven').replace('MAP_OLDALE_TOWN_POKEMON_CENTER_1F','MAP_TIDEHAVEN_POKEMON_CENTER').replace('MAP_OLDALE_TOWN','MAP_TIDEHAVEN').replace('LOCALID_OLDALE','LOCALID_TIDEHAVEN'));u['region_map_section']='MAPSEC_TIDEHAVEN'
MAPS.append((u,open(R+'data/maps/OldaleTown_PokemonCenter_2F/scripts.inc').read().replace('OldaleTown','Tidehaven')))
for m,sc in MAPS:
    n=m['name'];os.makedirs(R+'data/maps/'+n,exist_ok=True);json.dump(m,open(R+f'data/maps/{n}/map.json','w'),indent=2,ensure_ascii=False);open(R+f'data/maps/{n}/scripts.inc','w').write(sc)
f=R+'data/maps/map_groups.json';g=json.load(open(f));k=[k for k in g['group_order'] if 'NeonCity_Arena' in g[k]][0]
for m,_ in MAPS:
    if m['name'] not in g[k]:g[k].append(m['name'])
json.dump(g,open(f,'w'),indent=2)
f=R+'data/event_scripts.s';t=open(f).read()
for m,_ in MAPS:
    q=f'\t.include "data/maps/{m["name"]}/scripts.inc"\n'
    if q not in t:t=t.replace('\t.include "data/maps/NeonCity_Arena/scripts.inc"\n','\t.include "data/maps/NeonCity_Arena/scripts.inc"\n'+q)
open(f,'w').write(t)
f=R+'src/data/heal_locations.json';h=json.load(open(f));
if not any(x['id']=='HEAL_LOCATION_TIDEHAVEN' for x in h['heal_locations']):h['heal_locations'].append(dict(id='HEAL_LOCATION_TIDEHAVEN',map='MAP_TIDEHAVEN',x=27,y=17,respawn_map='MAP_TIDEHAVEN_POKEMON_CENTER',respawn_npc='LOCALID_TIDEHAVEN_NURSE',respawn_x=7,respawn_y=4));json.dump(h,open(f,'w'),indent=2)
# ---------------- the lakeside opens
f=R+'data/maps/EvermereLakeside/map.json';m=json.load(open(f));m['connections']=[c for c in m['connections'] if c['map']!='MAP_ROUTE103_COAST']+[dict(map='MAP_ROUTE103_COAST',offset=-8,direction='down')];json.dump(m,open(f,'w'),indent=2,ensure_ascii=False)
f=R+'data/maps/EvermereLakeside/scripts.inc';s=open(f).read()
s=re.sub(r'EvermereLakeside_SouthReady:.*?(?=EvermereLakeside_TextSouthReady:)','EvermereLakeside_SouthReady:\n\tsetvar VAR_TEMP_7, 1\n\treleaseall\n\tend\n',s,flags=re.S);s=re.sub(r'EvermereLakeside_TextSouthReady:\n.*?\$"\n','',s,flags=re.S);open(f,'w').write(s)
# ---------------- wild Pokemon
f=R+'src/data/wild_encounters.json';d=json.load(open(f))
for g in d['wild_encounter_groups']:
    if any(e.get('map')=='MAP_EVERMERE_LAKESIDE' for e in g['encounters']):
        q=next(e for e in g['encounters'] if e.get('map')=='MAP_EVERMERE_LAKESIDE');mm=lambda l:[dict(min_level=a,max_level=b,species='SPECIES_'+s) for s,a,b in l]
        water=[('WINGULL',13,16),('TENTACOOL',13,16),('DRIFTRAY',14,17),('MANTYKE',15,17),('WAILMER',17,19)];fish=[('MAGIKARP',5,10),('TENTACOOL',5,10),('MAGIKARP',12,16),('KRABBY',12,16),('HORSEA',13,16),('STARYU',20,25),('HORSEA',20,25),('CLAMPERL',20,25),('CARVANHA',25,30),('GYARADOS',28,32)]
        land=[('WINGULL',12,14),('SHELLOS',12,14),('SKITWREN',13,14),('GROWLITHE',13,14),('MAREEP',13,14),('BUIZEL',13,15),('THISTLOP',13,14),('WINGULL',14,15),('KRABBY',14,15),('PACHIRISU',14,15),('SANDYGAST',15,15),('EEVEE',15,15)]
        for mid,lab,ld in(('MAP_ROUTE103_COAST','gRoute103Coast',land),('MAP_TIDEHAVEN','gTidehaven',None)):
            e=dict(map=mid,base_label=lab)
            if ld:e['land_mons']=dict(encounter_rate=q['land_mons']['encounter_rate'],mons=mm(ld))
            e['water_mons']=dict(encounter_rate=q['water_mons']['encounter_rate'],mons=mm(water));e['fishing_mons']=dict(encounter_rate=q['fishing_mons']['encounter_rate'],mons=mm(fish))
            g['encounters']=[x for x in g['encounters'] if x.get('map')!=mid]+[e]
json.dump(d,open(f,'w'),indent=2,ensure_ascii=False)
# ---------------- can everybody stand where they stand, and can you walk there?
import numpy as np
for (m,_),f_,st in((MAPS[0],'Route103Coast',(26,0)),(MAPS[1],'Tidehaven',(21,0))):
    l=[x for x in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if x.get('name')==f_+'_Layout'][0];d=np.fromfile(R+f'data/layouts/{f_}/map.bin','<u2').reshape(l['height'],l['width']);ok=((d>>10&3)==0)&(d>>12!=1);seen={st};q=[st];obs={(o['x'],o['y']) for o in m['object_events'] if 'WANDER' not in o['movement_type']}
    while q:
        x,y=q.pop()
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            c=(x+a,y+b)
            if 0<=c[0]<l['width'] and 0<=c[1]<l['height'] and ok[c[1],c[0]] and c not in seen and c not in obs:seen.add(c);q.append(c)
    near=lambda x,y:any((x+a,y+b) in seen for a,b in((1,0),(-1,0),(0,1),(0,-1)))
    print(f_,'edge reachable',[(x,l['height']-1) in seen for x in range(16,28)],'side',[c for c in seen if c[0] in(0,l['width']-1)][:5]);A={(e['x'],e['y']) for e in m['warp_events']}
    for o in m['object_events']:
        if not ok[o['y'],o['x']] or not near(o['x'],o['y']) or (o['x'],o['y']-1) in A:print('  BAD',o['graphics_id'],o['x'],o['y'],ok[o['y'],o['x']])
    for w in m['warp_events']:
        if (w['x'],w['y']+1) not in seen:print('  DOOR',w)
        print('   door',w['x'],w['y'],'col',int(d[w['y'],w['x']])>>10&3,end=';')
    for b in m['bg_events']:
        if not((b['x'],b['y']+1) in seen or near(b['x'],b['y'])) or (b['type']=='hidden_item' and (b['x'],b['y']) not in seen):print('  SIGN',b['x'],b['y'],b['type'])
    print()
