Emberline_Inn_MapScripts::
	.byte 0

EmberInn_Keeper::
	lock
	faceplayer
	goto_if_set FLAG_EMBER_CHARCOAL, EmberInn_KeeperRest
	msgbox EmberInn_Keeper_Hello, MSGBOX_DEFAULT
	giveitem ITEM_CHARCOAL
	goto_if_eq VAR_RESULT, FALSE, EmberInn_KeeperFull
	setflag FLAG_EMBER_CHARCOAL
EmberInn_KeeperRest:
	msgbox EmberInn_Keeper_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EmberInn_KeeperNo
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox EmberInn_Keeper_Up, MSGBOX_DEFAULT
	release
	end
EmberInn_KeeperNo:
	msgbox EmberInn_Keeper_No, MSGBOX_DEFAULT
	release
	end
EmberInn_KeeperFull:
	msgbox EmberInn_Keeper_Full, MSGBOX_DEFAULT
	release
	end

EmberInn_Litwick::
	lock
	faceplayer
	playmoncry SPECIES_LITWICK, CRY_MODE_NORMAL
	msgbox EmberInn_Litwick_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

EmberInn_Keeper_Hello:
	.string "Welcome to THE LAST SPARK! Every\n"
	.string "room is taken, the trains are not\l"
	.string "going.\p"
	.string "But nobody leaves my house with\n"
	.string "cold hands. Here, from my own stove.$"

EmberInn_Keeper_Ask:
	.string "The sofa by the fire is still free.\n"
	.string "Rest a while?$"

EmberInn_Keeper_Up:
	.string "There. You even have some color\n"
	.string "again.$"

EmberInn_Keeper_No:
	.string "The sofa is not going anywhere.\n"
	.string "Neither are the trains.$"

EmberInn_Keeper_Full:
	.string "Your BAG is full! Make some room\n"
	.string "and come back.$"

EmberInn_Driver::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 6, EmberInn_DriverAfter
	msgbox EmberInn_Driver_Text, MSGBOX_DEFAULT
	release
	end

EmberInn_Stoker::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 6, EmberInn_StokerAfter
	msgbox EmberInn_Stoker_Text, MSGBOX_DEFAULT
	release
	end

EmberInn_Guest::
	msgbox EmberInn_Guest_Text, MSGBOX_NPC
	end

EmberInn_Guest_Text:
	.string "I had a ticket to the big city in\n"
	.string "the east. Museums! Trams! Cake!\p"
	.string "Now I have a sofa and a very\n"
	.string "friendly LITWICK.$"

EmberInn_Litwick_Text:
	.string "LITWICK is the night light here.\n"
	.string "It gets paid in marshmallows.$"

EmberInn_Hiker::
	msgbox EmberInn_Hiker_Text, MSGBOX_NPC
	end

EmberInn_Hiker_Text:
	.string "Somebody down in the CAVERN swears\n"
	.string "he saw a lamp move, deep below the\l"
	.string "cart track, where nobody works.$"

EmberInn_DriverAfter:
	msgbox EmberInn_Driver_After, MSGBOX_DEFAULT
	release
	end

EmberInn_Driver_Text:
	.string "I drive the mountain train. That is\n"
	.string "to say, I did, until Tuesday.\p"
	.string "One little relay is missing and the\n"
	.string "whole line stands still.$"

EmberInn_Driver_After:
	.string "My shift starts in an hour. I have\n"
	.string "never been so happy to go to work.$"

EmberInn_StokerAfter:
	msgbox EmberInn_Stoker_After, MSGBOX_DEFAULT
	release
	end

EmberInn_Stoker_Text:
	.string "He has told that story eleven times\n"
	.string "now. In the last one he fought off\l"
	.string "a STEELIX.$"

EmberInn_Stoker_After:
	.string "Now he tells everyone that he fixed\n"
	.string "the line himself.$"

