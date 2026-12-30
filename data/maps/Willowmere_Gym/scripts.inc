Willowmere_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, BloomGym_OnLoad
	.byte 0

@ VAR_TEMP_9: the garden that has water. 0 none, 1 red, 2 yellow, 3 blue
BloomGym_OnLoad:
	call BloomGym_Water
	end

BloomGym_Water:
	call BloomGym_RedShut
	call BloomGym_YellowShut
	call BloomGym_BlueShut
	call_if_eq VAR_TEMP_9, 1, BloomGym_RedOpen
	call_if_eq VAR_TEMP_9, 2, BloomGym_YellowOpen
	call_if_eq VAR_TEMP_9, 3, BloomGym_BlueOpen
	return

BloomGym_RedOpen:
	setmetatile 5, 9, 190, FALSE
	setmetatile 6, 9, 191, FALSE
	setmetatile 7, 9, 190, FALSE
	setmetatile 5, 10, 187, FALSE
	setmetatile 6, 10, 189, FALSE
	setmetatile 7, 10, 187, FALSE
	setmetatile 3, 17, 186, FALSE
	setmetatile 4, 17, 188, FALSE
	setmetatile 3, 18, 187, FALSE
	setmetatile 4, 18, 189, FALSE
	return

BloomGym_RedShut:
	setmetatile 5, 9, 75, TRUE
	setmetatile 6, 9, 76, TRUE
	setmetatile 7, 9, 75, TRUE
	setmetatile 5, 10, 89, TRUE
	setmetatile 6, 10, 90, TRUE
	setmetatile 7, 10, 89, TRUE
	setmetatile 3, 17, 143, TRUE
	setmetatile 4, 17, 144, TRUE
	setmetatile 3, 18, 89, TRUE
	setmetatile 4, 18, 90, TRUE
	return

BloomGym_YellowOpen:
	setmetatile 10, 7, 196, FALSE
	setmetatile 11, 7, 197, FALSE
	setmetatile 10, 8, 194, FALSE
	setmetatile 11, 8, 192, FALSE
	setmetatile 7, 14, 192, FALSE
	setmetatile 8, 14, 194, FALSE
	setmetatile 9, 14, 192, FALSE
	setmetatile 7, 15, 193, FALSE
	setmetatile 8, 15, 195, FALSE
	setmetatile 9, 15, 193, FALSE
	return

BloomGym_YellowShut:
	setmetatile 10, 7, 66, TRUE
	setmetatile 11, 7, 67, TRUE
	setmetatile 10, 8, 69, TRUE
	setmetatile 11, 8, 70, TRUE
	setmetatile 7, 14, 70, TRUE
	setmetatile 8, 14, 69, TRUE
	setmetatile 9, 14, 70, TRUE
	setmetatile 7, 15, 127, TRUE
	setmetatile 8, 15, 128, TRUE
	setmetatile 9, 15, 127, TRUE
	return

BloomGym_BlueOpen:
	setmetatile 12, 11, 198, FALSE
	setmetatile 13, 11, 200, FALSE
	setmetatile 12, 12, 199, FALSE
	setmetatile 13, 12, 201, FALSE
	setmetatile 12, 17, 198, FALSE
	setmetatile 13, 17, 200, FALSE
	setmetatile 12, 18, 199, FALSE
	setmetatile 13, 18, 201, FALSE
	return

BloomGym_BlueShut:
	setmetatile 12, 11, 103, TRUE
	setmetatile 13, 11, 104, TRUE
	setmetatile 12, 12, 106, TRUE
	setmetatile 13, 12, 107, TRUE
	setmetatile 12, 17, 103, TRUE
	setmetatile 13, 17, 104, TRUE
	setmetatile 12, 18, 106, TRUE
	setmetatile 13, 18, 107, TRUE
	return

BloomGym_TapRed::
	lockall
	goto_if_eq VAR_TEMP_9, 1, BloomGym_TapRunning
	msgbox BloomGym_AskRed_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BloomGym_TapEnd
	closemessage
	setvar VAR_TEMP_9, 1
	goto BloomGym_Turn

BloomGym_AskRed_Text:
	.string "A tap for the RED garden.\p"
	.string "Turn it? The water will leave the\n"
	.string "other gardens.$"

BloomGym_TapYellow::
	lockall
	goto_if_eq VAR_TEMP_9, 2, BloomGym_TapRunning
	msgbox BloomGym_AskYellow_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BloomGym_TapEnd
	closemessage
	setvar VAR_TEMP_9, 2
	goto BloomGym_Turn

BloomGym_AskYellow_Text:
	.string "A tap for the YELLOW garden.\p"
	.string "Turn it? The water will leave the\n"
	.string "other gardens.$"

BloomGym_TapBlue::
	lockall
	goto_if_eq VAR_TEMP_9, 3, BloomGym_TapRunning
	msgbox BloomGym_AskBlue_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BloomGym_TapEnd
	closemessage
	setvar VAR_TEMP_9, 3
	goto BloomGym_Turn

BloomGym_AskBlue_Text:
	.string "A tap for the BLUE garden.\p"
	.string "Turn it? The water will leave the\n"
	.string "other gardens.$"

