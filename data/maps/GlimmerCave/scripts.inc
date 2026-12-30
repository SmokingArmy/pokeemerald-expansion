GlimmerCave_MapScripts::
	.byte 0

GlimmerCave_Carbink::
	lock
	faceplayer
	msgbox GlimmerCave_Carbink_Text, MSGBOX_DEFAULT
	waitse
	playmoncry SPECIES_CARBINK, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_CARBINK, 12, ITEM_NONE
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	setflag FLAG_GLIMMER_CARBINK
	removeobject VAR_LAST_TALKED
	release
	end

GlimmerCave_Crystal::
	msgbox GlimmerCave_Crystal_Text, MSGBOX_SIGN
	end

GlimmerCave_Carbink_Text:
	.string "You thought it was a crystal.\n"
	.string "It opened its eyes!$"

GlimmerCave_Crystal_Text:
	.string "The crystal is warm. If you hold\n"
	.string "your breath, you can hear it hum.$"

GlimmerCave_Hiker::
	msgbox GlimmerCave_Hiker_Text, MSGBOX_NPC
	end

GlimmerCave_Hiker_Text:
	.string "I only came in here to stay dry!\p"
	.string "The crystals weren't glowing when I\n"
	.string "was a kid. They started a few weeks\l"
	.string "ago, all in one night.$"

