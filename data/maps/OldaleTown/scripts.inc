OldaleTown_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, OldaleTown_OnTransition
	.byte 0

OldaleTown_OnTransition:
	call SideQuest_CROWHide
	call Harvest_Setup
	call Common_EventScript_SetupRivalGfxId
	setflag FLAG_VISITED_OLDALE_TOWN
	setflag FLAG_HIDE_OLDALE_TOWN_RIVAL
	call_if_set FLAG_ADVENTURE_STARTED, OldaleTown_EventScript_SetOldaleState
	end

@ This script seems pointless because nothing uses VAR_OLDALE_TOWN_STATE
OldaleTown_EventScript_SetOldaleState::
	setvar VAR_OLDALE_TOWN_STATE, 1
	return

OldaleTown_EventScript_BlockWestEntrance::
	setobjectxyperm LOCALID_FOOTPRINTS_MAN, 1, 11
	setobjectmovementtype LOCALID_FOOTPRINTS_MAN, MOVEMENT_TYPE_FACE_LEFT
	return

OldaleTown_EventScript_MoveMartEmployee::
	setobjectxyperm LOCALID_OLDALE_MART_EMPLOYEE, 13, 14
	setobjectmovementtype LOCALID_OLDALE_MART_EMPLOYEE, MOVEMENT_TYPE_FACE_DOWN
	return

OldaleTown_EventScript_TownSign::
	msgbox OldaleTown_Text_TownSign, MSGBOX_SIGN
	end

OldaleTown_EventScript_Girl::
	msgbox OldaleTown_Text_SavingMyProgress, MSGBOX_NPC
	end

OldaleTown_EventScript_MartEmployee::
    msgbox MultiverseOldale_TextMart, MSGBOX_NPC
    end

OldaleTown_LegacyMartEmployee:
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_POTION_OLDALE, OldaleTown_EventScript_ExplainPotion
	goto_if_set FLAG_TEMP_1, OldaleTown_EventScript_ExplainPotion
	setflag FLAG_TEMP_1
	playbgm MUS_FOLLOW_ME, FALSE
	msgbox OldaleTown_Text_IWorkAtPokemonMart, MSGBOX_DEFAULT
	closemessage
	switch VAR_FACING
	case DIR_SOUTH, OldaleTown_EventScript_GoToMartSouth
	case DIR_NORTH, OldaleTown_EventScript_GoToMartNorth
	case DIR_EAST, OldaleTown_EventScript_GoToMartEast
	end

OldaleTown_EventScript_GoToMartSouth::
	applymovement LOCALID_OLDALE_MART_EMPLOYEE, OldaleTown_Movement_EmployeeSouth
	applymovement LOCALID_PLAYER, OldaleTown_Movement_PlayerSouth
	waitmovement 0
	goto OldaleTown_EventScript_ExplainPokemonMart
	end

OldaleTown_EventScript_GoToMartNorth::
	applymovement LOCALID_OLDALE_MART_EMPLOYEE, OldaleTown_Movement_EmployeeNorth
	applymovement LOCALID_PLAYER, OldaleTown_Movement_PlayerNorth
	waitmovement 0
	goto OldaleTown_EventScript_ExplainPokemonMart
	end

OldaleTown_EventScript_GoToMartEast::
	applymovement LOCALID_PLAYER, OldaleTown_Movement_PlayerEast
	applymovement LOCALID_OLDALE_MART_EMPLOYEE, OldaleTown_Movement_EmployeeEast
	waitmovement 0
	goto OldaleTown_EventScript_ExplainPokemonMart
	end

OldaleTown_EventScript_ExplainPokemonMart::
	msgbox OldaleTown_Text_ThisIsAPokemonMart, MSGBOX_DEFAULT
	giveitem ITEM_POTION
	goto_if_eq VAR_RESULT, FALSE, OldaleTown_EventScript_BagIsFull
	msgbox OldaleTown_Text_PotionExplanation, MSGBOX_DEFAULT
	setflag FLAG_RECEIVED_POTION_OLDALE
	fadedefaultbgm
	release
	end

