Stillworld_Hut_MapScripts::
	.byte 0

StillHut_Ida::
	lock
	faceplayer
	goto_if_ge VAR_CROWN_STATE, 16, StillHut_After
	msgbox StillHut_Ida_0, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	setrespawn HEAL_LOCATION_STILLWORLD
	fadescreen FADE_FROM_BLACK
	msgbox StillHut_Ida_1, MSGBOX_DEFAULT
	release
	end

StillHut_Ida_0:
	.string "Shh. In, in, before the lamps turn. I\n"
	.string "am IDA. I grew the vegetables here,\l"
	.string "back when there was a morning.\p"
	.string "You look tired. Sit down, both of your\n"
	.string "hands round the cup.$"

StillHut_Ida_1:
	.string "We all came because he promised us\n"
	.string "every world there is. Then the wind\l"
	.string "stopped. Then the sea.\p"
	.string "Most of us took the last train. I could\n"
	.string "not leave the plants.\p"
	.string "The lamps in the yard: run behind them.\n"
	.string "And switch off the box at the far end.\l"
	.string "I would do it, but my knees…$"

StillHut_Mon::
	lock
	faceplayer
	playmoncry SPECIES_ROSELIA, CRY_MODE_NORMAL
	msgbox StillHut_Mon_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

StillHut_Mon_0:
	.string "ROSELIA grows towards a small lamp. IDA\n"
	.string "turns it by hand, once a day.$"

StillHut_After:
	msgbox StillHut_After_0, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	release
	end

StillHut_After_0:
	.string "I hung the washing out this morning.\n"
	.string "This MORNING! We have mornings again!\p"
	.string "Sit down, sit down. Tea?$"

