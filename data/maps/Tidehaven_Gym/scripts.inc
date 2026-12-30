Tidehaven_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, TideGym_OnLoad
	.byte 0

@ VAR_TEMP_9: 0 high water, the docks float; 1 low water, the sandbars lie dry
TideGym_OnLoad:
	call_if_eq VAR_TEMP_9, 1, TideGym_LowWater
	end

TideGym_LowWater:
	setmetatile 3, 7, 179, TRUE
	setmetatile 4, 7, 180, FALSE
	setmetatile 5, 7, 181, FALSE
	setmetatile 6, 7, 182, TRUE
	setmetatile 3, 8, 183, TRUE
	setmetatile 4, 8, 184, FALSE
	setmetatile 5, 8, 185, FALSE
	setmetatile 6, 8, 186, TRUE
	setmetatile 2, 9, 187, TRUE
	setmetatile 9, 9, 188, TRUE
	setmetatile 10, 9, 189, TRUE
	setmetatile 11, 9, 190, TRUE
	setmetatile 12, 9, 191, TRUE
	setmetatile 13, 9, 192, TRUE
	setmetatile 9, 10, 193, TRUE
	setmetatile 10, 10, 194, TRUE
	setmetatile 11, 10, 195, TRUE
	setmetatile 12, 10, 196, TRUE
	setmetatile 13, 10, 197, TRUE
	setmetatile 9, 11, 198, TRUE
	setmetatile 10, 11, 45, TRUE
	setmetatile 11, 11, 46, TRUE
	setmetatile 12, 11, 199, TRUE
	setmetatile 13, 11, 200, TRUE
	setmetatile 6, 13, 201, TRUE
	setmetatile 7, 13, 202, TRUE
	setmetatile 8, 13, 203, TRUE
	setmetatile 9, 13, 204, TRUE
	setmetatile 10, 13, 205, TRUE
	setmetatile 15, 13, 206, TRUE
	setmetatile 1, 14, 207, TRUE
	setmetatile 6, 14, 208, FALSE
	setmetatile 7, 14, 209, FALSE
	setmetatile 8, 14, 210, FALSE
	setmetatile 9, 14, 211, FALSE
	setmetatile 10, 14, 212, FALSE
	setmetatile 6, 15, 213, FALSE
	setmetatile 7, 15, 214, FALSE
	setmetatile 8, 15, 215, FALSE
	setmetatile 9, 15, 216, FALSE
	setmetatile 10, 15, 217, FALSE
	setmetatile 6, 16, 218, TRUE
	setmetatile 7, 16, 219, TRUE
	setmetatile 8, 16, 220, TRUE
	setmetatile 9, 16, 221, TRUE
	setmetatile 10, 16, 222, TRUE
	setmetatile 13, 16, 223, TRUE
	setmetatile 14, 16, 224, FALSE
	setmetatile 15, 16, 225, TRUE
	setmetatile 2, 17, 226, TRUE
	setmetatile 3, 17, 227, TRUE
	setmetatile 2, 18, 228, TRUE
	setmetatile 3, 18, 229, TRUE
	setmetatile 2, 19, 230, FALSE
	setmetatile 12, 20, 231, TRUE
	return

