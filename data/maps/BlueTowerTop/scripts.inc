BlueTowerTop_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BTop_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, BTop_OnFrame
	.byte 0

BTop_OnTransition:
	call BlueWorld_Flags
	goto_if_ge VAR_BLUE_STATE, 6, BTop_InColor
	end
BTop_InColor:
	setmaplayoutindex LAYOUT_BLUE_TOWER_TOP_COLOR
	savebgm MUS_BLUE_COLOR
	end

BTop_OnFrame:
	map_script_2 VAR_BLUE_STATE, 5, BTop_Scene
	.2byte 0

BTop_Cubone::
	end

BTop_Scene::
	lockall
	delay 30
	applymovement LOCALID_PLAYER, BTop_WalkIn
	waitmovement LOCALID_PLAYER
	msgbox BTop_0, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_BTOP_MAROWAK, Common_Movement_FaceRight
	applymovement LOCALID_BTOP_CUBONE, BTop_ToMother
	waitmovement LOCALID_BTOP_CUBONE
	playmoncry SPECIES_CUBONE, CRY_MODE_WEAK
	msgbox BTop_1, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	delay 30
	playse SE_M_MORNING_SUN
	applymovement LOCALID_BTOP_MAROWAK, BTop_Rises
	waitmovement LOCALID_BTOP_MAROWAK
	removeobject LOCALID_BTOP_MAROWAK
	delay 40
	msgbox BTop_2, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox BTop_3, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_PC_LOGIN
	delay 40
	msgbox BTop_4, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 1
	playse SE_M_THUNDERBOLT2
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 24
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	fadescreen FADE_TO_WHITE
	setvar VAR_BLUE_STATE, 6
	playbgm MUS_BLUE_COLOR, FALSE
	delay 60
	warpsilent MAP_BLUE_TOWN, 17, 10
	waitstate
	releaseall
	end

BTop_WalkIn:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_in_place_faster_up
	step_end
BTop_ToMother:
	face_down
	delay_16
	walk_down
	face_left
	step_end
BTop_Rises:
	face_right
	delay_16
	slide_up
	slide_up
	slide_up
	slide_up
	step_end

BTop_0:
	.string "The world comes apart up here. Squares\n"
	.string "flicker as if they had forgotten what\l"
	.string "they were.\p"
	.string "And in front of all of it: two small\n"
	.string "shapes, side by side.$"

BTop_1:
	.string "MAROWAK puts one colored flower behind\n"
	.string "CUBONE's ear.\p"
	.string "They do not say anything. They do not\n"
	.string "have to.$"

BTop_2:
	.string "She is gone. CUBONE looks up for a\n"
	.string "while. Then she comes and stands next\l"
	.string "to you.$"

BTop_3:
	.string "This hole is where I fell in. If I can\n"
	.string "close it, I can open a proper door.$"

BTop_4:
	.string "NEXUS DEVICE: Repairing. The hole needs\n"
	.string "something to fill it.\p"
	.string "Colors available: more than enough.$"