OldaleTown_EventScript_ExplainPotion::
	msgbox OldaleTown_Text_PotionExplanation, MSGBOX_DEFAULT
	release
	end

OldaleTown_EventScript_BagIsFull::
	msgbox gText_TooBadBagIsFull, MSGBOX_DEFAULT
	fadedefaultbgm
	release
	end

OldaleTown_Movement_EmployeeEast:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_in_place_faster_down
	step_end

OldaleTown_Movement_EmployeeSouth:
	walk_left
	walk_up
	walk_up
	walk_right
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_in_place_faster_down
	step_end

OldaleTown_Movement_EmployeeNorth:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_in_place_faster_down
	step_end

OldaleTown_Movement_Unknown1:
	walk_up
	walk_up
	walk_right
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	delay_8
	walk_in_place_faster_down
	step_end

OldaleTown_Movement_PlayerEast:
	walk_right
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

OldaleTown_Movement_PlayerSouth:
	delay_16
	delay_16
	delay_16
	delay_16
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

OldaleTown_Movement_PlayerNorth:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

OldaleTown_Movement_Unknown2:
	walk_left
	walk_up
	walk_up
	walk_right
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

OldaleTown_EventScript_FootprintsMan::
	lock
	faceplayer
	goto_if_set FLAG_ADVENTURE_STARTED, OldaleTown_EventScript_NotBlockingPath
	msgbox OldaleTown_Text_DiscoveredFootprints, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FOOTPRINTS_MAN, Common_Movement_FaceOriginalDirection
	waitmovement 0
	release
	end

OldaleTown_EventScript_BlockedPath::
	lockall
	applymovement LOCALID_PLAYER, OldaleTown_Movement_PlayerStepBack
	applymovement LOCALID_FOOTPRINTS_MAN, OldaleTown_Movement_BackUp
	waitmovement 0
	msgbox OldaleTown_Text_WaitDontComeInHere, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_FOOTPRINTS_MAN, OldaleTown_Movement_ReturnToOriginalPosition
	waitmovement 0
	releaseall
	end

OldaleTown_EventScript_NotBlockingPath::
	msgbox OldaleTown_Text_FinishedSketchingFootprints, MSGBOX_DEFAULT
	release
	end

OldaleTown_EventScript_Rival::
	lockall
	applymovement LOCALID_OLDALE_RIVAL, Common_Movement_FacePlayer
	waitmovement 0
	setvar VAR_0x8009, 0
	goto OldaleTown_EventScript_ShowRivalMessage
	end

OldaleTown_EventScript_RivalTrigger1::
	lockall
	applymovement LOCALID_OLDALE_RIVAL, OldaleTown_Movement_RivalApproachPlayer1
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	setvar VAR_0x8009, 1
	goto OldaleTown_EventScript_ShowRivalMessage
	end

OldaleTown_EventScript_RivalTrigger2::
	lockall
	applymovement LOCALID_OLDALE_RIVAL, OldaleTown_Movement_RivalApproachPlayer2
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	setvar VAR_0x8009, 1
	goto OldaleTown_EventScript_ShowRivalMessage
	end

OldaleTown_EventScript_RivalTrigger3::
	lockall
	applymovement LOCALID_OLDALE_RIVAL, OldaleTown_Movement_RivalApproachPlayer3
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	setvar VAR_0x8009, 1
	goto OldaleTown_EventScript_ShowRivalMessage
	end

OldaleTown_EventScript_ShowRivalMessage::
	checkplayergender
	goto_if_eq VAR_RESULT, MALE, OldaleTown_EventScript_ShowMayMessage
	goto_if_eq VAR_RESULT, FEMALE, OldaleTown_EventScript_ShowBrendanMessage
	end

OldaleTown_EventScript_ShowMayMessage::
	msgbox OldaleTown_Text_MayLetsGoBack, MSGBOX_DEFAULT
	goto OldaleTown_EventScript_RivalFinish
	end

OldaleTown_EventScript_ShowBrendanMessage::
	msgbox OldaleTown_Text_BrendanLetsGoBack, MSGBOX_DEFAULT
	goto OldaleTown_EventScript_RivalFinish
	end

