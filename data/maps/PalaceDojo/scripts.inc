PalaceDojo_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, PalDojo_OnLoad
	.byte 0

PalDojo_OnLoad:
	call_if_ge VAR_LEAGUE_RUN, 2, PalDojo_Open
	end
PalDojo_Open:
	setmetatile 7, 1, 0xF, TRUE
	setmetatile 8, 1, 0x82, TRUE
	setmetatile 9, 1, 0x11, TRUE
	setmetatile 7, 2, 0x8A, TRUE
	setmetatile 8, 2, 0x8B, TRUE
	setmetatile 9, 2, 0x8C, TRUE
	setmetatile 7, 3, 0x8D, TRUE
	setmetatile 8, 3, 0x8E, FALSE
	setmetatile 9, 3, 0x8F, TRUE
	return

PalDojo_Master::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_RUN, 2, PalDojo_Beaten
	playbgm MUS_ENCOUNTER_ELITE_FOUR, FALSE
	msgbox PalDojo_In, MSGBOX_DEFAULT
	cleartrainerflag TRAINER_LEAGUE_THORA
	trainerbattle_no_intro TRAINER_LEAGUE_THORA, PalDojo_Lose
	setvar VAR_LEAGUE_RUN, 2
	playse SE_DOOR
	call PalDojo_Open
	special DrawWholeMapView
	delay 20
PalDojo_Beaten:
	msgbox PalDojo_After, MSGBOX_DEFAULT
	release
	end

PalDojo_In:
	.string "Shoes off! No? Fine. The mat has seen\n"
	.string "worse.\p"
	.string "I am THORA. I do not believe in luck, I\n"
	.string "believe in getting up at five. BOW!\l"
	.string "And now: FIGHT!$"

PalDojo_Lose:
	.string "HA! That one hit home!$"

PalDojo_After:
	.string "Good stance, good heart. Tomorrow I\n"
	.string "get up at four.\p"
	.string "OSRIC is next door. Do not let him\n"
	.string "start telling stories. You will never\l"
	.string "get out.$"

