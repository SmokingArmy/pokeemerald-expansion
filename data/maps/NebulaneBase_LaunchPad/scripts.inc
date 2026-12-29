@ The hangar of the Nexus ship. VAR_SHIP_LOCATION says which pad it stands on; the other pad uses its _EMPTY layout.
NebulaneBase_LaunchPad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, NebulaneLaunchPad_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, NebulaneLaunchPad_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, NebulaneLaunchPad_OnFrame
	.byte 0

NebulaneLaunchPad_OnTransition:
	call_if_ne VAR_SHIP_LOCATION, 0, NebulaneLaunchPad_ShipIsAway
	end

NebulaneLaunchPad_ShipIsAway:
	setmaplayoutindex LAYOUT_NEBULANE_BASE_LAUNCH_PAD_EMPTY
	return

NebulaneLaunchPad_OnWarp:
	map_script_2 VAR_SHIP_ARRIVING, 1, NebulaneLaunchPad_StillInside
	.2byte 0

NebulaneLaunchPad_StillInside:
	hideobjectat LOCALID_PLAYER, MAP_NEBULANE_BASE_LAUNCH_PAD
	end

NebulaneLaunchPad_OnFrame:
	map_script_2 VAR_SHIP_ARRIVING, 1, NebulaneLaunchPad_Arrive
	.2byte 0

@ The player steps down the ramp
NebulaneLaunchPad_Arrive::
	lockall
	applymovement LOCALID_PLAYER, NebulaneLaunchPad_Hide
	waitmovement LOCALID_PLAYER
	setvar VAR_SHIP_ARRIVING, 0
	delay 30
	playse SE_SLIDING_DOOR
	applymovement LOCALID_PLAYER, NebulaneLaunchPad_WalkOut
	waitmovement LOCALID_PLAYER
	releaseall
	end

NebulaneLaunchPad_Board::
	lockall
	msgbox NebulaneLaunchPad_TextBoard, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NebulaneLaunchPad_StepBack
	closemessage
	applymovement LOCALID_PLAYER, NebulaneLaunchPad_WalkIn
	waitmovement LOCALID_PLAYER
	playse SE_SLIDING_DOOR
	delay 24
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	callnative Script_FlyShip
	waitstate
	releaseall
	end

NebulaneLaunchPad_StepBack::
	closemessage
	applymovement LOCALID_PLAYER, NebulaneLaunchPad_WalkDown
	waitmovement LOCALID_PLAYER
	releaseall
	end

NebulaneLaunchPad_Hide:
	set_invisible
	face_down
	step_end

NebulaneLaunchPad_WalkIn:
	walk_up
	set_invisible
	step_end

NebulaneLaunchPad_WalkOut:
	set_visible
	walk_down
	walk_down
	step_end

NebulaneLaunchPad_WalkDown:
	walk_down
	step_end

@ Got here some other way while the ship is on the other world: have it flown back
NebulaneLaunchPad_CallShip::
	msgbox NebulaneLaunchPad_TextCallShip, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NebulaneLaunchPad_NoCall
	closemessage
	setvar VAR_SHIP_LOCATION, 0
	fadescreen FADE_TO_BLACK
	playse SE_SHIP
	delay 60
	warpsilent MAP_NEBULANE_BASE_LAUNCH_PAD, 14, 14
	waitstate
	end

NebulaneLaunchPad_NoCall::
	closemessage
	releaseall
	end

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
	.string "The ship's ramp is down.\n"
	.string "Fly to the VERDANT EXPANSE?$"
NebulaneLaunchPad_TextCallShip:
	.string "Your ship is still parked on the\n"
	.string "VERDANT EXPANSE.\p"
	.string "Want me to fly it home by remote?$"
NebulaneLaunchPad_TextEngineer:
	.string "She's fueled and ready to fly!\n"
	.string "Just walk up the ramp.\p"
	.string "Hold B in the warp tunnel if you\n"
	.string "want to see what she can really do.$"
NebulaneLaunchPad_TextMechanic:
	.string "Asteroids again? I only just got the\n"
	.string "last dents out…$"
NebulaneLaunchPad_TextCrates:
	.string "Spare parts. Every box says\n"
	.string "“DO NOT SHAKE.”$"
NebulaneLaunchPad_TextTanks:
	.string "Something small is swimming around\n"
	.string "in the glowing water.$"
NebulaneLaunchPad_TextHouse:
	.string "The control room. Someone inside\n"
	.string "waves at you.$"
NebulaneLaunchPad_TextFuel:
	.string "A fuel cell charger. It hums softly.$"
NebulaneLaunchPad_TextWindow:
	.string "Home looks tiny from up here…$"
