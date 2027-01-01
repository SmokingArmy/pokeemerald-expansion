@ Rift battles: six wild cosmic POKéMON out in the world. The player picks a live fight (src/live_arena.c) or the usual battle;
@ both give the same. Nothing in the story needs them.

@ As in include/live_arena.h
.set LIVE_ARENA_RIFT, 4
.set RIFT_VERDANT, 0
.set RIFT_RIVER, 1
.set RIFT_CRYSTAL, 2
.set RIFT_THALASSA, 3
.set RIFT_SKY, 4
.set RIFT_FROST, 5

.macro rift_battle name:req, place:req, species:req, level:req, item:req, flag:req
.global Rift_\name
Rift_\name:
	lock
	setvar VAR_0x8009, RIFT_\place
	bufferspeciesname STR_VAR_1, \species
	call Rift_Flicker
	playmoncry \species, CRY_MODE_ENCOUNTER
	waitmoncry
	call Rift_Ask
	goto_if_eq VAR_RESULT, 0, Rift_\name\()_Live
	goto_if_eq VAR_RESULT, 1, Rift_\name\()_Turns
	goto Rift_NotNow
Rift_\name\()_Live:
	call Rift_LiveFight
	goto_if_eq VAR_RESULT, TRUE, Rift_\name\()_Won
	goto Rift_NotNow
Rift_\name\()_Turns:
	closemessage
	setwildbattle \species, \level
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, Rift_\name\()_Won
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, Rift_\name\()_Won
	release
	end
Rift_\name\()_Won:
	bufferspeciesname STR_VAR_1, \species
	msgbox Rift_Text_Calm, MSGBOX_DEFAULT
	giveitem \item
	goto_if_eq VAR_RESULT, FALSE, Rift_BagFull
	closemessage
	call Rift_Flicker
	setflag \flag
	playse SE_M_TELEPORT
	removeobject VAR_LAST_TALKED
	goto Rift_Count
.endm

	rift_battle Starcurl, VERDANT, SPECIES_STARCURL, 18, ITEM_MUSCLE_BAND, FLAG_RIFT_BATTLE_VERDANT
	rift_battle Nebclaw, RIVER, SPECIES_NEBCLAW, 23, ITEM_SILVER_POWDER, FLAG_RIFT_BATTLE_RIVER
	rift_battle Riftcairn, CRYSTAL, SPECIES_RIFTCAIRN, 31, ITEM_EVIOLITE, FLAG_RIFT_BATTLE_CRYSTAL
	rift_battle Astroray, THALASSA, SPECIES_ASTRORAY, 40, ITEM_WISE_GLASSES, FLAG_RIFT_BATTLE_THALASSA
	rift_battle Novawren, SKY, SPECIES_NOVAWREN, 46, ITEM_CHOICE_SCARF, FLAG_RIFT_BATTLE_SKY
	rift_battle Voidlop, FROST, SPECIES_VOIDLOP, 53, ITEM_EXPERT_BELT, FLAG_RIFT_BATTLE_FROST

Rift_Flicker:
	applymovement VAR_LAST_TALKED, Rift_Move_Flicker
	playse SE_M_CONFUSE_RAY
	waitmovement 0
	return

Rift_Move_Flicker:
	set_invisible
	delay_4
	set_visible
	delay_8
	set_invisible
	delay_4
	set_visible
	delay_4
	set_invisible
	delay_8
	set_visible
	step_end

Rift_Ask:
	goto_if_set FLAG_RIFT_BATTLE_SEEN, Rift_AskAgain
	msgbox Rift_Text_First, MSGBOX_DEFAULT
	setflag FLAG_RIFT_BATTLE_SEEN
	goto Rift_Choose
Rift_AskAgain:
	msgbox Rift_Text_Again, MSGBOX_DEFAULT
Rift_Choose:
	dynmultichoice 15, 4, FALSE, 3, 0, DYN_MULTICHOICE_CB_NONE, Rift_OptLive, Rift_OptTurns, Rift_OptNo
	return

@ VAR_RESULT: TRUE if it was won
Rift_LiveFight:
	msgbox Rift_Text_Who, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, Rift_LiveNo
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, Rift_LiveEgg
	setvar VAR_0x8005, LIVE_ARENA_RIFT
	copyvar VAR_0x8006, VAR_0x8009
	callnative Script_LiveArena
	waitstate
	return
Rift_LiveEgg:
	msgbox Rift_Text_Egg, MSGBOX_DEFAULT
Rift_LiveNo:
	setvar VAR_RESULT, FALSE
	return

Rift_NotNow:
	closemessage
	release
	end

Rift_BagFull:
	msgbox Rift_Text_BagFull, MSGBOX_DEFAULT
	release
	end

Rift_Count:
	goto_if_unset FLAG_RIFT_BATTLE_VERDANT, Rift_NotNow
	goto_if_unset FLAG_RIFT_BATTLE_RIVER, Rift_NotNow
	goto_if_unset FLAG_RIFT_BATTLE_CRYSTAL, Rift_NotNow
	goto_if_unset FLAG_RIFT_BATTLE_THALASSA, Rift_NotNow
	goto_if_unset FLAG_RIFT_BATTLE_SKY, Rift_NotNow
	goto_if_unset FLAG_RIFT_BATTLE_FROST, Rift_NotNow
	msgbox Rift_Text_All, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 5
	release
	end

Rift_OptLive:
	.string "Live battle$"
Rift_OptTurns:
	.string "Turn-based$"
Rift_OptNo:
	.string "Not now$"

Rift_Text_First:
	.string "{STR_VAR_1} flickers in and out.\n"
	.string "A small rift is bending time around it!\p"
	.string "Jump in and fight it LIVE, without\n"
	.string "turns? Or battle the usual way?$"
Rift_Text_Again:
	.string "{STR_VAR_1} flickers in and out.\n"
	.string "How will you battle it?$"
Rift_Text_Who:
	.string "Who jumps into the rift?$"
Rift_Text_Egg:
	.string "An EGG should stay out of there!$"
Rift_Text_Calm:
	.string "Time moves normally again.\n"
	.string "{STR_VAR_1} looks calm now.\p"
	.string "It leaves something for you!$"
Rift_Text_BagFull:
	.string "Your BAG is full. It waits for you\n"
	.string "while you make room.$"
Rift_Text_All:
	.string "That was the sixth rift. Everything\n"
	.string "feels still for a moment…\p"
	.string "There is something on the ground!$"