OldaleTown_EventScript_RivalFinish::
	closemessage
	call_if_eq VAR_0x8009, 0, OldaleTown_EventScript_DoExitMovement1
	call_if_eq VAR_0x8009, 1, OldaleTown_EventScript_DoExitMovement2
	applymovement LOCALID_OLDALE_RIVAL, OldaleTown_Movement_RivalExit
	waitmovement 0
	removeobject LOCALID_OLDALE_RIVAL
	setvar VAR_OLDALE_RIVAL_STATE, 2
	setflag FLAG_HIDE_OLDALE_TOWN_RIVAL
	releaseall
	end

OldaleTown_EventScript_DoExitMovement1::
	goto_if_ne VAR_FACING, DIR_SOUTH, OldaleTown_EventScript_DoExitMovement2
	applymovement LOCALID_OLDALE_RIVAL, OldaleTown_Movement_RivalExit
	waitmovement 0
	return

OldaleTown_EventScript_DoExitMovement2::
	applymovement LOCALID_PLAYER, OldaleTown_Movement_WatchRivalExit
	applymovement LOCALID_OLDALE_RIVAL, OldaleTown_Movement_RivalExit
	waitmovement 0
	return

OldaleTown_Movement_RivalApproachPlayer1:
	walk_left
	walk_left
	step_end

OldaleTown_Movement_RivalApproachPlayer2:
	walk_left
	step_end

OldaleTown_Movement_RivalApproachPlayer3:
	face_left
	step_end

OldaleTown_Movement_RivalExit:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

OldaleTown_Movement_WatchRivalExit:
	delay_8
	delay_4
	walk_in_place_faster_down
	step_end

OldaleTown_Movement_PlayerStepBack:
	delay_8
	walk_right
	step_end

OldaleTown_Movement_BackUp:
	walk_fast_up
	walk_in_place_faster_left
	lock_facing_direction
	walk_right
	unlock_facing_direction
	step_end

OldaleTown_Movement_ReturnToOriginalPosition:
	walk_down
	walk_left
	step_end

OldaleTown_Text_SavingMyProgress:
	.string "The road north joins ROUTE 102.\p"
	.string "Follow it west and you'll reach\n"
	.string "DRESCO, the biggest city around!$"

OldaleTown_Text_IWorkAtPokemonMart:
	.string "Hi!\n"
	.string "I work at a POKéMON MART.\p"
	.string "Can I get you to come with me?$"

OldaleTown_Text_ThisIsAPokemonMart:
	.string "This is a POKéMON MART.\n"
	.string "Just look for our blue roof.\p"
	.string "We sell a variety of goods including\n"
	.string "POKé BALLS for catching POKéMON.\p"
	.string "Here, I'd like you to have this as\n"
	.string "a promotional item.$"

OldaleTown_Text_PotionExplanation:
	.string "A POTION can be used anytime, so it's\n"
	.string "even more useful than a POKéMON CENTER\l"
	.string "in certain situations.$"

OldaleTown_Text_WaitDontComeInHere:
	.string "Aaaaah! Wait!\n"
	.string "Please don't come in here.\p"
	.string "I just discovered the footprints of\n"
	.string "a rare POKéMON!\p"
	.string "Wait until I finish sketching\n"
	.string "them, okay?$"

OldaleTown_Text_DiscoveredFootprints:
	.string "I just discovered the footprints of\n"
	.string "a rare POKéMON!\p"
	.string "Wait until I finish sketching\n"
	.string "them, okay?$"

OldaleTown_Text_FinishedSketchingFootprints:
	.string "I finished sketching the footprints of\n"
	.string "a rare POKéMON.\p"
	.string "But it turns out they were only my\n"
	.string "own footprints…$"

OldaleTown_Text_MayLetsGoBack:
	.string "MAY: {PLAYER}{KUN}!\n"
	.string "Over here!\l"
	.string "Let's hurry home!$"

OldaleTown_Text_BrendanLetsGoBack:
	.string "BRENDAN: I'm heading back to my dad's\n"
	.string "LAB now.\l"
	.string "{PLAYER}, you should hustle back, too.$"

