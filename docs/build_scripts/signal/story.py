"""Signal Platform: map, people, story and the calls of the Nexus Device"""
import sys,json,re,os;sys.path[:0]=['/home/claude/w']
from coast_helpers import *
SW=json.load(open('/home/claude/w/signal/swaps.json'))
# ---------------- slots
fl=['MISSION_PLATFORM_ACTIVE','MISSION_PLATFORM_DONE','MISSION_RECORDING_ACTIVE','MISSION_RECORDING_DONE','SIGNAL_BUOY_1','SIGNAL_BUOY_2','SIGNAL_BUOY_3','SIGNAL_ASTRORAY','ITEM_SIGNAL_PLATFORM_1','ITEM_SIGNAL_PLATFORM_2','CALL_HARBOR','CALL_MOM_ROAD','CALL_PROFESSOR_NEON','CALL_COSMIC','CALL_FRIEND','CALL_MOM_BADGE']
note={'SIGNAL_ASTRORAY':'the lost Astroray is gone from the platform','CALL_HARBOR':'the harbor master called about the platform'}
for i,n in enumerate(fl):
    k='0x%X'%(0x264+i);ed('include/constants/flags.h',(f'#define FLAG_UNUSED_{k}  {k} // Unused Flag',f'#define FLAG_{n}  {k} // '+note.get(n,'Signal Platform' if i<10 else 'Nexus call heard')))
