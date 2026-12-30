SilverHut_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SHut_OnTransition
	.byte 0

SHut_OnTransition:
	goto_if_ge VAR_SILVER_STATE, 6, SHut_Sunny
	end
SHut_Sunny:
	savebgm MUS_SILVER_SUN
	end

SHut_Gran::
	lock
	faceplayer
	goto_if_ge VAR_SILVER_STATE, 6, SHut_Gran_Later
	msgbox SHut_Gran_1, MSGBOX_DEFAULT
	release
	end
SHut_Gran_Later:
	msgbox SHut_Gran_2, MSGBOX_DEFAULT
	release
	end

SHut_Gran_1:
	.string "Come in, sit down, drip on the mat.\p"
	.string "My great-grandfather built that gate.\n"
	.string "He said it is a door, and a door needs\l"
	.string "somebody to walk through it.\p"
	.string "We always thought he meant boats.$"

SHut_Gran_2:
	.string "So it WAS a door. And you are the\n"
	.string "second one to come through it.\p"
	.string "The first one fixed my stove and forgot\n"
	.string "his spoon. If you see him, tell him I\l"
	.string "have it.$"

SHut_Books::
	msgbox SHut_Books_Text, MSGBOX_SIGN
	end

SHut_Books_Text:
	.string "FISHING WITHOUT FISH. A YEAR OF RAIN.\n"
	.string "And one with a rocket on it, upside\l"
	.string "down.$"

SHut_Table::
	msgbox SHut_Table_Text, MSGBOX_SIGN
	end

SHut_Table_Text:
	.string "A spoon with a bent handle. A note next\n"
	.string "to it says: his.$"

