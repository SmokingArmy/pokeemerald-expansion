PalaceGarden_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, PalGarden_OnLoad
	.byte 0

PalGarden_OnLoad:
	call_if_ge VAR_LEAGUE_RUN, 99, PalGarden_Open
	end
PalGarden_Open:
	setmetatile 7, 1, 0xF, TRUE
	setmetatile 8, 1, 0xAA, TRUE
	setmetatile 9, 1, 0x11, TRUE
	setmetatile 7, 2, 0xB2, TRUE
	setmetatile 8, 2, 0xB3, TRUE
	setmetatile 9, 2, 0xB4, TRUE
	setmetatile 7, 3, 0xB5, TRUE
	setmetatile 8, 3, 0xB6, FALSE
	setmetatile 9, 3, 0xB7, TRUE
	return

PalGarden_Elara::
	lockall
	goto_if_ge VAR_LEAGUE_RUN, 5, PalGarden_AfterTalk
	goto PalGarden_Talk
PalGarden_Meet::
	lockall
PalGarden_Talk:
	fadeoutbgm 1
	delay 20
	msgbox PalGarden_0, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_ENCOUNTER_CHAMPION, FALSE
	applymovement LOCALID_ELARA, Common_Movement_FaceDown
	waitmovement 0
	delay 20
	msgbox PalGarden_1, MSGBOX_DEFAULT
	msgbox PalGarden_2, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_BUTTERFREE, CRY_MODE_NORMAL
	applymovement LOCALID_ELARA_BUTTERFREE, PalGarden_Hop
	waitmovement 0
	waitmoncry
	cleartrainerflag TRAINER_LEAGUE_ELARA
	trainerbattle_no_intro TRAINER_LEAGUE_ELARA, PalGarden_Lose
	setvar VAR_LEAGUE_RUN, 5
	special HealPlayerParty
	playbgm MUS_VERDANTURF, FALSE
	delay 30
	msgbox PalGarden_3, MSGBOX_DEFAULT
	goto_if_ge VAR_LEAGUE_STATE, 10, PalGarden_Rematch
	msgbox PalGarden_4, MSGBOX_DEFAULT
	closemessage
	delay 20
	playse SE_CLICK
	delay 40
	msgbox PalGarden_5, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox PalGarden_6, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playfanfare MUS_OBTAIN_ITEM
	message PalGarden_7
	waitmessage
	waitfanfare
	msgbox PalGarden_8, MSGBOX_DEFAULT
	closemessage
	setvar VAR_LEAGUE_STATE, 10
	setflag FLAG_MISSION_LEAGUE_DONE
	setflag FLAG_IS_CHAMPION
	fadescreen FADE_TO_BLACK
	delay 60
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, PalGarden_HomeGirl
	warpsilent MAP_LITTLEROOT_TOWN_BRENDANS_HOUSE_2F, 5, 6
	waitstate
	end
PalGarden_HomeGirl:
	warpsilent MAP_LITTLEROOT_TOWN_MAYS_HOUSE_2F, 5, 6
	waitstate
	end
PalGarden_Rematch:
	msgbox PalGarden_9, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	warpsilent MAP_LEAGUE_SQUARE, 24, 13
	waitstate
	releaseall
	end
PalGarden_AfterTalk:
	msgbox PalGarden_9, MSGBOX_DEFAULT
	releaseall
	end
PalGarden_Hop:
	jump_in_place_right
	jump_in_place_down
	step_end

PalGarden_0:
	.string "You can come closer. It is only a\n"
	.string "garden.$"

PalGarden_1:
	.string "I am ELARA. I heard the stories about\n"
	.string "you. The stolen star, the planet that\l"
	.string "stood still, the man in the hat.\p"
	.string "But this is the LEAGUE. I do not need a\n"
	.string "hero in front of me. I need a TRAINER.$"

PalGarden_2:
	.string "This is BUTTERFREE. She was a CATERPIE\n"
	.string "on my shoulder when I first came up\l"
	.string "here. Everybody laughed.\p"
	.string "Show me what grew between YOU and\n"
	.string "yours!$"

PalGarden_Lose:
	.string "There it is. Look at that. Oh, how\n"
	.string "lovely.$"

PalGarden_3:
	.string "ELARA: Nine years I have waited for\n"
	.string "somebody who smiles in the middle of a\l"
	.string "battle. You did. Did you notice?$"

PalGarden_4:
	.string "ELARA: Come over to the tree. There is\n"
	.string "a book in the hollow. Every CHAMPION\l"
	.string "has written a line in it.\p"
	.string "HALVARD’s is mostly a coffee stain.$"

PalGarden_5:
	.string "ELARA: It is your turn. Write\n"
	.string "something. It does not have to be\l"
	.string "clever.$"

PalGarden_6:
	.string "What did YOU write?$"

PalGarden_7:
	.string "{PLAYER} is the new CHAMPION!$"

PalGarden_8:
	.string "ELARA: “They laughed at CATERPIE.”\p"
	.string "Now go home and tell somebody who\n"
	.string "loves you. That is the best part. It is\l"
	.string "much better than the fight.$"

PalGarden_9:
	.string "ELARA: CHAMPION! The tea is still hot,\n"
	.string "and BUTTERFREE missed you. Come back\l"
	.string "any time.$"

PalGarden_Butterfree::
	lock
	faceplayer
	playmoncry SPECIES_BUTTERFREE, CRY_MODE_NORMAL
	msgbox PalGarden_Butterfree_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

PalGarden_Butterfree_0:
	.string "BUTTERFREE sits down on your head for a\n"
	.string "moment. She has done this before.$"

PalGarden_Caterpie::
	lock
	faceplayer
	playmoncry SPECIES_CATERPIE, CRY_MODE_NORMAL
	msgbox PalGarden_Caterpie_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

PalGarden_Caterpie_0:
	.string "A very small CATERPIE looks up at you.\n"
	.string "You know what THIS one is thinking.$"

