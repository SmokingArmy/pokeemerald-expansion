Emberline_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, EmberGym_OnLoad
	.byte 0

@ VAR_TEMP_9: 1 when every belt runs the other way
EmberGym_OnLoad:
	call_if_eq VAR_TEMP_9, 1, EmberGym_BeltsBack
	end

EmberGym_BeltsFirst:
	setmetatile 4, 5, 66, FALSE
	setmetatile 4, 6, 79, TRUE
	setmetatile 8, 8, 97, FALSE
	setmetatile 9, 8, 98, FALSE
	setmetatile 10, 8, 99, FALSE
	setmetatile 1, 9, 101, TRUE
	setmetatile 8, 9, 97, FALSE
	setmetatile 9, 9, 98, FALSE
	setmetatile 10, 9, 99, FALSE
	setmetatile 17, 9, 101, TRUE
	setmetatile 1, 10, 102, TRUE
	setmetatile 17, 10, 115, TRUE
	setmetatile 6, 11, 118, FALSE
	setmetatile 12, 11, 118, FALSE
	setmetatile 6, 12, 125, FALSE
	setmetatile 12, 12, 125, FALSE
	setmetatile 2, 14, 97, FALSE
	setmetatile 3, 14, 99, FALSE
	setmetatile 15, 14, 140, FALSE
	setmetatile 16, 14, 141, FALSE
	setmetatile 2, 15, 97, FALSE
	setmetatile 3, 15, 99, FALSE
	setmetatile 15, 15, 140, FALSE
	setmetatile 16, 15, 141, FALSE
	setmetatile 2, 16, 97, FALSE
	setmetatile 3, 16, 99, FALSE
	setmetatile 15, 16, 140, FALSE
	setmetatile 16, 16, 141, FALSE
	setmetatile 3, 21, 97, FALSE
	setmetatile 4, 21, 99, FALSE
	setmetatile 14, 21, 140, FALSE
	setmetatile 15, 21, 141, FALSE
	setmetatile 3, 22, 97, FALSE
	setmetatile 4, 22, 99, FALSE
	setmetatile 14, 22, 140, FALSE
	setmetatile 15, 22, 141, FALSE
	setmetatile 3, 23, 97, FALSE
	setmetatile 4, 23, 99, FALSE
	setmetatile 7, 23, 101, TRUE
	setmetatile 14, 23, 140, FALSE
	setmetatile 15, 23, 141, FALSE
	setmetatile 7, 24, 182, TRUE
	return

EmberGym_BeltsBack:
	setmetatile 4, 5, 193, FALSE
	setmetatile 4, 6, 194, TRUE
	setmetatile 8, 8, 140, FALSE
	setmetatile 9, 8, 195, FALSE
	setmetatile 10, 8, 141, FALSE
	setmetatile 1, 9, 196, TRUE
	setmetatile 8, 9, 140, FALSE
	setmetatile 9, 9, 195, FALSE
	setmetatile 10, 9, 141, FALSE
	setmetatile 17, 9, 196, TRUE
	setmetatile 1, 10, 197, TRUE
	setmetatile 17, 10, 198, TRUE
	setmetatile 6, 11, 199, FALSE
	setmetatile 12, 11, 199, FALSE
	setmetatile 6, 12, 200, FALSE
	setmetatile 12, 12, 200, FALSE
	setmetatile 2, 14, 140, FALSE
	setmetatile 3, 14, 141, FALSE
	setmetatile 15, 14, 97, FALSE
	setmetatile 16, 14, 99, FALSE
	setmetatile 2, 15, 140, FALSE
	setmetatile 3, 15, 141, FALSE
	setmetatile 15, 15, 97, FALSE
	setmetatile 16, 15, 99, FALSE
	setmetatile 2, 16, 140, FALSE
	setmetatile 3, 16, 141, FALSE
	setmetatile 15, 16, 97, FALSE
	setmetatile 16, 16, 99, FALSE
	setmetatile 3, 21, 140, FALSE
	setmetatile 4, 21, 141, FALSE
	setmetatile 14, 21, 97, FALSE
	setmetatile 15, 21, 99, FALSE
	setmetatile 3, 22, 140, FALSE
	setmetatile 4, 22, 141, FALSE
	setmetatile 14, 22, 97, FALSE
	setmetatile 15, 22, 99, FALSE
	setmetatile 3, 23, 140, FALSE
	setmetatile 4, 23, 141, FALSE
	setmetatile 7, 23, 196, TRUE
	setmetatile 14, 23, 97, FALSE
	setmetatile 15, 23, 99, FALSE
	setmetatile 7, 24, 201, TRUE
	return

EmberGym_Lever::
	lockall
	msgbox EmberGym_Lever_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EmberGym_LeverEnd
	closemessage
	playse SE_CLICK
	delay 12
	playse SE_VEND
	goto_if_eq VAR_TEMP_9, 1, EmberGym_LeverFirst
	setvar VAR_TEMP_9, 1
	call EmberGym_BeltsBack
	goto EmberGym_LeverDone
EmberGym_LeverFirst:
	setvar VAR_TEMP_9, 0
	call EmberGym_BeltsFirst
