EmberlineOldLab_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EmberlineOldLab_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, EmberlineOldLab_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, EmberlineOldLab_OnFrame
	.byte 0

EmberlineOldLab_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	call_if_eq VAR_MOUNTAIN_STATE, 4, EmberlineOldLab_FriendHere
	call_if_eq VAR_MOUNTAIN_STATE, 5, EmberlineOldLab_FriendReads
	end

EmberlineOldLab_FriendHere:
	clearflag FLAG_TEMP_12
	return

EmberlineOldLab_FriendReads:
	clearflag FLAG_TEMP_12
	setobjectxyperm LOCALID_LAB_FRIEND, 6, 8
	setobjectmovementtype LOCALID_LAB_FRIEND, MOVEMENT_TYPE_FACE_LEFT
	return

EmberlineOldLab_OnLoad:
	call_if_ge VAR_MOUNTAIN_STATE, 5, EmberlineOldLab_RelayGone
	end

EmberlineOldLab_RelayGone:
	setmetatile 17, 3, 180, TRUE
	setmetatile 17, 4, 181, TRUE
	return

EmberlineOldLab_OnFrame:
	map_script_2 VAR_MOUNTAIN_STATE, 4, EmberlineOldLab_Scene
	.2byte 0

EmberlineOldLab_Scene:
	lockall
	delay 20
	applymovement LOCALID_PLAYER, EmberlineOldLab_PlayerIn
	applymovement LOCALID_LAB_FRIEND, EmberlineOldLab_FriendIn
	waitmovement 0
	call Friend_Face
	msgbox EmberlineOldLab_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_LAB_FRIEND, EmberlineOldLab_FriendToMap
	waitmovement 0
	delay 20
	call Friend_FaceHappy
	msgbox EmberlineOldLab_2, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_LAB_FRIEND, EmberlineOldLab_FriendToTape
	applymovement LOCALID_PLAYER, EmberlineOldLab_PlayerToTape
	waitmovement 0
	msgbox EmberlineOldLab_3, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 1
	playse SE_CLICK
	delay 30
	playse SE_POKENAV_ON
	delay 20
	msgbox EmberlineOldLab_Tape1, MSGBOX_DEFAULT
	call Friend_FaceSad
	msgbox EmberlineOldLab_4, MSGBOX_DEFAULT
	hidemugshot
	msgbox EmberlineOldLab_Tape2, MSGBOX_DEFAULT
	closemessage
	playse SE_POKENAV_OFF
	delay 50
	call Friend_FaceSet
	msgbox EmberlineOldLab_5, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadeinbgm 1
	delay 20
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox EmberlineOldLab_Prof1, MSGBOX_DEFAULT
	msgbox EmberlineOldLab_Prof2, MSGBOX_DEFAULT
	call Nexus_HangUp
	call Friend_FaceSet
	msgbox EmberlineOldLab_6, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox EmberlineOldLab_7, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_CLICK
	call EmberlineOldLab_RelayGone
	special DrawWholeMapView
	delay 20
	playfanfare MUS_OBTAIN_ITEM
	message EmberlineOldLab_Relay
	waitfanfare
	waitmessage
	waitbuttonpress
	setvar VAR_MOUNTAIN_STATE, 5
	call Friend_FaceHappy
	msgbox EmberlineOldLab_8, MSGBOX_DEFAULT
	hidemugshot
	releaseall
	end

EmberlineOldLab_PlayerIn:
	walk_up
	walk_up
	walk_up
	step_end
EmberlineOldLab_FriendIn:
	delay_16
	walk_up
	walk_up
	face_right
	step_end
EmberlineOldLab_FriendToMap:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end
EmberlineOldLab_FriendToTape:
	walk_left
	walk_left
	walk_left
	walk_left
	face_up
	step_end
EmberlineOldLab_PlayerToTape:
	walk_up
	walk_up
	walk_up
	walk_up
	face_left
	step_end

EmberlineOldLab_Friend::
	lock
	faceplayer
	call Friend_FaceSet
	msgbox EmberlineOldLab_FriendReading, MSGBOX_DEFAULT
	release
	end

EmberlineOldLab_Tape::
	msgbox EmberlineOldLab_Tape2, MSGBOX_SIGN
	end

EmberlineOldLab_Rack::
	lockall
	goto_if_ge VAR_MOUNTAIN_STATE, 5, EmberlineOldLab_RackEmpty
	releaseall
	end
EmberlineOldLab_RackEmpty:
	msgbox EmberlineOldLab_Rack_Text, MSGBOX_DEFAULT
	releaseall
	end

EmberlineOldLab_1:
	.string "Whoa… Somebody worked down here. For\n"
	.string "years, by the look of that chair.\p"
	.string "And it is warm. As if they only went\n"
	.string "out for a coffee.$"

EmberlineOldLab_2:
	.string "{PLAYER}, look at the map on the wall.\n"
	.string "Those red lines. That handwriting.\p"
	.string "That is Dad! He drew this!$"

EmberlineOldLab_3:
	.string "An old tape recorder. The tape inside\n"
	.string "has a label: “Do not erase. Ever.”$"

