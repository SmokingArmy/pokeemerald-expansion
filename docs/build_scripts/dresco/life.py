"""Dresco City: a Center and a Mart to walk into, people with something to do, the lunch run, street ball"""
import sys,json,re,os;sys.path[:0]=['/home/claude/w']
from coast_helpers import *
import numpy as np
fl=['MISSION_LUNCH_ACTIVE','MISSION_LUNCH_DONE','LUNCH_1','LUNCH_2','LUNCH_3']
for i,n in enumerate(fl):
    k='0x%X'%(0x28B+i);ed('include/constants/flags.h',(f'#define FLAG_UNUSED_{k}  {k} // Unused Flag',f'#define FLAG_{n}  {k} // Dresco lunch run'))
ed('include/constants/vars.h',('#define VAR_UNUSED_0x40B8                                0x40B8 // Unused Var','#define VAR_LUNCH_COUNT                                  0x40B8 // Dresco lunch run: sandwiches delivered'))
ed('include/constants/opponents.h',('#define TRAINER_DRESCO_JETT           858','#define TRAINER_DRESCO_ACE            TRAINER_WINSTON_1\n#define TRAINER_DRESCO_TREY           TRAINER_DARIAN_UNUSED\n#define TRAINER_DRESCO_JETT           858') if 0 else ('#define TRAINER_DRESCO_JETT           858','#define TRAINER_DRESCO_ACE            TRAINER_WINSTON_1\n#define TRAINER_DRESCO_TREY           TRAINER_HALEY_1\n#define TRAINER_DRESCO_JETT           858'))
def tr(name,cl,g,mu,L,iv=6):return f'Name: {name}\nClass: {cl}\nPic: '+('Running Triathlete M' if cl=='Triathlete' else cl)+f'\nGender: {g}\nMusic: {mu}\nDouble Battle: No\nAI: Check Bad Move / Try To Faint\n'+''.join(f'\n{sp}\nLevel: {lv}\nIVs: '+' / '.join(f'{iv} {q}' for q in('HP','Atk','Def','SpA','SpD','Spe'))+'\n' for sp,lv in L)
f=R+'src/data/trainers.party';s=open(f).read()
for k,v in dict(WINSTON_1=tr('ACE','Youngster','Male','Male',[('Machop',10),('Skitwren',10)]),HALEY_1=tr('TREY','Triathlete','Male','Male',[('Doduo',11)])).items():
    s,c=re.subn(r'(=== TRAINER_'+k+r' ===\n).*?(?=\n=== )',lambda m:m[1]+v,s,count=1,flags=re.S);assert c==1,k
open(f,'w').write(s)
# ---------------- doors
p=R+'data/layouts/DrescoCity/map.bin';d=np.fromfile(p,'<u2').reshape(76,64)
for x,y in((10,15),(30,27)):d[y,x]=int(d[y,x])&~0xC00
d[28,30]=int(d[28,30])&~0xC00
d.tofile(p)
# ---------------- the city
f=R+'data/maps/DrescoCity/map.json';m=json.load(open(f));m['bg_events']=[e for e in m['bg_events'] if e['script'] not in('NebulaneBase_Center','NebulaneBase_Mart')]
for w in(W(10,15,'MAP_DRESCO_CITY_POKEMON_CENTER',0),W(30,27,'MAP_DRESCO_CITY_MART',0)):
    if not any(x['dest_map']==w['dest_map'] for x in m['warp_events']):m['warp_events'].append(w)