EmberGym_LeverDone:
	special DrawWholeMapView
	delay 10
	playse SE_TRUCK_STOP
	delay 20
	waitse
EmberGym_LeverEnd:
	releaseall
	end

EmberGym_Lever_Text:
	.string "A heavy lever. It turns every belt\n"
	.string "in the hall around. Pull it?$"

EmberGym_Cobb::
	trainerbattle_single TRAINER_EMBER_COBB, EmberGym_Cobb_Hi, EmberGym_Cobb_Lose
	msgbox EmberGym_Cobb_After, MSGBOX_AUTOCLOSE
	end

EmberGym_Cobb_Hi:
	.string "Mind your shoes! The last pair\n"
	.string "melted right to the floor.$"

EmberGym_Cobb_Lose:
	.string "Cooled off…$"

EmberGym_Cobb_After:
	.string "The belts only listen to the levers,\n"
	.string "and the levers only listen to you.$"

EmberGym_Rosa::
	trainerbattle_single TRAINER_EMBER_ROSA, EmberGym_Rosa_Hi, EmberGym_Rosa_Lose
	msgbox EmberGym_Rosa_After, MSGBOX_AUTOCLOSE
	end

EmberGym_Rosa_Hi:
	.string "I train up here because the air is\n"
	.string "so hot that running is a workout!$"

EmberGym_Rosa_Lose:
	.string "Phew! Water break.$"

EmberGym_Rosa_After:
	.string "Stuck? Look at the lamps. Yellow and\n"
	.string "blue never run the same way.$"

EmberGym_Bruno::
	trainerbattle_single TRAINER_EMBER_BRUNO, EmberGym_Bruno_Hi, EmberGym_Bruno_Lose
	msgbox EmberGym_Bruno_After, MSGBOX_AUTOCLOSE
	end

EmberGym_Bruno_Hi:
	.string "Nobody gets to the big furnace\n"
	.string "without passing me!$"

EmberGym_Bruno_Lose:
	.string "Fine. You passed me.$"

EmberGym_Bruno_After:
	.string "ASHER has not lost his temper once in\n"
	.string "ten years. His TALONFLAME has.$"

EmberGym_Leader::
	lock
	faceplayer
	goto_if_set FLAG_BADGE05_GET, EmberGym_Reward
	trainerbattle_single TRAINER_EMBER_LEADER, EmberGym_Leader_Hi, EmberGym_Leader_Lose, EmberGym_Badge
	goto EmberGym_Badge

EmberGym_Badge:
	goto_if_set FLAG_BADGE05_GET, EmberGym_Reward
	setflag FLAG_BADGE05_GET
	message EmberGym_Badge_Text
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox EmberGym_Gift_Text, MSGBOX_DEFAULT
EmberGym_Reward:
	goto_if_set FLAG_EMBER_TM_RECEIVED, EmberGym_LeaderAfter
	giveitem ITEM_TM_OVERHEAT
	goto_if_eq VAR_RESULT, FALSE, EmberGym_LeaderAfter
	setflag FLAG_EMBER_TM_RECEIVED
EmberGym_LeaderAfter:
	msgbox EmberGym_LeaderAfter_Text, MSGBOX_DEFAULT
	release
	end

EmberGym_Guide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE05_GET, EmberGym_GuideWon
	msgbox EmberGym_Guide_Text, MSGBOX_DEFAULT
	release
	end

EmberGym_GuideWon:
	msgbox EmberGym_GuideWon_Text, MSGBOX_DEFAULT
	release
	end

EmberGym_Leader_Hi:
	.string "You took the long way. Good. People\n"
	.string "who rush in here lose their eyebrows.\p"
	.string "I am ASHER. I pour the rails this\n"
	.string "whole valley rides on.\p"
	.string "You want to know if iron is any good?\n"
	.string "You hit it. If it rings, it is ready.\p"
	.string "Let me hear you ring.$"

EmberGym_Leader_Lose:
	.string "Hah! Clear as a bell.$"

EmberGym_Badge_Text:
	.string "{PLAYER} received the EMBER BADGE!$"

EmberGym_Gift_Text:
	.string "ASHER: I cast that one myself, this\n"
	.string "morning. Careful, it is still warm.\p"
	.string "And here. OVERHEAT hits harder than\n"
	.string "I do, but it wears you out.$"

EmberGym_LeaderAfter_Text:
	.string "ASHER: Somebody pulled a relay out of\n"
	.string "my line, clean as a surgeon. That was\l"
	.string "no thief looking for scrap.\p"
	.string "Keep your eyes open in those tunnels.$"

EmberGym_Guide_Text:
	.string "Welcome to the EMBERLINE GYM! Warm,\n"
	.string "isn't it?\p"
	.string "The belts carry you one way only. Any\n"
	.string "lever turns all of them around.\p"
	.string "WATER, GROUND and ROCK moves put out\n"
	.string "FIRE types!$"

EmberGym_GuideWon_Text:
	.string "The EMBER BADGE! Do not put it in\n"
	.string "your pocket just yet.$"