TideGym_HighWater:
	setmetatile 3, 7, 67, TRUE
	setmetatile 4, 7, 68, TRUE
	setmetatile 5, 7, 69, TRUE
	setmetatile 6, 7, 70, TRUE
	setmetatile 3, 8, 57, TRUE
	setmetatile 4, 8, 78, TRUE
	setmetatile 5, 8, 79, TRUE
	setmetatile 6, 8, 56, TRUE
	setmetatile 2, 9, 80, TRUE
	setmetatile 9, 9, 82, FALSE
	setmetatile 10, 9, 83, FALSE
	setmetatile 11, 9, 84, FALSE
	setmetatile 12, 9, 85, FALSE
	setmetatile 13, 9, 86, FALSE
	setmetatile 9, 10, 89, FALSE
	setmetatile 10, 10, 90, FALSE
	setmetatile 11, 10, 91, FALSE
	setmetatile 12, 10, 92, FALSE
	setmetatile 13, 10, 93, FALSE
	setmetatile 9, 11, 98, TRUE
	setmetatile 10, 11, 99, TRUE
	setmetatile 11, 11, 100, TRUE
	setmetatile 12, 11, 101, FALSE
	setmetatile 13, 11, 102, FALSE
	setmetatile 6, 13, 45, TRUE
	setmetatile 7, 13, 46, TRUE
	setmetatile 8, 13, 45, TRUE
	setmetatile 9, 13, 46, TRUE
	setmetatile 10, 13, 45, TRUE
	setmetatile 15, 13, 110, TRUE
	setmetatile 1, 14, 111, TRUE
	setmetatile 6, 14, 113, TRUE
	setmetatile 7, 14, 114, TRUE
	setmetatile 8, 14, 115, TRUE
	setmetatile 9, 14, 116, TRUE
	setmetatile 10, 14, 117, TRUE
	setmetatile 6, 15, 120, TRUE
	setmetatile 7, 15, 121, TRUE
	setmetatile 8, 15, 122, TRUE
	setmetatile 9, 15, 123, TRUE
	setmetatile 10, 15, 124, TRUE
	setmetatile 6, 16, 56, TRUE
	setmetatile 7, 16, 57, TRUE
	setmetatile 8, 16, 56, TRUE
	setmetatile 9, 16, 57, TRUE
	setmetatile 10, 16, 56, TRUE
	setmetatile 13, 16, 129, TRUE
	setmetatile 14, 16, 130, TRUE
	setmetatile 15, 16, 131, TRUE
	setmetatile 2, 17, 133, FALSE
	setmetatile 3, 17, 134, FALSE
	setmetatile 2, 18, 139, FALSE
	setmetatile 3, 18, 140, FALSE
	setmetatile 2, 19, 149, FALSE
	setmetatile 12, 20, 157, TRUE
	return

TideGym_Wheel::
	lockall
	goto_if_eq VAR_TEMP_9, 1, TideGym_WheelLow
	msgbox TideGym_AskLow_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TideGym_WheelEnd
	closemessage
	playse SE_VEND
	delay 20
	playse SE_M_WHIRLPOOL
	setvar VAR_TEMP_9, 1
	call TideGym_LowWater
	goto TideGym_WheelTurned

TideGym_WheelLow:
	msgbox TideGym_AskHigh_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TideGym_WheelEnd
	closemessage
	playse SE_VEND
	delay 20
	playse SE_M_WHIRLPOOL
	setvar VAR_TEMP_9, 0
	call TideGym_HighWater
TideGym_WheelTurned:
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 6
	setvar VAR_0x8007, 4
	special ShakeCamera
	special DrawWholeMapView
	waitstate
	waitse
TideGym_WheelEnd:
	releaseall
	end

TideGym_AskLow_Text:
	.string "The tide wheel. The water is high.\p"
	.string "Turn it and let the water out?$"

TideGym_AskHigh_Text:
	.string "The tide wheel. The water is low.\p"
	.string "Turn it and let the water in?$"

TideGym_Finley::
	trainerbattle_single TRAINER_TIDE_FINLEY, TideGym_Finley_Hi, TideGym_Finley_Lose
	msgbox TideGym_Finley_After, MSGBOX_AUTOCLOSE
	end

TideGym_Finley_Hi:
	.string "High water, low water, I swim\n"
	.string "through both!$"

TideGym_Finley_Lose:
	.string "Glub!$"

TideGym_Finley_After:
	.string "Low tide uncovers sand. High tide\n"
	.string "lifts wood. Look down before you\l"
	.string "turn a wheel.$"

TideGym_Maren::
	trainerbattle_single TRAINER_TIDE_MAREN, TideGym_Maren_Hi, TideGym_Maren_Lose
	msgbox TideGym_Maren_After, MSGBOX_AUTOCLOSE
	end

