CorruptedWorld_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, CorruptedWorld_OnLoad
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
	setmetatile 26, 14, 260, TRUE
	setmetatile 27, 14, 261, TRUE
	setmetatile 28, 14, 261, TRUE
	setmetatile 29, 14, 261, TRUE
	setmetatile 30, 14, 261, TRUE
	setmetatile 31, 14, 261, TRUE
	setmetatile 32, 14, 261, TRUE
	setmetatile 33, 14, 261, TRUE
	setmetatile 34, 14, 262, TRUE
	setmetatile 35, 14, 263, TRUE
	setmetatile 26, 15, 281, TRUE
	setmetatile 27, 15, 282, TRUE
	setmetatile 28, 15, 282, TRUE
	setmetatile 29, 15, 282, TRUE
	setmetatile 30, 15, 282, TRUE
	setmetatile 31, 15, 282, TRUE
	setmetatile 32, 15, 282, TRUE
	setmetatile 33, 15, 282, TRUE
	setmetatile 34, 15, 283, TRUE
	setmetatile 35, 15, 284, TRUE
	setmetatile 25, 39, 728, TRUE
	setmetatile 26, 39, 729, TRUE
	setmetatile 27, 39, 730, TRUE
	setmetatile 28, 39, 731, TRUE
	setmetatile 29, 39, 732, TRUE
	setmetatile 30, 39, 733, TRUE
	setmetatile 31, 39, 734, TRUE
	setmetatile 32, 39, 735, TRUE
	setmetatile 33, 39, 262, TRUE
	setmetatile 25, 40, 743, TRUE
	setmetatile 26, 40, 744, TRUE
	setmetatile 27, 40, 745, TRUE
	setmetatile 28, 40, 746, TRUE
	setmetatile 29, 40, 747, TRUE
	setmetatile 30, 40, 748, TRUE
	setmetatile 31, 40, 749, TRUE
	setmetatile 32, 40, 750, TRUE
	setmetatile 33, 40, 751, TRUE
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
	setmetatile 53, 56, 260, TRUE
	setmetatile 54, 56, 261, TRUE
	setmetatile 55, 56, 261, TRUE
	setmetatile 56, 56, 261, TRUE
	setmetatile 57, 56, 262, TRUE
	setmetatile 53, 57, 281, TRUE
	setmetatile 54, 57, 282, TRUE
	setmetatile 55, 57, 282, TRUE
	setmetatile 56, 57, 282, TRUE
	setmetatile 57, 57, 962, TRUE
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
	setmetatile 49, 41, 768, TRUE
	setmetatile 50, 41, 769, TRUE
	setmetatile 51, 41, 770, TRUE
	setmetatile 52, 41, 771, TRUE
	setmetatile 53, 41, 771, TRUE
	setmetatile 54, 41, 771, TRUE
	setmetatile 55, 41, 771, TRUE
	setmetatile 56, 41, 771, TRUE
	setmetatile 57, 41, 771, TRUE
	setmetatile 58, 41, 771, TRUE
	setmetatile 59, 41, 772, TRUE
	setmetatile 47, 42, 779, TRUE
	setmetatile 48, 42, 780, TRUE
	setmetatile 49, 42, 781, TRUE
	setmetatile 50, 42, 782, TRUE
	setmetatile 51, 42, 783, TRUE
	setmetatile 52, 42, 784, TRUE
	setmetatile 53, 42, 784, TRUE
	setmetatile 54, 42, 784, TRUE
	setmetatile 55, 42, 784, TRUE
	setmetatile 56, 42, 784, TRUE
	setmetatile 57, 42, 784, TRUE
	setmetatile 58, 42, 784, TRUE
	setmetatile 59, 42, 785, TRUE
	setmetatile 47, 43, 798, TRUE
	setmetatile 48, 43, 799, TRUE
	setmetatile 47, 44, 810, TRUE
	setmetatile 48, 44, 811, TRUE
	setmetatile 47, 45, 825, TRUE
	setmetatile 48, 45, 826, TRUE
	setmetatile 18, 46, 831, TRUE
	setmetatile 19, 46, 780, TRUE
	setmetatile 47, 46, 842, TRUE
	setmetatile 48, 46, 843, TRUE
	setmetatile 18, 47, 848, TRUE
	setmetatile 19, 47, 849, TRUE
	setmetatile 47, 47, 857, TRUE
	setmetatile 48, 47, 843, TRUE
	setmetatile 18, 48, 866, TRUE
	setmetatile 19, 48, 867, TRUE
	setmetatile 47, 48, 872, TRUE
	setmetatile 48, 48, 873, TRUE
	setmetatile 18, 49, 857, TRUE
	setmetatile 19, 49, 879, TRUE
	setmetatile 47, 49, 885, TRUE
	setmetatile 48, 49, 886, TRUE
	setmetatile 18, 50, 891, TRUE
	setmetatile 19, 50, 892, TRUE
	setmetatile 18, 51, 900, TRUE
	setmetatile 19, 51, 901, TRUE
	setmetatile 18, 52, 900, TRUE
	setmetatile 19, 52, 901, TRUE
	setmetatile 18, 53, 920, TRUE
	setmetatile 19, 53, 921, TRUE
	setmetatile 18, 54, 936, TRUE
	setmetatile 19, 54, 937, TRUE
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