new=[O('REPORTER_F',16,38,'DrescoCity_Reporter','FACE_RIGHT'),O('CAMERAMAN',17,38,'DrescoCity_Camera','FACE_LEFT'),
 O('RUNNING_TRIATHLETE_M',33,64,'DrescoCity_Runner','WALK_LEFT_AND_RIGHT',3,1),
 O('LITTLE_BOY',42,39,'DrescoCity_Kid','FACE_RIGHT'),O('SPECIES(SKITWREN)',43,39,'DrescoCity_Bird','LOOK_AROUND'),
 O('POKEFAN_F',14,61,'DrescoCity_CatLady','FACE_RIGHT'),O('SPECIES(GECURL)',15,61,'DrescoCity_Gecurl','LOOK_AROUND'),
 O('ARTIST',36,17,'DrescoCity_Artist','FACE_UP'),O('HIKER',18,9,'DrescoCity_RoadWorker','FACE_UP'),
 O('WOMAN_5',44,28,'DrescoCity_Office','WALK_LEFT_AND_RIGHT',3,1),O('MAN_4',24,61,'DrescoCity_Courier','WALK_LEFT_AND_RIGHT',2,1),O('EXPERT_M',18,64,'DrescoCity_BenchMan','FACE_DOWN')]
ns={o['script'] for o in new};m['object_events']=[o for o in m['object_events'] if o['script'] not in ns]+new
[o.update(x=12,y=39) for o in m['object_events'] if o['script']=='DrescoCity_Npc5']
json.dump(m,open(f,'w'),indent=2,ensure_ascii=False)
f=R+'data/maps/DrescoCity/scripts.inc';s=open(f).read()
def cut(n,nxt,new):
    global s
    if new in s:return
    i=s.index(n+'::');j=s.index(nxt+'::');s=s[:i]+new+s[j:]
