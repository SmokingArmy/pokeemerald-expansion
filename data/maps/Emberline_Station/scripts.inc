Emberline_Station_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EmberStation_OnTransition
	.byte 0

EmberStation_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	call_if_ge VAR_MOUNTAIN_STATE, 6, EmberStation_FriendHere
	call_if_ge VAR_MERIDIAN_STATE, 1, EmberStation_FriendGone
	end

EmberStation_FriendGone:
	setflag FLAG_TEMP_12
	return

EmberStation_FriendHere:
	clearflag FLAG_TEMP_12
	return

EmberStation_Guard::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 6, EmberStation_GuardAfter
	msgbox EmberStation_Guard_Text, MSGBOX_DEFAULT
	release
	end

EmberStation_Clerk::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 6, EmberStation_Ride
	msgbox EmberStation_Clerk_Text, MSGBOX_DEFAULT
	release
	end

EmberStation_Woman::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 6, EmberStation_WomanAfter
	msgbox EmberStation_Woman_Text, MSGBOX_DEFAULT
	release
	end

EmberStation_Boy::
	msgbox EmberStation_Boy_Text, MSGBOX_NPC
	end

EmberStation_Boy_Text:
	.string "If you put your ear on the rail, you\n"
	.string "can hear the mountain hum.\p"
	.string "Since a few days ago it hums a\n"
	.string "different song.$"

EmberStation_Board::
	lockall
	goto_if_ge VAR_MOUNTAIN_STATE, 6, EmberStation_BoardOn
	msgbox EmberStation_Board_Text, MSGBOX_DEFAULT
	releaseall
	end
EmberStation_BoardOn:
	msgbox EmberStation_Board_Now, MSGBOX_DEFAULT
	releaseall
	end

EmberStation_Board_Text:
	.string "EMBERLINE STATION, DEPARTURES\n"
	.string "09:10  Delayed\p"
	.string "13:40  Delayed\n"
	.string "18:05  Somebody drew a sad face.$"

EmberStation_Ride:
	message EmberStation_Clerk_After
	waitmessage
	dynmultichoice 16, 2, FALSE, 3, 0, DYN_MULTICHOICE_CB_NONE, EmberStation_OptMeridian, EmberStation_OptRoute, EmberStation_OptNo
	switch VAR_RESULT
	case 0, EmberStation_RideEast
	case 1, EmberStation_RideRoute
	goto EmberStation_RideNo
EmberStation_RideEast:
	call_if_eq VAR_MERIDIAN_STATE, 0, EmberStation_FirstRide
	msgbox EmberStation_Clerk_East, MSGBOX_DEFAULT
	closemessage
	playse SE_RG_SS_ANNE_HORN
	delay 60
	fadescreen FADE_TO_BLACK
	playse SE_TRUCK_MOVE
	delay 90
	playse SE_TRUCK_STOP
	delay 60
	warpsilent MAP_MERIDIAN_STATION, 6, 8
	waitstate
	release
	end
EmberStation_FirstRide:
	setvar VAR_MERIDIAN_STATE, 1
	return

EmberStation_RideRoute:
	msgbox EmberStation_Clerk_Go, MSGBOX_DEFAULT
	closemessage
	playse SE_RG_SS_ANNE_HORN
	delay 60
	fadescreen FADE_TO_BLACK
	playse SE_TRUCK_MOVE
	delay 90
	playse SE_TRUCK_STOP
	delay 60
	warpsilent MAP_MOUNTAIN_ROAD, 52, 14
	waitstate
	release
	end
EmberStation_RideNo:
	msgbox EmberStation_Clerk_No, MSGBOX_DEFAULT
	release
	end

EmberStation_Clerk_Text:
	.string "Tickets to the east? I would love to\n"
	.string "sell you one.\p"
	.string "ILSE is outside. She runs the line,\n"
	.string "and right now she runs it on coffee.$"

EmberStation_Clerk_After:
	.string "You ride for free, chief's orders!\p"
	.string "And the long line is open. Where do\n"
	.string "you want to go?$"

EmberStation_Clerk_Go:
	.string "All aboard!$"

EmberStation_Clerk_No:
	.string "They go all day now. Isn't it\n"
	.string "wonderful?$"

EmberStation_GuardAfter:
	msgbox EmberStation_Guard_After, MSGBOX_DEFAULT
	release
	end

EmberStation_Guard_Text:
	.string "Platform is closed, friend. Nothing\n"
	.string "to see but an empty track.$"

EmberStation_Guard_After:
	.string "Mind the gap! I have waited three days\n"
	.string "to say that.$"

EmberStation_WomanAfter:
	msgbox EmberStation_Woman_After, MSGBOX_DEFAULT
	release
	end

EmberStation_Woman_Text:
	.string "My sister lives one stop away. One!\n"
	.string "I could have walked there by now.$"

EmberStation_Woman_After:
	.string "I called my sister. She is baking!\n"
	.string "I am taking the next train.$"

EmberStation_Board_Now:
	.string "EMBERLINE STATION, DEPARTURES\n"
	.string "ROUTE 105  On time\p"
	.string "MERIDIAN  On time\n"
	.string "Somebody turned the sad face around.$"

EmberStation_Friend::
	lock
	faceplayer
	call Friend_FaceHappy
	msgbox EmberStation_Friend_1, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox EmberStation_Friend_2, MSGBOX_DEFAULT
	hidemugshot
	release
	end

EmberStation_Friend_1:
	.string "I heard the bell all the way down in\n"
	.string "that lab! You did it!$"

EmberStation_Friend_2:
	.string "I read everything. There is one more\n"
	.string "name on his list: a museum in the big\l"
	.string "city in the east.\p"
	.string "It is the next train out. Ask at the\n"
	.string "counter! I will save you a window.$"

EmberStation_OptMeridian:
	.string "MERIDIAN CITY$"

EmberStation_OptRoute:
	.string "ROUTE 105$"

EmberStation_OptNo:
	.string "Stay here$"

EmberStation_Clerk_East:
	.string "The long line! Over nine bridges and\n"
	.string "through the hills. All aboard!$"

