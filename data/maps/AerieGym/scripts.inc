AerieGym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, SkyGym_OnLoad
	.byte 0

SkyGym_OnLoad:
	callnative SkyGym_Draw
	end

SkyGym_Pad::
	lockall
	callnative SkyGym_Fly
	goto_if_eq VAR_RESULT, FALSE, SkyGym_PadEnd
	hidefollower
	playse SE_M_GUST
	applymovement LOCALID_PLAYER, gSkyGymPath
	waitmovement 0
	callnative SkyGym_Land
	playse SE_M_SKETCH
SkyGym_PadEnd:
	releaseall
	end

SkyGym_Dial::
	lockall
	playse SE_CLICK
	callnative SkyGym_Turn
	special DrawWholeMapView
	delay 6
	playse SE_M_GUST
	delay 10
	releaseall
	end

SkyGym_Item::
	finditem ITEM_FLYING_GEM
	end

SkyGym_Guide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE07_GET, SkyGym_GuideWon
	msgbox SkyGym_Guide_0, MSGBOX_DEFAULT
	release
	end
SkyGym_GuideWon:
	msgbox SkyGym_Guide_1, MSGBOX_DEFAULT
	release
	end

SkyGym_Ferry::
	lock
	faceplayer
	msgbox SkyGym_Ferry_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SkyGym_FerryStay
	closemessage
	playse SE_M_GUST
	fadescreen FADE_TO_WHITE
	warpsilent MAP_AERIE_GYM, 17, 36
	waitstate
	release
	end
SkyGym_FerryStay:
	msgbox SkyGym_Ferry_1, MSGBOX_DEFAULT
	release
	end

SkyGym_Leader::
	lock
	faceplayer
	goto_if_set FLAG_BADGE07_GET, SkyGym_Reward
	trainerbattle_single TRAINER_SKY_LARK, SkyGym_Leader_Hi, SkyGym_Leader_Lose, SkyGym_Badge
	goto SkyGym_Badge

SkyGym_Badge:
	goto_if_set FLAG_BADGE07_GET, SkyGym_Reward
	setflag FLAG_BADGE07_GET
	call_if_lt VAR_WIND_STATE, 5, SkyGym_SetState
	message SkyGym_Badge_0
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox SkyGym_Leader_1, MSGBOX_DEFAULT
SkyGym_Reward:
	goto_if_set FLAG_SKYGYM_TM, SkyGym_LeaderAfter
	giveitem ITEM_TM_AERIAL_ACE
	goto_if_eq VAR_RESULT, FALSE, SkyGym_LeaderAfter
	setflag FLAG_SKYGYM_TM
SkyGym_LeaderAfter:
	msgbox SkyGym_Leader_2, MSGBOX_DEFAULT
	release
	end
SkyGym_SetState:
	setvar VAR_WIND_STATE, 5
	return

SkyGym_Guide_0:
	.string "Welcome aboard! Yes, it is moving. No,\n"
	.string "you can not get off.\p"
	.string "The dial shows where the wind blows.\n"
	.string "Push it: the wind turns by a quarter.\p"
	.string "When a pad lights up, step on it. We\n"
	.string "hand you a kite, and up you go!\p"
	.string "FLYING types hate ELECTRIC, ICE and\n"
	.string "ROCK moves. And closed windows.$"

SkyGym_Guide_1:
	.string "Seven badges! You land better than half\n"
	.string "of the staff.$"

SkyGym_Ferry_0:
	.string "Shall I drop you off at the door? It is\n"
	.string "only a short fall.$"

SkyGym_Ferry_1:
	.string "Take your time. The sky is not going\n"
	.string "anywhere.$"

SkyGym_Ikar::
	trainerbattle_single TRAINER_SKY_IKAR, SkyGym_Ikar_Hi, SkyGym_Ikar_Lose
	msgbox SkyGym_Ikar_After, MSGBOX_AUTOCLOSE
	end

SkyGym_Ikar_Hi:
	.string "Is this deck yours or mine? Never\n"
	.string "mind. We will see!$"

SkyGym_Ikar_Lose:
	.string "Yours. Definitely yours.$"

SkyGym_Ikar_After:
	.string "I flew too close to the sun once. I got\n"
	.string "a very nice tan.$"

SkyGym_Piper::
	trainerbattle_single TRAINER_SKY_PIPER, SkyGym_Piper_Hi, SkyGym_Piper_Lose
	msgbox SkyGym_Piper_After, MSGBOX_AUTOCLOSE
	end

SkyGym_Piper_Hi:
	.string "I came up here with nothing but an\n"
	.string "umbrella and a good wind.$"

SkyGym_Piper_Lose:
	.string "Inside out! Again!$"

SkyGym_Piper_After:
	.string "The wind goes round like a clock. If\n"
	.string "you miss it, wait for the next quarter.$"

SkyGym_Orville::
	trainerbattle_single TRAINER_SKY_ORVILLE, SkyGym_Orville_Hi, SkyGym_Orville_Lose
	msgbox SkyGym_Orville_After, MSGBOX_AUTOCLOSE
	end

SkyGym_Orville_Hi:
	.string "My brother and I built the first deck.\n"
	.string "He said it would never fly.$"

SkyGym_Orville_Lose:
	.string "He would have laughed at that.$"

SkyGym_Orville_After:
	.string "Twelve seconds in the air, the first\n"
	.string "time. The best twelve seconds I had.$"

SkyGym_Swablu::
	lock
	faceplayer
	playmoncry SPECIES_SWABLU, CRY_MODE_NORMAL
	msgbox SkyGym_Swablu_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SkyGym_Swablu_0:
	.string "SWABLU is a small cloud with a beak.$"

SkyGym_Leader_Hi:
	.string "Hup! Sorry, I was upside down. You see\n"
	.string "more that way.\p"
	.string "I am LARK. I came down once, in spring.\n"
	.string "Did not like it. Everything stays where\l"
	.string "it is down there!\p"
	.string "You rode my wind and you did not scream\n"
	.string "once. Well. Once.\p"
	.string "Show me what you do when there is no\n"
	.string "floor!$"

SkyGym_Leader_Lose:
	.string "Ha! What a landing!$"

SkyGym_Badge_0:
	.string "{PLAYER} received the KITE BADGE!$"

SkyGym_Leader_1:
	.string "LARK: The KITE BADGE. A kite only flies\n"
	.string "because somebody holds the string.\l"
	.string "Remember who holds yours.\p"
	.string "And take this. AERIAL ACE never misses.\n"
	.string "I wish I could say that of my mail.$"

SkyGym_Leader_2:
	.string "LARK: On clear days I can see the whole\n"
	.string "world from here. North is odd now.\p"
	.string "The snow did not melt. And under the\n"
	.string "ice something shines, blue, all night.\p"
	.string "I would fly over and look. But the wind\n"
	.string "will not go there. It turns around.$"

