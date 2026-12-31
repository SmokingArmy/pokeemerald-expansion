Meridian_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Meridian_OnTransition
	.byte 0

Meridian_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_13
	call_if_le VAR_MERIDIAN_STATE, 3, Meridian_Waiting
	end

Meridian_Waiting:
	clearflag FLAG_TEMP_13
	return

Meridian_Curator::
	lock
	faceplayer
	goto_if_eq VAR_MERIDIAN_STATE, 3, Meridian_CuratorTakes
	goto_if_eq VAR_MERIDIAN_STATE, 2, Meridian_CuratorWaits
	msgbox Meridian_Curator_1, MSGBOX_DEFAULT
	msgbox Meridian_Curator_2, MSGBOX_DEFAULT
	setvar VAR_MERIDIAN_STATE, 2
	setflag FLAG_MISSION_MUSEUM_ACTIVE
	release
	end
Meridian_CuratorWaits:
	msgbox Meridian_Curator_2, MSGBOX_DEFAULT
	release
	end
Meridian_CuratorTakes:
	msgbox Meridian_Curator_3, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_M_ROCK_THROW
	delay 40
	playse SE_M_ROCK_THROW
	delay 40
	playse SE_DOOR
	delay 50
	setvar VAR_MERIDIAN_STATE, 4
	removeobject LOCALID_MERIDIAN_CURATOR
	removeobject LOCALID_MERIDIAN_FRIEND
	setflag FLAG_TEMP_13
	fadescreen FADE_FROM_BLACK
	msgbox Meridian_Curator_4, MSGBOX_DEFAULT
	release
	end

Meridian_Curator_1:
	.string "CURATOR: We open today! We SHOULD\n"
	.string "open. But the last crate is missing.\p"
	.string "Old tales about POKéMON from the\n"
	.string "stars, and the biggest painting of\l"
	.string "them all is not here!$"

Meridian_Curator_2:
	.string "CURATOR: My assistant left it at\n"
	.string "CENTRAL STATION. He forgot his lunch\l"
	.string "there, too.\p"
	.string "Take TRAM 5 over there, will you? I\n"
	.string "cannot leave this door.$"

Meridian_Curator_3:
	.string "CURATOR: The crate! It still hums!\n"
	.string "Quick, everybody, help me carry!$"

Meridian_Curator_4:
	.string "The big door stands open. The first\n"
	.string "guests are already going in.\p"
	.string "Your friend was the very first.$"

Meridian_TramEast::
	lockall
	msgbox Meridian_TramEast_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Meridian_TramEastNo
	closemessage
	hidefollower
	setvar VAR_0x8004, 1
	special Tram_Call
	playse SE_BIKE_BELL
	delay 110
	applymovement LOCALID_PLAYER, Meridian_TramEast_In
	waitmovement 0
	playse SE_BIKE_BELL
	delay 24
	special Tram_Board
	applymovement LOCALID_PLAYER, Meridian_TramEast_Go
	waitmovement 0
	special Tram_Leave
	playse SE_BIKE_BELL
	applymovement LOCALID_PLAYER, Meridian_TramEast_Out
	waitmovement 0
	releaseall
	end
Meridian_TramEastNo:
	msgbox Meridian_TramEast_No, MSGBOX_DEFAULT
	releaseall
	end

Meridian_TramEast_In:
	walk_down
	walk_down
	walk_down
	set_invisible
	step_end

Meridian_TramEast_Go:
	walk_right
	walk_right
	walk_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_right
	walk_right
	walk_right
	step_end

Meridian_TramEast_Out:
	set_visible
	walk_up
	walk_up
	walk_up
	delay_16
	step_end

Meridian_TramEast_Ask:
	.string "TRAM 5, for the MUSEUM and the\n"
	.string "OBSERVATORY. The ride is free.\p"
	.string "Hop on?$"

Meridian_TramEast_No:
	.string "Trams come all day long.$"

