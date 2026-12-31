PalaceStone_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, PalStone_OnLoad
	.byte 0

PalStone_OnLoad:
	call_if_ge VAR_LEAGUE_RUN, 1, PalStone_Open
	end
PalStone_Open:
	setmetatile 7, 1, 0xF, TRUE
	setmetatile 8, 1, 0x8F, TRUE
	setmetatile 9, 1, 0x11, TRUE
	setmetatile 7, 2, 0x97, TRUE
	setmetatile 8, 2, 0x98, TRUE
	setmetatile 9, 2, 0x99, TRUE
	setmetatile 7, 3, 0x9A, TRUE
	setmetatile 8, 3, 0x9B, FALSE
	setmetatile 9, 3, 0x9C, TRUE
	return

PalStone_Master::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_RUN, 1, PalStone_Beaten
	playbgm MUS_ENCOUNTER_ELITE_FOUR, FALSE
	msgbox PalStone_In, MSGBOX_DEFAULT
	cleartrainerflag TRAINER_LEAGUE_HARLAN
	trainerbattle_no_intro TRAINER_LEAGUE_HARLAN, PalStone_Lose
	setvar VAR_LEAGUE_RUN, 1
	playse SE_DOOR
	call PalStone_Open
	special DrawWholeMapView
	delay 20
PalStone_Beaten:
	msgbox PalStone_After, MSGBOX_DEFAULT
	release
	end

PalStone_In:
	.string "So you are the one with the flame! I am\n"
	.string "HARLAN. I dig up what others have\l"
	.string "forgotten.\p"
	.string "This big fellow here lived a hundred\n"
	.string "million years ago. He had no plan,\l"
	.string "either. Show me yours!$"

PalStone_Lose:
	.string "You dig deep. Respect.$"

PalStone_After:
	.string "A stone does not hurry. But it gets\n"
	.string "there. Go on, the door is open.$"

