PalaceBooks_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, PalBooks_OnLoad
	.byte 0

PalBooks_OnLoad:
	call_if_ge VAR_LEAGUE_RUN, 3, PalBooks_Open
	end
PalBooks_Open:
	setmetatile 7, 1, 0x10, TRUE
	setmetatile 8, 1, 0x94, TRUE
	setmetatile 9, 1, 0x12, TRUE
	setmetatile 7, 2, 0x9C, TRUE
	setmetatile 8, 2, 0x9D, TRUE
	setmetatile 9, 2, 0x9E, TRUE
	setmetatile 7, 3, 0x9F, TRUE
	setmetatile 8, 3, 0xA0, FALSE
	setmetatile 9, 3, 0xA1, TRUE
	return

PalBooks_Master::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_RUN, 3, PalBooks_Beaten
	playbgm MUS_ENCOUNTER_ELITE_FOUR, FALSE
	msgbox PalBooks_In, MSGBOX_DEFAULT
	cleartrainerflag TRAINER_LEAGUE_OSRIC
	trainerbattle_no_intro TRAINER_LEAGUE_OSRIC, PalBooks_Lose
	setvar VAR_LEAGUE_RUN, 3
	playse SE_DOOR
	call PalBooks_Open
	special DrawWholeMapView
	delay 20
PalBooks_Beaten:
	msgbox PalBooks_After, MSGBOX_DEFAULT
	release
	end

PalBooks_In:
	.string "Quiet, please. They are reading.\p"
	.string "…Oh, the ghosts, I mean. I am OSRIC. I\n"
	.string "have written down every battle ever\l"
	.string "fought in this palace.\p"
	.string "Yours is still missing. Shall we fill a\n"
	.string "page?$"

PalBooks_Lose:
	.string "What a sentence. What an ending!$"

PalBooks_After:
	.string "Chapter one: a child with a torch. I\n"
	.string "know a good beginning when I see one.\p"
	.string "Mind the third step. The third step\n"
	.string "does not exist.$"

