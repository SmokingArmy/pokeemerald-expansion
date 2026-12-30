EmberlineTunnel_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EmberlineTunnel_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, EmberlineTunnel_OnLoad
	.byte 0

EmberlineTunnel_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	call_if_eq VAR_MOUNTAIN_STATE, 4, EmberlineTunnel_FriendHere
	goto_if_ge VAR_MOUNTAIN_STATE, 4, EmberlineTunnel_Bright
	setvar VAR_TEMP_1, 0
	call_if_set FLAG_TUNNEL_FUSE_RED, EmberlineTunnel_CountUp
	call_if_set FLAG_TUNNEL_FUSE_YELLOW, EmberlineTunnel_CountUp
	call_if_set FLAG_TUNNEL_FUSE_BLUE, EmberlineTunnel_CountUp
	goto_if_eq VAR_TEMP_1, 0, EmberlineTunnel_Dark0
	goto_if_eq VAR_TEMP_1, 1, EmberlineTunnel_Dark1
	setflashlevel 1
	end
EmberlineTunnel_Dark0:
	setflashlevel 5
	end
EmberlineTunnel_Dark1:
	setflashlevel 3
	end
EmberlineTunnel_Bright:
	setflashlevel 0
	end

EmberlineTunnel_CountUp:
	addvar VAR_TEMP_1, 1
	return

EmberlineTunnel_FriendHere:
	clearflag FLAG_TEMP_12
	return

EmberlineTunnel_OnLoad:
	goto_if_ge VAR_MOUNTAIN_STATE, 4, EmberlineTunnel_LoadBright
	call_if_set FLAG_TUNNEL_FUSE_RED, EmberlineTunnel_RedOn
	call_if_set FLAG_TUNNEL_FUSE_YELLOW, EmberlineTunnel_YellowOn
	call_if_set FLAG_TUNNEL_FUSE_BLUE, EmberlineTunnel_BlueOn
	end
EmberlineTunnel_LoadBright:
	call EmberlineTunnel_AllOn
	end

EmberlineTunnel_RedOn:
	setmetatile 6, 3, 274, TRUE
	setmetatile 6, 4, 275, TRUE
	return

EmberlineTunnel_YellowOn:
	setmetatile 35, 2, 276, TRUE
	setmetatile 35, 3, 277, TRUE
	return

EmberlineTunnel_BlueOn:
	setmetatile 6, 21, 278, FALSE
	setmetatile 6, 22, 279, TRUE
	return

EmberlineTunnel_AllOn:
	setmetatile 35, 2, 276, TRUE
	setmetatile 6, 3, 274, TRUE
	setmetatile 26, 3, 286, TRUE
	setmetatile 27, 3, 287, TRUE
	setmetatile 32, 3, 280, TRUE
	setmetatile 35, 3, 277, TRUE
	setmetatile 6, 4, 275, TRUE
	setmetatile 8, 4, 280, TRUE
	setmetatile 26, 4, 288, TRUE
	setmetatile 27, 4, 289, TRUE
	setmetatile 15, 5, 280, TRUE
	setmetatile 26, 5, 290, FALSE
	setmetatile 27, 5, 291, FALSE
	setmetatile 25, 11, 281, FALSE
	setmetatile 26, 11, 292, FALSE
	setmetatile 27, 11, 293, FALSE
	setmetatile 25, 12, 283, TRUE
	setmetatile 26, 12, 294, TRUE
	setmetatile 27, 12, 295, TRUE
	setmetatile 10, 18, 280, TRUE
	setmetatile 17, 18, 280, TRUE
	setmetatile 25, 18, 280, TRUE
	setmetatile 32, 18, 280, TRUE
	setmetatile 6, 21, 278, FALSE
	setmetatile 6, 22, 279, TRUE
	setmetatile 33, 22, 285, TRUE
	return

@ light, but the door is still shut
EmberlineTunnel_LampsOn:
	setmetatile 35, 2, 276, TRUE
	setmetatile 6, 3, 274, TRUE
	setmetatile 32, 3, 280, TRUE
	setmetatile 35, 3, 277, TRUE
	setmetatile 6, 4, 275, TRUE
	setmetatile 8, 4, 280, TRUE
	setmetatile 15, 5, 280, TRUE
	setmetatile 25, 11, 281, FALSE
	setmetatile 26, 11, 282, FALSE
	setmetatile 25, 12, 283, TRUE
	setmetatile 26, 12, 284, TRUE
	setmetatile 10, 18, 280, TRUE
	setmetatile 17, 18, 280, TRUE
	setmetatile 25, 18, 280, TRUE
	setmetatile 32, 18, 280, TRUE
	setmetatile 6, 21, 278, FALSE
	setmetatile 6, 22, 279, TRUE
	setmetatile 33, 22, 285, TRUE
	return

