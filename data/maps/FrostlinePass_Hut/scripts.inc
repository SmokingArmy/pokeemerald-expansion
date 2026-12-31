FrostlinePass_Hut_MapScripts::
	.byte 0

FrostHut_Gran::
	lock
	faceplayer
	msgbox FrostHut_Gran_0, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox FrostHut_Gran_1, MSGBOX_DEFAULT
	release
	end

FrostHut_Gran_0:
	.string "Shut the door, shut the door! There.\n"
	.string "Sit down. Cocoa for you, and for the\l"
	.string "little ones too.$"

FrostHut_Gran_1:
	.string "Everybody warm? Good. Come back when\n"
	.string "your toes complain.$"

FrostHut_Man::
	msgbox FrostHut_Man_0, MSGBOX_NPC
	end

FrostHut_Man_0:
	.string "I only came in for five minutes. That\n"
	.string "was on Tuesday.$"

FrostHut_Torkoal::
	lock
	faceplayer
	playmoncry SPECIES_TORKOAL, CRY_MODE_NORMAL
	msgbox FrostHut_Torkoal_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

FrostHut_Torkoal_0:
	.string "TORKOAL is the stove. It is very proud\n"
	.string "of that.$"

