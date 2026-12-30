@ The landing meadow on the Verdant Expanse. The trail south opens after the call (VAR_SKY_STATE).
.set LOCALID_VERDANT_DRONE, 3

VerdantExpanse_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, VerdantExpanse_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, VerdantExpanse_OnWarp
	map_script MAP_SCRIPT_ON_FRAME_TABLE, VerdantExpanse_OnFrame
	.byte 0

VerdantExpanse_OnTransition:
	call_if_ne VAR_SHIP_LOCATION, 1, VerdantExpanse_ShipIsAway
	call_if_ge VAR_SKY_STATE, 1, VerdantExpanse_TrailIsOpen
	end

VerdantExpanse_TrailIsOpen:
	setobjectxyperm LOCALID_VERDANT_RANGER, 22, 46
	setobjectmovementtype LOCALID_VERDANT_RANGER, MOVEMENT_TYPE_FACE_LEFT
	return

VerdantExpanse_South::
	lockall
	fadescreen FADE_TO_BLACK
	warpsilent MAP_SKYBREAK_EDGE, 28, 5
	waitstate
	end

VerdantExpanse_ShipIsAway:
	setmaplayoutindex LAYOUT_VERDANT_EXPANSE_EMPTY
	return

VerdantExpanse_OnWarp:
	map_script_2 VAR_SHIP_ARRIVING, 1, VerdantExpanse_StillInside
	.2byte 0

VerdantExpanse_StillInside:
	hideobjectat LOCALID_PLAYER, MAP_VERDANT_EXPANSE
	end

VerdantExpanse_OnFrame:
	map_script_2 VAR_SHIP_ARRIVING, 1, VerdantExpanse_Arrive
	.2byte 0

@ The player steps down the ramp
VerdantExpanse_Arrive::
	lockall
	applymovement LOCALID_PLAYER, VerdantExpanse_Hide
	waitmovement LOCALID_PLAYER
	setvar VAR_SHIP_ARRIVING, 0
	delay 30
	playse SE_SLIDING_DOOR
	applymovement LOCALID_PLAYER, VerdantExpanse_WalkOut
	waitmovement LOCALID_PLAYER
	releaseall
	end

VerdantExpanse_Board::
	lockall
	call Ship_EventScript_ChooseWorld
	goto_if_eq VAR_RESULT, NO, VerdantExpanse_StepBack
	closemessage
	applymovement LOCALID_PLAYER, VerdantExpanse_WalkIn
	waitmovement LOCALID_PLAYER
	playse SE_SLIDING_DOOR
	delay 24
	setvar VAR_0x8004, 1
	callnative Script_FlyShip
	waitstate
	releaseall
	end

VerdantExpanse_StepBack::
	closemessage
	applymovement LOCALID_PLAYER, VerdantExpanse_WalkDown
	waitmovement LOCALID_PLAYER
	releaseall
	end

VerdantExpanse_Hide:
	set_invisible
	face_down
	step_end

VerdantExpanse_WalkIn:
	walk_up
	set_invisible
	step_end

VerdantExpanse_WalkOut:
	set_visible
	walk_down
	walk_down
	step_end

VerdantExpanse_WalkDown:
	walk_down
	step_end

@ Got here some other way while the ship is on the other world: have it flown back
VerdantExpanse_CallShip::
	msgbox Ship_Text_Call, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, VerdantExpanse_NoCall
	closemessage
	setvar VAR_SHIP_LOCATION, 1
	fadescreen FADE_TO_BLACK
	playse SE_SHIP
	delay 60
	warpsilent MAP_VERDANT_EXPANSE, 21, 23
	waitstate
	end

VerdantExpanse_NoCall::
	closemessage
	releaseall
	end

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
	goto_if_ge VAR_SKY_STATE, 1, VerdantExpanse_RangerOpen
	msgbox VerdantExpanse_TextRanger, MSGBOX_NPC
	end
VerdantExpanse_RangerOpen:
	msgbox VerdantExpanse_TextRangerOpen, MSGBOX_NPC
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

VerdantExpanse_TextLost:
	.string "Welcome to the VERDANT EXPANSE!\n"
	.string "Nobody has mapped this place yet.\p"
	.string "My survey PORYGON was helping me,\n"
	.string "but it floated off toward the hill.\p"
	.string "If you see it up there, could you\n"
	.string "send it home?$"
VerdantExpanse_TextFound:
	.string "It's back! And it filmed the whole\n"
	.string "valley on the way down.\p"
	.string "Please take this. It's all over the\n"
	.string "place out here.$"
VerdantExpanse_TextNoRoom:
	.string "Your BAG is full! Come back when\n"
	.string "there's some room in it.$"
VerdantExpanse_TextDone:
	.string "The film shows more of those old\n"
	.string "stones, deeper in the forest.\p"
	.string "Every one of them points the same way.$"
VerdantExpanse_TextDrone:
	.string "PORYGON: Bzzt. Survey complete.\n"
	.string "Returning to base.$"
VerdantExpanse_TextRanger:
	.string "The trail south gets wild fast.\n"
	.string "We're still clearing a safe way in.\p"
	.string "At night the whole forest lights up.\n"
	.string "You'll want to come back for that.$"
VerdantExpanse_TextStone:
	.string "An old stone, warm to the touch.\n"
	.string "It hums like the rift at the lake…\p"
	.string "A map of stars is carved into it.\n"
	.string "One star has been scratched out.$"
VerdantExpanse_TextFlag:
	.string "NEBULANE SURVEY TEAM\n"
	.string "Tread softly. Everything is alive.$"
VerdantExpanse_TextContainer:
	.string "Survey gear, tents and a mountain of\n"
	.string "instant noodles.$"
VerdantExpanse_TextPond:
	.string "The water glows faintly where the\n"
	.string "falls hit it.$"
VerdantExpanse_TextRangerOpen:
	.string "The trail is clear, all the way down to\n"
	.string "the end. I mean the END end.\p"
	.string "Watch your step, and do not run.$"

