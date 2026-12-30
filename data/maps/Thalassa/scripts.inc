Thalassa_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Thalassa_OnLoad
	.byte 0

Thalassa_OnLoad:
	call_if_set FLAG_PEARL_1, Thalassa_Shut1
	call_if_set FLAG_PEARL_2, Thalassa_Shut2
	call_if_set FLAG_PEARL_3, Thalassa_Shut3
	call_if_set FLAG_PEARL_4, Thalassa_Shut4
	call_if_lt VAR_THALASSA_STATE, 3, Thalassa_DoorShut
	end

Thalassa_DoorShut:
	setmetatile 31, 16, 311, TRUE
	setmetatile 32, 16, 312, TRUE
	return

Thalassa_Shut1:
	setmetatile 5, 53, 927, FALSE
	setmetatile 6, 53, 928, FALSE
	setmetatile 5, 54, 929, TRUE
	setmetatile 6, 54, 930, TRUE
	return

Thalassa_Shut2:
	setmetatile 57, 53, 927, FALSE
	setmetatile 58, 53, 928, FALSE
	setmetatile 57, 54, 929, TRUE
	setmetatile 58, 54, 930, TRUE
	return

Thalassa_Shut3:
	setmetatile 4, 9, 931, FALSE
	setmetatile 5, 9, 932, FALSE
	setmetatile 4, 10, 933, TRUE
	setmetatile 5, 10, 934, TRUE
	return

Thalassa_Shut4:
	setmetatile 57, 15, 927, FALSE
	setmetatile 58, 15, 928, FALSE
	setmetatile 57, 16, 929, TRUE
	setmetatile 58, 16, 930, TRUE
	return

Thalassa_Clam1::
	lockall
	goto_if_set FLAG_PEARL_1, Thalassa_ClamEmpty
	special Thalassa_IsClamOpen
	goto_if_eq VAR_RESULT, FALSE, Thalassa_ClamShut
	playse SE_CLICK
	setflag FLAG_PEARL_1
	call Thalassa_Shut1
	special DrawWholeMapView
	goto Thalassa_GotPearl

Thalassa_Clam2::
	lockall
	goto_if_set FLAG_PEARL_2, Thalassa_ClamEmpty
	special Thalassa_IsClamOpen
	goto_if_eq VAR_RESULT, FALSE, Thalassa_ClamShut
	playse SE_CLICK
	setflag FLAG_PEARL_2
	call Thalassa_Shut2
	special DrawWholeMapView
	goto Thalassa_GotPearl

Thalassa_Clam3::
	lockall
	goto_if_set FLAG_PEARL_3, Thalassa_ClamEmpty
	special Thalassa_IsClamOpen
	goto_if_eq VAR_RESULT, FALSE, Thalassa_ClamShut
	playse SE_CLICK
	setflag FLAG_PEARL_3
	call Thalassa_Shut3
	special DrawWholeMapView
	goto Thalassa_GotPearl

Thalassa_Clam4::
	lockall
	goto_if_set FLAG_PEARL_4, Thalassa_ClamEmpty
	special Thalassa_IsClamOpen
	goto_if_eq VAR_RESULT, FALSE, Thalassa_ClamShut
	playse SE_CLICK
	setflag FLAG_PEARL_4
	call Thalassa_Shut4
	special DrawWholeMapView
	goto Thalassa_GotPearl

Thalassa_ClamEmpty:
	msgbox Thalassa_ClamEmpty_Text, MSGBOX_DEFAULT
	releaseall
	end
Thalassa_ClamShut:
	playse SE_M_BITE
	msgbox Thalassa_ClamShut_Text, MSGBOX_DEFAULT
	releaseall
	end
Thalassa_GotPearl:
	playfanfare MUS_OBTAIN_ITEM
	message Thalassa_GotPearl_Text
	waitmessage
	waitfanfare
	closemessage
	releaseall
	end

@ VAR_TEMP_1 counts the pearls
Thalassa_Count:
	setvar VAR_TEMP_1, 0
	call_if_set FLAG_PEARL_1, Thalassa_CountOne
	call_if_set FLAG_PEARL_2, Thalassa_CountOne
	call_if_set FLAG_PEARL_3, Thalassa_CountOne
	call_if_set FLAG_PEARL_4, Thalassa_CountOne
	return
Thalassa_CountOne:
	addvar VAR_TEMP_1, 1
	return

Thalassa_Keeper::
	lock
	faceplayer
	goto_if_ge VAR_THALASSA_STATE, 4, Thalassa_KeeperAfter
	goto_if_eq VAR_THALASSA_STATE, 3, Thalassa_KeeperOpen
	call_if_lt VAR_THALASSA_STATE, 2, Thalassa_KeeperHello
	call Thalassa_Count
	goto_if_ge VAR_TEMP_1, 3, Thalassa_KeeperTakes
	msgbox Thalassa_Keeper_2, MSGBOX_DEFAULT
	release
	end
