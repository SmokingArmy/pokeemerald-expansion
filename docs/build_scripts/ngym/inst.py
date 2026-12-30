import re,json,numpy as np
R='/home/claude/repo/'
def ed(p,*subs):
    s=open(R+p).read()
    for a,b in subs:
        assert s.count(a)>=1,(p,a);s=s.replace(a,b,1)
    open(R+p,'w').write(s)
# battle background
s=open(R+'src/data/battle_environment.h').read();m=re.search(r'    \[BATTLE_ENVIRONMENT_DRESCO_GYM\] =.*?\n    \},\n',s,re.S)
n=m[0].replace('DRESCO_GYM','NEON_GYM').replace('Dresco Gym','Neon Gym').replace('DrescoGym','NeonGym').replace('MOVE_FLASH_CANNON','MOVE_THUNDERBOLT').replace('TYPE_STEEL','TYPE_ELECTRIC');open(R+'src/data/battle_environment.h','w').write(s.replace(m[0],m[0]+n))
for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
    s=open(R+f).read();L=[l for l in s.split('\n') if 'DrescoGym' in l];b='\n'.join(L);assert b in s;open(R+f,'w').write(s.replace(b,b+'\n'+b.replace('DrescoGym','NeonGym').replace('dresco_gym','neon_gym')))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_VERDANT_NIGHT,\n','    BATTLE_ENVIRONMENT_VERDANT_NIGHT,\n    BATTLE_ENVIRONMENT_NEON_GYM,\n'))
ed('src/battle_setup.c',('        return BATTLE_ENVIRONMENT_DRESCO_GYM;\n','        return BATTLE_ENVIRONMENT_DRESCO_GYM;\n    if (gMapHeader.mapLayoutId == LAYOUT_NEON_CITY_GYM)\n        return BATTLE_ENVIRONMENT_NEON_GYM;\n'))
ed('src/battle_bg.c',('return gBattleEnvironment == BATTLE_ENVIRONMENT_DRESCO_GYM ?','return (gBattleEnvironment == BATTLE_ENVIRONMENT_DRESCO_GYM || gBattleEnvironment == BATTLE_ENVIRONMENT_NEON_GYM) ?'))
# leader pictures
ed('include/constants/trainers.h',('    TRAINER_PIC_COUNT,','    TRAINER_PIC_NEON_LEADER,\n    TRAINER_PIC_COUNT,'))
ed('src/data/graphics/trainers.h',('const u32 gTrainerFrontPic_EngineerFrlg[]','const u32 gTrainerFrontPic_NeonLeader[] = INCGFX_U32("graphics/trainers/front_pics/neon_leader.png", ".4bpp.smol");\nconst u16 gTrainerPalette_NeonLeader[] = INCGFX_U16("graphics/trainers/front_pics/neon_leader.png", ".gbapal");\nconst u32 gTrainerFrontPic_EngineerFrlg[]'),
   ('    [TRAINER_PIC_ENGINEER_FRLG] =','    [TRAINER_PIC_NEON_LEADER] =\n    {\n        .frontPic = TRAINER_FRONT_PIC(gTrainerFrontPic_NeonLeader, gTrainerPalette_NeonLeader),\n    },\n    [TRAINER_PIC_ENGINEER_FRLG] ='))
