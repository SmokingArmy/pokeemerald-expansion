Route103Coast_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CoastRoute_OnTransition
	.byte 0

CoastRoute_OnTransition:
	setflag FLAG_TEMP_11
	call_if_eq VAR_TIDEHAVEN_BEACON, 1, CoastRoute_LensHere
	end

CoastRoute_LensHere:
	clearflag FLAG_TEMP_11
	return

CoastRoute_Lens::
	lockall
	msgbox CoastRoute_Lens_Text1, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message CoastRoute_Lens_Text2
	waitfanfare
	waitbuttonpress
	setvar VAR_TIDEHAVEN_BEACON, 2
	removeobject VAR_LAST_TALKED
	msgbox CoastRoute_Lens_Text3, MSGBOX_DEFAULT
	releaseall
	end

CoastRoute_Lens_Text1:
	.string "A crate, washed up on the sand.\n"
	.string "The label says TIDEHAVEN LIGHT.$"

CoastRoute_Lens_Text2:
	.string "{PLAYER} found the lighthouse LENS!$"

CoastRoute_Lens_Text3:
	.string "Not a scratch on it. The keeper\n"
	.string "in TIDEHAVEN needs this back.$"

CoastRoute_Dale::
	trainerbattle_single TRAINER_COAST_DALE, CoastRoute_Dale_Hi, CoastRoute_Dale_Lose
	msgbox CoastRoute_Dale_After, MSGBOX_AUTOCLOSE
	end

CoastRoute_Dale_Hi:
	.string "Hey! You came down from the lake!\n"
	.string "Then you must be strong!$"

CoastRoute_Dale_Lose:
	.string "Yep. Strong.$"

CoastRoute_Dale_After:
	.string "This road goes all the way to the\n"
	.string "sea. You can smell the salt.$"

CoastRoute_Wren::
	trainerbattle_single TRAINER_COAST_WREN, CoastRoute_Wren_Hi, CoastRoute_Wren_Lose
	msgbox CoastRoute_Wren_After, MSGBOX_AUTOCLOSE
	end

CoastRoute_Wren_Hi:
	.string "I dared myself to battle the next\n"
	.string "person who walked by. Hi!$"

CoastRoute_Wren_Lose:
	.string "A dare is a dare!$"

CoastRoute_Wren_After:
	.string "MAREEP hates sand in its wool.\n"
	.string "I have to brush it every night.$"

CoastRoute_Bram::
	trainerbattle_single TRAINER_COAST_BRAM, CoastRoute_Bram_Hi, CoastRoute_Bram_Lose
	msgbox CoastRoute_Bram_After, MSGBOX_AUTOCLOSE
	end

CoastRoute_Bram_Hi:
	.string "Shore leave is boring, sailor!\n"
	.string "Give me a proper battle!$"

CoastRoute_Bram_Lose:
	.string "Man overboard!$"

CoastRoute_Bram_After:
	.string "My ship is stuck in port. No light\n"
	.string "at night, so nobody sails.$"

CoastRoute_Ollie::
	trainerbattle_single TRAINER_COAST_OLLIE, CoastRoute_Ollie_Hi, CoastRoute_Ollie_Lose
	msgbox CoastRoute_Ollie_After, MSGBOX_AUTOCLOSE
	end

CoastRoute_Ollie_Hi:
	.string "Shh! You're scaring the fish!\n"
	.string "Now you owe me a battle!$"

CoastRoute_Ollie_Lose:
	.string "They all got away…$"

CoastRoute_Ollie_After:
	.string "The creek is good. The sea is\n"
	.string "better. Try both.$"

CoastRoute_Finn::
	trainerbattle_single TRAINER_COAST_FINN, CoastRoute_Finn_Hi, CoastRoute_Finn_Lose
	msgbox CoastRoute_Finn_After, MSGBOX_AUTOCLOSE
	end

CoastRoute_Finn_Hi:
	.string "You found my lookout! Nobody comes\n"
	.string "up here without a fight.$"

CoastRoute_Finn_Lose:
	.string "The view is yours too, then.$"

CoastRoute_Finn_After:
	.string "On a clear night you could see the\n"
	.string "TIDEHAVEN light from here.\p"
	.string "It has been dark all week.$"

CoastRoute_Tuber::
	msgbox CoastRoute_Tuber_Text, MSGBOX_NPC
	end

CoastRoute_Tuber_Text:
	.string "I built a sandcastle with a moat!\n"
	.string "A KRABBY moved in.$"

CoastRoute_Swimmer::
	msgbox CoastRoute_Swimmer_Text, MSGBOX_NPC
	end

CoastRoute_Swimmer_Text:
	.string "Ride a hoverboard over the water\n"
	.string "and you can reach every rock.$"

CoastRoute_Hiker::
	msgbox CoastRoute_Hiker_Text, MSGBOX_NPC
	end

CoastRoute_Hiker_Text:
	.string "ROUTE 103 starts here. Woods first,\n"
	.string "then beach, then TIDEHAVEN.\p"
	.string "Take your time. It is a nice walk.$"

CoastRoute_SignNorth::
	msgbox CoastRoute_SignNorth_Text, MSGBOX_SIGN
	end

CoastRoute_SignNorth_Text:
	.string "ROUTE 103\n"
	.string "{UP_ARROW} EVERMERE   {DOWN_ARROW} TIDEHAVEN$"

CoastRoute_SignBeach::
	msgbox CoastRoute_SignBeach_Text, MSGBOX_SIGN
	end

CoastRoute_SignBeach_Text:
	.string "LONG BEACH\n"
	.string "Please take your trash home.$"