EmberlineTunnel_FuseRed::
	lockall
	goto_if_set FLAG_TUNNEL_FUSE_RED, EmberlineTunnel_FuseDone
	msgbox EmberlineTunnel_FuseRed_Text, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	delay 20
	playse SE_SWITCH
	call EmberlineTunnel_RedOn
	special DrawWholeMapView
	setflag FLAG_TUNNEL_FUSE_RED
	delay 20
	goto EmberlineTunnel_FuseCount

EmberlineTunnel_FuseYellow::
	lockall
	goto_if_set FLAG_TUNNEL_FUSE_YELLOW, EmberlineTunnel_FuseDone
	msgbox EmberlineTunnel_FuseYellow_Text, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	delay 20
	playse SE_SWITCH
	call EmberlineTunnel_YellowOn
	special DrawWholeMapView
	setflag FLAG_TUNNEL_FUSE_YELLOW
	delay 20
	goto EmberlineTunnel_FuseCount

EmberlineTunnel_FuseBlue::
	lockall
	goto_if_set FLAG_TUNNEL_FUSE_BLUE, EmberlineTunnel_FuseDone
	msgbox EmberlineTunnel_FuseBlue_Text, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	delay 20
	playse SE_SWITCH
	call EmberlineTunnel_BlueOn
	special DrawWholeMapView
	setflag FLAG_TUNNEL_FUSE_BLUE
	delay 20
	goto EmberlineTunnel_FuseCount

EmberlineTunnel_FuseDone:
	msgbox EmberlineTunnel_FuseDone_Text, MSGBOX_DEFAULT
	releaseall
	end

EmberlineTunnel_FuseCount:
	setvar VAR_TEMP_1, 0
	call_if_set FLAG_TUNNEL_FUSE_RED, EmberlineTunnel_CountUp
	call_if_set FLAG_TUNNEL_FUSE_YELLOW, EmberlineTunnel_CountUp
	call_if_set FLAG_TUNNEL_FUSE_BLUE, EmberlineTunnel_CountUp
	playse SE_M_CHARGE
	goto_if_eq VAR_TEMP_1, 1, EmberlineTunnel_Fuse1
	goto_if_eq VAR_TEMP_1, 2, EmberlineTunnel_Fuse2
	animateflash 0
	setflashlevel 0
	call EmberlineTunnel_LampsOn
	special DrawWholeMapView
	setvar VAR_MOUNTAIN_STATE, 4
	waitse
	playfanfare MUS_OBTAIN_ITEM
	message EmberlineTunnel_AllOn_Text
	waitfanfare
	waitmessage
	waitbuttonpress
	closemessage
	playse SE_M_EARTHQUAKE
	setvar VAR_0x8004, 0
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 8
	setvar VAR_0x8007, 4
	special ShakeCamera
	waitstate
	call EmberlineTunnel_AllOn
	special DrawWholeMapView
	msgbox EmberlineTunnel_Door_Text, MSGBOX_DEFAULT
	clearflag FLAG_TEMP_12
	addobject LOCALID_TUNNEL_FRIEND
	releaseall
	end
EmberlineTunnel_Fuse1:
	animateflash 3
	setflashlevel 3
	msgbox EmberlineTunnel_Fuse1_Text, MSGBOX_DEFAULT
	releaseall
	end
EmberlineTunnel_Fuse2:
	animateflash 1
	setflashlevel 1
	msgbox EmberlineTunnel_Fuse2_Text, MSGBOX_DEFAULT
	releaseall
	end

EmberlineTunnel_Electabuzz::
	lockall
	waitse
	playmoncry SPECIES_ELECTABUZZ, CRY_MODE_ENCOUNTER
	msgbox EmberlineTunnel_Electabuzz_Text, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_ELECTABUZZ, 34, ITEM_ELECTIRIZER
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, EmberlineTunnel_ElectabuzzStays
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, EmberlineTunnel_ElectabuzzStays
	setflag FLAG_TUNNEL_ELECTABUZZ
	removeobject LOCALID_TUNNEL_ELECTABUZZ
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, EmberlineTunnel_ElectabuzzStays
	msgbox EmberlineTunnel_ElectabuzzLeft_Text, MSGBOX_DEFAULT
EmberlineTunnel_ElectabuzzStays:
	releaseall
	end

EmberlineTunnel_Friend::
	lock
	faceplayer
	call Friend_FaceHappy
	msgbox EmberlineTunnel_Friend_Text, MSGBOX_DEFAULT
	release
	end

EmberlineTunnel_Desk::
	lockall
	goto_if_ge VAR_MOUNTAIN_STATE, 4, EmberlineTunnel_DeskOn
	msgbox EmberlineTunnel_DeskOff_Text, MSGBOX_DEFAULT
	releaseall
	end
EmberlineTunnel_DeskOn:
	msgbox EmberlineTunnel_DeskOn_Text, MSGBOX_DEFAULT
	releaseall
	end

EmberlineTunnel_Turbine::
	lockall
	goto_if_ge VAR_MOUNTAIN_STATE, 4, EmberlineTunnel_TurbineOn
	msgbox EmberlineTunnel_TurbineOff_Text, MSGBOX_DEFAULT
	releaseall
	end
