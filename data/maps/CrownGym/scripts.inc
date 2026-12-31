CrownGym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, DraGym_OnLoad
	.byte 0

DraGym_OnLoad:
	callnative DragonGym_Draw
	end

DraGym_Drum0::
	lockall
	setvar VAR_0x8004, 0
	goto DraGym_Beat

DraGym_Drum1::
	lockall
	setvar VAR_0x8004, 1
	goto DraGym_Beat

DraGym_Drum2::
	lockall
	setvar VAR_0x8004, 2
	goto DraGym_Beat

DraGym_Drum3::
	lockall
	setvar VAR_0x8004, 3
	goto DraGym_Beat

DraGym_Beat:
	playse SE_M_BELLY_DRUM
	delay 14
	playse SE_M_BELLY_DRUM
	delay 20
	special DragonGym_Call
	waitstate
	goto_if_eq VAR_RESULT, TRUE, DraGym_BeatEnd
	msgbox DraGym_Drum_0, MSGBOX_DEFAULT
DraGym_BeatEnd:
	releaseall
	end

DraGym_Drum_0:
	.string "The old dragon opens one eye. It lies\n"
	.string "there already.$"

DraGym_Item::
	finditem ITEM_DRAGON_GEM
	end

DraGym_Guide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE08_GET, DraGym_GuideWon
	msgbox DraGym_Guide_0, MSGBOX_DEFAULT
	release
	end
DraGym_GuideWon:
	msgbox DraGym_Guide_1, MSGBOX_DEFAULT
	release
	end

DraGym_Ferry::
	lock
	faceplayer
	msgbox DraGym_Ferry_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, DraGym_FerryStay
	closemessage
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_CROWN_GYM, 12, 34
	waitstate
	release
	end
DraGym_FerryStay:
	msgbox DraGym_Ferry_1, MSGBOX_DEFAULT
	release
	end

DraGym_Leader::
	lock
	faceplayer
	goto_if_set FLAG_BADGE08_GET, DraGym_Reward
	trainerbattle_single TRAINER_DRAGYM_SUZU, DraGym_Leader_Hi, DraGym_Leader_Lose, DraGym_Badge
	goto DraGym_Badge

DraGym_Badge:
	goto_if_set FLAG_BADGE08_GET, DraGym_Reward
	setflag FLAG_BADGE08_GET
	setvar VAR_CROWN_STATE, 2
	setflag FLAG_MISSION_DRAGYM_DONE
	message DraGym_Badge_0
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox DraGym_Leader_1, MSGBOX_DEFAULT
DraGym_Reward:
	goto_if_set FLAG_DRAGYM_TM, DraGym_LeaderAfter
	giveitem ITEM_TM_DRAGON_CLAW
	goto_if_eq VAR_RESULT, FALSE, DraGym_LeaderAfter
	setflag FLAG_DRAGYM_TM
DraGym_LeaderAfter:
	msgbox DraGym_Leader_2, MSGBOX_DEFAULT
	release
	end

DraGym_Guide_0:
	.string "Psst. Not so loud. It is very old, and\n"
	.string "it hears everything.\p"
	.string "Four drums, four songs. Each colour\n"
	.string "calls the dragon to another bed. And\l"
	.string "where it lies, you can walk.\p"
	.string "Beat the drum, wait, and go over its\n"
	.string "back. It says it tickles.\p"
	.string "ICE, FAIRY and other DRAGON moves hurt\n"
	.string "a dragon. Bad manners do, too.$"

DraGym_Guide_1:
	.string "Eight badges! It winked at you. Did you\n"
	.string "see that? It WINKED!$"

DraGym_Ferry_0:
	.string "Shall I carry you down to the door? I\n"
	.string "am very careful.$"

DraGym_Ferry_1:
	.string "As you like. The view is good.$"

DraGym_Nobu::
	trainerbattle_single TRAINER_DRAGYM_NOBU, DraGym_Nobu_Hi, DraGym_Nobu_Lose
	msgbox DraGym_Nobu_After, MSGBOX_AUTOCLOSE
	end

DraGym_Nobu_Hi:
	.string "Stop! Were you just walking on the old\n"
	.string "one? With THOSE shoes?$"

DraGym_Nobu_Lose:
	.string "It let you pass. So do I.$"

DraGym_Nobu_After:
	.string "I polish its scales on Sundays. There\n"
	.string "are nine thousand. I am on number six\l"
	.string "hundred.$"

DraGym_Lin::
	trainerbattle_single TRAINER_DRAGYM_LIN, DraGym_Lin_Hi, DraGym_Lin_Lose
	msgbox DraGym_Lin_After, MSGBOX_AUTOCLOSE
	end

DraGym_Lin_Hi:
	.string "It is dark in here. My dragons make\n"
	.string "their own light!$"

DraGym_Lin_Lose:
	.string "Lights out.$"

DraGym_Lin_After:
	.string "Red, blue, gold, green. I still mix up\n"
	.string "the drums. Last week I slept on the\l"
	.string "wrong deck.$"

DraGym_Haro::
	trainerbattle_single TRAINER_DRAGYM_HARO, DraGym_Haro_Hi, DraGym_Haro_Lose
	msgbox DraGym_Haro_After, MSGBOX_AUTOCLOSE
	end

DraGym_Haro_Hi:
	.string "SUZU has only one rule: stand still\n"
	.string "when a dragon looks at you.$"

DraGym_Haro_Lose:
	.string "You did not even blink!$"

DraGym_Haro_After:
	.string "The green drum brings you to her. Bow\n"
	.string "first. Then fight as hard as you can.$"

DraGym_Old::
	msgbox DraGym_Old_0, MSGBOX_NPC
	end

DraGym_Old_0:
	.string "I came here as a boy to beat the drums.\n"
	.string "Now I am eighty. The dragon has not\l"
	.string "changed one bit. Unfair.$"

DraGym_Dratini::
	lock
	faceplayer
	playmoncry SPECIES_DRATINI, CRY_MODE_NORMAL
	msgbox DraGym_Dratini_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

DraGym_Dratini_0:
	.string "DRATINI watches the old dragon with big\n"
	.string "eyes. It wants to be like that.$"

DraGym_Leader_Hi:
	.string "Ah. Come in, come in. Sit. No? They\n"
	.string "never sit.\p"
	.string "I am SUZU. When I was your age I fell\n"
	.string "down those stairs forty times.\p"
	.string "People think a dragon belongs to the\n"
	.string "strongest. Nonsense. It stays with the\l"
	.string "one who comes back.\p"
	.string "The old one let you walk on its back.\n"
	.string "Now let me see what kind of feet you\l"
	.string "have!$"

DraGym_Leader_Lose:
	.string "Hoo! Such feet!$"

DraGym_Badge_0:
	.string "{PLAYER} received the SCALE BADGE!$"

DraGym_Leader_1:
	.string "SUZU: The SCALE BADGE. The old one\n"
	.string "loses one scale in a hundred years. I\l"
	.string "keep them for people like you.\p"
	.string "And this is DRAGON CLAW. Use it with\n"
	.string "respect. And with a run-up.$"

DraGym_Leader_2:
	.string "SUZU: Eight badges. Do you know how\n"
	.string "many come this far? I can count them\l"
	.string "on my fan.\p"
	.string "The road to the LEAGUE starts behind\n"
	.string "this tower. Snow and stones came down\l"
	.string "there last night. My grandsons dig.\p"
	.string "Rest. Eat something. And keep that star\n"
	.string "of yours close, child. The old dragon\l"
	.string "sleeps badly since it came.$"