Meridian_TramWest::
	lockall
	msgbox Meridian_TramWest_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Meridian_TramWestNo
	closemessage
	hidefollower
	setvar VAR_0x8004, 0
	special Tram_Call
	playse SE_BIKE_BELL
	delay 110
	applymovement LOCALID_PLAYER, Meridian_TramWest_In
	waitmovement 0
	playse SE_BIKE_BELL
	delay 24
	special Tram_Board
	applymovement LOCALID_PLAYER, Meridian_TramWest_Go
	waitmovement 0
	special Tram_Leave
	playse SE_BIKE_BELL
	applymovement LOCALID_PLAYER, Meridian_TramWest_Out
	waitmovement 0
	releaseall
	end
Meridian_TramWestNo:
	msgbox Meridian_TramWest_No, MSGBOX_DEFAULT
	releaseall
	end

Meridian_TramWest_In:
	walk_down
	set_invisible
	step_end

Meridian_TramWest_Go:
	walk_left
	walk_left
	walk_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_left
	walk_left
	walk_left
	step_end

Meridian_TramWest_Out:
	set_visible
	walk_up
	delay_16
	step_end

Meridian_TramWest_Ask:
	.string "TRAM 5, for CENTRAL STATION and the\n"
	.string "CLOCK SQUARE. The ride is free.\p"
	.string "Hop on?$"

Meridian_TramWest_No:
	.string "Trams come all day long.$"

Meridian_Friend::
	lock
	faceplayer
	call Friend_FaceHappy
	msgbox Meridian_Friend_1, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox Meridian_Friend_2, MSGBOX_DEFAULT
	hidemugshot
	release
	end

Meridian_Waiter::
	lock
	faceplayer
	message Meridian_Waiter_Text
	waitmessage
	pokemart Meridian_CafeMenu
	msgbox Meridian_Waiter_Bye, MSGBOX_DEFAULT
	release
	end

	.align 2
Meridian_CafeMenu:
	.2byte ITEM_MOOMOO_MILK
	.2byte ITEM_CASTELIACONE
	.2byte ITEM_LUMIOSE_GALETTE
	.2byte ITEM_OLD_GATEAU
	.2byte ITEM_SWEET_HEART
	pokemartlistend

Meridian_Friend_1:
	.string "There you are! I came with the first\n"
	.string "train. I had cake on the train.\p"
	.string "Then I had cake here.$"

Meridian_Friend_2:
	.string "The MUSEUM is the last name on Dad's\n"
	.string "list. And look at that door!\p"
	.string "They are putting up a new exhibit. It\n"
	.string "opens soon, and I am not moving.\p"
	.string "You go look around. Ride the tram!$"

Meridian_Waiter_Text:
	.string "Welcome to THE TWELFTH CHIME! Sit\n"
	.string "anywhere, the view is free.$"

Meridian_Waiter_Bye:
	.string "Enjoy! And hold your cup when the\n"
	.string "clock strikes.$"

Meridian_Clock::
	msgbox Meridian_Clock_Text, MSGBOX_NPC
	end

Meridian_Clock_Text:
	.string "The sun and the moon go around that\n"
	.string "clock, just like the real ones.\p"
	.string "My grandfather oiled it. So did my\n"
	.string "father. My knees say it is over.$"

Meridian_Star::
	msgbox Meridian_Star_Text, MSGBOX_NPC
	end

Meridian_Star_Text:
	.string "If you stand on the star and spin,\n"
	.string "the whole city spins with you!\p"
	.string "Then you fall over.$"

Meridian_Coffee::
	msgbox Meridian_Coffee_Text, MSGBOX_NPC
	end

Meridian_Coffee_Text:
	.string "One coffee, one hour, one newspaper.\n"
	.string "That is how you live to be ninety.$"

Meridian_Cake::
	msgbox Meridian_Cake_Text, MSGBOX_NPC
	end

Meridian_Cake_Text:
	.string "I only came to change trains.\n"
	.string "That was four cakes ago.$"

Meridian_Queue::
	msgbox Meridian_Queue_Text, MSGBOX_NPC
	end

