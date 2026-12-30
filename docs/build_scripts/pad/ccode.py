import json,re,numpy as np
def sub(p,l):
    s=open(p).read()
    for a,b in l:
        assert a in s,(p,a);s=s.replace(a,b,1)
    open(p,'w').write(s)
EN=re.findall(r'^\s+(MB_\w+)',open('include/constants/metatile_behaviors.h').read(),re.M)
# door of the hangar on Nebulane
p='data/tilesets/primary/nebulane_base/metatile_attributes.bin';a=np.fromfile(p,'<u2');a[121]=(int(a[121])&0xFE00)|EN.index('MB_NON_ANIMATED_DOOR');a.tofile(p)
p='data/maps/NebulaneBase/map.json';m=json.load(open(p))
m['bg_events']=[b for b in m['bg_events'] if (b['x'],b['y'])!=(58,13)]+[dict(type='sign',x=59,y=14,elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_ANY',script='NebulaneBase_LaunchPadSign')]
assert len(m['warp_events'])==6;m['warp_events'].append(dict(x=58,y=13,elevation=0,dest_map='MAP_NEBULANE_BASE_LAUNCH_PAD',dest_warp_id='0'));json.dump(m,open(p,'w'),indent=2)
open('data/maps/NebulaneBase/scripts.inc','a').write('''
NebulaneBase_LaunchPadSign::
	msgbox NebulaneBase_TextLaunchPad, MSGBOX_SIGN
	end

NebulaneBase_TextLaunchPad:
	.string "NEBULANE LAUNCH PAD\\n"
	.string "Next stop: the stars!$"
''')
sub('include/constants/vars.h',[("#define VAR_UNUSED_0x40FD                                0x40FD // Unused Var","#define VAR_SHIP_LOCATION                                0x40FD // Where the ship is parked: 0 Nebulane launch pad, 1 Verdant Expanse"),("#define VAR_UNUSED_0x40FE                                0x40FE // Unused Var","#define VAR_SHIP_ARRIVING                                0x40FE // 1 while the player is about to step out of the ship")])
sub('include/constants/flags.h',[("#define FLAG_UNUSED_0x02B    0x2B // Unused Flag","#define FLAG_VERDANT_DRONE_GONE       0x2B // The lost survey drone was found"),("#define FLAG_UNUSED_0x02C    0x2C // Unused Flag","#define FLAG_VERDANT_DRONE_REWARD     0x2C // The surveyor said thank you"),("#define FLAG_UNUSED_0x02D    0x2D // Unused Flag","#define FLAG_ITEM_VERDANT_EXPANSE_1   0x2D"),("#define FLAG_UNUSED_0x02E    0x2E // Unused Flag","#define FLAG_ITEM_VERDANT_EXPANSE_2   0x2E")])
p='src/data/region_map/region_map_sections.json';j=json.load(open(p))
if not any(q['id']=='MAPSEC_VERDANT_EXPANSE' for q in j['map_sections']):j['map_sections'].append({'id':'MAPSEC_VERDANT_EXPANSE','name':'VERDANT EXPANSE'})
json.dump(j,open(p,'w'),indent=2)
p='src/data/wild_encounters.json';w=json.load(open(p));g=w['wild_encounter_groups'][0]['encounters']
if not any(e['map']=='MAP_VERDANT_EXPANSE' for e in g):
    L=[('MORELULL',14,16),('PETILIL',14,16),('CUTIEFLY',14,16),('FOMANTIS',15,17),('COTTONEE',15,17),('MORELULL',15,17),('DEWPIDER',15,17),('CUTIEFLY',16,18),('FLABEBE',15,17),('FOMANTIS',16,18),('SMOLIV',16,18),('COMFEY',17,18)]
    g.append(dict(map='MAP_VERDANT_EXPANSE',base_label='gVerdantExpanse',land_mons=dict(encounter_rate=15,mons=[dict(min_level=a,max_level=b,species='SPECIES_'+n) for n,a,b in L])));json.dump(w,open(p,'w'),indent=2);open(p,'a').write('\n')
sub('src/data/tilesets/headers.h',[("    .metatileAttributes = gMetatileAttributes_VerdantExpanse,\n    .callback = NULL,","    .metatileAttributes = gMetatileAttributes_VerdantExpanse,\n    .callback = InitTilesetAnim_VerdantExpanse,")])
sub('include/tileset_anims.h',[("void InitTilesetAnim_NebulaneHQ(void);","void InitTilesetAnim_NebulaneHQ(void);\nvoid InitTilesetAnim_VerdantExpanse(void);")])
sub('src/tileset_anims.c',[("static void TilesetAnim_General(u16 timer)\n{","""// Verdant Expanse: the falls. Their tiles come first in the tileset; build_scripts/pad/vinst.py writes waterfall.bin
// and prints the count.
#define VERDANT_FALLS_TILES """+open('/tmp/fr/vn').read()+"""
static const u16 sTilesetAnims_VerdantFalls[] = INCBIN_U16("data/tilesets/primary/verdant_expanse/anim/waterfall.bin");

static void TilesetAnim_VerdantExpanse(u16 timer)
{
    if (timer % 6 == 0)
        AppendTilesetAnimToBuffer(sTilesetAnims_VerdantFalls + (timer / 6) % 8 * VERDANT_FALLS_TILES * TILE_SIZE_4BPP / 2, (u16 *)(BG_VRAM + TILE_OFFSET_4BPP(1)), VERDANT_FALLS_TILES * TILE_SIZE_4BPP);
}

void InitTilesetAnim_VerdantExpanse(void)
{
    sPrimaryTilesetAnimCounter = 0;
    sPrimaryTilesetAnimCounterMax = 240;
    sPrimaryTilesetAnimCallback = TilesetAnim_VerdantExpanse;
}

static void TilesetAnim_General(u16 timer)
{""")])
# ---- scripts
def pad(P,here,there,name,row,col):
    return f'''
{P}_OnTransition:
	call_if_ne VAR_SHIP_LOCATION, {here}, {P}_ShipIsAway
	end

{P}_ShipIsAway:
	setmaplayoutindex LAYOUT_{name}_EMPTY
	return

{P}_OnFrame:
	map_script_2 VAR_SHIP_ARRIVING, 1, {P}_Arrive
	.2byte 0

@ The player steps down the ramp
{P}_Arrive::
	lockall
	applymovement LOCALID_PLAYER, {P}_Hide
	waitmovement LOCALID_PLAYER
	setvar VAR_SHIP_ARRIVING, 0
	delay 30
	playse SE_SLIDING_DOOR
	applymovement LOCALID_PLAYER, {P}_WalkOut
	waitmovement LOCALID_PLAYER
	releaseall
	end

{P}_Board::
	lockall
	msgbox {P}_TextBoard, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, {P}_StepBack
	closemessage
	applymovement LOCALID_PLAYER, {P}_WalkIn
	waitmovement LOCALID_PLAYER
	playse SE_SLIDING_DOOR
	delay 24
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, {there}
	callnative Script_FlyShip
	waitstate
	releaseall
	end

{P}_StepBack::
	closemessage
	applymovement LOCALID_PLAYER, {P}_WalkDown
	waitmovement LOCALID_PLAYER
	releaseall
	end

{P}_Hide:
	set_invisible
	face_down
	step_end

{P}_WalkIn:
	walk_up
	set_invisible
	step_end

{P}_WalkOut:
	set_visible
	walk_down
	walk_down
	step_end

{P}_WalkDown:
	walk_down
	step_end

@ Got here some other way while the ship is on the other world: have it flown back
{P}_CallShip::
	msgbox {P}_TextCallShip, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, {P}_NoCall
	closemessage
	setvar VAR_SHIP_LOCATION, {here}
	fadescreen FADE_TO_BLACK
	playse SE_SHIP
	delay 60
	warpsilent MAP_{name}, {col}, {row}
	waitstate
	end

{P}_NoCall::
	closemessage
	releaseall
	end
'''
open('data/maps/NebulaneBase_LaunchPad/scripts.inc','w').write('''@ The hangar of the Nexus ship. VAR_SHIP_LOCATION says which pad it stands on; the other pad uses its _EMPTY layout.
NebulaneBase_LaunchPad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, NebulaneLaunchPad_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, NebulaneLaunchPad_OnFrame
	.byte 0
'''+pad('NebulaneLaunchPad',0,1,'NEBULANE_BASE_LAUNCH_PAD',14,14)+'''
NebulaneLaunchPad_Engineer::
	lock
	faceplayer
	goto_if_ne VAR_SHIP_LOCATION, 0, NebulaneLaunchPad_CallShip
	msgbox NebulaneLaunchPad_TextEngineer, MSGBOX_DEFAULT
	release
	end

NebulaneLaunchPad_Mechanic::
	msgbox NebulaneLaunchPad_TextMechanic, MSGBOX_NPC
	end

NebulaneLaunchPad_Crates::
	msgbox NebulaneLaunchPad_TextCrates, MSGBOX_SIGN
	end

NebulaneLaunchPad_Tanks::
	msgbox NebulaneLaunchPad_TextTanks, MSGBOX_SIGN
	end

NebulaneLaunchPad_House::
	msgbox NebulaneLaunchPad_TextHouse, MSGBOX_SIGN
	end

NebulaneLaunchPad_Fuel::
	msgbox NebulaneLaunchPad_TextFuel, MSGBOX_SIGN
	end

NebulaneLaunchPad_Window::
	msgbox NebulaneLaunchPad_TextWindow, MSGBOX_SIGN
	end

NebulaneLaunchPad_TextBoard:
	.string "The ship's ramp is down.\\n"
	.string "Fly to the VERDANT EXPANSE?$"
NebulaneLaunchPad_TextCallShip:
	.string "Your ship is still parked on the\\n"
	.string "VERDANT EXPANSE.\\p"
	.string "Want me to fly it home by remote?$"
NebulaneLaunchPad_TextEngineer:
	.string "She's fueled and ready to fly!\\n"
	.string "Just walk up the ramp.\\p"
	.string "Hold B in the warp tunnel if you\\n"
	.string "want to see what she can really do.$"
NebulaneLaunchPad_TextMechanic:
	.string "Asteroids again? I only just got the\\n"
	.string "last dents out…$"
NebulaneLaunchPad_TextCrates:
	.string "Spare parts. Every box says\\n"
	.string "“DO NOT SHAKE.”$"
NebulaneLaunchPad_TextTanks:
	.string "Something small is swimming around\\n"
	.string "in the glowing water.$"
NebulaneLaunchPad_TextHouse:
	.string "The control room. Someone inside\\n"
	.string "waves at you.$"
NebulaneLaunchPad_TextFuel:
	.string "A fuel cell charger. It hums softly.$"
NebulaneLaunchPad_TextWindow:
	.string "Home looks tiny from up here…$"
''')
open('data/maps/VerdantExpanse/scripts.inc','w').write('''@ The landing meadow on the Verdant Expanse. The trail south is closed until the next map exists.
VerdantExpanse_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, VerdantExpanse_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, VerdantExpanse_OnFrame
	.byte 0
'''+pad('VerdantExpanse',1,0,'VERDANT_EXPANSE',21,22)+'''
@ Side quest: a survey drone flew off up the hill
VerdantExpanse_Surveyor::
	lock
	faceplayer
	goto_if_ne VAR_SHIP_LOCATION, 1, VerdantExpanse_CallShip
	goto_if_set FLAG_VERDANT_DRONE_REWARD, VerdantExpanse_SurveyorDone
	goto_if_set FLAG_VERDANT_DRONE_GONE, VerdantExpanse_SurveyorReward
	msgbox VerdantExpanse_TextLost, MSGBOX_DEFAULT
	release
	end

VerdantExpanse_SurveyorReward::
	msgbox VerdantExpanse_TextFound, MSGBOX_DEFAULT
	giveitem ITEM_LEAF_STONE
	goto_if_eq VAR_RESULT, FALSE, VerdantExpanse_SurveyorNoRoom
	setflag FLAG_VERDANT_DRONE_REWARD
VerdantExpanse_SurveyorDone::
	msgbox VerdantExpanse_TextDone, MSGBOX_DEFAULT
	release
	end

VerdantExpanse_SurveyorNoRoom::
	msgbox VerdantExpanse_TextNoRoom, MSGBOX_DEFAULT
	release
	end

VerdantExpanse_Drone::
	lock
	faceplayer
	playmoncry SPECIES_PORYGON, CRY_MODE_NORMAL
	msgbox VerdantExpanse_TextDrone, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	fadescreen FADE_TO_WHITE
	playse SE_WARP_OUT
	removeobject LOCALID_VERDANT_DRONE
	setflag FLAG_VERDANT_DRONE_GONE
	delay 20
	fadescreen FADE_FROM_WHITE
	release
	end

VerdantExpanse_Ranger::
	msgbox VerdantExpanse_TextRanger, MSGBOX_NPC
	end

VerdantExpanse_Stone::
	lockall
	playse SE_M_CHARGE
	msgbox VerdantExpanse_TextStone, MSGBOX_DEFAULT
	releaseall
	end

VerdantExpanse_Flag::
	msgbox VerdantExpanse_TextFlag, MSGBOX_SIGN
	end

VerdantExpanse_Container::
	msgbox VerdantExpanse_TextContainer, MSGBOX_SIGN
	end

VerdantExpanse_Pond::
	msgbox VerdantExpanse_TextPond, MSGBOX_SIGN
	end

VerdantExpanse_TextBoard:
	.string "The ship's ramp is down.\\n"
	.string "Fly back to NEBULANE BASE?$"
VerdantExpanse_TextCallShip:
	.string "How did you get here without your\\n"
	.string "ship? It's still at NEBULANE BASE.\\p"
	.string "Want me to call it over?$"
VerdantExpanse_TextLost:
	.string "Welcome to the VERDANT EXPANSE!\\n"
	.string "Nobody has mapped this place yet.\\p"
	.string "My survey PORYGON was helping me,\\n"
	.string "but it floated off toward the hill.\\p"
	.string "If you see it up there, could you\\n"
	.string "send it home?$"
VerdantExpanse_TextFound:
	.string "It's back! And it filmed the whole\\n"
	.string "valley on the way down.\\p"
	.string "Please take this. It's all over the\\n"
	.string "place out here.$"
VerdantExpanse_TextNoRoom:
	.string "Your BAG is full! Come back when\\n"
	.string "there's some room in it.$"
VerdantExpanse_TextDone:
	.string "The film shows more of those old\\n"
	.string "stones, deeper in the forest.\\p"
	.string "Every one of them points the same way.$"
VerdantExpanse_TextDrone:
	.string "PORYGON: Bzzt. Survey complete.\\n"
	.string "Returning to base.$"
VerdantExpanse_TextRanger:
	.string "The trail south gets wild fast.\\n"
	.string "We're still clearing a safe way in.\\p"
	.string "At night the whole forest lights up.\\n"
	.string "You'll want to come back for that.$"
VerdantExpanse_TextStone:
	.string "An old stone, warm to the touch.\\n"
	.string "It hums like the rift at the lake…\\p"
	.string "A map of stars is carved into it.\\n"
	.string "One star has been scratched out.$"
VerdantExpanse_TextFlag:
	.string "NEBULANE SURVEY TEAM\\n"
	.string "Tread softly. Everything is alive.$"
VerdantExpanse_TextContainer:
	.string "Survey gear, tents and a mountain of\\n"
	.string "instant noodles.$"
VerdantExpanse_TextPond:
	.string "The water glows faintly where the\\n"
	.string "falls hit it.$"
''')
s=open('data/maps/VerdantExpanse/scripts.inc').read().replace("VerdantExpanse_MapScripts::",".set LOCALID_VERDANT_DRONE, 3\n\nVerdantExpanse_MapScripts::",1);open('data/maps/VerdantExpanse/scripts.inc','w').write(s)
sub('data/scripts/debug.inc',[("Debug_EventScript_FlyShip::\n","Debug_EventScript_FlyShip::\n\tsetvar VAR_0x8004, 0\n\tsetvar VAR_0x8005, 1\n")])
open('data/scripts/debug.inc','a').write('''
Debug_EventScript_GoLaunchPad::
	closemessage
	setvar VAR_SHIP_LOCATION, 0
	warp MAP_NEBULANE_BASE_LAUNCH_PAD, 12, 16
	waitstate
	end
''')
sub('src/debug.c',[('extern const u8 Debug_EventScript_FlyShip[];','extern const u8 Debug_EventScript_FlyShip[];\nextern const u8 Debug_EventScript_GoLaunchPad[];'),('    { COMPOUND_STRING("Fly the ship")','    { COMPOUND_STRING("Go: Launch Pad"), DebugAction_ExecuteScript, Debug_EventScript_GoLaunchPad },\n    { COMPOUND_STRING("Fly the ship")')])
