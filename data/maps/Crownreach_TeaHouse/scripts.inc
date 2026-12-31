Crownreach_TeaHouse_MapScripts::
	.byte 0

CrownTea_Gran::
	lock
	faceplayer
	msgbox CrownTea_Gran_0, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox CrownTea_Gran_1, MSGBOX_DEFAULT
	release
	end

CrownTea_Gran_0:
	.string "Mountain tea. The leaves grow above the\n"
	.string "clouds. Drink it slowly.$"

CrownTea_Gran_1:
	.string "There. Now you will not be tired until\n"
	.string "next Thursday.$"

CrownTea_Man::
	msgbox CrownTea_Man_0, MSGBOX_NPC
	end

CrownTea_Man_0:
	.string "I have been to the LEAGUE four times. I\n"
	.string "always stop here on the way back, and\l"
	.string "she never asks how it went.$"