Meridian_Queue_Text:
	.string "Line 5 crosses the whole city, wall\n"
	.string "to wall. Stand at the glass and wave.$"

Meridian_Arrive::
	msgbox Meridian_Arrive_Text, MSGBOX_NPC
	end

Meridian_Arrive_Text:
	.string "Straight ahead for the river, right\n"
	.string "over the street for the big clock.\p"
	.string "And look left AND right. The trams\n"
	.string "are quieter than you think.$"

Meridian_Doors::
	msgbox Meridian_Doors_Text, MSGBOX_NPC
	end

Meridian_Doors_Text:
	.string "Every house on STARLING ROW has its\n"
	.string "own color. That way the mailman never\l"
	.string "gets lost. He still does.$"

Meridian_Row::
	msgbox Meridian_Row_Text, MSGBOX_NPC
	end

Meridian_Row_Text:
	.string "They wanted to tear this row down and\n"
	.string "build something tall, like DRESCO.\p"
	.string "We said no. All forty of us. With\n"
	.string "frying pans.$"

Meridian_Painter::
	msgbox Meridian_Painter_Text, MSGBOX_NPC
	end

Meridian_Painter_Text:
	.string "I am painting the bridge. It is my\n"
	.string "ninth try.\p"
	.string "The water will not hold still.$"

Meridian_Statue::
	msgbox Meridian_Statue_Text, MSGBOX_NPC
	end

Meridian_Statue_Text:
	.string "Those stone guards are older than the\n"
	.string "museum. Nobody knows who made them.\p"
	.string "At night I say good evening to them.\n"
	.string "Just in case.$"

Meridian_Gym::
	msgbox Meridian_Gym_Text, MSGBOX_NPC
	end

Meridian_Gym_Text:
	.string "I knew you would talk to me.\p"
	.string "The GYM is right here in the\n"
	.string "OBSERVATORY. The LEADER, VESPER,\l"
	.string "reads the stars. And people.\p"
	.string "She already knows your name. I told\n"
	.string "her. I dreamed it.$"

Meridian_Dome::
	msgbox Meridian_Dome_Text, MSGBOX_NPC
	end

Meridian_Dome_Text:
	.string "From up there you can see the lights\n"
	.string "of EMBERLINE. And on a clear night\l"
	.string "something much further away.$"

Meridian_Wall::
	msgbox Meridian_Wall_Text, MSGBOX_NPC
	end

Meridian_Wall_Text:
	.string "Only trams go through the east gate\n"
	.string "right now. The road behind it is\l"
	.string "still being laid.$"

Meridian_River::
	msgbox Meridian_River_Text, MSGBOX_NPC
	end

Meridian_River_Text:
	.string "The SWANNA own this river. We are\n"
	.string "only allowed to look at it.$"

Meridian_Hide::
	msgbox Meridian_Hide_Text, MSGBOX_NPC
	end

Meridian_Hide_Text:
	.string "Shh! I am hiding from my sister.\p"
	.string "I have been hiding since lunch. Maybe\n"
	.string "she is not looking.$"

Meridian_FURFROU::
	lock
	faceplayer
	playmoncry SPECIES_FURFROU, CRY_MODE_NORMAL
	msgbox Meridian_FURFROU_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Meridian_FURFROU_Text:
	.string "FURFROU was at the hairdresser and\nwants everybody to know.$"

Meridian_PIDOVE::
	lock
	faceplayer
	setvar VAR_0x8005, 2
	call Meridian_Voice
	playmoncry SPECIES_PIDOVE, CRY_MODE_NORMAL
	msgbox Meridian_PIDOVE_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Meridian_PIDOVE_Text:
	.string "PIDOVE is waiting for cake to fall.$"

Meridian_SKITTY::
	lock
	faceplayer
	playmoncry SPECIES_SKITTY, CRY_MODE_NORMAL
	msgbox Meridian_SKITTY_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Meridian_SKITTY_Text:
	.string "SKITTY is chasing the shadow of the\nclock hand.$"