Thalassa_KeeperHello:
	msgbox Thalassa_Keeper_1, MSGBOX_DEFAULT
	setvar VAR_THALASSA_STATE, 2
	return
Thalassa_KeeperTakes:
	msgbox Thalassa_Keeper_3, MSGBOX_DEFAULT
	closemessage
	playse SE_M_MORNING_SUN
	delay 60
	playse SE_DOOR
	setvar VAR_THALASSA_STATE, 3
	setmetatile 31, 16, 311, FALSE
	setmetatile 32, 16, 312, FALSE
	special DrawWholeMapView
	delay 40
Thalassa_KeeperOpen:
	msgbox Thalassa_Keeper_4, MSGBOX_DEFAULT
	release
	end
Thalassa_KeeperAfter:
	goto_if_set FLAG_THALASSA_GIFT, Thalassa_KeeperRest
	call Thalassa_Count
	goto_if_lt VAR_TEMP_1, 4, Thalassa_KeeperRest
	msgbox Thalassa_Keeper_5, MSGBOX_DEFAULT
	giveitem ITEM_DEEP_SEA_SCALE
	goto_if_eq VAR_RESULT, FALSE, Thalassa_KeeperRest
	setflag FLAG_THALASSA_GIFT
Thalassa_KeeperRest:
	msgbox Thalassa_Keeper_6, MSGBOX_DEFAULT
	release
	end

Thalassa_ClamShut_Text:
	.string "SNAP! The clam shuts in front of your\n"
	.string "nose. Wait until it opens up.$"

Thalassa_ClamEmpty_Text:
	.string "The clam is taking a nap.$"

Thalassa_GotPearl_Text:
	.string "{PLAYER} grabbed a SINGING PEARL just\n"
	.string "in time!$"

Thalassa_Keeper_1:
	.string "KEEPER: Air around a dry one! I have\n"
	.string "not seen that since the traveler.\p"
	.string "I am NERINE. I keep the HALL OF THE\n"
	.string "SHELL. He slept here for a month and\l"
	.string "built something that listens.$"

Thalassa_Keeper_2:
	.string "NERINE: The hall only opens for three\n"
	.string "SINGING PEARLS. That is an old rule.\p"
	.string "The big purple clams have them. Reach\n"
	.string "in when they are open. Be quick!\p"
	.string "The currents carry you across the\n"
	.string "deep. Just step in and let go.$"

Thalassa_Keeper_3:
	.string "NERINE: Three pearls! Hush. Listen to\n"
	.string "them sing.$"

Thalassa_Keeper_4:
	.string "NERINE: The hall is open. The thing he\n"
	.string "built is right in front of the big\l"
	.string "pearl. It has been blinking for days.$"

Thalassa_Keeper_5:
	.string "NERINE: All four pearls! Nobody ever\n"
	.string "brings the fourth one. Take this. My\l"
	.string "grandmother wore it.$"

Thalassa_Keeper_6:
	.string "NERINE: He said somebody would come\n"
	.string "and listen. He did not say it would\l"
	.string "be somebody so young.$"

Thalassa_Finn::
	trainerbattle_single TRAINER_THAL_FINN, Thalassa_Finn_Hi, Thalassa_Finn_Lose
	msgbox Thalassa_Finn_After, MSGBOX_AUTOCLOSE
	end

Thalassa_Finn_Hi:
	.string "Nobody swims through my kelp without\n"
	.string "a battle!$"

Thalassa_Finn_Lose:
	.string "Glub.$"

Thalassa_Finn_After:
	.string "The clam behind me? It bit my toe\n"
	.string "yesterday. We do not talk.$"

Thalassa_Coralie::
	trainerbattle_single TRAINER_THAL_CORALIE, Thalassa_Coralie_Hi, Thalassa_Coralie_Lose
	msgbox Thalassa_Coralie_After, MSGBOX_AUTOCLOSE
	end

Thalassa_Coralie_Hi:
	.string "You walk like you are on land. How\n"
	.string "funny! Show me how you battle!$"

Thalassa_Coralie_Lose:
	.string "Not so funny after all.$"

Thalassa_Coralie_After:
	.string "Let the current carry you. The more\n"
	.string "you fight it, the sillier you look.$"

Thalassa_Triton::
	trainerbattle_single TRAINER_THAL_TRITON, Thalassa_Triton_Hi, Thalassa_Triton_Lose
	msgbox Thalassa_Triton_After, MSGBOX_AUTOCLOSE
	end

Thalassa_Triton_Hi:
	.string "I guard the old columns. From whom? I\n"
	.string "forgot. Maybe from you!$"

Thalassa_Triton_Lose:
	.string "Then it was not you.$"

Thalassa_Triton_After:
	.string "These stones stood in the sun once.\n"
	.string "Can you imagine? Sun!$"

