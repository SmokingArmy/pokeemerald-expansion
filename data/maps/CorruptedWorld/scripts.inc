CorruptedWorld_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, CorruptedWorld_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, CorruptedWorld_OnFrame
	.byte 0

CorruptedWorld_OnLoad:
	call_if_set FLAG_CORRUPTED_BLUE_BRIDGES, CorruptedWorld_BlueOn
	end

@ One colour of light bridge is up at a time. Every console flips them.
CorruptedWorld_Console::
	lockall
	playse SE_PC_LOGIN
	delay 20
	goto_if_set FLAG_CORRUPTED_BLUE_BRIDGES, CorruptedWorld_ToPink
	setflag FLAG_CORRUPTED_BLUE_BRIDGES
	call CorruptedWorld_BlueOn
	special DrawWholeMapView
	playse SE_M_CHARGE
	delay 30
	msgbox CorruptedWorld_TextBlue, MSGBOX_DEFAULT
	releaseall
	end
CorruptedWorld_ToPink:
	clearflag FLAG_CORRUPTED_BLUE_BRIDGES
	call CorruptedWorld_PinkOn
	special DrawWholeMapView
	playse SE_M_CHARGE
	delay 30
	msgbox CorruptedWorld_TextPink, MSGBOX_DEFAULT
	releaseall
	end

CorruptedWorld_Sign::
	msgbox CorruptedWorld_TextSign, MSGBOX_SIGN
	end

CorruptedWorld_GateSign::
	msgbox CorruptedWorld_TextGateSign, MSGBOX_SIGN
	end

@ The villain's planet is behind this gate. It opens later in the story.
CorruptedWorld_Gate::
	lockall
	goto_if_eq VAR_CROWN_STATE, 6, CorruptedWorld_GateCall
	goto_if_ge VAR_CROWN_STATE, 8, CorruptedWorld_GateOpen
	msgbox CorruptedWorld_TextGate, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, CorruptedWorld_StepBack
	waitmovement LOCALID_PLAYER
	releaseall
	end
CorruptedWorld_StepBack:
	walk_down
	step_end

CorruptedWorld_TextBlue:
	.string "The blue bridges light up.\n"
	.string "The pink ones go dark.$"
CorruptedWorld_TextPink:
	.string "The pink bridges light up.\n"
	.string "The blue ones go dark.$"
CorruptedWorld_TextSign:
	.string "The light bridges run on one line.\n"
	.string "Blue or pink. Never both.$"
CorruptedWorld_TextGateSign:
	.string "The screen flickers. One word is left:\n"
	.string "“HIS.”$"
CorruptedWorld_TextGate:
	.string "The gate won't open.\n"
	.string "Something on the other side is awake…$"