ed('include/constants/vars.h',('#define VAR_UNUSED_0x40A8                                0x40A8 // Unused Var','#define VAR_SIGNAL_STATE                                 0x40A8 // Signal Platform: 0 not asked, 1 asked, 2 met the crew, 3 Astroray calmed, 4 power back, 5 told the engineer, 6 told the professor'))
j=json.load(open(R+'src/data/region_map/region_map_sections.json'))
if not any(x['id']=='MAPSEC_SIGNAL_PLATFORM' for x in j['map_sections']):j['map_sections'].append(dict(id='MAPSEC_SIGNAL_PLATFORM',name='SIGNAL PLATFORM',x=12,y=14,width=1,height=1));open(R+'src/data/region_map/region_map_sections.json','w').write(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
ed('include/constants/opponents.h',('#define TRAINER_DRESCO_JETT           858','#define TRAINER_SIGNAL_CORA           TRAINER_BETH\n#define TRAINER_SIGNAL_REEF           TRAINER_DARRIN\n#define TRAINER_DRESCO_JETT           858'))
def tr(name,cl,g,L,iv=10):return f'Name: {name}\nClass: {cl}\nPic: {cl}\nGender: {g}\nMusic: Swimmer\nDouble Battle: No\nAI: Check Bad Move / Try To Faint\n'+''.join(f'\n{sp}\nLevel: {lv}\nIVs: '+' / '.join(f'{iv} {q}' for q in('HP','Atk','Def','SpA','SpD','Spe'))+'\n' for sp,lv in L)
f=R+'src/data/trainers.party';s=open(f).read()
for k,v in dict(BETH=tr('CORA','Swimmer F','Female',[('Luvdisc',21),('Driftray',22)]),DARRIN=tr('REEF','Swimmer M','Male',[('Chinchou',21),('Tentacool',21),('Pelipper',22)])).items():
    s,c=re.subn(r'(=== TRAINER_'+k+r' ===\n).*?(?=\n=== )',lambda m:m[1]+v,s,count=1,flags=re.S);assert c==1,k
open(f,'w').write(s)
# ---------------- the map
BAL=lambda x,y,i,f:O('ITEM_BALL',x,y,'Common_EventScript_FindItem',rx=0,ry=0,flag=f,tid=i)
ob=[O('VAR_0',18,28,'SignalPlatform_Friend',flag='FLAG_TEMP_12',lid='LOCALID_SIGNAL_FRIEND'),
 O('SAILOR',21,27,'SignalPlatform_Sailor','LOOK_AROUND',flag='FLAG_TEMP_13'),O('SCIENTIST_1',25,26,'SignalPlatform_Tech','FACE_UP',flag='FLAG_TEMP_13'),O('MAN_3',27,30,'SignalPlatform_Worker','FACE_UP',flag='FLAG_TEMP_13'),
 O('SPECIES(ASTRORAY)',19,25,'SignalPlatform_Astroray','FACE_DOWN',flag='FLAG_TEMP_14',lid='LOCALID_SIGNAL_ASTRORAY'),
 O('SWIMMER_F_WATER',22,10,'SignalPlatform_Cora','LOOK_AROUND',tr=3,el=1),O('SWIMMER_M_WATER',34,33,'SignalPlatform_Reef','LOOK_AROUND',tr=3,el=1),
 BAL(34,17,'ITEM_BIG_PEARL','FLAG_ITEM_SIGNAL_PLATFORM_1'),BAL(5,35,'ITEM_DAWN_STONE','FLAG_ITEM_SIGNAL_PLATFORM_2')]
bg=[S(11,18,'SignalPlatform_Buoy1'),S(33,24,'SignalPlatform_Buoy2'),S(20,39,'SignalPlatform_Buoy3'),S(19,24,'SignalPlatform_Console'),S(20,24,'SignalPlatform_Console'),S(17,25,'SignalPlatform_HutDoor'),S(24,24,'SignalPlatform_HouseDoor'),S(25,24,'SignalPlatform_HouseDoor'),
 S(27,29,'SignalPlatform_Generator'),S(28,29,'SignalPlatform_Generator'),S(16,29,'SignalPlatform_Crates'),S(7,16,'SignalPlatform_Wreck'),S(6,16,'SignalPlatform_Wreck'),S(8,16,'SignalPlatform_Wreck'),S(33,40,'SignalPlatform_Stone'),S(34,40,'SignalPlatform_Stone'),HI(38,18,'ITEM_STARDUST','FLAG_HIDDEN_ITEM_ROUTE_106_STARDUST')]
co=[dict(type='trigger',x=x,y=30,elevation=3,var='VAR_SIGNAL_STATE',var_value='1',script='SignalPlatform_Arrive') for x in(17,18)]
M=mp('SignalPlatform','MAP_SIGNAL_PLATFORM','LAYOUT_SIGNAL_PLATFORM','MUS_ROUTE119','MAPSEC_SIGNAL_PLATFORM','MAP_TYPE_OCEAN_ROUTE',[dict(map='MAP_TIDEHAVEN',offset=-12,direction='up')],ob,[],bg,co,show=True)
def lit(cells):return ''.join(f'\tsetmetatile {x}, {y}, {i}, {"TRUE" if c else "FALSE"}\n' for x,y,i,c in SW if (x,y) in cells)
B={1:(11,17),2:(33,23),3:(20,38)};CON=[(x,y) for x,y,_,_ in SW if (x,y) not in B.values()]
s='''@ An old radar station off Tidehaven. VAR_SIGNAL_STATE is described in constants/vars.h.
SignalPlatform_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SignalPlatform_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, SignalPlatform_OnLoad
	.byte 0

SignalPlatform_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	setflag FLAG_TEMP_13
	setflag FLAG_TEMP_14
	call_if_eq VAR_SIGNAL_STATE, 1, SignalPlatform_CrewHere
	call_if_eq VAR_SIGNAL_STATE, 2, SignalPlatform_CrewHere
	call_if_eq VAR_SIGNAL_STATE, 3, SignalPlatform_CrewHere
	call_if_eq VAR_SIGNAL_STATE, 1, SignalPlatform_AstrorayHere
	call_if_eq VAR_SIGNAL_STATE, 2, SignalPlatform_AstrorayHere
	call_if_lt VAR_SIGNAL_STATE, 4, SignalPlatform_Fog
	end

SignalPlatform_Fog:
	setweather WEATHER_FOG_HORIZONTAL
	return

SignalPlatform_CrewHere:
	clearflag FLAG_TEMP_12
	clearflag FLAG_TEMP_13
	return

SignalPlatform_AstrorayHere:
	clearflag FLAG_TEMP_14
	return

SignalPlatform_OnLoad:
	call_if_set FLAG_SIGNAL_BUOY_1, SignalPlatform_Lit1
	call_if_set FLAG_SIGNAL_BUOY_2, SignalPlatform_Lit2
	call_if_set FLAG_SIGNAL_BUOY_3, SignalPlatform_Lit3
	call_if_ge VAR_SIGNAL_STATE, 4, SignalPlatform_ConsoleOn
	end

'''
for n,c in B.items():s+=f'SignalPlatform_Lit{n}:\n{lit([c])}\treturn\n\n'
s+=f'SignalPlatform_ConsoleOn:\n{lit(CON)}\treturn\n\n'
for n in B:
    s+=f'''SignalPlatform_Buoy{n}::
	lockall
	goto_if_set FLAG_SIGNAL_BUOY_{n}, SignalPlatform_BuoyBurning
	goto_if_eq VAR_SIGNAL_STATE, 0, SignalPlatform_BuoyDead
	msgbox SignalPlatform_Buoy_Fix, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	delay 25
	playse SE_SWITCH
	call SignalPlatform_Lit{n}
	special DrawWholeMapView
	setflag FLAG_SIGNAL_BUOY_{n}
	delay 25
	goto SignalPlatform_BuoyCount

'''
s+='''SignalPlatform_BuoyCount:
	setvar VAR_TEMP_1, 3
	call_if_set FLAG_SIGNAL_BUOY_1, SignalPlatform_CountDown
	call_if_set FLAG_SIGNAL_BUOY_2, SignalPlatform_CountDown
	call_if_set FLAG_SIGNAL_BUOY_3, SignalPlatform_CountDown
	goto_if_eq VAR_TEMP_1, 0, SignalPlatform_BuoyAll
	buffernumberstring STR_VAR_1, VAR_TEMP_1
	msgbox SignalPlatform_Buoy_Left, MSGBOX_DEFAULT
	releaseall
	end
SignalPlatform_BuoyAll:
	playfanfare MUS_OBTAIN_ITEM
	message SignalPlatform_Buoy_All
	waitfanfare
	waitbuttonpress
	releaseall
	end
SignalPlatform_CountDown:
	subvar VAR_TEMP_1, 1
	return
SignalPlatform_BuoyBurning:
	msgbox SignalPlatform_Buoy_Burning, MSGBOX_DEFAULT
	releaseall
	end
SignalPlatform_BuoyDead:
	msgbox SignalPlatform_Buoy_Dead, MSGBOX_DEFAULT
	releaseall
	end

'''
s+=T('SignalPlatform_Buoy_Fix','The lamp is dead. One cable hangs\\n','loose.\\p','{PLAYER} pushed it back in.$')+T('SignalPlatform_Buoy_Left','The buoy glows blue through the fog!\\p','Buoys still dark: {STR_VAR_1}$')+T('SignalPlatform_Buoy_All','All three buoys are burning!\\n','The platform has power again!$')+T('SignalPlatform_Buoy_Burning','Blue light, steady and calm.$')+T('SignalPlatform_Buoy_Dead','A marker buoy. The lamp is dark.$')
# ---- arriving
s+='''SignalPlatform_Arrive::
	lockall
	playse SE_PIN
	applymovement LOCALID_SIGNAL_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	delay 20
	call Friend_FaceHappy
	msgbox SignalPlatform_Arrive_1, MSGBOX_DEFAULT
	call Friend_Face
	msgbox SignalPlatform_Arrive_2, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_SIGNAL_FRIEND, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	waitse
	playmoncry SPECIES_ASTRORAY, CRY_MODE_NORMAL
	delay 30
	waitmoncry
	applymovement LOCALID_SIGNAL_FRIEND, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	call Friend_FaceSet
	msgbox SignalPlatform_Arrive_3, MSGBOX_DEFAULT
	setvar VAR_SIGNAL_STATE, 2
	call SignalPlatform_CheckPower
	goto_if_eq VAR_RESULT, TRUE, SignalPlatform_ArriveLit
	msgbox SignalPlatform_Arrive_Dark, MSGBOX_DEFAULT
	releaseall
	end
SignalPlatform_ArriveLit:
	msgbox SignalPlatform_Arrive_Lit, MSGBOX_DEFAULT
	releaseall
	end

@ VAR_RESULT: do all three buoys burn?
SignalPlatform_CheckPower:
	setvar VAR_RESULT, FALSE
	goto_if_unset FLAG_SIGNAL_BUOY_1, Common_EventScript_NopReturn
	goto_if_unset FLAG_SIGNAL_BUOY_2, Common_EventScript_NopReturn
	goto_if_unset FLAG_SIGNAL_BUOY_3, Common_EventScript_NopReturn
	setvar VAR_RESULT, TRUE
	return

'''+T('SignalPlatform_Arrive_1','{PLAYER}! I knew that was you out\\n','there in the fog!$')+T('SignalPlatform_Arrive_2','The crew came to fix this station,\\n','so I asked for a ride.\\p','My dad worked here once. His name\\n','is on the wall of that cabin.\\p','Then the lights went out, and no\\n','boat can find us.$')+T('SignalPlatform_Arrive_3','And that one sits on the console and\\n','lets nobody near it. I think it is\\l','just as lost as we are.$')+T('SignalPlatform_Arrive_Dark','The power comes in through three\\n','buoys around the platform.\\p','You have a board. Can you light\\n','them?$')+T('SignalPlatform_Arrive_Lit','But the buoys are burning again!\\n','Was that you?\\p','Then try the console. Be gentle.$')
s+='''SignalPlatform_Friend::
	lock
	faceplayer
	goto_if_ge VAR_SIGNAL_STATE, 4, SignalPlatform_FriendAfter
	call SignalPlatform_CheckPower
	goto_if_eq VAR_RESULT, TRUE, SignalPlatform_FriendLit
	call Friend_Face
	msgbox SignalPlatform_Arrive_Dark, MSGBOX_DEFAULT
	release
	end
SignalPlatform_FriendLit:
	call Friend_Face
	msgbox SignalPlatform_Friend_Lit, MSGBOX_DEFAULT
	release
	end
SignalPlatform_FriendAfter:
	call Friend_FaceHappy
	msgbox SignalPlatform_Friend_After, MSGBOX_DEFAULT
	release
	end

'''+T('SignalPlatform_Friend_Lit','We have power! Now somebody has to\\n','talk to that POKéMON.$')+T('SignalPlatform_Friend_After','I keep playing it in my head.\\n','He sounded fine. Tired, but fine.\\p','Go on ahead. I will ride back with\\n','the crew.$')
for n,a,b_ in(('Sailor',('My boat is tied up on the far side.\\n','Without the buoys I would hit a rock\\l','before I could say “rock”.$',),('Clear sky, blue lights! We cast off\\n','as soon as I find my hat.$',)),('Tech',('This antenna used to talk to every\\n','town on the coast.\\p','It has been silent for years. So who\\n','keeps calling it at night?$',),('Look at her turn! I only read about\\n','this in old books.$',)),('Worker',('Good news: the generator works.\\n','Bad news: it is out of fuel.$',),('Power from the buoys. Clever, those\\n','old builders.$',))):
    s+=f'''SignalPlatform_{n}::
	lock
	faceplayer
	goto_if_ge VAR_SIGNAL_STATE, 4, SignalPlatform_{n}After
	msgbox SignalPlatform_{n}_Text, MSGBOX_DEFAULT
	release
	end
SignalPlatform_{n}After:
	msgbox SignalPlatform_{n}_After, MSGBOX_DEFAULT
	release
	end

'''+T(f'SignalPlatform_{n}_Text',*a)+T(f'SignalPlatform_{n}_After',*b_)
# ---- the lost one, and what the console remembers
s+='''SignalPlatform_Astroray::
	lockall
	call SignalPlatform_CheckPower
	goto_if_eq VAR_RESULT, FALSE, SignalPlatform_AstrorayAfraid
	msgbox SignalPlatform_Astroray_Text, MSGBOX_DEFAULT
	waitse
	playmoncry SPECIES_ASTRORAY, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_ASTRORAY, 24, ITEM_NONE
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, SignalPlatform_AstrorayStays
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, SignalPlatform_AstrorayStays
	setflag FLAG_SIGNAL_ASTRORAY
	setvar VAR_SIGNAL_STATE, 3
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, SignalPlatform_AstrorayCaught
	removeobject LOCALID_SIGNAL_ASTRORAY
	msgbox SignalPlatform_Astroray_Left, MSGBOX_DEFAULT
	goto SignalPlatform_Recording
SignalPlatform_AstrorayCaught:
	removeobject LOCALID_SIGNAL_ASTRORAY
	goto SignalPlatform_Recording
SignalPlatform_AstrorayStays:
	releaseall
	end
SignalPlatform_AstrorayAfraid:
	waitse
	playmoncry SPECIES_ASTRORAY, CRY_MODE_NORMAL
	msgbox SignalPlatform_Astroray_Afraid, MSGBOX_DEFAULT
	waitmoncry
	releaseall
	end

'''+T('SignalPlatform_Astroray_Afraid','ASTRORAY: …Rrrooo.\\p','It is staring at the dark buoys.\\n','It will not leave the console.$')+T('SignalPlatform_Astroray_Text','The blue light wakes it up.\\n','It turns around, startled!$')+T('SignalPlatform_Astroray_Left','ASTRORAY looked at the lights on the\\n','water, and glided away after them.$')
s+='''SignalPlatform_Console::
	lockall
	goto_if_ge VAR_SIGNAL_STATE, 4, SignalPlatform_ConsoleAfter
	goto_if_eq VAR_SIGNAL_STATE, 3, SignalPlatform_Recording
	msgbox SignalPlatform_Console_Dark, MSGBOX_DEFAULT
	releaseall
	end
SignalPlatform_ConsoleAfter:
	msgbox SignalPlatform_Console_After, MSGBOX_DEFAULT
	releaseall
	end

SignalPlatform_Recording:
	closemessage
	fadescreen FADE_TO_BLACK
	getplayerxy VAR_TEMP_2, VAR_TEMP_3
	setvar VAR_TEMP_4, 20
	call_if_eq VAR_TEMP_2, 20, SignalPlatform_FriendOtherSide
	setobjectxy LOCALID_SIGNAL_FRIEND, VAR_TEMP_4, 25
	turnobject LOCALID_SIGNAL_FRIEND, DIR_NORTH
	call SignalPlatform_ConsoleOn
	special DrawWholeMapView
	delay 30
	playse SE_PC_ON
	delay 30
	fadescreen FADE_FROM_BLACK
	call Friend_FaceHappy
	msgbox SignalPlatform_Rec_Try, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_CLICK
	delay 20
	setvar VAR_SIGNAL_STATE, 4
	setweather WEATHER_SUNNY
	doweather
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, SignalPlatform_CameraUp
	waitmovement LOCALID_CAMERA
	playse SE_M_CHARGE
	delay 110
	applymovement LOCALID_CAMERA, SignalPlatform_CameraDown
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	delay 20
	msgbox SignalPlatform_Rec_Found, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 1
	delay 30
	playse SE_POKENAV_ON
	msgbox SignalPlatform_Rec_Voice1, MSGBOX_DEFAULT
	call Friend_FaceSad
	msgbox SignalPlatform_Rec_Friend1, MSGBOX_DEFAULT
	hidemugshot
	msgbox SignalPlatform_Rec_Voice2, MSGBOX_DEFAULT
	closemessage
	playse SE_POKENAV_OFF
	delay 60
	fadeinbgm 1
	call Friend_FaceSad
	msgbox SignalPlatform_Rec_Friend2, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox SignalPlatform_Rec_Friend3, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	delay 20
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox SignalPlatform_Rec_Prof, MSGBOX_DEFAULT
	call Nexus_HangUp
	call Friend_FaceHappy
	msgbox SignalPlatform_Rec_Friend4, MSGBOX_DEFAULT
	hidemugshot
	releaseall
	end
SignalPlatform_FriendOtherSide:
	setvar VAR_TEMP_4, 21
	return

SignalPlatform_CameraUp:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	walk_right
	step_end

SignalPlatform_CameraDown:
	walk_left
	walk_left
	walk_left
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

'''
s+=T('SignalPlatform_Console_Dark','An old control desk. The screen is\\n','black.$')+T('SignalPlatform_Console_After','CHANNEL 1: HARBOR. Clear.\\n','CHANNEL 2: UNKNOWN. Listening…$')
s+=T('SignalPlatform_Rec_Try','It worked! The console has power!\\n','Let me try the big switch.$')+T('SignalPlatform_Rec_Found','The fog is lifting!\\p','The console found one saved\\n','recording.$')+T('SignalPlatform_Rec_Voice1','RECORDING: Is this on? Good.\\p','Day forty-one. The relays along the\\n','coast are not broken.\\p','They are answering somebody.\\n','And it is not one of us.$')+T('SignalPlatform_Rec_Friend1','…That is my dad.$')+T('SignalPlatform_Rec_Voice2','RECORDING: The strongest echo comes\\n','from inland, up the river.\\p','I am going to look. If my kid ever\\n','hears this: I am okay.\\p','And finish your vegetables.$')+T('SignalPlatform_Rec_Friend2','He is alright. He is really out\\n','there.$')+T('SignalPlatform_Rec_Friend3','Up the river. That is a place.\\n','That is somewhere I can go!$')+T('SignalPlatform_Rec_Prof','PROFESSOR: {PLAYER}! My screens just\\n','lit up. What did you switch on?\\p','A second signal rides on that old\\n','antenna. I have seen it before.\\p','At the lake, the day the fracture\\n','opened.\\p','Bring me the recording at NEBULANE\\n','HQ. Take your time. Get everyone\\l','home first.$')+T('SignalPlatform_Rec_Friend4','Tell the HARBOR OFFICE we are safe,\\n','okay? The crew takes me back.\\p','And {PLAYER}… thank you.$')
s+=sign('SignalPlatform_HutDoor','Names are scratched into the frame.\\n','One of them is your friend\'s last\\l','name.$')+sign('SignalPlatform_HouseDoor','ANTENNA CONTROL\\n','It is locked, and quite rusty.$')+sign('SignalPlatform_Generator','The tank is bone dry.$')+sign('SignalPlatform_Crates','Canned berries, best before a very\\n','long time ago.$')+sign('SignalPlatform_Wreck','A fishing boat, stuck on the rocks\\n','for years.\\p','A KRABBY waves from the window.$')
s+='''SignalPlatform_Stone::
	lockall
	playse SE_M_CHARGE
	msgbox SignalPlatform_Stone_Text, MSGBOX_DEFAULT
	releaseall
	end

'''+T('SignalPlatform_Stone_Text','A stone, much older than the station.\\p','A ring is carved into it. It hums\\n','when you hold the NEXUS DEVICE near.$')
def tb(n,t,a,b,c):return f'SignalPlatform_{n}::\n\ttrainerbattle_single {t}, SignalPlatform_{n}_Hi, SignalPlatform_{n}_Lose\n\tmsgbox SignalPlatform_{n}_After, MSGBOX_AUTOCLOSE\n\tend\n\n'+T(f'SignalPlatform_{n}_Hi',*a)+T(f'SignalPlatform_{n}_Lose',*b)+T(f'SignalPlatform_{n}_After',*c)
s+=tb('Cora','TRAINER_SIGNAL_CORA',('Somebody out here with a dry shirt?\\n','Not for long!$',),('Glub.$',),('Blue lights mark the rocks. When\\n','they burn, I swim a lot faster.$',))
s+=tb('Reef','TRAINER_SIGNAL_REEF',('I swam out from the harbor for a\\n','little peace and quiet!$',),('Loud. That was loud.$',),('There is a stone over there that\\n','sings. I am not joking.$',))
save([(M,s)],'Tidehaven_Gym')
f=R+'data/maps/Tidehaven/map.json';m=json.load(open(f))
if not any(c['map']=='MAP_SIGNAL_PLATFORM' for c in m['connections']):m['connections'].append(dict(map='MAP_SIGNAL_PLATFORM',offset=12,direction='down'));json.dump(m,open(f,'w'),indent=2,ensure_ascii=False)
# ---------------- wild Pokemon
f=R+'src/data/wild_encounters.json';d=json.load(open(f));mm=lambda l:[dict(min_level=a,max_level=b,species='SPECIES_'+q) for q,a,b in l]
for g in d['wild_encounter_groups']:
    if any(e.get('map')=='MAP_TIDEHAVEN' for e in g['encounters']):
        q=next(e for e in g['encounters'] if e.get('map')=='MAP_TIDEHAVEN');e=dict(map='MAP_SIGNAL_PLATFORM',base_label='gSignalPlatform',water_mons=dict(encounter_rate=6,mons=mm([('TENTACOOL',17,20),('DRIFTRAY',18,20),('CHINCHOU',18,21),('PELIPPER',20,22),('LANTURN',23,24)])),fishing_mons=dict(encounter_rate=q['fishing_mons']['encounter_rate'],mons=mm([(x['species'][8:],x['min_level']+3,x['max_level']+3) for x in q['fishing_mons']['mons']])))
        g['encounters']=[x for x in g['encounters'] if x.get('map')!='MAP_SIGNAL_PLATFORM']+[e]
json.dump(d,open(f,'w'),indent=2,ensure_ascii=False)
# ---------------- the harbor office
f=R+'data/maps/Tidehaven_HarborOffice/scripts.inc';t=open(f).read();i=t.index('TideHarbor_Engineer::');k=t.index('TideHarbor_Worker::')
t=t[:i]+'''@ The engineer sends the player out to the Signal Platform once the Tide Badge is won
TideHarbor_Engineer::
	lock
	faceplayer
	goto_if_ge VAR_SIGNAL_STATE, 5, TideHarbor_EngineerDone
	goto_if_eq VAR_SIGNAL_STATE, 4, TideHarbor_EngineerThanks
	goto_if_ge VAR_SIGNAL_STATE, 1, TideHarbor_EngineerWait
	goto_if_set FLAG_BADGE03_GET, TideHarbor_EngineerAsk
	msgbox TideHarbor_Engineer_Text, MSGBOX_DEFAULT
	release
	end
TideHarbor_EngineerAsk:
	msgbox TideHarbor_Engineer_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TideHarbor_EngineerNo
	goto_if_set FLAG_HOVERBOARD, TideHarbor_EngineerHasBoard
	msgbox TideHarbor_Engineer_Board, MSGBOX_DEFAULT
	giveitem ITEM_HOVERBOARD
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_HOVERBOARD
	msgbox TideHarbor_Engineer_HowTo, MSGBOX_DEFAULT
	goto TideHarbor_EngineerGo
TideHarbor_EngineerHasBoard:
	msgbox TideHarbor_Engineer_HasBoard, MSGBOX_DEFAULT
TideHarbor_EngineerGo:
	setvar VAR_SIGNAL_STATE, 1
	setvar VAR_FRIEND_STATE, 5
	setflag FLAG_CALL_HARBOR
	setflag FLAG_MISSION_PLATFORM_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 6
	playfanfare MUS_OBTAIN_ITEM
	message TideHarbor_Engineer_Mission
	waitfanfare
	waitbuttonpress
TideHarbor_EngineerWait:
	msgbox TideHarbor_Engineer_Wait, MSGBOX_DEFAULT
	release
	end
TideHarbor_EngineerNo:
	msgbox TideHarbor_Engineer_No, MSGBOX_DEFAULT
	release
	end
TideHarbor_EngineerThanks:
	msgbox TideHarbor_Engineer_Thanks, MSGBOX_DEFAULT
	giveitem ITEM_MAGNET
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	addmoney 4000
	playse SE_SHOP
	setvar VAR_SIGNAL_STATE, 5
	setflag FLAG_MISSION_PLATFORM_DONE
	setflag FLAG_MISSION_RECORDING_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 7
TideHarbor_EngineerDone:
	msgbox TideHarbor_Engineer_Done, MSGBOX_DEFAULT
	release
	end

'''+T('TideHarbor_Engineer_Text','This hull is for speed. That one is\\n','for storms. I sleep in the third.$')+T('TideHarbor_Engineer_Ask','You are the one with the TIDE BADGE!\\n','I need a trainer.\\p','I sent a crew to the old SIGNAL\\n','PLATFORM. Then the fog came in, and\\l','its lights went out.\\p','No boat gets past the rocks without\\n','them. Will you go and look?$')+T('TideHarbor_Engineer_No','I see. Come back if you change your\\n','mind. They have food for a few days.$')+T('TideHarbor_Engineer_Board','You need something that floats over\\n','the rocks. Wait here.\\p','We built this HOVERBOARD for our own\\n','people. Bring them back, and it is\\l','yours.$')+T('TideHarbor_Engineer_HowTo','Stand at the water and press A.\\n','It holds you up. Usually.$')+T('TideHarbor_Engineer_HasBoard','And you have a HOVERBOARD already?\\n','You were made for this job.$')+T('TideHarbor_Engineer_Mission','New mission: THE SILENT PLATFORM$')+T('TideHarbor_Engineer_Wait','Ride straight south from the piers,\\n','out past the last rocks.\\p','Three buoys feed the platform. Get\\n','them burning again.$')+T('TideHarbor_Engineer_Thanks','The boat just came in. Everyone is\\n','safe, and laughing about it!\\p','Take this. It came off the old\\n','antenna. You have earned it.$')+T('TideHarbor_Engineer_Done','We can see your three blue lights\\n','from the pier every night now.$')+t[k:]
open(f,'w').write(t)
f=R+'data/maps/Tidehaven_HarborOffice/scripts.inc'
# ---------------- the professor
ed('data/maps/NebulaneBase_HQ/scripts.inc',('	goto_if_eq VAR_NEBULANE_HQ_STATE, 2, NebulaneHQ_GiveAgain\n	mugshot MUGSHOT_PROFESSOR\n','	goto_if_eq VAR_NEBULANE_HQ_STATE, 2, NebulaneHQ_GiveAgain\n	mugshot MUGSHOT_PROFESSOR\n	goto_if_eq VAR_SIGNAL_STATE, 5, NebulaneHQ_Recording\n	goto_if_eq VAR_SIGNAL_STATE, 6, NebulaneHQ_RecordingAfter\n'),
('NebulaneHQ_FractureFound:\n','''@ The recording from the Signal Platform
NebulaneHQ_Recording:
	msgbox NebulaneHQ_TextRec1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_POKENAV_ON
	delay 60
	playse SE_POKENAV_OFF
	delay 20
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox NebulaneHQ_TextRec2, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox NebulaneHQ_TextRec3, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextRec4, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	giveitem ITEM_RARE_CANDY, 2
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setvar VAR_SIGNAL_STATE, 6
	setflag FLAG_MISSION_RECORDING_DONE
	playfanfare MUS_LEVEL_UP
	message NebulaneHQ_TextRecDone
	waitfanfare
	waitbuttonpress
	release
	end
NebulaneHQ_RecordingAfter:
	msgbox NebulaneHQ_TextRecAfter, MSGBOX_DEFAULT
	release
	end
'''+T('NebulaneHQ_TextRec1','PROFESSOR: You brought it? Let me\\n','hear it.$')+T('NebulaneHQ_TextRec2','PROFESSOR: …I know that voice.\\p','He wrote to me, years ago. He said\\n','the old relays were listening.\\p','I told him it was only noise.$')+T('NebulaneHQ_TextRec3','{PLAYER}: Then we find him.$')+T('NebulaneHQ_TextRec4','PROFESSOR: We will. The echo leads up\\n','the river, but that road is closed\\l','for repairs right now.\\p','I will call you when it opens. Rest,\\n','train, see the world.\\p','Not everything is an emergency. Even\\n','up here I forget that sometimes.$')+T('NebulaneHQ_TextRecDone','Mission complete:\\n','A VOICE ON THE LINE$')+T('NebulaneHQ_TextRecAfter','PROFESSOR: I keep an ear on that\\n','signal. When the river road opens,\\l','you will be the first to know.$')+'NebulaneHQ_FractureFound:\n'))
# ---------------- missions
ed('src/nexus_mission_registry.inc',('''        .reward = COMPOUND_STRING("Rare items from HQ"),
    },
''','''        .reward = COMPOUND_STRING("Rare items from HQ"),
    },
    {
        .id = 6, .category = NX_MISSION_STORY,
        .acceptedFlag = FLAG_MISSION_PLATFORM_ACTIVE, .completedFlag = FLAG_MISSION_PLATFORM_DONE,
        .title = COMPOUND_STRING("THE SILENT PLATFORM"),
        .description = COMPOUND_STRING("A crew is stuck south of TIDEHAVEN."),
        .objective = COMPOUND_STRING("Light 3 buoys. Save the crew."),
        .reward = COMPOUND_STRING("The harbor's thanks"),
    },
    {
        .id = 7, .category = NX_MISSION_STORY,
        .acceptedFlag = FLAG_MISSION_RECORDING_ACTIVE, .completedFlag = FLAG_MISSION_RECORDING_DONE,
        .title = COMPOUND_STRING("A VOICE ON THE LINE"),
        .description = COMPOUND_STRING("A father left a message."),
        .objective = COMPOUND_STRING("Take it to the PROFESSOR at HQ."),
        .reward = COMPOUND_STRING("A direction"),
    },
'''))
# ---------------- calls
calls='''@ Calls on the Nexus Device. src/nexus_calls.c decides when one comes in.
Nexus_Ring::
	playse SE_POKENAV_CALL
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	message Nexus_Text_Ring
	waitmessage
	delay 30
	playse SE_POKENAV_CALL
	delay 50
	return

Nexus_HangUp::
	hidemugshot
	closemessage
	playse SE_POKENAV_HANG_UP
	delay 20
	return

Nexus_Text_Ring:
	.string "The NEXUS DEVICE is ringing!$"

'''
def call(n,flag,parts):
    b=f'NexusCall_{n}::\n\tlockall\n\tsetflag {flag}\n\tcall Nexus_Ring\n';t=''
    for k,(face,lines) in enumerate(parts):
        b+=('\t'+face+'\n' if face else '')+f'\tmsgbox NexusCall_{n}_{k}, MSGBOX_DEFAULT\n';t+=T(f'NexusCall_{n}_{k}',*lines)
    return b+'\tcall Nexus_HangUp\n\treleaseall\n\tend\n\n'+t
calls+=call('Harbor','FLAG_CALL_HARBOR',[('',('HARBOR OFFICE: Hello? Is this thing\\n','working?\\p','We have a problem, and you have a\\n','TIDE BADGE.\\p','Come to the HARBOR OFFICE in\\n','TIDEHAVEN and ask for our engineer.$'))])
calls+=call('MomRoad','FLAG_CALL_MOM_ROAD',[('mugshot MUGSHOT_MOM, MUGSHOT_HAPPY',('MOM: {PLAYER}! It really is you!\\n','This gadget is wonderful.\\p','So you are off to the sea? Pack a\\n','sweater. It gets windy there.$')),('mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY',('{PLAYER}: Yes, Mom.$',)),('mugshot MUGSHOT_MOM',('MOM: And stop by for dinner once in\\n','a while. Your bed is always made.$',))])
calls+=call('ProfNeon','FLAG_CALL_PROFESSOR_NEON',[('mugshot MUGSHOT_PROFESSOR_HOLOGRAM',('PROFESSOR: You landed in NEON CITY?\\n','Lucky you.\\p','Do not only look for trouble there.\\n','Look around. Eat something strange.\\p','And try the races. I never got past\\n','the first corner.$'))])
calls+=call('Cosmic','FLAG_CALL_COSMIC',[('',('HQ LAB: Six kinds of COSMIC FORMS!\\n','The whole lab is cheering!\\p','Come by the HQ when you can. We put\\n','something aside for you.$'))])
calls+=call('Friend','FLAG_CALL_FRIEND',[('call Friend_FaceHappy',('{PLAYER}! Guess who is calling!\\p','The harbor gave me one of these too.\\n','I pressed every button to find you.$')),('call Friend_Face',('I am camping by the river. The road\\n','up is still blocked, but the people\\l','here know my dad!\\p','He fixed their well and left without\\n','a word. Typical.$')),('call Friend_FaceSet',('Get stronger, okay? I want a real\\n','battle when we go up there.$',))])
calls+=call('MomBadge','FLAG_CALL_MOM_BADGE',[('mugshot MUGSHOT_MOM, MUGSHOT_SURPRISED',('MOM: You were on TV!\\p','A GYM badge in a city in SPACE!\\n','I called the whole street over.$')),('mugshot MUGSHOT_MOM, MUGSHOT_HAPPY',('MOM: They all say you look just like\\n','me. I say so too.$',))])
open(R+'data/scripts/nexus_calls.inc','w').write(calls)
f=R+'data/event_scripts.s';t=open(f).read();q='\t.include "data/scripts/nexus_calls.inc"\n'
if q not in t:i=t.index('\t.include "data/scripts/');t=t[:i]+q+t[i:];open(f,'w').write(t)
open(R+'include/nexus_calls.h','w').write('#ifndef GUARD_NEXUS_CALLS_H\n#define GUARD_NEXUS_CALLS_H\n\nbool32 TryStartNexusCall(void);\n\n#endif // GUARD_NEXUS_CALLS_H\n')
open(R+'src/nexus_calls.c','w').write('''#include "global.h"
#include "event_data.h"
#include "field_player_avatar.h"
#include "nexus_calls.h"
#include "overworld.h"
#include "script.h"
#include "constants/flags.h"
#include "constants/region_map_sections.h"
#include "constants/vars.h"

// People who call the player on the Nexus Device. Every call comes once, outdoors, on foot,
// and never right after another one. The scripts are in data/scripts/nexus_calls.inc.
#define STEPS_AFTER_LOADING 40
#define STEPS_BETWEEN_CALLS 250

struct NexusCall
{
    u16 flag;
    bool32 (*ready)(void);
    const u8 *script;
};

extern const u8 NexusCall_Harbor[];
extern const u8 NexusCall_MomRoad[];
extern const u8 NexusCall_ProfNeon[];
extern const u8 NexusCall_Cosmic[];
extern const u8 NexusCall_Friend[];
extern const u8 NexusCall_MomBadge[];

static EWRAM_DATA u16 sSteps = 0;
static EWRAM_DATA bool8 sCalled = FALSE;

static bool32 Ready_Harbor(void)
{
    return FlagGet(FLAG_BADGE03_GET) && VarGet(VAR_SIGNAL_STATE) == 0 && VarGet(VAR_FRIEND_STATE) != 2;
}

static bool32 Ready_MomRoad(void)
{
    return FlagGet(FLAG_CHAPTER1_COMPLETE) && gMapHeader.regionMapSectionId == MAPSEC_ROUTE_103;
}

static bool32 Ready_ProfNeon(void)
{
    return gMapHeader.regionMapSectionId == MAPSEC_NEON_CITY && VarGet(VAR_NEON_DELIVERY) == 0;
}

static bool32 Ready_Cosmic(void)
{
    return FlagGet(FLAG_MISSION_COSMIC_ACTIVE) && !FlagGet(FLAG_MISSION_COSMIC_DONE) && VarGet(VAR_COSMIC_RESEARCH) >= 6;
}

static bool32 Ready_Friend(void)
{
    return VarGet(VAR_SIGNAL_STATE) >= 6 && gMapHeader.regionMapSectionId != MAPSEC_NEBULANE_BASE;
}

static bool32 Ready_MomBadge(void)
{
    return FlagGet(FLAG_BADGE02_GET) && gMapHeader.regionMapSectionId != MAPSEC_LITTLEROOT_TOWN;
}

static const struct NexusCall sNexusCalls[] =
{
    {FLAG_CALL_HARBOR,         Ready_Harbor,   NexusCall_Harbor},
    {FLAG_CALL_FRIEND,         Ready_Friend,   NexusCall_Friend},
    {FLAG_CALL_COSMIC,         Ready_Cosmic,   NexusCall_Cosmic},
    {FLAG_CALL_PROFESSOR_NEON, Ready_ProfNeon, NexusCall_ProfNeon},
    {FLAG_CALL_MOM_ROAD,       Ready_MomRoad,  NexusCall_MomRoad},
    {FLAG_CALL_MOM_BADGE,      Ready_MomBadge, NexusCall_MomBadge},
};

// Once per step, after everything else that a step can start
bool32 TryStartNexusCall(void)
{
    u32 i;

    if (!FlagGet(FLAG_NEXUS_DEVICE) || !TestPlayerAvatarFlags(PLAYER_AVATAR_FLAG_ON_FOOT)
     || !IsMapTypeOutdoors(gMapHeader.mapType) || VarGet(VAR_NEON_DELIVERY) != 0)
        return FALSE;
    if (sSteps < STEPS_BETWEEN_CALLS)
        sSteps++;
    if (sSteps < (sCalled ? STEPS_BETWEEN_CALLS : STEPS_AFTER_LOADING))
        return FALSE;

    for (i = 0; i < ARRAY_COUNT(sNexusCalls); i++)
    {
        if (!FlagGet(sNexusCalls[i].flag) && sNexusCalls[i].ready())
        {
            sSteps = 0;
            sCalled = TRUE;
            ScriptContext_SetupScript(sNexusCalls[i].script);
            return TRUE;
        }
    }
    return FALSE;
}
''')
ed('src/field_control_avatar.c',('    if (OnStep_DexNavSearch())\n        return TRUE;\n    return FALSE;','    if (OnStep_DexNavSearch())\n        return TRUE;\n    if (TryStartNexusCall())\n        return TRUE;\n    return FALSE;'),('#include "overworld.h"\n','#include "nexus_calls.h"\n#include "overworld.h"\n'))
print('story ok')
# ---------------- a sea fog you can still see through, and boarding from the end of the piers
ed('src/field_weather_effect.c',('''            else
            {
                Weather_SetTargetBlendCoeffs(12, 8, 3);
                UpdateShadowColor(RGB_GRAY);
            }
''','''            else if (gMapHeader.regionMapSectionId == MAPSEC_SIGNAL_PLATFORM)
            {
                Weather_SetTargetBlendCoeffs(6, 10, 3); // the way between the rocks has to stay visible
                UpdateShadowColor(RGB_GRAY);
            }
            else
            {
                Weather_SetTargetBlendCoeffs(12, 8, 3);
                UpdateShadowColor(RGB_GRAY);
            }
'''))
s=open(R+'src/field_weather_effect.c').read()
if 'region_map_sections.h' not in s:s=s.replace('#include "constants/songs.h"\n','#include "constants/region_map_sections.h"\n#include "constants/songs.h"\n',1);open(R+'src/field_weather_effect.c','w').write(s)
import numpy as np
p=R+'data/tilesets/secondary/evermere_coast/metatile_attributes.bin';a=np.fromfile(p,'<u2')
for i in(940,941,945):a[i-512]=a[i-512]&0xF000|0x10
a.tofile(p);p=R+'data/layouts/Tidehaven/map.bin';d=np.fromfile(p,'<u2').reshape(-1,68)
for x,y in((24,46),(25,46),(26,46),(41,44),(42,44),(43,44)):d[y,x]=int(d[y,x])&1023|1<<12
d.tofile(p)
# ---------------- four more rows of sea below Tidehaven, so the piers are out of sight at the border
f=R+'data/layouts/layouts.json';j=json.load(open(f));l=next(x for x in j['layouts'] if x.get('id')=='LAYOUT_TIDEHAVEN')
if l['height']==52:
    p=R+'data/layouts/Tidehaven/map.bin';d=np.fromfile(p,'<u2').reshape(52,68);e=np.full((4,68),97|1<<12,'<u2')
    for x,y in((6,1),(17,2),(30,0),(38,2),(49,1),(61,2)):e[y,x]=94|1<<10|3<<12
    for x,y in((12,1),(55,1)):
        for k,i in enumerate((112,113,120,121)):e[y+k//2,x+k%2]=i|1<<10|3<<12
    np.concatenate([d,e]).astype('<u2').tofile(p);l['height']=56;json.dump(j,open(f,'w'),indent=2)