Thalassa_Old::
	msgbox Thalassa_Old_Text, MSGBOX_NPC
	end

Thalassa_Old_Text:
	.string "My grandfather walked these streets\n"
	.string "when they were dry.\p"
	.string "One night the sea came up. It was very\n"
	.string "polite about it. Nobody got hurt.$"

Thalassa_Kid::
	msgbox Thalassa_Kid_Text, MSGBOX_NPC
	end

Thalassa_Kid_Text:
	.string "A dry one! A dry one! Do you have\n"
	.string "trees at home? Do they bite?$"

Thalassa_Lady::
	msgbox Thalassa_Lady_Text, MSGBOX_NPC
	end

Thalassa_Lady_Text:
	.string "Did you see that shadow? That is OLD\n"
	.string "MARLO. He swims over the city every\l"
	.string "day and never says hello.$"

Thalassa_Guide::
	msgbox Thalassa_Guide_Text, MSGBOX_NPC
	end

Thalassa_Guide_Text:
	.string "CENTER on the left, homes on the\n"
	.string "right, the HALL up north across the\l"
	.string "deep.\p"
	.string "And please do not shake the domes.$"

Thalassa_Star::
	msgbox Thalassa_Star_Text, MSGBOX_NPC
	end

Thalassa_Star_Text:
	.string "STARYU has been sitting there since I\n"
	.string "was a child. I think it is winning.$"

Thalassa_CORSOLA::
	lock
	faceplayer
	playmoncry SPECIES_CORSOLA, CRY_MODE_NORMAL
	msgbox Thalassa_CORSOLA_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Thalassa_CORSOLA_Text:
	.string "CORSOLA is pretending to be a coral.\nBadly.$"

Thalassa_HORSEA::
	lock
	faceplayer
	playmoncry SPECIES_HORSEA, CRY_MODE_NORMAL
	msgbox Thalassa_HORSEA_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Thalassa_HORSEA_Text:
	.string "HORSEA blows a ring of bubbles\naround you.$"

Thalassa_LUVDISC::
	lock
	faceplayer
	playmoncry SPECIES_LUVDISC, CRY_MODE_NORMAL
	msgbox Thalassa_LUVDISC_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Thalassa_LUVDISC_Text:
	.string "LUVDISC only has eyes for the other\nLUVDISC.$"

Thalassa_CHINCHOU::
	lock
	faceplayer
	playmoncry SPECIES_CHINCHOU, CRY_MODE_NORMAL
	msgbox Thalassa_CHINCHOU_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Thalassa_CHINCHOU_Text:
	.string "CHINCHOU turns its lights on and off.\nOn. Off. On.$"

Thalassa_MANTYKE::
	lock
	faceplayer
	playmoncry SPECIES_MANTYKE, CRY_MODE_NORMAL
	msgbox Thalassa_MANTYKE_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Thalassa_MANTYKE_Text:
	.string "MANTYKE wants to be carried.$"

Thalassa_RELICANTH::
	lock
	faceplayer
	playmoncry SPECIES_RELICANTH, CRY_MODE_NORMAL
	msgbox Thalassa_RELICANTH_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Thalassa_RELICANTH_Text:
	.string "RELICANTH has not moved in a hundred\nmillion years.$"

Thalassa_LAPRAS::
	lock
	faceplayer
	playmoncry SPECIES_LAPRAS, CRY_MODE_NORMAL
	msgbox Thalassa_LAPRAS_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Thalassa_LAPRAS_Text:
	.string "LAPRAS hums the song of the pearls.$"

Thalassa_SEADRA::
	lock
	faceplayer
	playmoncry SPECIES_SEADRA, CRY_MODE_NORMAL
	msgbox Thalassa_SEADRA_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Thalassa_SEADRA_Text:
	.string "SEADRA nods at you like an old\nsoldier.$"

Thalassa_KRABBY::
	lock
	faceplayer
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
	msgbox Thalassa_KRABBY_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Thalassa_KRABBY_Text:
	.string "KRABBY waves. Or it is a threat.$"

Thalassa_FEEBAS::
	lock
	faceplayer
	playmoncry SPECIES_FEEBAS, CRY_MODE_NORMAL
	msgbox Thalassa_FEEBAS_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Thalassa_FEEBAS_Text:
	.string "FEEBAS looks lost, but happy.$"

Thalassa_Statue::
	msgbox Thalassa_Statue_Text, MSGBOX_SIGN
	end

Thalassa_Statue_Text:
	.string "THE GUARDIAN OF THE SEA\p"
	.string "“When the water rose, it held back the\n"
	.string "waves until everybody was safe.”$"

Thalassa_Door::
	msgbox Thalassa_Door_Text, MSGBOX_SIGN
	end

Thalassa_Door_Text:
	.string "Two doors of black shell. Three round\n"
	.string "holes, each as big as a pearl.$"

