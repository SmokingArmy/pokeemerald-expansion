BlueOldMan_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BOld_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, BOld_OnLoad
	.byte 0

BOld_OnTransition:
	call BlueWorld_Flags
	goto_if_ge VAR_BLUE_STATE, 6, BOld_InColor
	end
BOld_InColor:
	setmaplayoutindex LAYOUT_BLUE_OLD_MAN_COLOR
	savebgm MUS_BLUE_COLOR
	end

BOld_OnLoad:
	goto_if_ge VAR_BLUE_STATE, 6, BOld_LoadEnd
	call_if_set FLAG_BLUE_FLOWER_2, BOld_AllRings
BOld_LoadEnd:
	end

BOld_AllRings:
	call BOld_Ring0
	call BOld_Ring1
	call BOld_Ring2
	return

BOld_Flower::
	lockall
	goto_if_lt VAR_BLUE_STATE, 4, BOld_FlowerPlain
	msgbox BOld_FlowerTouch, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_BLUE_FLOWER_2
	clearflag FLAG_BLUE_BLOOM_2
	playse SE_M_MORNING_SUN
	removeobject LOCALID_BOLD_FLOWER
	addobject LOCALID_BOLD_BLOOM
	call BOld_Ring0
	special DrawWholeMapView
	playse SE_SELECT
	delay 16
	call BOld_Ring1
	special DrawWholeMapView
	playse SE_SELECT
	delay 16
	call BOld_Ring2
	special DrawWholeMapView
	playse SE_SELECT
	delay 16
	delay 20
	playfanfare MUS_OBTAIN_ITEM
	msgbox BlueWorld_GotFlower, MSGBOX_DEFAULT
	waitfanfare
	call BlueWorld_CountFlowers
	releaseall
	end
BOld_FlowerPlain:
	msgbox BOld_FlowerSee, MSGBOX_DEFAULT
	releaseall
	end
BOld_Bloom::
	msgbox BlueWorld_BloomText, MSGBOX_SIGN
	end
BOld_Ring0:
	setmetatile 9, 2, 36, FALSE
	setmetatile 8, 3, 37, FALSE
	setmetatile 9, 3, 37, FALSE
	setmetatile 10, 3, 38, TRUE
	setmetatile 9, 4, 36, FALSE
	return
BOld_Ring1:
	setmetatile 8, 1, 33, TRUE
	setmetatile 9, 1, 31, TRUE
	setmetatile 10, 1, 32, TRUE
	setmetatile 7, 2, 36, FALSE
	setmetatile 8, 2, 36, FALSE
	setmetatile 10, 2, 36, FALSE
	setmetatile 7, 3, 37, FALSE
	setmetatile 7, 4, 39, FALSE
	setmetatile 8, 4, 36, FALSE
	setmetatile 10, 4, 36, FALSE
	setmetatile 8, 5, 37, FALSE
	setmetatile 9, 5, 37, FALSE
	setmetatile 10, 5, 37, FALSE
	return
BOld_Ring2:
	return

BOld_FlowerSee:
	.string "A flower in a pot. It has two shades\n"
	.string "and does its best with them.$"

BOld_FlowerTouch:
	.string "You touch it with your colorful hand…$"

BOld_Man::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 5, BOld_Man5
	goto_if_eq VAR_BLUE_STATE, 4, BOld_Man4
	msgbox BOld_0, MSGBOX_DEFAULT
	msgbox BOld_1, MSGBOX_DEFAULT
	msgbox BOld_2, MSGBOX_DEFAULT
	msgbox BOld_3, MSGBOX_DEFAULT
	setvar VAR_BLUE_STATE, 4
	release
	end
BOld_Man4:
	msgbox BOld_4, MSGBOX_DEFAULT
	release
	end
BOld_Man5:
	msgbox BOld_5, MSGBOX_DEFAULT
	release
	end
BOld_Cubone::
	lock
	faceplayer
	playmoncry SPECIES_CUBONE, CRY_MODE_WEAK
	msgbox BOld_6, MSGBOX_DEFAULT
	waitmoncry
	release
	end

BOld_0:
	.string "OLD MAN: Come in, come in. You do not\n"
	.string "frighten me. I am too old for that.\p"
	.string "You need a door out of here. There is a\n"
	.string "torn place on top of the TOWER. That\l"
	.string "is where the world comes apart.$"

BOld_1:
	.string "OLD MAN: But a GHOST guards the last\n"
	.string "stairs. She lets nobody pass.\p"
	.string "She was the mother of this little one.\n"
	.string "Bad people came, and she stood in\l"
	.string "their way so that her child could run.$"

BOld_2:
	.string "OLD MAN: She loved flowers. We bring\n"
	.string "her some every week. She does not even\l"
	.string "look at them.\p"
	.string "All our flowers are the same. Light and\n"
	.string "dark. How would she know they are for\l"
	.string "HER?$"

BOld_3:
	.string "OLD MAN: But you… whatever you have, it\n"
	.string "might rub off. Touch a flower!\p"
	.string "Take three: the one in my pot, one by\n"
	.string "the fence near the sea, and one that\l"
	.string "somebody left inside the TOWER.$"

BOld_4:
	.string "OLD MAN: Three flowers. My pot, the\n"
	.string "fence by the sea, and the second floor\l"
	.string "of the TOWER.$"

BOld_5:
	.string "OLD MAN: She let you pass? Then hurry!\n"
	.string "The little one ran off to the TOWER.\l"
	.string "She wants to say goodbye.$"

BOld_6:
	.string "CUBONE: …Bone.\p"
	.string "It holds its bone very tight.$"

BOld_Books::
	msgbox BOld_Books_Text, MSGBOX_SIGN
	end

BOld_Books_Text:
	.string "A POKéMON book. “There are 151 kinds.\n"
	.string "The last one is only a rumor.”$"

BOld_Table::
	msgbox BOld_Table_Text, MSGBOX_SIGN
	end

BOld_Table_Text:
	.string "A cup of tea. It could also be soup.\n"
	.string "It is hard to tell in here.$"