BloomGym_Turn:
	playse SE_VEND
	delay 20
	playse SE_M_WHIRLPOOL
	call BloomGym_Water
	special DrawWholeMapView
	delay 20
	playse SE_M_MORNING_SUN
	delay 30
	waitse
BloomGym_TapEnd:
	releaseall
	end

BloomGym_TapRunning:
	msgbox BloomGym_Running_Text, MSGBOX_DEFAULT
	releaseall
	end

BloomGym_Running_Text:
	.string "Water is already running to this\n"
	.string "garden. Its lily pads are open.$"

BloomGym_Tilly::
	trainerbattle_single TRAINER_BLOOM_TILLY, BloomGym_Tilly_Hi, BloomGym_Tilly_Lose
	msgbox BloomGym_Tilly_After, MSGBOX_AUTOCLOSE
	end

BloomGym_Tilly_Hi:
	.string "Careful! The lily pads only carry\n"
	.string "you while they are open.$"

BloomGym_Tilly_Lose:
	.string "My little garden!$"

BloomGym_Tilly_After:
	.string "Red, yellow, blue. Only one of them\n"
	.string "gets water at a time.$"

BloomGym_Bramble::
	trainerbattle_single TRAINER_BLOOM_BRAMBLE, BloomGym_Bramble_Hi, BloomGym_Bramble_Lose
	msgbox BloomGym_Bramble_After, MSGBOX_AUTOCLOSE
	end

BloomGym_Bramble_Hi:
	.string "A leaf without a bug is only half\n"
	.string "a leaf!$"

BloomGym_Bramble_Lose:
	.string "Squashed!$"

BloomGym_Bramble_After:
	.string "From this side the BLUE pads go two\n"
	.string "ways. One of them leads back home.$"

BloomGym_Fern::
	trainerbattle_single TRAINER_BLOOM_FERN, BloomGym_Fern_Hi, BloomGym_Fern_Lose
	msgbox BloomGym_Fern_After, MSGBOX_AUTOCLOSE
	end

BloomGym_Fern_Hi:
	.string "Breathe in. Lavender, mint, and a\n"
	.string "trainer who came to win!$"

BloomGym_Fern_Lose:
	.string "A rose has thorns. So do you.$"

BloomGym_Fern_After:
	.string "MARIGOLD waters every plant in here\n"
	.string "by hand. The pond is just for show.$"

BloomGym_Leader::
	lock
	faceplayer
	goto_if_set FLAG_BADGE04_GET, BloomGym_Reward
	trainerbattle_single TRAINER_BLOOM_LEADER, BloomGym_Leader_Hi, BloomGym_Leader_Lose, BloomGym_Badge
	goto BloomGym_Badge

BloomGym_Badge:
	goto_if_set FLAG_BADGE04_GET, BloomGym_Reward
	setflag FLAG_BADGE04_GET
	message BloomGym_Badge_Text
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox BloomGym_Gift_Text, MSGBOX_DEFAULT
BloomGym_Reward:
	goto_if_set FLAG_BLOOM_TM_RECEIVED, BloomGym_LeaderAfter
	giveitem ITEM_TM_GIGA_DRAIN
	goto_if_eq VAR_RESULT, FALSE, BloomGym_LeaderAfter
	setflag FLAG_BLOOM_TM_RECEIVED
BloomGym_LeaderAfter:
	msgbox BloomGym_LeaderAfter_Text, MSGBOX_DEFAULT
	release
	end

BloomGym_Guide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE04_GET, BloomGym_GuideWon
	msgbox BloomGym_Guide_Text, MSGBOX_DEFAULT
	release
	end

BloomGym_GuideWon:
	msgbox BloomGym_GuideWon_Text, MSGBOX_DEFAULT
	release
	end

BloomGym_Leader_Hi:
	.string "Oh! Wipe your shoes, please. Just\n"
	.string "joking. Dirt is good here.\p"
	.string "I am MARIGOLD. I grow vegetables in\n"
	.string "the morning and champions after\l"
	.string "lunch.\p"
	.string "You cannot hurry a seed. You water\n"
	.string "it, you wait, and one day it is\l"
	.string "taller than you.\p"
	.string "Show me what you have grown!$"

BloomGym_Leader_Lose:
	.string "Look at that. Full bloom!$"

BloomGym_Badge_Text:
	.string "{PLAYER} received the BLOOM BADGE!$"

BloomGym_Gift_Text:
	.string "MARIGOLD: Somebody took good care of\n"
	.string "that team. It shows.\p"
	.string "Take this too. GIGA DRAIN gives back\n"
	.string "half of what it takes.$"

BloomGym_LeaderAfter_Text:
	.string "MARIGOLD: The mountain road starts\n"
	.string "east of here. They are clearing\l"
	.string "rocks off it right now.\p"
	.string "No rush. Eat something first. You\n"
	.string "look thin.$"

BloomGym_Guide_Text:
	.string "Welcome to the WILLOWMERE GYM!\p"
	.string "Each tap sends the pond water to one\n"
	.string "garden. Its lily pads open, and all\l"
	.string "the others close.\p"
	.string "FIRE, FLYING and BUG moves make\n"
	.string "GRASS types wilt!$"

BloomGym_GuideWon_Text:
	.string "The BLOOM BADGE! It even smells\n"
	.string "nice. Go on, smell it.$"