EmberlineOldLab_Tape1:
	.string "TAPE: …field log, late. The second\n"
	.string "letter this week.\p"
	.string "They want the coordinates of the far\n"
	.string "station. The one we never published.$"

EmberlineOldLab_4:
	.string "That is his voice…$"

EmberlineOldLab_Tape2:
	.string "TAPE: I said no. A door like that\n"
	.string "needs a person standing next to it.\p"
	.string "They asked if I was sure. Very\n"
	.string "politely. I did not like that at all.\p"
	.string "So the notes go home with me. If you\n"
	.string "find this: do not… kssht…$"

EmberlineOldLab_5:
	.string "Who, Dad? Who was asking?\p"
	.string "…He never says the name.$"

EmberlineOldLab_Prof1:
	.string "PROFESSOR: {PLAYER}! Your device just\n"
	.string "sent me a reading I have not seen in\l"
	.string "twenty years. Where are you?\p"
	.string "…The branch laboratory. I had hoped\n"
	.string "it was empty by now.$"

EmberlineOldLab_Prof2:
	.string "PROFESSOR: Engineers, surveyors, us:\n"
	.string "we built the anchors together. To\l"
	.string "keep the worlds safe. Not to tear\l"
	.string "down every wall between them.\p"
	.string "The ring in that room was a test. It\n"
	.string "became unstable, so we stopped.\p"
	.string "A request for a station that was never\n"
	.string "published… I will go through our old\l"
	.string "letters. Keep that tape safe.$"

EmberlineOldLab_6:
	.string "He said no to somebody. And a few\n"
	.string "weeks later, he was gone.\p"
	.string "I am going to read every single page\n"
	.string "in this room.$"

EmberlineOldLab_7:
	.string "But hey. That gold thing in the rack\n"
	.string "over there. Is that not exactly what\l"
	.string "the trains are missing?$"

EmberlineOldLab_Relay:
	.string "{PLAYER} took the old RELAY out of the\n"
	.string "rack!$"

EmberlineOldLab_8:
	.string "Take it to the chief at the station.\n"
	.string "A whole mountain is waiting for you!\p"
	.string "I am fine down here. I have a lamp, a\n"
	.string "chair and a mystery.$"

EmberlineOldLab_FriendReading:
	.string "He writes his sevens with a little\n"
	.string "line. I do that too. I never knew\l"
	.string "where I got it from.\p"
	.string "Bring the trains back. I will catch\n"
	.string "up!$"

EmberlineOldLab_Rack_Text:
	.string "Old measuring gear, still blinking.\n"
	.string "One slot is empty now.$"

EmberlineOldLab_Map::
	msgbox EmberlineOldLab_Map_Text, MSGBOX_SIGN
	end

EmberlineOldLab_Map_Text:
	.string "A survey map of two lands. Red lines\n"
	.string "join five points. One of them lies in\l"
	.string "the middle of nowhere.$"

EmberlineOldLab_Plaque::
	msgbox EmberlineOldLab_Plaque_Text, MSGBOX_SIGN
	end

EmberlineOldLab_Plaque_Text:
	.string "“ANCHOR NETWORK, BRANCH LABORATORY”\p"
	.string "“Built by the League of Engineers and\n"
	.string "the PROFESSOR'S team. For safe roads\l"
	.string "between the worlds.”$"

EmberlineOldLab_Photo::
	msgbox EmberlineOldLab_Photo_Text, MSGBOX_SIGN
	end

EmberlineOldLab_Photo_Text:
	.string "Three people in front of the ring,\n"
	.string "covered in dust, laughing.\p"
	.string "The one on the left looks a lot like\n"
	.string "your friend.$"

EmberlineOldLab_Screen::
	msgbox EmberlineOldLab_Screen_Text, MSGBOX_SIGN
	end

EmberlineOldLab_Screen_Text:
	.string "Rows of green numbers: readings from\n"
	.string "the anchors.\p"
	.string "LAST LOGIN: 3 DAYS AGO.\p"
	.string "…Somebody is still reading along.$"

EmberlineOldLab_Files::
	msgbox EmberlineOldLab_Files_Text, MSGBOX_SIGN
	end

EmberlineOldLab_Files_Text:
	.string "Folders, sorted by year. The last one\n"
	.string "is missing.$"

EmberlineOldLab_Ring::
	msgbox EmberlineOldLab_Ring_Text, MSGBOX_SIGN
	end

EmberlineOldLab_Ring_Text:
	.string "An early ring. Two of its coils are\n"
	.string "burnt out.\p"
	.string "The light inside turns very slowly,\n"
	.string "like something asleep.$"

EmberlineOldLab_Desk::
	msgbox EmberlineOldLab_Desk_Text, MSGBOX_SIGN
	end

EmberlineOldLab_Desk_Text:
	.string "Notes in small, neat letters. A cup\n"
	.string "of coffee stands on them.\p"
	.string "The coffee is older than you are.$"

EmberlineOldLab_Crystal::
	msgbox EmberlineOldLab_Crystal_Text, MSGBOX_SIGN
	end

EmberlineOldLab_Crystal_Text:
	.string "Crystals from the cavern grew right\n"
	.string "through the wall.$"