OldaleTown_Text_TownSign:
	.string "BELLIN TOWN\n"
	.string "“A quiet stop on the road ahead.”$"


MultiverseOldale_ToRoute101::
    lockall
    warp MAP_ROUTE101, 23, 6
    waitstate
    releaseall
    end
MultiverseOldale_NorthClosed::
    lockall
    warp MAP_ROUTE102, 51, 38
    waitstate
    releaseall
    end
MultiverseOldale_StepBack:
    walk_down
    step_end
MultiverseOldale_TextClosed:
    .string "The road ahead is not open yet.$"
MultiverseOldale_TextMart:
    .string "Welcome! The POKé MART is\nnear the west side of town.$"

Multiverse_DoorLocked::
	msgbox Multiverse_TextDoorLocked, MSGBOX_SIGN
	end
Multiverse_TextDoorLocked:
	.string "It's locked. No one seems to be home.$"

@ ---- autumn in Bellin: five shy Pokemon in the leaf piles
Harvest_Setup:
	setflag FLAG_TEMP_1A
	call_if_set FLAG_BELLIN_LEAF_1, Harvest_Show1
	setflag FLAG_TEMP_1B
	call_if_set FLAG_BELLIN_LEAF_2, Harvest_Show2
	setflag FLAG_TEMP_1C
	call_if_set FLAG_BELLIN_LEAF_3, Harvest_Show3
	setflag FLAG_TEMP_1D
	call_if_set FLAG_BELLIN_LEAF_4, Harvest_Show4
	setflag FLAG_TEMP_1E
	call_if_set FLAG_BELLIN_LEAF_5, Harvest_Show5
	return

Harvest_Show1:
	clearflag FLAG_TEMP_1A
	return

Harvest_Show2:
	clearflag FLAG_TEMP_1B
	return

Harvest_Show3:
	clearflag FLAG_TEMP_1C
	return

Harvest_Show4:
	clearflag FLAG_TEMP_1D
	return

Harvest_Show5:
	clearflag FLAG_TEMP_1E
	return

Harvest_Count:
	setvar VAR_TEMP_1, 0
	call_if_set FLAG_BELLIN_LEAF_1, Harvest_AddOne
	call_if_set FLAG_BELLIN_LEAF_2, Harvest_AddOne
	call_if_set FLAG_BELLIN_LEAF_3, Harvest_AddOne
	call_if_set FLAG_BELLIN_LEAF_4, Harvest_AddOne
	call_if_set FLAG_BELLIN_LEAF_5, Harvest_AddOne
	return
Harvest_AddOne:
	addvar VAR_TEMP_1, 1
	return

Harvest_Girl::
	lock
	faceplayer
	goto_if_set FLAG_BELLIN_LEAF_PRIZE, Harvest_GirlAfter
	call Harvest_Count
	goto_if_eq VAR_TEMP_1, 5, Harvest_GirlPrize
	msgbox Harvest_Girl_Ask, MSGBOX_DEFAULT
	goto_if_eq VAR_TEMP_1, 0, Harvest_GirlEnd
	buffernumberstring STR_VAR_1, VAR_TEMP_1
	msgbox Harvest_Girl_Some, MSGBOX_DEFAULT
Harvest_GirlEnd:
	release
	end
Harvest_GirlPrize:
	msgbox Harvest_Girl_Prize, MSGBOX_DEFAULT
	giveitem ITEM_LEAF_STONE
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_BELLIN_LEAF_PRIZE
Harvest_GirlAfter:
	msgbox Harvest_Girl_After, MSGBOX_DEFAULT
	release
	end

Harvest_Girl_Ask:
	.string "We're playing hide-and-seek, and\n"
	.string "I can't find anybody!\p"
	.string "Five POKéMON are hiding in the leaf\n"
	.string "piles around town. Help me look?$"

Harvest_Girl_Some:
	.string "You found {STR_VAR_1} so far! Keep going!$"

Harvest_Girl_Prize:
	.string "All five! You're the best seeker in\n"
	.string "BELLIN! This is for you!$"

Harvest_Girl_After:
	.string "They play under the big tree every\n"
	.string "day now. Come back and say hi!$"