CorruptedWorld_BlueOn:
	setmetatile 26, 14, 264, TRUE
	setmetatile 27, 14, 265, TRUE
	setmetatile 28, 14, 265, TRUE
	setmetatile 29, 14, 265, TRUE
	setmetatile 30, 14, 265, TRUE
	setmetatile 31, 14, 265, TRUE
	setmetatile 32, 14, 265, TRUE
	setmetatile 33, 14, 265, TRUE
	setmetatile 34, 14, 266, TRUE
	setmetatile 35, 14, 267, TRUE
	setmetatile 26, 15, 286, TRUE
	setmetatile 27, 15, 287, TRUE
	setmetatile 28, 15, 287, TRUE
	setmetatile 29, 15, 287, TRUE
	setmetatile 30, 15, 287, TRUE
	setmetatile 31, 15, 287, TRUE
	setmetatile 32, 15, 287, TRUE
	setmetatile 33, 15, 287, TRUE
	setmetatile 34, 15, 288, TRUE
	setmetatile 35, 15, 289, TRUE
	setmetatile 25, 39, 724, TRUE
	setmetatile 26, 39, 725, TRUE
	setmetatile 27, 39, 726, TRUE
	setmetatile 28, 39, 727, TRUE
	setmetatile 29, 39, 728, TRUE
	setmetatile 30, 39, 729, TRUE
	setmetatile 31, 39, 730, TRUE
	setmetatile 32, 39, 731, TRUE
	setmetatile 33, 39, 266, TRUE
	setmetatile 25, 40, 739, TRUE
	setmetatile 26, 40, 740, TRUE
	setmetatile 27, 40, 741, TRUE
	setmetatile 28, 40, 742, TRUE
	setmetatile 29, 40, 743, TRUE
	setmetatile 30, 40, 744, TRUE
	setmetatile 31, 40, 745, TRUE
	setmetatile 32, 40, 746, TRUE
	setmetatile 33, 40, 747, TRUE
	setmetatile 49, 41, 1010, FALSE
	setmetatile 50, 41, 1010, FALSE
	setmetatile 51, 41, 1010, FALSE
	setmetatile 52, 41, 1010, FALSE
	setmetatile 53, 41, 1010, FALSE
	setmetatile 54, 41, 1010, FALSE
	setmetatile 55, 41, 1010, FALSE
	setmetatile 56, 41, 1010, FALSE
	setmetatile 57, 41, 1010, FALSE
	setmetatile 58, 41, 1010, FALSE
	setmetatile 59, 41, 1010, FALSE
	setmetatile 47, 42, 1006, FALSE
	setmetatile 48, 42, 1007, FALSE
	setmetatile 49, 42, 1011, FALSE
	setmetatile 50, 42, 1011, FALSE
	setmetatile 51, 42, 1011, FALSE
	setmetatile 52, 42, 1011, FALSE
	setmetatile 53, 42, 1011, FALSE
	setmetatile 54, 42, 1011, FALSE
	setmetatile 55, 42, 1011, FALSE
	setmetatile 56, 42, 1011, FALSE
	setmetatile 57, 42, 1011, FALSE
	setmetatile 58, 42, 1011, FALSE
	setmetatile 59, 42, 1011, FALSE
	setmetatile 47, 43, 1006, FALSE
	setmetatile 48, 43, 1007, FALSE
	setmetatile 47, 44, 1006, FALSE
	setmetatile 48, 44, 1007, FALSE
	setmetatile 47, 45, 1006, FALSE
	setmetatile 48, 45, 1007, FALSE
	setmetatile 18, 46, 1006, FALSE
	setmetatile 19, 46, 1007, FALSE
	setmetatile 47, 46, 1006, FALSE
	setmetatile 48, 46, 1007, FALSE
	setmetatile 18, 47, 1006, FALSE
	setmetatile 19, 47, 1007, FALSE
	setmetatile 47, 47, 1006, FALSE
	setmetatile 48, 47, 1007, FALSE
	setmetatile 18, 48, 1006, FALSE
	setmetatile 19, 48, 1007, FALSE
	setmetatile 47, 48, 1006, FALSE
	setmetatile 48, 48, 1007, FALSE
	setmetatile 18, 49, 1006, FALSE
	setmetatile 19, 49, 1007, FALSE
	setmetatile 47, 49, 1006, FALSE
	setmetatile 48, 49, 1007, FALSE
	setmetatile 18, 50, 1006, FALSE
	setmetatile 19, 50, 1007, FALSE
	setmetatile 18, 51, 1006, FALSE
	setmetatile 19, 51, 1007, FALSE
	setmetatile 18, 52, 1006, FALSE
	setmetatile 19, 52, 1007, FALSE
	setmetatile 18, 53, 1006, FALSE
	setmetatile 19, 53, 1007, FALSE
	setmetatile 18, 54, 1006, FALSE
	setmetatile 19, 54, 1007, FALSE
	setmetatile 53, 56, 264, TRUE
	setmetatile 54, 56, 265, TRUE
	setmetatile 55, 56, 265, TRUE
	setmetatile 56, 56, 265, TRUE
	setmetatile 57, 56, 266, TRUE
	setmetatile 53, 57, 286, TRUE
	setmetatile 54, 57, 287, TRUE
	setmetatile 55, 57, 287, TRUE
	setmetatile 56, 57, 287, TRUE
	setmetatile 57, 57, 960, TRUE
	return