EmberlineTunnel_TurbineOn:
	msgbox EmberlineTunnel_TurbineOn_Text, MSGBOX_DEFAULT
	releaseall
	end

EmberlineTunnel_Door::
	msgbox EmberlineTunnel_DoorShut_Text, MSGBOX_SIGN
	end

EmberlineTunnel_FuseRed_Text:
	.string "The RED fuse box. The main fuse hangs\n"
	.string "loose in its socket.\p"
	.string "{PLAYER} pushed it back in.$"

EmberlineTunnel_FuseYellow_Text:
	.string "The YELLOW fuse box. Something has\n"
	.string "chewed on the wires, but they hold.\p"
	.string "{PLAYER} pushed the fuse back in.$"

EmberlineTunnel_FuseBlue_Text:
	.string "The BLUE fuse box. The fuse lies on\n"
	.string "the ground below it.\p"
	.string "{PLAYER} pushed it back in.$"

EmberlineTunnel_FuseDone_Text:
	.string "The fuse sits tight. The little lamp\n"
	.string "is green.$"

EmberlineTunnel_Fuse1_Text:
	.string "A few lamps wake up! It is not so\n"
	.string "dark anymore.\p"
	.string "Two boxes to go. The cables on the\n"
	.string "floor should lead there.$"

EmberlineTunnel_Fuse2_Text:
	.string "More light! One more fuse box, and\n"
	.string "the turbine should turn again.$"

EmberlineTunnel_AllOn_Text:
	.string "The whole tunnel lights up, and the\n"
	.string "great turbine starts to turn!$"

EmberlineTunnel_Door_Text:
	.string "Somewhere in the turbine hall, a\n"
	.string "heavy door is sliding open…$"

EmberlineTunnel_Electabuzz_Text:
	.string "An ELECTABUZZ is having the yellow\n"
	.string "cable for lunch! It is not sharing!$"

EmberlineTunnel_ElectabuzzLeft_Text:
	.string "ELECTABUZZ ran off, still chewing.$"

EmberlineTunnel_Friend_Text:
	.string "{PLAYER}! Was that you with the\n"
	.string "lights? I was feeling my way along\l"
	.string "the wall like a DIGLETT!\p"
	.string "This door is on no plan of the town.\n"
	.string "But it is on Dad's map.\p"
	.string "You go first. No, I am not scared.\n"
	.string "You just have the better shoes.$"

EmberlineTunnel_DeskOff_Text:
	.string "A control desk. Every lamp is dark.\p"
	.string "A note: “Red in the west, yellow in\n"
	.string "the east, blue in the south.”$"

EmberlineTunnel_DeskOn_Text:
	.string "All three lamps are lit. The turbine\n"
	.string "runs as if it had never stopped.$"

EmberlineTunnel_TurbineOff_Text:
	.string "A turbine as big as a house. It runs\n"
	.string "on the heat of the mountain.\p"
	.string "Right now it does not run at all.$"

EmberlineTunnel_TurbineOn_Text:
	.string "The air hums. You can feel it in your\n"
	.string "teeth.$"

EmberlineTunnel_DoorShut_Text:
	.string "A steel door with no handle and no\n"
	.string "sign. It needs power to open.$"

EmberlineTunnel_Rack::
	msgbox EmberlineTunnel_Rack_Text, MSGBOX_SIGN
	end

EmberlineTunnel_Rack_Text:
	.string "The shelf for spare RELAYS. Every\n"
	.string "single one is gone.\p"
	.string "In the dust you see where they stood.\n"
	.string "Somebody took them not long ago.$"

EmberlineTunnel_Garth::
	trainerbattle_single TRAINER_TUNNEL_GARTH, EmberlineTunnel_Garth_Hi, EmberlineTunnel_Garth_Lose
	msgbox EmberlineTunnel_Garth_After, MSGBOX_AUTOCLOSE
	end

EmberlineTunnel_Garth_Hi:
	.string "Who is there? Friend, foe or lunch?$"

EmberlineTunnel_Garth_Lose:
	.string "Definitely not lunch.$"

EmberlineTunnel_Garth_After:
	.string "Follow the cables on the floor. That\n"
	.string "is how I found my way in.\p"
	.string "Out is another story.$"

EmberlineTunnel_Juno::
	trainerbattle_single TRAINER_TUNNEL_JUNO, EmberlineTunnel_Juno_Hi, EmberlineTunnel_Juno_Lose
	msgbox EmberlineTunnel_Juno_After, MSGBOX_AUTOCLOSE
	end

EmberlineTunnel_Juno_Hi:
	.string "My torch gave up an hour ago. I am\n"
	.string "battling by ear!$"

EmberlineTunnel_Juno_Lose:
	.string "I heard that one coming…$"

EmberlineTunnel_Juno_After:
	.string "Something with big teeth sits in the\n"
	.string "east room. It crackles.$"