Harvest_Empty:
	playse SE_PUDDLE
	msgbox Harvest_Empty_Text, MSGBOX_DEFAULT
	releaseall
	end

Harvest_Empty_Text:
	.string "Just leaves this time. Crunch!$"

Harvest_Pile1::
	lockall
	goto_if_set FLAG_BELLIN_LEAF_1, Harvest_Empty
	playse SE_PUDDLE
	msgbox Harvest_Rustle_Text, MSGBOX_DEFAULT
	playmoncry SPECIES_SENTRET, CRY_MODE_ENCOUNTER
	msgbox Harvest_Found1_Text, MSGBOX_DEFAULT
	waitmoncry
	setflag FLAG_BELLIN_LEAF_1
	clearflag FLAG_TEMP_1A
	addobject 12
	releaseall
	end

Harvest_Found1_Text:
	.string "SENTRET popped out of the leaves!\n"
	.string "It runs off to the big tree.$"

Harvest_Mon1::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SENTRET, CRY_MODE_NORMAL
	msgbox Harvest_Mon1_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Harvest_Mon1_Text:
	.string "SENTRET has leaves all over it.\n"
	.string "It looks very happy.$"

Harvest_Pile2::
	lockall
	goto_if_set FLAG_BELLIN_LEAF_2, Harvest_Empty
	playse SE_PUDDLE
	msgbox Harvest_Rustle_Text, MSGBOX_DEFAULT
	playmoncry SPECIES_PACHIRISU, CRY_MODE_ENCOUNTER
	msgbox Harvest_Found2_Text, MSGBOX_DEFAULT
	waitmoncry
	setflag FLAG_BELLIN_LEAF_2
	clearflag FLAG_TEMP_1B
	addobject 13
	releaseall
	end

Harvest_Found2_Text:
	.string "PACHIRISU popped out of the leaves!\n"
	.string "It runs off to the big tree.$"

Harvest_Mon2::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_PACHIRISU, CRY_MODE_NORMAL
	msgbox Harvest_Mon2_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Harvest_Mon2_Text:
	.string "PACHIRISU has leaves all over it.\n"
	.string "It looks very happy.$"

Harvest_Pile3::
	lockall
	goto_if_set FLAG_BELLIN_LEAF_3, Harvest_Empty
	playse SE_PUDDLE
	msgbox Harvest_Rustle_Text, MSGBOX_DEFAULT
	playmoncry SPECIES_HOOTHOOT, CRY_MODE_ENCOUNTER
	msgbox Harvest_Found3_Text, MSGBOX_DEFAULT
	waitmoncry
	setflag FLAG_BELLIN_LEAF_3
	clearflag FLAG_TEMP_1C
	addobject 14
	releaseall
	end

Harvest_Found3_Text:
	.string "HOOTHOOT popped out of the leaves!\n"
	.string "It runs off to the big tree.$"

Harvest_Mon3::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_HOOTHOOT, CRY_MODE_NORMAL
	msgbox Harvest_Mon3_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Harvest_Mon3_Text:
	.string "HOOTHOOT has leaves all over it.\n"
	.string "It looks very happy.$"

Harvest_Pile4::
	lockall
	goto_if_set FLAG_BELLIN_LEAF_4, Harvest_Empty
	playse SE_PUDDLE
	msgbox Harvest_Rustle_Text, MSGBOX_DEFAULT
	playmoncry SPECIES_DEERLING_AUTUMN, CRY_MODE_ENCOUNTER
	msgbox Harvest_Found4_Text, MSGBOX_DEFAULT
	waitmoncry
	setflag FLAG_BELLIN_LEAF_4
	clearflag FLAG_TEMP_1D
	addobject 15
	releaseall
	end

Harvest_Found4_Text:
	.string "DEERLING popped out of the leaves!\n"
	.string "It runs off to the big tree.$"

Harvest_Mon4::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_DEERLING_AUTUMN, CRY_MODE_NORMAL
	msgbox Harvest_Mon4_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Harvest_Mon4_Text:
	.string "DEERLING has leaves all over it.\n"
	.string "It looks very happy.$"