Meridian_ESPURR::
	lock
	faceplayer
	playmoncry SPECIES_ESPURR, CRY_MODE_NORMAL
	msgbox Meridian_ESPURR_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Meridian_ESPURR_Text:
	.string "ESPURR looks right through you.$"

Meridian_NATU::
	lock
	faceplayer
	setvar VAR_0x8005, 0
	call Meridian_Voice
	playmoncry SPECIES_NATU, CRY_MODE_NORMAL
	msgbox Meridian_NATU_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Meridian_NATU_Text:
	.string "NATU has not blinked once.\nYou lost.$"

Meridian_HERDIER::
	lock
	faceplayer
	setvar VAR_0x8005, 1
	call Meridian_Voice
	playmoncry SPECIES_HERDIER, CRY_MODE_NORMAL
	msgbox Meridian_HERDIER_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Meridian_HERDIER_Text:
	.string "HERDIER walks its trainer. Not the\nother way around.$"

Meridian_GLAMEOW::
	lock
	faceplayer
	playmoncry SPECIES_GLAMEOW, CRY_MODE_NORMAL
	msgbox Meridian_GLAMEOW_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Meridian_GLAMEOW_Text:
	.string "GLAMEOW pretends you are not there.$"

Meridian_CHATOT::
	lock
	faceplayer
	setvar VAR_0x8005, 3
	call Meridian_Voice
	playmoncry SPECIES_CHATOT, CRY_MODE_NORMAL
	msgbox Meridian_CHATOT_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Meridian_CHATOT_Text:
	.string "CHATOT: DING! DING! Tram! Tram!$"

Meridian_MINCCINO::
	lock
	faceplayer
	playmoncry SPECIES_MINCCINO, CRY_MODE_NORMAL
	msgbox Meridian_MINCCINO_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Meridian_MINCCINO_Text:
	.string "MINCCINO is sweeping the whole\nplaza. With its tail.$"

Meridian_SWANNA::
Meridian_DUCKLETT::
	end

Meridian_Tower::
	msgbox Meridian_Tower_Text, MSGBOX_SIGN
	end

Meridian_Tower_Text:
	.string "THE GREAT CLOCK OF MERIDIAN\p"
	.string "“The sun hand shows the day. The moon\n"
	.string "hand shows the night. The third hand\l"
	.string "moves, but nobody knows for what.”$"

Meridian_Bell::
	msgbox Meridian_Bell_Text, MSGBOX_SIGN
	end

Meridian_Bell_Text:
	.string "A row of brass doorbells, polished\n"
	.string "until they shine.$"

Meridian_Stone::
	msgbox Meridian_Stone_Text, MSGBOX_SIGN
	end

Meridian_Stone_Text:
	.string "A stone guard. Something is carved\n"
	.string "into its foot, too worn to read.\p"
	.string "It looks a little like a star.$"

@ Side quest: four voices, one after the other
Meridian_Ludo::
	lock
	faceplayer
	goto_if_set FLAG_MISSION_SONG_DONE, Meridian_LudoAfter
	goto_if_set FLAG_SONG_ALL, Meridian_LudoThanks
	goto_if_set FLAG_MISSION_SONG_ACTIVE, Meridian_LudoVerse
	msgbox Meridian_Ludo_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Meridian_LudoNo
	setflag FLAG_MISSION_SONG_ACTIVE
Meridian_LudoVerse:
	msgbox Meridian_Ludo_1, MSGBOX_DEFAULT
	msgbox Meridian_Ludo_2, MSGBOX_DEFAULT
	release
	end
Meridian_LudoNo:
	msgbox Meridian_Ludo_No, MSGBOX_DEFAULT
	release
	end
