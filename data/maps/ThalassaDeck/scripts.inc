ThalassaDeck_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ThalassaDeck_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, ThalassaDeck_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, ThalassaDeck_OnFrame
	.byte 0

ThalassaDeck_OnTransition:
	call_if_ne VAR_SHIP_LOCATION, 4, ThalassaDeck_ShipIsAway
	end

ThalassaDeck_ShipIsAway:
	setmaplayoutindex LAYOUT_THALASSA_DECK_EMPTY
	return

ThalassaDeck_OnWarp:
	map_script_2 VAR_SHIP_ARRIVING, 1, ThalassaDeck_StillInside
	.2byte 0

ThalassaDeck_StillInside:
	hideobjectat LOCALID_PLAYER, MAP_THALASSA_DECK
	end

ThalassaDeck_OnFrame:
	map_script_2 VAR_SHIP_ARRIVING, 1, ThalassaDeck_Arrive
	.2byte 0

@ The player steps down the ramp
ThalassaDeck_Arrive::
	lockall
	applymovement LOCALID_PLAYER, ThalassaDeck_Hide
	waitmovement LOCALID_PLAYER
	setvar VAR_SHIP_ARRIVING, 0
	delay 30
	playse SE_SLIDING_DOOR
	applymovement LOCALID_PLAYER, ThalassaDeck_WalkOut
	waitmovement LOCALID_PLAYER
	releaseall
	end

ThalassaDeck_Board::
	lockall
	call Ship_EventScript_ChooseWorld
	goto_if_eq VAR_RESULT, NO, ThalassaDeck_StepBack
	closemessage
	applymovement LOCALID_PLAYER, ThalassaDeck_WalkIn
	waitmovement LOCALID_PLAYER
	playse SE_SLIDING_DOOR
	delay 24
	setvar VAR_0x8004, 1
	callnative Script_FlyShip
	waitstate
	releaseall
	end

ThalassaDeck_StepBack::
	closemessage
	applymovement LOCALID_PLAYER, ThalassaDeck_WalkDown
	waitmovement LOCALID_PLAYER
	releaseall
	end

ThalassaDeck_Hide:
	set_invisible
	face_down
	step_end

ThalassaDeck_WalkIn:
	walk_up
	set_invisible
	step_end

ThalassaDeck_WalkOut:
	set_visible
	walk_down
	walk_down
	step_end

ThalassaDeck_WalkDown:
	walk_down
	step_end

@ Got here some other way while the ship is on the other world: have it flown back
ThalassaDeck_CallShip::
	msgbox Ship_Text_Call, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, ThalassaDeck_NoCall
	closemessage
	setvar VAR_SHIP_LOCATION, 4
	fadescreen FADE_TO_BLACK
	playse SE_SHIP
	delay 60
	warpsilent MAP_THALASSA_DECK, 19, 14
	waitstate
	end

ThalassaDeck_NoCall::
	closemessage
	releaseall
	end

ThalassaDeck_Diver::
	lock
	faceplayer
	goto_if_ne VAR_SHIP_LOCATION, 4, ThalassaDeck_CallShip
	msgbox ThalassaDeck_Diver_Text, MSGBOX_DEFAULT
	release
	end

ThalassaDeck_Diver_Text:
	.string "Welcome to THALASSA! You are standing\n"
	.string "on the only dry spot of the planet.\p"
	.string "The city is down there. The LIFT takes\n"
	.string "you to the bottom in no time.\p"
	.string "Your ears will pop. So will mine. They\n"
	.string "always do.$"

ThalassaDeck_Girl::
	msgbox ThalassaDeck_Girl_Text, MSGBOX_NPC
	end

ThalassaDeck_Girl_Text:
	.string "I count the waves. I am at four\n"
	.string "million and six.\p"
	.string "Seven.$"

ThalassaDeck_Lift_Sign::
	msgbox ThalassaDeck_Lift_Sign_Text, MSGBOX_SIGN
	end

ThalassaDeck_Lift_Sign_Text:
	.string "LIFT TO THE CITY\n"
	.string "“Breathe in. Now breathe normally.”$"

ThalassaDeck_Sea::
	end