Harvest_Pile5::
	lockall
	goto_if_set FLAG_BELLIN_LEAF_5, Harvest_Empty
	playse SE_PUDDLE
	msgbox Harvest_Rustle_Text, MSGBOX_DEFAULT
	playmoncry SPECIES_TEDDIURSA, CRY_MODE_ENCOUNTER
	msgbox Harvest_Found5_Text, MSGBOX_DEFAULT
	waitmoncry
	setflag FLAG_BELLIN_LEAF_5
	clearflag FLAG_TEMP_1E
	addobject 16
	releaseall
	end

Harvest_Found5_Text:
	.string "TEDDIURSA popped out of the leaves!\n"
	.string "It runs off to the big tree.$"

Harvest_Mon5::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_TEDDIURSA, CRY_MODE_NORMAL
	msgbox Harvest_Mon5_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Harvest_Mon5_Text:
	.string "TEDDIURSA has leaves all over it.\n"
	.string "It looks very happy.$"

Harvest_Rustle_Text:
	.string "The leaf pile rustles…$"

Harvest_Farmer::
	lock
	faceplayer
	goto_if_set FLAG_MISSION_CROW_DONE, Harvest_FarmerAfter
	goto_if_set FLAG_CROW_ALL, Harvest_FarmerThanks
	goto_if_set FLAG_MISSION_CROW_ACTIVE, Harvest_FarmerWait
	msgbox Harvest_Farmer_Text, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Harvest_FarmerYes
	msgbox Harvest_Farmer_No, MSGBOX_DEFAULT
	release
	end

Harvest_Farmer_Text:
	.string "It is always autumn in BELLIN.\n"
	.string "Nobody knows why.\p"
	.string "Good for the wheat, so I don't ask.\p"
	.string "But this morning three MURKROW took\n"
	.string "three pumpkin pies! From my window!\l"
	.string "Will you get them back?$"

Harvest_Picnic::
	msgbox Harvest_Picnic_Text, MSGBOX_NPC
	end

Harvest_Picnic_Text:
	.string "I brought ten sandwiches!\p"
	.string "…I brought six sandwiches.$"

Harvest_Picnic2::
	msgbox Harvest_Picnic2_Text, MSGBOX_NPC
	end

Harvest_Picnic2_Text:
	.string "He ate four on the way here.$"

Harvest_Raker::
	msgbox Harvest_Raker_Text, MSGBOX_NPC
	end

Harvest_Raker_Text:
	.string "I rake the leaves. The POKéMON jump\n"
	.string "in. I rake them again.\p"
	.string "Best job in the world.$"

Harvest_StallBerry::
	lock
	faceplayer
	message Harvest_StallBerry_Text
	waitmessage
	pokemart Harvest_StallBerry_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Harvest_StallBerry_Items:
	.2byte ITEM_ORAN_BERRY
	.2byte ITEM_PECHA_BERRY
	.2byte ITEM_CHERI_BERRY
	.2byte ITEM_RAWST_BERRY
	.2byte ITEM_ASPEAR_BERRY
	pokemartlistend

Harvest_StallBerry_Text:
	.string "Fresh from the trees! Have a look!$"

Harvest_StallSweet::
	lock
	faceplayer
	message Harvest_StallSweet_Text
	waitmessage
	pokemart Harvest_StallSweet_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
Harvest_StallSweet_Items:
	.2byte ITEM_MOOMOO_MILK
	.2byte ITEM_LAVA_COOKIE
	.2byte ITEM_HONEY
	pokemartlistend

Harvest_StallSweet_Text:
	.string "Warm cakes and cold milk!$"

@ Side quest: pie thieves
SideQuest_CROWHide::
	goto_if_set FLAG_MISSION_CROW_ACTIVE, SideQuest_Return
	setflag FLAG_CROW_1
	setflag FLAG_CROW_2
	setflag FLAG_CROW_3
	return

PieCrow_1::
	lock
	faceplayer
	playmoncry SPECIES_MURKROW, CRY_MODE_ENCOUNTER
	msgbox PieCrow_1_0, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_MURKROW, 9
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, PieCrow_Laughs
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, PieCrow_Laughs
	removeobject LOCALID_BELLIN_CROW_1
	setflag FLAG_CROW_1
	goto PieCrow_Count