Meridian_LudoThanks:
	msgbox Meridian_Ludo_3, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_NATU, CRY_MODE_NORMAL
	waitmoncry
	playmoncry SPECIES_HERDIER, CRY_MODE_NORMAL
	waitmoncry
	playmoncry SPECIES_PIDOVE, CRY_MODE_NORMAL
	waitmoncry
	playmoncry SPECIES_CHATOT, CRY_MODE_NORMAL
	waitmoncry
	msgbox Meridian_Ludo_4, MSGBOX_DEFAULT
	giveitem ITEM_METRONOME
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_MISSION_SONG_DONE
	addmoney 3000
	playse SE_SHOP
Meridian_LudoAfter:
	msgbox Meridian_Ludo_5, MSGBOX_DEFAULT
	release
	end

@ VAR_0x8005: who sings
Meridian_Voice:
	goto_if_unset FLAG_MISSION_SONG_ACTIVE, Meridian_VoiceEnd
	goto_if_set FLAG_SONG_ALL, Meridian_VoiceEnd
	goto_if_ne VAR_TEMP_D, VAR_0x8005, Meridian_VoiceWrong
	addvar VAR_TEMP_D, 1
	playse SE_PIN
	goto_if_eq VAR_TEMP_D, 4, Meridian_VoiceAll
	buffernumberstring STR_VAR_1, VAR_TEMP_D
	msgbox Meridian_Voice_Right, MSGBOX_DEFAULT
	return
Meridian_VoiceAll:
	setflag FLAG_SONG_ALL
	msgbox Meridian_Voice_All, MSGBOX_DEFAULT
	return
Meridian_VoiceWrong:
	goto_if_eq VAR_TEMP_D, 0, Meridian_VoiceEnd
	setvar VAR_TEMP_D, 0
	playse SE_FAILURE
	msgbox Meridian_Voice_Wrong, MSGBOX_DEFAULT
Meridian_VoiceEnd:
	return

Meridian_Ludo_0:
	.string "LUDO: I am writing the song of this\n"
	.string "city! It has a melody, a beat, and no\l"
	.string "singers. The band quit.\p"
	.string "But the city is full of voices. Could\n"
	.string "you record four of them for me?$"

Meridian_Ludo_1:
	.string "LUDO: The order matters! It goes like\n"
	.string "this:\p"
	.string "“First, the one who sees tomorrow.\n"
	.string "Then the drum on four legs.”$"

Meridian_Ludo_2:
	.string "LUDO: “Third, the grey one, waiting for\n"
	.string "crumbs. And last of all, the one who\l"
	.string "steals every word.”\p"
	.string "Mix them up, and we start again from\n"
	.string "the top.$"

Meridian_Ludo_No:
	.string "LUDO: Then I will hum. Hmm. Hmmmm.\n"
	.string "Terrible.$"

Meridian_Ludo_3:
	.string "LUDO: You have all four? Quick, let me\n"
	.string "hear!$"

Meridian_Ludo_4:
	.string "LUDO: …I am crying. Are you crying? It\n"
	.string "is a hit! Here, my old METRONOME, and\l"
	.string "your share of the concert.$"

Meridian_Ludo_5:
	.string "LUDO: Next, an opera. I only need nine\n"
	.string "SNORLAX.$"

Meridian_Voice_Right:
	.string "The NEXUS DEVICE records the voice.\n"
	.string "Voices so far: {STR_VAR_1}$"

Meridian_Voice_All:
	.string "The fourth voice! That is the whole\n"
	.string "song. LUDO will be happy.$"

Meridian_Voice_Wrong:
	.string "That does not fit the verse. The song\n"
	.string "starts again from the top.$"

Meridian_EastGate::
	lockall
	goto_if_eq VAR_WIND_STATE, 0, Meridian_EastGateShut
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_WINDWARD, 8, 31
	waitstate
	releaseall
	end
Meridian_EastGateShut:
	msgbox Meridian_EastGate_0, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Meridian_StepWest
	waitmovement 0
	releaseall
	end
Meridian_StepWest:
	walk_left
	step_end

Meridian_EastGate_0:
	.string "A chain hangs across the gate. “Storm\n"
	.string "over WINDWARD HIGHLANDS. Your hat will\l"
	.string "be in the sea before you are.”$"

