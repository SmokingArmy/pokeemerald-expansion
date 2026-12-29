@ The landing platform of NEON CITY. The walkway north leads into the city.
NeonCity_Port_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, NeonPort_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, NeonPort_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, NeonPort_OnFrame
	.byte 0

NeonPort_OnTransition:
	call_if_ne VAR_SHIP_LOCATION, 2, NeonPort_ShipIsAway
	end

NeonPort_ShipIsAway:
	setmaplayoutindex LAYOUT_NEON_CITY_PORT_EMPTY
	return

NeonPort_OnWarp:
	map_script_2 VAR_SHIP_ARRIVING, 1, NeonPort_StillInside
	.2byte 0

NeonPort_StillInside:
	hideobjectat LOCALID_PLAYER, MAP_NEON_CITY_PORT
	end

NeonPort_OnFrame:
	map_script_2 VAR_SHIP_ARRIVING, 1, NeonPort_Arrive
	.2byte 0

@ The player steps down the ramp
NeonPort_Arrive::
	lockall
	applymovement LOCALID_PLAYER, NeonPort_Hide
	waitmovement LOCALID_PLAYER
	setvar VAR_SHIP_ARRIVING, 0
	delay 30
	playse SE_SLIDING_DOOR
	applymovement LOCALID_PLAYER, NeonPort_WalkOut
	waitmovement LOCALID_PLAYER
	releaseall
	end

NeonPort_Board::
	lockall
	call Ship_EventScript_ChooseWorld
	goto_if_eq VAR_RESULT, NO, NeonPort_StepBack
	closemessage
	applymovement LOCALID_PLAYER, NeonPort_WalkIn
	waitmovement LOCALID_PLAYER
	playse SE_SLIDING_DOOR
	delay 24
	setvar VAR_0x8004, 1
	callnative Script_FlyShip
	waitstate
	releaseall
	end

NeonPort_StepBack::
	closemessage
	applymovement LOCALID_PLAYER, NeonPort_WalkDown
	waitmovement LOCALID_PLAYER
	releaseall
	end

NeonPort_Hide:
	set_invisible
	face_down
	step_end

NeonPort_WalkIn:
	walk_up
	set_invisible
	step_end

NeonPort_WalkOut:
	set_visible
	walk_down
	walk_down
	step_end

NeonPort_WalkDown:
	walk_down
	step_end

@ Got here some other way while the ship is on the other world: have it flown back
NeonPort_CallShip::
	msgbox Ship_Text_Call, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NeonPort_NoCall
	closemessage
	setvar VAR_SHIP_LOCATION, 2
	fadescreen FADE_TO_BLACK
	playse SE_SHIP
	delay 60
	warpsilent MAP_NEON_CITY_PORT, 17, 17
	waitstate
	end

NeonPort_NoCall::
	closemessage
	releaseall
	end

NeonPort_Engineer::
	lock
	faceplayer
	goto_if_ne VAR_SHIP_LOCATION, 2, NeonPort_CallShip
	msgbox NeonPort_TextEngineer, MSGBOX_DEFAULT
	release
	end

NeonPort_Guard::
	msgbox NeonPort_TextGuard, MSGBOX_NPC
	end

NeonPort_Traveler1::
	msgbox NeonPort_TextTraveler1, MSGBOX_NPC
	end

NeonPort_Traveler2::
	msgbox NeonPort_TextTraveler2, MSGBOX_NPC
	end

NeonPort_Sign::
	msgbox NeonPort_TextSign, MSGBOX_SIGN
	end

NeonPort_TextEngineer:
	.string "DOCK CHIEF: Clean landing! Your\n"
	.string "spot here is always free.\p"
	.string "Take the walkway up. It goes\n"
	.string "straight into the city.$"
NeonPort_TextGuard:
	.string "Welcome to NEON CITY! It never\n"
	.string "sleeps, and neither do I.$"
NeonPort_TextTraveler1:
	.string "I came for one night. That was\n"
	.string "two years ago!$"
NeonPort_TextTraveler2:
	.string "Is that ship yours? You're only\n"
	.string "a kid… That's so cool!$"
NeonPort_TextSign:
	.string "NEON CITY PORT\n"
	.string "North: Market, Arcade, Arena$"