PieCrow_1_0:
	.string "A MURKROW with crumbs on its beak. It\n"
	.string "looks at you, then at the pie.$"

PieCrow_2::
	lock
	faceplayer
	playmoncry SPECIES_MURKROW, CRY_MODE_ENCOUNTER
	msgbox PieCrow_2_0, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_MURKROW, 9
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, PieCrow_Laughs
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, PieCrow_Laughs
	removeobject LOCALID_BELLIN_CROW_2
	setflag FLAG_CROW_2
	goto PieCrow_Count

PieCrow_2_0:
	.string "This MURKROW wears a pie tin as a hat.\n"
	.string "It thinks nobody can see it.$"

PieCrow_3::
	lock
	faceplayer
	playmoncry SPECIES_MURKROW, CRY_MODE_ENCOUNTER
	msgbox PieCrow_3_0, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	setwildbattle SPECIES_MURKROW, 9
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, PieCrow_Laughs
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, PieCrow_Laughs
	removeobject LOCALID_BELLIN_CROW_3
	setflag FLAG_CROW_3
	goto PieCrow_Count

PieCrow_3_0:
	.string "A very round MURKROW. It cannot fly\n"
	.string "right now. It can still be angry!$"

PieCrow_Laughs:
	msgbox PieCrow_Laughs_0, MSGBOX_DEFAULT
	release
	end
PieCrow_Count:
	playse SE_SELECT
	msgbox PieCrow_Back, MSGBOX_DEFAULT
	goto_if_unset FLAG_CROW_1, PieCrow_End
	goto_if_unset FLAG_CROW_2, PieCrow_End
	goto_if_unset FLAG_CROW_3, PieCrow_End
	setflag FLAG_CROW_ALL
	msgbox PieCrow_All, MSGBOX_DEFAULT
PieCrow_End:
	release
	end

Harvest_FarmerYes:
	setflag FLAG_MISSION_CROW_ACTIVE
	clearflag FLAG_CROW_1
	clearflag FLAG_CROW_2
	clearflag FLAG_CROW_3
	addobject LOCALID_BELLIN_CROW_1
	addobject LOCALID_BELLIN_CROW_2
	addobject LOCALID_BELLIN_CROW_3
	playse SE_PIN
	msgbox Harvest_Farmer_Yes, MSGBOX_DEFAULT
	release
	end
Harvest_FarmerWait:
	msgbox Harvest_Farmer_Wait, MSGBOX_DEFAULT
	release
	end
Harvest_FarmerThanks:
	msgbox Harvest_Farmer_Thanks, MSGBOX_DEFAULT
	giveitem ITEM_BLACK_GLASSES
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_MISSION_CROW_DONE
	giveitem ITEM_MOOMOO_MILK, 3
Harvest_FarmerAfter:
	msgbox Harvest_Farmer_After, MSGBOX_DEFAULT
	release
	end

PieCrow_Laughs_0:
	.string "MURKROW laughs and stays where it is.$"

PieCrow_Back:
	.string "You got one pumpkin pie back! It is\n"
	.string "only a little bit pecked.$"

PieCrow_All:
	.string "That was the last pie. Back to the\n"
	.string "farmer!$"

Harvest_Farmer_Yes:
	.string "They flew off in three directions. One\n"
	.string "west, one up to the blue house, one\l"
	.string "past the wood pile in the east.\p"
	.string "Black feathers, big appetite.$"

Harvest_Farmer_No:
	.string "Then no pie this year. The wheat looks\n"
	.string "nice, at least.$"

Harvest_Farmer_Wait:
	.string "Any pie yet? West of the big path, at\n"
	.string "the blue house, and by the wood pile.$"

Harvest_Farmer_Thanks:
	.string "My pies! Well, most of my pies. One of\n"
	.string "those rascals dropped these. Very\l"
	.string "stylish. You should have them.$"

Harvest_Farmer_After:
	.string "It is always autumn in BELLIN. Nobody\n"
	.string "knows why. Good for the pies, so I do\l"
	.string "not ask.$"