TideGym_Maren_Hi:
	.string "You kept your shoes dry this far?\n"
	.string "Let's fix that!$"

TideGym_Maren_Lose:
	.string "I'm all washed up!$"

TideGym_Maren_After:
	.string "There is something shiny on the\n"
	.string "little rock south of here.\p"
	.string "I keep missing the right tide.$"

TideGym_Otto::
	trainerbattle_single TRAINER_TIDE_OTTO, TideGym_Otto_Hi, TideGym_Otto_Lose
	msgbox TideGym_Otto_After, MSGBOX_AUTOCLOSE
	end

TideGym_Otto_Hi:
	.string "Halt! Nobody sees the captain\n"
	.string "without a battle!$"

TideGym_Otto_Lose:
	.string "Permission to pass…$"

TideGym_Otto_After:
	.string "One more turn of the wheel and\n"
	.string "you can walk right up to him.$"

TideGym_Leader::
	lock
	faceplayer
	goto_if_set FLAG_BADGE03_GET, TideGym_Reward
	trainerbattle_single TRAINER_TIDE_LEADER, TideGym_Leader_Hi, TideGym_Leader_Lose, TideGym_Badge
	goto TideGym_Badge

TideGym_Badge:
	goto_if_set FLAG_BADGE03_GET, TideGym_Reward
	setflag FLAG_BADGE03_GET
	call_if_lt VAR_FRIEND_STATE, 2, TideGym_FriendWaits
	message TideGym_Badge_Text
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox TideGym_Gift_Text, MSGBOX_DEFAULT
TideGym_Reward:
	goto_if_set FLAG_TIDE_TM_RECEIVED, TideGym_LeaderAfter
	giveitem ITEM_TM_WATER_PULSE
	goto_if_eq VAR_RESULT, FALSE, TideGym_LeaderAfter
	setflag FLAG_TIDE_TM_RECEIVED
TideGym_LeaderAfter:
	msgbox TideGym_LeaderAfter_Text, MSGBOX_DEFAULT
	release
	end

TideGym_FriendWaits:
	setvar VAR_FRIEND_STATE, 2
	return

TideGym_Guide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE03_GET, TideGym_GuideWon
	msgbox TideGym_Guide_Text, MSGBOX_DEFAULT
	release
	end

TideGym_GuideWon:
	msgbox TideGym_GuideWon_Text, MSGBOX_DEFAULT
	release
	end

TideGym_Leader_Hi:
	.string "Welcome aboard! CAPTAIN DELMAR,\n"
	.string "back from the open sea.\p"
	.string "The tide doesn't care who you are.\n"
	.string "It comes, it goes, and only the\l"
	.string "patient ones cross.\p"
	.string "You crossed. Now let's see if you\n"
	.string "can stand in a storm!$"

TideGym_Leader_Lose:
	.string "Ha! Swept clean off my own deck!$"

TideGym_Badge_Text:
	.string "{PLAYER} received the TIDE BADGE!$"

TideGym_Gift_Text:
	.string "DELMAR: You read the water well.\n"
	.string "Take this. WATER PULSE rolls out in\l"
	.string "rings and can leave a foe dizzy.$"

TideGym_LeaderAfter_Text:
	.string "DELMAR: Out there I saw a light under\n"
	.string "the waves. It blinked, like a signal.\p"
	.string "The sea keeps its secrets. For now.$"

TideGym_Guide_Text:
	.string "Welcome to the TIDEHAVEN GYM!\p"
	.string "Red wheels move the tide. High water\n"
	.string "lifts the docks, low water uncovers\l"
	.string "the sandbars.\p"
	.string "GRASS and ELECTRIC moves work\n"
	.string "wonders on WATER types!$"

TideGym_GuideWon_Text:
	.string "The TIDE BADGE! I cheered so loud\n"
	.string "that a WINGULL answered.$"