tb=lambda n,t,a,b,c:f'DrescoCity_{n}::\n\ttrainerbattle_single {t}, DrescoCity_{n}_Hi, DrescoCity_{n}_Lose\n\tmsgbox DrescoCity_{n}_After, MSGBOX_AUTOCLOSE\n\tend\n\n'+T(f'DrescoCity_{n}_Hi',*a)+T(f'DrescoCity_{n}_Lose',*b)+T(f'DrescoCity_{n}_After',*c)
cut('DrescoCity_Npc2','DrescoCity_Npc3',tb('Npc2','TRAINER_DRESCO_ACE',('Next bucket wins! You want in?\\n','Then beat my team first!$',),('Air ball…$',),('Okay, you can play. But you are on\\n','his side.$',)))
cut('DrescoCity_Npc3','DrescoCity_Npc4',tb('Npc3','TRAINER_DRESCO_TREY',('He says “next bucket wins” every\\n','single time. I just want to run!$',),('Out of breath!$',),('Best court in DRESCO, and it is free.\\n','You cannot beat that.$',)))
def eat(n,k,hungry,thanks,plain):return f'''DrescoCity_{n}::
	lock
	faceplayer
	goto_if_unset FLAG_MISSION_LUNCH_ACTIVE, DrescoCity_{n}Plain
	goto_if_set FLAG_LUNCH_{k}, DrescoCity_{n}Plain
	msgbox DrescoCity_{n}_Lunch, MSGBOX_DEFAULT
	setflag FLAG_LUNCH_{k}
	addvar VAR_LUNCH_COUNT, 1
	playse SE_PIN
	msgbox DrescoCity_{n}_Thanks, MSGBOX_DEFAULT
	goto_if_ge VAR_LUNCH_COUNT, 3, DrescoCity_LunchAll
	release
	end
DrescoCity_{n}Plain:
	msgbox DrescoCity_Text{n}, MSGBOX_DEFAULT
	release
	end
'''+T(f'DrescoCity_{n}_Lunch',*hungry)+T(f'DrescoCity_{n}_Thanks',*thanks)+T(f'DrescoCity_Text{n}',*plain)
cut('DrescoCity_Npc4','DrescoCity_Npc5',eat('Npc4',1,('Is that my egg and cheese? Finally!$',),('Extra pickles! He never forgets.$',),('Nobody has opened that red door in\\n','years. So why is a light on upstairs?$')))
cut('DrescoCity_Npc6','DrescoCity_Npc7','''DrescoCity_Npc6::
	lock
	faceplayer
	goto_if_set FLAG_MISSION_LUNCH_DONE, DrescoCity_LunchShop
	goto_if_ge VAR_LUNCH_COUNT, 3, DrescoCity_LunchReward
	goto_if_set FLAG_MISSION_LUNCH_ACTIVE, DrescoCity_LunchWait
	msgbox DrescoCity_Lunch_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, DrescoCity_LunchNo
	setflag FLAG_MISSION_LUNCH_ACTIVE
	msgbox DrescoCity_Lunch_Yes, MSGBOX_DEFAULT
	release
	end
DrescoCity_LunchNo:
	msgbox DrescoCity_Lunch_No, MSGBOX_DEFAULT
	release
	end
DrescoCity_LunchWait:
	msgbox DrescoCity_Lunch_Wait, MSGBOX_DEFAULT
	release
	end
DrescoCity_LunchReward:
	msgbox DrescoCity_Lunch_Thanks, MSGBOX_DEFAULT
	giveitem ITEM_QUICK_CLAW
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	addmoney 1500
	playse SE_SHOP
	setflag FLAG_MISSION_LUNCH_DONE
	msgbox DrescoCity_Lunch_After, MSGBOX_DEFAULT
	release
	end
DrescoCity_LunchShop:
	message DrescoCity_Lunch_Shop
	waitmessage
	pokemart DrescoCity_LunchItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end
	.align 2
DrescoCity_LunchItems:
	.2byte ITEM_FRESH_WATER
	.2byte ITEM_LEMONADE
	.2byte ITEM_ORAN_BERRY
	.2byte ITEM_PECHA_BERRY
	.2byte ITEM_CHERI_BERRY
	pokemartlistend

DrescoCity_LunchAll:
	playfanfare MUS_OBTAIN_ITEM
	message DrescoCity_Lunch_All
	waitfanfare
	waitbuttonpress
	release
	end

'''+T('DrescoCity_Lunch_Ask','Best sandwich on the block! And the\\n','slowest delivery. My bike is broken.\\p','Three lunches are getting cold. You\\n','have fast legs. Help me out?$')+T('DrescoCity_Lunch_Yes','You are a lifesaver!\\p','One for the lady by the red door.\\n','One for the kid behind the court.\\p','And one for the fisherman down by\\n','the water. Go, go!$')+T('DrescoCity_Lunch_No','Then I hope they like it cold.$')+T('DrescoCity_Lunch_Wait','The red door, the court, and the\\n','waterfront. Do not eat them!$')+T('DrescoCity_Lunch_Thanks','All three? Still warm?!\\n','You are faster than my bike ever was.\\p','Here, my cousin swears by this.$')+T('DrescoCity_Lunch_After','Come by any time. For you I open the\\n','good fridge.$')+T('DrescoCity_Lunch_Shop','My favorite courier! Hungry?$')+T('DrescoCity_Lunch_All','All three lunches delivered!\\n','Go back to the sandwich man.$'))
cut('DrescoCity_Npc7','DrescoCity_Npc8',eat('Npc7',3,('Tuna? You brought a fisherman…tuna?$',),('Ha! Perfect. Best catch of the day.$',),('You can catch more than old boots\\n','out here. Sometimes.$')))
i=s.index('DrescoCity_Npc9::');j=s.index('DrescoCity_GymClosed::') if s.index('DrescoCity_GymClosed::')>i else len(s)
if 'DrescoCity_Npc9_Lunch' not in s:s=s[:i]+eat('Npc9',2,('Lunch! I was about to eat my\\n','basketball.$',),('Thank you! Mmf. Fank you.$',),('Watch the cars! They never stop for\\n','anybody.$'))+s[j:]
add=talk('DrescoCity_Reporter','We are live in front of the DRESCO\\n','GYM! And behind me…nothing happens.\\p','Yet! Stay with us!$')+talk('DrescoCity_Camera','Do not look into the lens.\\p','You looked.$')+talk('DrescoCity_Runner','One end of the water to the other!\\n','Forty times! Thirty-one to go!$')+talk('DrescoCity_Kid','We are playing copycat. I whistle,\\n','it whistles. It is winning.$')
add+=''.join(f'''DrescoCity_{n}::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_{sp}, CRY_MODE_NORMAL
	msgbox DrescoCity_{n}_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

'''+T(f'DrescoCity_{n}_Text',t) for n,sp,t in(('Bird','SKITWREN','SKITWREN: Tweet-tweeeet!$'),('Gecurl','GECURL','GECURL: Prrrl.$')))
add+=talk('DrescoCity_CatLady','She picks the way, I pay for the\\n','snacks. A fair deal.$')+talk('DrescoCity_Artist','Every window has its own light.\\n','I have painted two hundred so far.\\p','There are only nine thousand left.$')+talk('DrescoCity_RoadWorker','New pipes under the whole street.\\n','It will take a week.\\p','I said that last month, too.$')+talk('DrescoCity_Office','Coffee, meeting, coffee, meeting.\\n','I dream of tall grass.$')+talk('DrescoCity_Courier','Letters for ROUTE 102, letters for\\n','TIDEHAVEN… I do it all on foot.\\p','The GATE down the street is the\\n','fastest way out of town.$')+talk('DrescoCity_BenchMan','Sit down for a minute, kid.\\p','You hear that? Waves on one side,\\n','horns on the other. That is home.$')
if 'DrescoCity_Reporter::' not in s:s=s.rstrip('\n')+'\n\n'+add
open(f,'w').write(s)
# ---------------- Center, upstairs, Mart
f=R+'src/data/heal_locations.json';h=json.load(open(f))
if not any(x['id']=='HEAL_LOCATION_DRESCO_CITY' for x in h['heal_locations']):h['heal_locations'].append(dict(id='HEAL_LOCATION_DRESCO_CITY',map='MAP_DRESCO_CITY',x=10,y=16,respawn_map='MAP_DRESCO_CITY_POKEMON_CENTER',respawn_npc='LOCALID_DRESCO_CITY_NURSE',respawn_x=7,respawn_y=4));json.dump(h,open(f,'w'),indent=2)
pc=mp('DrescoCity_PokemonCenter','MAP_DRESCO_CITY_POKEMON_CENTER','LAYOUT_POKEMON_CENTER_1F','MUS_POKE_CENTER','MAPSEC_DRESCO_CITY','MAP_TYPE_INDOOR',None,[O('NURSE',7,2,'DrescoCenter_Nurse',lid='LOCALID_DRESCO_CITY_NURSE'),O('WOMAN_5',4,4,'DrescoCenter_Woman','FACE_LEFT'),O('POKEFAN_M',10,6,'DrescoCenter_Man','WANDER_AROUND'),O('CAMPER',3,7,'DrescoCenter_Boy','LOOK_AROUND')],[W(7,8,'MAP_DRESCO_CITY',3),W(6,8,'MAP_DRESCO_CITY',3),W(1,6,'MAP_DRESCO_CITY_POKEMON_CENTER_2F',0)])
ps='''DrescoCity_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, DrescoCenter_OnTransition
	.byte 0

DrescoCenter_OnTransition:
	setrespawn HEAL_LOCATION_DRESCO_CITY
	end

DrescoCenter_Nurse::
	setvar VAR_0x800B, LOCALID_DRESCO_CITY_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

'''+talk('DrescoCenter_Woman','The only quiet room in the city.\\n','I come here for lunch.$')+talk('DrescoCenter_Man','The GYM LEADER likes STEEL. My bugs\\n','bounced right off.$')+talk('DrescoCenter_Boy','I took the wrong train and ended up\\n','here. Best mistake ever!$')
u=json.load(open(R+'data/maps/OldaleTown_PokemonCenter_2F/map.json'));u=json.loads(json.dumps(u).replace('OldaleTown','DrescoCity').replace('MAP_OLDALE_TOWN_POKEMON_CENTER_1F','MAP_DRESCO_CITY_POKEMON_CENTER').replace('MAP_OLDALE_TOWN','MAP_DRESCO_CITY').replace('MAPSEC_OLDALE_TOWN','MAPSEC_DRESCO_CITY').replace('OLDALE_TOWN','DRESCO_CITY'))
t2=json.load(open(R+'data/maps/Tidehaven_PokemonCenter_2F/map.json'));u['warp_events'][0]['dest_warp_id']=t2['warp_events'][0]['dest_warp_id']
us=open(R+'data/maps/OldaleTown_PokemonCenter_2F/scripts.inc').read().replace('OldaleTown','DrescoCity')
mt=mp('DrescoCity_Mart','MAP_DRESCO_CITY_MART','LAYOUT_MART','MUS_POKE_MART','MAPSEC_DRESCO_CITY','MAP_TYPE_INDOOR',None,[O('MART_EMPLOYEE',1,3,'DrescoMart_Clerk','FACE_RIGHT'),O('WOMAN_2',5,5,'DrescoMart_Woman','WANDER_AROUND'),O('BOY_2',9,4,'DrescoMart_Boy')],[W(3,7,'MAP_DRESCO_CITY',4),W(4,7,'MAP_DRESCO_CITY',4)])
ms='''DrescoCity_Mart_MapScripts::
	.byte 0

DrescoMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	goto_if_set FLAG_BADGE01_GET, DrescoMart_Big
	pokemart DrescoMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end
DrescoMart_Big:
	pokemart DrescoMart_ItemsBadge
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
DrescoMart_Items:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

	.align 2
DrescoMart_ItemsBadge:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_QUICK_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REVIVE
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

'''+talk('DrescoMart_Woman','City prices! …Oh. It is the same as\\n','everywhere. Never mind.$')+talk('DrescoMart_Boy','After you beat the GYM they sell more\\n','things. My brother told me.$')
save([(pc,ps),(u,us),(mt,ms)],'DrescoCity_Gym')
ed('src/nexus_mission_registry.inc',('        .reward = COMPOUND_STRING("A direction"),\n    },\n','''        .reward = COMPOUND_STRING("A direction"),
    },
    {
        .id = 8, .category = NX_MISSION_SIDE,
        .acceptedFlag = FLAG_MISSION_LUNCH_ACTIVE, .completedFlag = FLAG_MISSION_LUNCH_DONE,
        .progressVar = VAR_LUNCH_COUNT, .target = 3,
        .title = COMPOUND_STRING("LUNCH RUN"),
        .description = COMPOUND_STRING("Three sandwiches, one city."),
        .objective = COMPOUND_STRING("Deliver them all in DRESCO CITY."),
        .reward = COMPOUND_STRING("Something from a cousin"),
    },
'''))
# ---------------- can everybody stand there?
ok=((d>>10&3)==0);D=json.load(open(R+'data/maps/DrescoCity/map.json'));obs={(o['x'],o['y']) for o in D['object_events']};seen={(52,61)};q=[(52,61)]
while q:
    x,y=q.pop()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        c=(x+a,y+b)
        if 0<=c[0]<64 and 0<=c[1]<76 and ok[c[1],c[0]] and c not in seen and c not in obs:seen.add(c);q.append(c)
for o in D['object_events']:
    x,y=o['x'],o['y']
    if not ok[y,x] or not any((x+a,y+b) in seen for a,b in((1,0),(-1,0),(0,1),(0,-1))):print('BAD',o['script'],x,y,int(d[y,x])>>10&3)
for w in D['warp_events']:print('door',w['x'],w['y'],(w['x'],w['y']+1) in seen)
print('life ok, ids',[(i,w['dest_map']) for i,w in enumerate(D['warp_events'])])
