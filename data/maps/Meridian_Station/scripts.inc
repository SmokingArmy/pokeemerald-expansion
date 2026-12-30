Meridian_Station_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MeriStation_OnTransition
	.byte 0

MeriStation_OnTransition:
	setflag FLAG_TEMP_13
	call_if_eq VAR_MERIDIAN_STATE, 2, MeriStation_CrateHere
	end

MeriStation_CrateHere:
	clearflag FLAG_TEMP_13
	return

MeriStation_Crate::
	lockall
	msgbox MeriStation_Crate_Text, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	removeobject LOCALID_STATION_CRATE
	setvar VAR_MERIDIAN_STATE, 3
	playfanfare MUS_OBTAIN_ITEM
	message MeriStation_Crate_Got
	waitmessage
	waitfanfare
	closemessage
	msgbox MeriStation_Crate_Clerk, MSGBOX_DEFAULT
	releaseall
	end

MeriStation_Clerk::
	lock
	faceplayer
	msgbox MeriStation_Clerk_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MeriStation_ClerkNo
	msgbox MeriStation_Clerk_Go, MSGBOX_DEFAULT
	closemessage
	playse SE_RG_SS_ANNE_HORN
	delay 60
	fadescreen FADE_TO_BLACK
	playse SE_TRUCK_MOVE
	delay 90
	playse SE_TRUCK_STOP
	delay 60
	warpsilent MAP_EMBERLINE_STATION, 6, 8
	waitstate
	release
	end
MeriStation_ClerkNo:
	msgbox MeriStation_Clerk_No, MSGBOX_DEFAULT
	release
	end

MeriStation_Crate_Text:
	.string "A long, flat crate. “MERIDIAN MUSEUM.\n"
	.string "THIS SIDE UP.” It is lying on its\l"
	.string "side. It hums, very softly.$"

MeriStation_Crate_Got:
	.string "{PLAYER} picked up the CRATE!$"

MeriStation_Crate_Clerk:
	.string "CLERK: Oh good, you are taking it! It\n"
	.string "sang all night. In harmony.\p"
	.string "Tell the young man his lunch is still\n"
	.string "here. Well, half of it.$"

MeriStation_Clerk_Ask:
	.string "CENTRAL STATION, good day! You\n"
	.string "brought the relay, right?\p"
	.string "The whole line knows you. Want to\n"
	.string "ride back to EMBERLINE?$"

MeriStation_Clerk_Go:
	.string "Platform one. Enjoy the view!$"

MeriStation_Clerk_No:
	.string "Then enjoy the city!$"

MeriStation_Man::
	msgbox MeriStation_Man_Text, MSGBOX_NPC
	end

MeriStation_Man_Text:
	.string "Three days without trains, and I had\n"
	.string "to talk to my neighbors.\p"
	.string "They are lovely people. Terrible.$"

MeriStation_Boy::
	msgbox MeriStation_Boy_Text, MSGBOX_NPC
	end

MeriStation_Boy_Text:
	.string "We are going to EMBERLINE to see the\n"
	.string "lava! GROWLITHE packed its own bag.\p"
	.string "It is all bones.$"

MeriStation_Guard::
	msgbox MeriStation_Guard_Text, MSGBOX_NPC
	end

MeriStation_Guard_Text:
	.string "All trains of the old line end here.\n"
	.string "One day it will go on, over the hills\l"
	.string "to the north.$"

MeriStation_Dog::
	msgbox MeriStation_Dog_Text, MSGBOX_NPC
	end

MeriStation_Dog_Text:
	.string "GROWLITHE sits like a real passenger.$"

MeriStation_Board::
	msgbox MeriStation_Board_Text, MSGBOX_SIGN
	end

MeriStation_Board_Text:
	.string "MERIDIAN CENTRAL, DEPARTURES\p"
	.string "EMBERLINE  On time\n"
	.string "ROUTE 105  Change in EMBERLINE\l"
	.string "NORTH LINE  Not yet$"

