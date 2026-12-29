@ The professor's first hangar, down the tunnel from the Red Door lab.
DrescoCity_Hangar_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, DrescoHangar_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, DrescoHangar_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, DrescoHangar_OnFrame
	.byte 0

DrescoHangar_OnTransition:
	call_if_ne VAR_SHIP_LOCATION, 3, DrescoHangar_ShipIsAway
	end

DrescoHangar_ShipIsAway:
	setmaplayoutindex LAYOUT_DRESCO_CITY_HANGAR_EMPTY
	return

DrescoHangar_OnWarp:
	map_script_2 VAR_SHIP_ARRIVING, 1, DrescoHangar_StillInside
	.2byte 0

DrescoHangar_StillInside:
	hideobjectat LOCALID_PLAYER, MAP_DRESCO_CITY_HANGAR
	end

DrescoHangar_OnFrame:
	map_script_2 VAR_SHIP_ARRIVING, 1, DrescoHangar_Arrive
	.2byte 0

@ The player steps down the ramp
DrescoHangar_Arrive::
	lockall
	applymovement LOCALID_PLAYER, DrescoHangar_Hide
	waitmovement LOCALID_PLAYER
	setvar VAR_SHIP_ARRIVING, 0
	delay 30
	playse SE_SLIDING_DOOR
	applymovement LOCALID_PLAYER, DrescoHangar_WalkOut
	waitmovement LOCALID_PLAYER
	releaseall
	end

DrescoHangar_Board::
	lockall
	call Ship_EventScript_ChooseWorld
	goto_if_eq VAR_RESULT, NO, DrescoHangar_StepBack
	closemessage
	applymovement LOCALID_PLAYER, DrescoHangar_WalkIn
	waitmovement LOCALID_PLAYER
	playse SE_SLIDING_DOOR
	delay 24
	setvar VAR_0x8004, 1
	callnative Script_FlyShip
	waitstate
	releaseall
	end

DrescoHangar_StepBack::
	closemessage
	applymovement LOCALID_PLAYER, DrescoHangar_WalkDown
	waitmovement LOCALID_PLAYER
	releaseall
	end

DrescoHangar_Hide:
	set_invisible
	face_down
	step_end

DrescoHangar_WalkIn:
	walk_up
	set_invisible
	step_end

DrescoHangar_WalkOut:
	set_visible
	walk_down
	walk_down
	step_end

DrescoHangar_WalkDown:
	walk_down
	step_end

@ Got here some other way while the ship is on the other world: have it flown back
DrescoHangar_CallShip::
	msgbox Ship_Text_Call, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, DrescoHangar_NoCall
	closemessage
	setvar VAR_SHIP_LOCATION, 3
	fadescreen FADE_TO_BLACK
	playse SE_SHIP
	delay 60
	warpsilent MAP_DRESCO_CITY_HANGAR, 14, 14
	waitstate
	end

DrescoHangar_NoCall::
	closemessage
	releaseall
	end

DrescoHangar_Porygon::
	lock
	faceplayer
	goto_if_ne VAR_SHIP_LOCATION, 3, DrescoHangar_CallShip
	msgbox DrescoHangar_TextPorygon, MSGBOX_DEFAULT
	release
	end

DrescoHangar_Crates::
	msgbox DrescoHangar_TextCrates, MSGBOX_SIGN
	end

DrescoHangar_Tanks::
	msgbox DrescoHangar_TextTanks, MSGBOX_SIGN
	end

DrescoHangar_House::
	msgbox DrescoHangar_TextHouse, MSGBOX_SIGN
	end

DrescoHangar_Doors::
	msgbox DrescoHangar_TextDoors, MSGBOX_SIGN
	end

DrescoHangar_TextPorygon:
	.string "PORYGON: Beep! HANGAR… READY.\p"
	.string "FUEL… FULL. DUST… ALSO FULL.$"
DrescoHangar_TextCrates:
	.string "The labels are fifteen years old.$"
DrescoHangar_TextTanks:
	.string "The coolant still glows.\n"
	.string "Someone kept this place running.$"
DrescoHangar_TextHouse:
	.string "The hangar's control room.\n"
	.string "The lights are on, but it's locked.$"
DrescoHangar_TextDoors:
	.string "Heavy doors to the sky. They open\n"
	.string "by themselves when a ship comes.$"
