Stillworld_Office_MapScripts::
	.byte 0

StillOffice_Log::
	lockall
	msgbox StillOffice_0, MSGBOX_DEFAULT
	msgbox StillOffice_1, MSGBOX_DEFAULT
	msgbox StillOffice_2, MSGBOX_DEFAULT
	msgbox StillOffice_3, MSGBOX_DEFAULT
	releaseall
	end

StillOffice_0:
	.string "A dusty logbook lies open on the desk.\p"
	.string "“DAY 1. Forty of us. New houses, a\n"
	.string "railway, a sea! He says a gate is only\l"
	.string "a bad habit, and here we will learn to\l"
	.string "do without.”$"

StillOffice_1:
	.string "“DAY 212. The ring is running. It takes\n"
	.string "its power from the planet itself. The\l"
	.string "wind has dropped. He says that is a\l"
	.string "coincidence.”$"

StillOffice_2:
	.string "“DAY 230. The sun has not moved since\n"
	.string "breakfast. He told us to write CALM in\l"
	.string "the weather report.”$"

StillOffice_3:
	.string "“DAY 231. It is still not enough, he\n"
	.string "says. A machine will never be enough.\l"
	.string "He needs something that is alive.”\p"
	.string "“I am taking the last train.”\p"
	.string "There is no DAY 232.$"