CorruptedWorld_PinkOn:
	setmetatile 26, 14, 1008, FALSE
	setmetatile 27, 14, 1008, FALSE
	setmetatile 28, 14, 1008, FALSE
	setmetatile 29, 14, 1008, FALSE
	setmetatile 30, 14, 1008, FALSE
	setmetatile 31, 14, 1008, FALSE
	setmetatile 32, 14, 1008, FALSE
	setmetatile 33, 14, 1008, FALSE
	setmetatile 34, 14, 1008, FALSE
	setmetatile 35, 14, 1008, FALSE
	setmetatile 26, 15, 1009, FALSE
	setmetatile 27, 15, 1009, FALSE
	setmetatile 28, 15, 1009, FALSE
	setmetatile 29, 15, 1009, FALSE
	setmetatile 30, 15, 1009, FALSE
	setmetatile 31, 15, 1009, FALSE
	setmetatile 32, 15, 1009, FALSE
	setmetatile 33, 15, 1009, FALSE
	setmetatile 34, 15, 1009, FALSE
	setmetatile 35, 15, 1009, FALSE
	setmetatile 25, 39, 1008, FALSE
	setmetatile 26, 39, 1008, FALSE
	setmetatile 27, 39, 1008, FALSE
	setmetatile 28, 39, 1008, FALSE
	setmetatile 29, 39, 1008, FALSE
	setmetatile 30, 39, 1008, FALSE
	setmetatile 31, 39, 1008, FALSE
	setmetatile 32, 39, 1008, FALSE
	setmetatile 33, 39, 1008, FALSE
	setmetatile 25, 40, 1009, FALSE
	setmetatile 26, 40, 1009, FALSE
	setmetatile 27, 40, 1009, FALSE
	setmetatile 28, 40, 1009, FALSE
	setmetatile 29, 40, 1009, FALSE
	setmetatile 30, 40, 1009, FALSE
	setmetatile 31, 40, 1009, FALSE
	setmetatile 32, 40, 1009, FALSE
	setmetatile 33, 40, 1009, FALSE
	setmetatile 49, 41, 761, TRUE
	setmetatile 50, 41, 762, TRUE
	setmetatile 51, 41, 763, TRUE
	setmetatile 52, 41, 764, TRUE
	setmetatile 53, 41, 764, TRUE
	setmetatile 54, 41, 764, TRUE
	setmetatile 55, 41, 764, TRUE
	setmetatile 56, 41, 764, TRUE
	setmetatile 57, 41, 764, TRUE
	setmetatile 58, 41, 764, TRUE
	setmetatile 59, 41, 765, TRUE
	setmetatile 47, 42, 773, TRUE
	setmetatile 48, 42, 774, TRUE
	setmetatile 49, 42, 775, TRUE
	setmetatile 50, 42, 776, TRUE
	setmetatile 51, 42, 777, TRUE
	setmetatile 52, 42, 778, TRUE
	setmetatile 53, 42, 778, TRUE
	setmetatile 54, 42, 778, TRUE
	setmetatile 55, 42, 778, TRUE
	setmetatile 56, 42, 778, TRUE
	setmetatile 57, 42, 778, TRUE
	setmetatile 58, 42, 778, TRUE
	setmetatile 59, 42, 779, TRUE
	setmetatile 47, 43, 791, TRUE
	setmetatile 48, 43, 792, TRUE
	setmetatile 47, 44, 803, TRUE
	setmetatile 48, 44, 804, TRUE
	setmetatile 47, 45, 821, TRUE
	setmetatile 48, 45, 822, TRUE
	setmetatile 18, 46, 827, TRUE
	setmetatile 19, 46, 774, TRUE
	setmetatile 47, 46, 839, TRUE
	setmetatile 48, 46, 840, TRUE
	setmetatile 18, 47, 846, TRUE
	setmetatile 19, 47, 847, TRUE
	setmetatile 47, 47, 855, TRUE
	setmetatile 48, 47, 840, TRUE
	setmetatile 18, 48, 864, TRUE
	setmetatile 19, 48, 865, TRUE
	setmetatile 47, 48, 870, TRUE
	setmetatile 48, 48, 871, TRUE
	setmetatile 18, 49, 855, TRUE
	setmetatile 19, 49, 877, TRUE
	setmetatile 47, 49, 883, TRUE
	setmetatile 48, 49, 884, TRUE
	setmetatile 18, 50, 888, TRUE
	setmetatile 19, 50, 889, TRUE
	setmetatile 18, 51, 896, TRUE
	setmetatile 19, 51, 897, TRUE
	setmetatile 18, 52, 896, TRUE
	setmetatile 19, 52, 897, TRUE
	setmetatile 18, 53, 915, TRUE
	setmetatile 19, 53, 916, TRUE
	setmetatile 18, 54, 929, TRUE
	setmetatile 19, 54, 930, TRUE
	setmetatile 53, 56, 1008, FALSE
	setmetatile 54, 56, 1008, FALSE
	setmetatile 55, 56, 1008, FALSE
	setmetatile 56, 56, 1008, FALSE
	setmetatile 57, 56, 1008, FALSE
	setmetatile 53, 57, 1009, FALSE
	setmetatile 54, 57, 1009, FALSE
	setmetatile 55, 57, 1009, FALSE
	setmetatile 56, 57, 1009, FALSE
	setmetatile 57, 57, 1009, FALSE
	return

