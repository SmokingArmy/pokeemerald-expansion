PalaceStage_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, PalStage_OnLoad
	.byte 0

PalStage_OnLoad:
	call_if_ge VAR_LEAGUE_RUN, 4, PalStage_Open
	end
PalStage_Open:
	setmetatile 7, 1, 0x10, TRUE
	setmetatile 8, 1, 0x93, TRUE
	setmetatile 9, 1, 0x12, TRUE
	setmetatile 7, 2, 0x9B, TRUE
	setmetatile 8, 2, 0x9C, TRUE
	setmetatile 9, 2, 0x9D, TRUE
	setmetatile 7, 3, 0x9E, TRUE
	setmetatile 8, 3, 0x9F, FALSE
	setmetatile 9, 3, 0xA0, TRUE
	return

PalStage_Master::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_RUN, 4, PalStage_Beaten
	playbgm MUS_ENCOUNTER_ELITE_FOUR, FALSE
	msgbox PalStage_In, MSGBOX_DEFAULT
	cleartrainerflag TRAINER_LEAGUE_LUZIA
	trainerbattle_no_intro TRAINER_LEAGUE_LUZIA, PalStage_Lose
	setvar VAR_LEAGUE_RUN, 4
	playse SE_DOOR
	call PalStage_Open
	special DrawWholeMapView
	delay 20
PalStage_Beaten:
	msgbox PalStage_After, MSGBOX_DEFAULT
	release
	end

PalStage_In:
	.string "Lights! Curtain! And there you are,\n"
	.string "exactly on your mark!\p"
	.string "I am LUZIA. Half of me is moonlight,\n"
	.string "the other half is the dark behind it.\l"
	.string "You will not know which one is coming!$"

PalStage_Lose:
	.string "Brava! BRAVA! What a finale!$"

PalStage_After:
	.string "They will talk about this one for\n"
	.string "years. I will make sure of that.\p"
	.string "Behind this door nobody claps. It is\n"
	.string "only a garden. Take a deep breath.$"