ed('include/constants/event_objects.h',('    OBJ_EVENT_GFX_MULTIVERSE_RACER,\n','    OBJ_EVENT_GFX_MULTIVERSE_RACER,\n    OBJ_EVENT_GFX_NEON_LEADER,\n'),('#define OBJ_EVENT_PAL_TAG_MULTIVERSE_RACER 0x1A83\n','#define OBJ_EVENT_PAL_TAG_MULTIVERSE_RACER 0x1A83\n#define OBJ_EVENT_PAL_TAG_NEON_LEADER 0x1A84\n'))
D='src/data/object_events/'
ed(D+'object_event_graphics.h',('const u32 gObjectEventPic_MultiverseRacer[]','const u32 gObjectEventPic_NeonLeader[] = INCGFX_U32("graphics/object_events/pics/people/multiverse_test/neon_leader.png", ".4bpp", "-mwidth 4 -mheight 4");\nconst u16 gObjectEventPal_NeonLeader[] = INCGFX_U16("graphics/object_events/palettes/neon_leader.pal", ".gbapal");\nconst u32 gObjectEventPic_MultiverseRacer[]'))
s=open(R+D+'object_event_graphics_info.h').read();m=re.search(r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_MultiverseRacer = \{.*?\n\};\n',s,re.S);open(R+D+'object_event_graphics_info.h','w').write(s.replace(m[0],m[0]+'\n'+m[0].replace('MultiverseRacer','NeonLeader').replace('MULTIVERSE_RACER','NEON_LEADER')))
ed(D+'object_event_pic_tables.h',('static const struct SpriteFrameImage sPicTable_MultiverseRacer[] = {','static const struct SpriteFrameImage sPicTable_NeonLeader[] = {\n    overworld_ascending_frames(gObjectEventPic_NeonLeader, 4, 4),\n};\n\nstatic const struct SpriteFrameImage sPicTable_MultiverseRacer[] = {'))
ed(D+'object_event_graphics_info_pointers.h',('extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_MultiverseRacer;\n','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_MultiverseRacer;\nextern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_NeonLeader;\n'),('    [OBJ_EVENT_GFX_MULTIVERSE_RACER] =','    [OBJ_EVENT_GFX_NEON_LEADER] =              &gObjectEventGraphicsInfo_NeonLeader,\n    [OBJ_EVENT_GFX_MULTIVERSE_RACER] ='))
ed('src/event_object_movement.c',('    {gObjectEventPal_MultiverseRacer,','    {gObjectEventPal_NeonLeader,            OBJ_EVENT_PAL_TAG_NEON_LEADER},\n    {gObjectEventPal_MultiverseRacer,'))
ed('include/constants/flags.h',('#define FLAG_UNUSED_0x049    0x49 // Unused Flag','#define FLAG_NEON_TM_RECEIVED 0x49'))
# trainers: the Hoenn gym these belonged to cannot be reached
ed('include/constants/opponents.h',('#define TRAINER_DRESCO_JETT           858','// Neon City Gym, in the slots of the unreachable Mauville Gym\n#define TRAINER_NEON_AXEL             TRAINER_KIRK\n#define TRAINER_NEON_IRIS             TRAINER_SHAWN\n#define TRAINER_NEON_MARLO            TRAINER_BEN\n#define TRAINER_NEON_LEADER           TRAINER_VIVIAN\n\n#define TRAINER_DRESCO_JETT           858'))
def tr(name,cl,pic,g,mu,iv,ai,L):
    o=f'Name: {name}\nClass: {cl}\nPic: {pic}\nGender: {g}\nMusic: {mu}\nDouble Battle: No\nAI: {ai}\n'
    for sp,lv,item,mv in L:o+=f'\n{sp}{" @ "+item if item else ""}\nLevel: {lv}\nIVs: '+' / '.join(f'{iv} {q}' for q in('HP','Atk','Def','SpA','SpD','Spe'))+'\n'+''.join(f'- {m}\n' for m in mv)
    return o
B='Check Bad Move / Try To Faint'
NEW={'TRAINER_KIRK':tr('AXEL','Rocker Frlg','Rocker Frlg','Male','Intense',10,B,[('Fizli',17,'',()),('Electrike',18,'',())]),
'TRAINER_SHAWN':tr('NILO','Psychic','Psychic M','Male','Intense',10,B,[('Loomi',18,'',()),('Magnemite',19,'',())]),
'TRAINER_BEN':tr('CORAL','Beauty','Beauty','Female','Female',10,B,[('Pachirisu',19,'',()),('Voltorb',19,'',()),('Luxio',20,'',())]),
'TRAINER_VIVIAN':tr('ZIVA','Leader','Neon Leader','Female','Intense',16,B+' / Check Viability',[('Electabuzz',21,'',('Shock Wave','Quick Attack','Low Kick','Light Screen')),('Luxio',22,'',('Spark','Bite','Leer','Quick Attack')),('Arcore',24,'Oran Berry',())])}
p=R+'src/data/trainers.party';s=open(p).read()
for k,v in NEW.items():s,c=re.subn(r'(=== '+k+r' ===\n).*?(?=\n=== )',lambda m:m[1]+v,s,count=1,flags=re.S);assert c==1
open(p,'w').write(s)
s=open(R+'include/constants/opponents.h').read().replace('TRAINER_NEON_IRIS ','TRAINER_NEON_NILO ').replace('TRAINER_NEON_MARLO','TRAINER_NEON_CORAL');open(R+'include/constants/opponents.h','w').write(s)
# scripts
G=json.load(open('/home/claude/w/ngym/open.json'));NL='\\n';mt=lambda ks:''.join(f'\tsetmetatile {k.replace(",",", ")}, {G[k]}, FALSE\n' for k in ks)
g1=mt(['8,11','8,12']);g2=mt([f'{x},{y}' for y in(7,8,9) for x in(11,12,13)])
def T(n,*l):return f'NeonGym_Text{n}:\n'+''.join(f'\t.string "{x}"\n' for x in l)+'\n'
sc=f'''NeonCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, NeonGym_OnLoad
	.byte 0

NeonGym_OnLoad:
	call_if_defeated TRAINER_NEON_AXEL, NeonGym_OpenGate1
	call_if_defeated TRAINER_NEON_NILO, NeonGym_OpenGate2
	end

NeonGym_OpenGate1:
{g1}	return

NeonGym_OpenGate2:
{g2}	return

NeonGym_Trainer1::
	trainerbattle_single TRAINER_NEON_AXEL, NeonGym_TextAxel, NeonGym_TextAxelLose, NeonGym_Won1
	msgbox NeonGym_TextAxelAfter, MSGBOX_AUTOCLOSE
	end

NeonGym_Won1:
	playse SE_PIN
	call NeonGym_OpenGate1
	special DrawWholeMapView
	msgbox NeonGym_TextAxelAfter, MSGBOX_AUTOCLOSE
	end

NeonGym_Trainer2::
	trainerbattle_single TRAINER_NEON_NILO, NeonGym_TextNilo, NeonGym_TextNiloLose, NeonGym_Won2
	msgbox NeonGym_TextNiloAfter, MSGBOX_AUTOCLOSE
	end

NeonGym_Won2:
	playse SE_PIN
	call NeonGym_OpenGate2
	special DrawWholeMapView
	msgbox NeonGym_TextNiloAfter, MSGBOX_AUTOCLOSE
	end

NeonGym_Trainer3::
	trainerbattle_single TRAINER_NEON_CORAL, NeonGym_TextCoral, NeonGym_TextCoralLose
	msgbox NeonGym_TextCoralAfter, MSGBOX_AUTOCLOSE
	end

NeonGym_Leader::
	lock
	faceplayer
	goto_if_set FLAG_BADGE02_GET, NeonGym_Reward
	goto_if_not_defeated TRAINER_NEON_CORAL, NeonGym_NotReady
	trainerbattle_single TRAINER_NEON_LEADER, NeonGym_TextLeader, NeonGym_TextLeaderLose, NeonGym_Badge
	goto NeonGym_Badge

NeonGym_NotReady:
	msgbox NeonGym_TextNotReady, MSGBOX_DEFAULT
	release
	end

NeonGym_Badge:
	goto_if_set FLAG_BADGE02_GET, NeonGym_Reward
	setflag FLAG_BADGE02_GET
	message NeonGym_TextBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox NeonGym_TextGift, MSGBOX_DEFAULT
NeonGym_Reward:
	goto_if_set FLAG_NEON_TM_RECEIVED, NeonGym_LeaderAfter
	giveitem ITEM_TM_SHOCK_WAVE
	goto_if_eq VAR_RESULT, FALSE, NeonGym_LeaderAfter
	setflag FLAG_NEON_TM_RECEIVED
NeonGym_LeaderAfter:
	msgbox NeonGym_TextLeaderAfter, MSGBOX_DEFAULT
	release
	end

NeonGym_Guide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE02_GET, NeonGym_GuideWon
	msgbox NeonGym_TextGuide, MSGBOX_DEFAULT
	release
	end

NeonGym_GuideWon:
	msgbox NeonGym_TextGuideWon, MSGBOX_DEFAULT
	release
	end

NeonGym_Screen::
	msgbox NeonGym_TextScreen, MSGBOX_SIGN
	end

NeonGym_Gate1::
	goto_if_defeated TRAINER_NEON_AXEL, NeonGym_GateOff
	msgbox NeonGym_TextGate, MSGBOX_SIGN
	end

NeonGym_Gate2::
	goto_if_defeated TRAINER_NEON_NILO, NeonGym_GateOff
	msgbox NeonGym_TextGate, MSGBOX_SIGN
	end

NeonGym_GateOff:
	end

'''
sc+=T('Axel','You want through the blue light?\\n','It listens to me!$')+T('AxelLose','Whoa! You blew my fuse!$')+T('AxelAfter','The blue light is off. Go on, the\\n','next one is tougher than me.$')
sc+=T('Nilo','I already felt you coming.\\p','Did you feel the static?$')+T('NiloLose','I didn\'t see that one…$')+T('NiloAfter','The yellow light is down. The stage\\n','is waiting for you.$')
sc+=T('Coral','Nobody walks onto ZIVA\'s stage\\n','without an opening act!$')+T('CoralLose','What a show!$')+T('CoralAfter','You warmed up the stage nicely.\\n','ZIVA is all yours.$')
sc+=T('Leader','Hear that hum? That\'s the whole city,\\n','running through this floor.\\p','I\'m ZIVA. I keep NEON CITY bright.\\n','Show me something brighter!$')
sc+=T('LeaderLose','Ha! Lights out for me!$')+T('Badge','{PLAYER} received the NEON BADGE!$')+T('Gift','ZIVA: You lit up the whole dome!\\p','Take this too. SHOCK WAVE never\\n','misses.$')
sc+=T('LeaderAfter','ZIVA: From orbit you can see this\\n','roof. Tonight it shines for you.$')+T('NotReady','ZIVA: Not yet! Give CORAL her\\n','opening act first.$')
sc+=T('Guide','Welcome to the NEON CITY GYM!\\p','Beat a trainer and the light gate\\n','they guard goes dark.\\p','GROUND moves stop ELECTRIC types\\n','cold. And don\'t look down!$')+T('GuideWon','The NEON BADGE! I could see the\\n','sparks from here!$')
sc+=T('Screen','The bars jump along with the music.$')+T('Gate','A gate of solid light. It\'s warm.\\p','Whoever guards it can turn it off.$')
open(R+'data/maps/NeonCity_Gym/scripts.inc','w').write(sc.rstrip()+'\n')
# the door in the city
j=json.load(open(R+'data/maps/NeonCity/map.json'));assert len(j['warp_events'])==12
j['warp_events'].append(dict(x=32,y=13,elevation=0,dest_map='MAP_NEON_CITY_GYM',dest_warp_id='0'));j['bg_events']=[b for b in j['bg_events'] if (b['x'],b['y'])!=(32,13)]
json.dump(j,open(R+'data/maps/NeonCity/map.json','w'),indent=2,ensure_ascii=False);open(R+'data/maps/NeonCity/map.json','a').write('\n')
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import mapr
m=mapr.Map('LAYOUT_NEON_CITY');k=int(m.d[13,32])&1023;S=m.P if k<512 else m.S;f=R+S.paths[1];q=np.fromfile(f,'<u2');q[k%512]=(int(q[k%512])&0xFF00)|0x60;q.tofile(f)
ed('data/maps/NeonCity/scripts.inc',('.string "The GYM LEADER is out training.\\p"','.string "ZIVA is back, and the GYM is open!\\p"'),('.string "Come back when the gate is open.$"','.string "Mind the gates of light inside.$"'))