CorruptedWorld_OnFrame:
	map_script_2 VAR_CROWN_STATE, 5, CorruptedWorld_Arrive
	.2byte 0

CorruptedWorld_Arrive:
	lockall
	setvar VAR_CROWN_STATE, 6
	delay 50
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox CorruptedWorld_Arrive_0, MSGBOX_DEFAULT
	msgbox CorruptedWorld_Arrive_1, MSGBOX_DEFAULT
	call Nexus_HangUp
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox CorruptedWorld_Arrive_2, MSGBOX_DEFAULT
	hidemugshot
	releaseall
	end

CorruptedWorld_GateCall:
	msgbox CorruptedWorld_TextGate, MSGBOX_DEFAULT
	call Nexus_Ring
	msgbox CorruptedWorld_Gate_0, MSGBOX_DEFAULT
	msgbox CorruptedWorld_Gate_1, MSGBOX_DEFAULT
	setvar VAR_CROWN_STATE, 7
	call Nexus_HangUp
	applymovement LOCALID_PLAYER, CorruptedWorld_StepBack
	waitmovement LOCALID_PLAYER
	releaseall
	end

@ The way back to HQ
CorruptedWorld_Home::
	lockall
	msgbox CorruptedWorld_Home_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, CorruptedWorld_HomeNo
	closemessage
	playse SE_WARP_OUT
	fadescreen FADE_TO_WHITE
	warpsilent MAP_NEBULANE_BASE_HQ, 21, 9
	waitstate
	releaseall
	end
CorruptedWorld_HomeNo:
	closemessage
	applymovement LOCALID_PLAYER, CorruptedWorld_StepRight
	waitmovement LOCALID_PLAYER
	releaseall
	end
CorruptedWorld_StepRight:
	walk_right
	step_end

CorruptedWorld_Arrive_0:
	.string "{PLAYER}? Can you h… me? Good. The\n"
	.string "bridges sh… one power line. Use the\l"
	.string "consoles. Blue or pink, never both.$"

CorruptedWorld_Arrive_1:
	.string "I keep the way back open for as long as\n"
	.string "I can. Follow the li…$"

CorruptedWorld_Arrive_2:
	.string "Hold on, LUMINEX. I am coming.$"

CorruptedWorld_Gate_0:
	.string "DAD: You found it! I can see it on my\n"
	.string "screen. That gate is his, no doubt. It\l"
	.string "only opens for HIS signature.$"

CorruptedWorld_Gate_1:
	.string "DAD: But I know his handwriting. I can\n"
	.string "cut you a key.\p"
	.string "DAD: Come back to HQ. By the time you\n"
	.string "are here, it will be ready.$"

CorruptedWorld_Home_0:
	.string "The ring that leads back to HQ. Go\n"
	.string "through?$"

CorruptedWorld_GateOpen:
	call_if_eq VAR_CROWN_STATE, 8, CorruptedWorld_GateFirst
	playse SE_WARP_IN
	fadescreen FADE_TO_WHITE
	warpsilent MAP_STILLWORLD, 30, 70
	waitstate
	releaseall
	end
CorruptedWorld_GateFirst:
	msgbox CorruptedWorld_GateOpen_0, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	delay 30
	playse SE_CLICK
	delay 20
	playse SE_CLICK
	delay 20
	msgbox CorruptedWorld_GateOpen_1, MSGBOX_DEFAULT
	closemessage
	special PortalFlash
	return

CorruptedWorld_GateOpen_0:
	.string "You hold up the FALSE SIGNATURE.$"

CorruptedWorld_GateOpen_1:
	.string "The screen thinks for a very long time.\n"
	.string "“WELCOME HOME.”$"

