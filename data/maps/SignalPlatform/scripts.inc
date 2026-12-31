@ An old radar station off Tidehaven. VAR_SIGNAL_STATE is described in constants/vars.h.
SignalPlatform_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SignalPlatform_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, SignalPlatform_OnLoad
	.byte 0

SignalPlatform_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	setflag FLAG_TEMP_13
	setflag FLAG_TEMP_14
	call_if_eq VAR_SIGNAL_STATE, 1, SignalPlatform_CrewHere
	call_if_eq VAR_SIGNAL_STATE, 2, SignalPlatform_CrewHere
	call_if_eq VAR_SIGNAL_STATE, 3, SignalPlatform_CrewHere
	call_if_eq VAR_SIGNAL_STATE, 1, SignalPlatform_AstrorayHere
	call_if_eq VAR_SIGNAL_STATE, 2, SignalPlatform_AstrorayHere
	call_if_lt VAR_SIGNAL_STATE, 4, SignalPlatform_Fog
	end

SignalPlatform_Fog:
	setweather WEATHER_FOG_HORIZONTAL
	return

SignalPlatform_CrewHere:
	clearflag FLAG_TEMP_12
	clearflag FLAG_TEMP_13
	return

SignalPlatform_AstrorayHere:
	clearflag FLAG_TEMP_14
	return

SignalPlatform_OnLoad:
	call_if_set FLAG_SIGNAL_BUOY_1, SignalPlatform_Lit1
	call_if_set FLAG_SIGNAL_BUOY_2, SignalPlatform_Lit2
	call_if_set FLAG_SIGNAL_BUOY_3, SignalPlatform_Lit3
	call_if_ge VAR_SIGNAL_STATE, 4, SignalPlatform_ConsoleOn
	end

SignalPlatform_Lit1:
	setmetatile 11, 17, 557, FALSE
	return

SignalPlatform_Lit2:
	setmetatile 33, 23, 557, FALSE
	return

SignalPlatform_Lit3:
	setmetatile 20, 38, 557, FALSE
	return

SignalPlatform_ConsoleOn:
	setmetatile 19, 23, 610, TRUE
	setmetatile 20, 23, 612, TRUE
	setmetatile 19, 24, 627, TRUE
	setmetatile 20, 24, 629, TRUE
	setmetatile 30, 28, 678, TRUE
	return

SignalPlatform_Buoy1::
	lockall
	goto_if_set FLAG_SIGNAL_BUOY_1, SignalPlatform_BuoyBurning
	goto_if_eq VAR_SIGNAL_STATE, 0, SignalPlatform_BuoyDead
	msgbox SignalPlatform_Buoy_Fix, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	delay 25
	playse SE_SWITCH
	call SignalPlatform_Lit1
	special DrawWholeMapView
	setflag FLAG_SIGNAL_BUOY_1
	delay 25
	goto SignalPlatform_BuoyCount

SignalPlatform_Buoy2::
	lockall
	goto_if_set FLAG_SIGNAL_BUOY_2, SignalPlatform_BuoyBurning
	goto_if_eq VAR_SIGNAL_STATE, 0, SignalPlatform_BuoyDead
	msgbox SignalPlatform_Buoy_Fix, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	delay 25
	playse SE_SWITCH
	call SignalPlatform_Lit2
	special DrawWholeMapView
	setflag FLAG_SIGNAL_BUOY_2
	delay 25
	goto SignalPlatform_BuoyCount

SignalPlatform_Buoy3::
	lockall
	goto_if_set FLAG_SIGNAL_BUOY_3, SignalPlatform_BuoyBurning
	goto_if_eq VAR_SIGNAL_STATE, 0, SignalPlatform_BuoyDead
	msgbox SignalPlatform_Buoy_Fix, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	delay 25
	playse SE_SWITCH
	call SignalPlatform_Lit3
	special DrawWholeMapView
	setflag FLAG_SIGNAL_BUOY_3
	delay 25
	goto SignalPlatform_BuoyCount

SignalPlatform_BuoyCount:
	setvar VAR_TEMP_1, 3
	call_if_set FLAG_SIGNAL_BUOY_1, SignalPlatform_CountDown
	call_if_set FLAG_SIGNAL_BUOY_2, SignalPlatform_CountDown
	call_if_set FLAG_SIGNAL_BUOY_3, SignalPlatform_CountDown
	goto_if_eq VAR_TEMP_1, 0, SignalPlatform_BuoyAll
	buffernumberstring STR_VAR_1, VAR_TEMP_1
	msgbox SignalPlatform_Buoy_Left, MSGBOX_DEFAULT
	releaseall
	end
SignalPlatform_BuoyAll:
	playfanfare MUS_OBTAIN_ITEM
	message SignalPlatform_Buoy_All
	waitfanfare
	waitbuttonpress
	releaseall
	end
SignalPlatform_CountDown:
	subvar VAR_TEMP_1, 1
	return
SignalPlatform_BuoyBurning:
	msgbox SignalPlatform_Buoy_Burning, MSGBOX_DEFAULT
	releaseall
	end
SignalPlatform_BuoyDead:
	msgbox SignalPlatform_Buoy_Dead, MSGBOX_DEFAULT
	releaseall
	end

SignalPlatform_Buoy_Fix:
	.string "The lamp is dead. One cable hangs\n"
	.string "loose.\p"
	.string "{PLAYER} pushed it back in.$"

SignalPlatform_Buoy_Left:
	.string "The buoy glows blue through the fog!\p"
	.string "Buoys still dark: {STR_VAR_1}$"

SignalPlatform_Buoy_All:
	.string "All three buoys are burning!\n"
	.string "The platform has power again!$"

SignalPlatform_Buoy_Burning:
	.string "Blue light, steady and calm.$"

SignalPlatform_Buoy_Dead:
	.string "A marker buoy. The lamp is dark.$"

SignalPlatform_Arrive::
	lockall
	playse SE_PIN
	applymovement LOCALID_SIGNAL_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	delay 20
	call Friend_FaceHappy
	msgbox SignalPlatform_Arrive_1, MSGBOX_DEFAULT
	call Friend_Face
	msgbox SignalPlatform_Arrive_2, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_SIGNAL_FRIEND, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	waitse
	playmoncry SPECIES_ASTRORAY, CRY_MODE_NORMAL
	delay 30
	waitmoncry
	applymovement LOCALID_SIGNAL_FRIEND, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	call Friend_FaceSet
	msgbox SignalPlatform_Arrive_3, MSGBOX_DEFAULT
	setvar VAR_SIGNAL_STATE, 2
	call SignalPlatform_CheckPower
	goto_if_eq VAR_RESULT, TRUE, SignalPlatform_ArriveLit
	msgbox SignalPlatform_Arrive_Dark, MSGBOX_DEFAULT
	releaseall
	end
SignalPlatform_ArriveLit:
	msgbox SignalPlatform_Arrive_Lit, MSGBOX_DEFAULT
	releaseall
	end

@ VAR_RESULT: do all three buoys burn?
SignalPlatform_CheckPower:
	setvar VAR_RESULT, FALSE
	goto_if_unset FLAG_SIGNAL_BUOY_1, Common_EventScript_NopReturn
	goto_if_unset FLAG_SIGNAL_BUOY_2, Common_EventScript_NopReturn
	goto_if_unset FLAG_SIGNAL_BUOY_3, Common_EventScript_NopReturn
	setvar VAR_RESULT, TRUE
	return

SignalPlatform_Arrive_1:
	.string "{PLAYER}! I knew that was you out\n"
	.string "there in the fog!$"

SignalPlatform_Arrive_2:
	.string "The crew came to fix this station,\n"
	.string "so I asked for a ride.\p"
	.string "My dad worked here once. His name\n"
	.string "is on the wall of that cabin.\p"
	.string "Then the lights went out, and no\n"
	.string "boat can find us.$"

SignalPlatform_Arrive_3:
	.string "And that one sits on the console and\n"
	.string "lets nobody near it. I think it is\l"
	.string "just as lost as we are.$"

SignalPlatform_Arrive_Dark:
	.string "The power comes in through three\n"
	.string "buoys around the platform.\p"
	.string "You have a board. Can you light\n"
	.string "them?$"

SignalPlatform_Arrive_Lit:
	.string "But the buoys are burning again!\n"
	.string "Was that you?\p"
	.string "Then try the console. Be gentle.$"

SignalPlatform_Friend::
	lock
	faceplayer
	goto_if_ge VAR_SIGNAL_STATE, 4, SignalPlatform_FriendAfter
	call SignalPlatform_CheckPower
	goto_if_eq VAR_RESULT, TRUE, SignalPlatform_FriendLit
	call Friend_Face
	msgbox SignalPlatform_Arrive_Dark, MSGBOX_DEFAULT
	release
	end
SignalPlatform_FriendLit:
	call Friend_Face
	msgbox SignalPlatform_Friend_Lit, MSGBOX_DEFAULT
	release
	end
SignalPlatform_FriendAfter:
	call Friend_FaceHappy
	msgbox SignalPlatform_Friend_After, MSGBOX_DEFAULT
	release
	end

SignalPlatform_Friend_Lit:
	.string "We have power! Now somebody has to\n"
	.string "talk to that POKéMON.$"

SignalPlatform_Friend_After:
	.string "I keep playing it in my head.\n"
	.string "He sounded fine. Tired, but fine.\p"
	.string "Go on ahead. I will ride back with\n"
	.string "the crew.$"

SignalPlatform_Sailor::
	lock
	faceplayer
	goto_if_ge VAR_SIGNAL_STATE, 4, SignalPlatform_SailorAfter
	msgbox SignalPlatform_Sailor_Text, MSGBOX_DEFAULT
	release
	end
SignalPlatform_SailorAfter:
	msgbox SignalPlatform_Sailor_After, MSGBOX_DEFAULT
	release
	end

SignalPlatform_Sailor_Text:
	.string "My boat is tied up on the far side.\n"
	.string "Without the buoys I would hit a rock\l"
	.string "before I could say “rock”.$"

SignalPlatform_Sailor_After:
	.string "Clear sky, blue lights! We cast off\n"
	.string "as soon as I find my hat.$"

SignalPlatform_Tech::
	lock
	faceplayer
	goto_if_ge VAR_SIGNAL_STATE, 4, SignalPlatform_TechAfter
	msgbox SignalPlatform_Tech_Text, MSGBOX_DEFAULT
	release
	end
SignalPlatform_TechAfter:
	msgbox SignalPlatform_Tech_After, MSGBOX_DEFAULT
	release
	end

SignalPlatform_Tech_Text:
	.string "This antenna used to talk to every\n"
	.string "town on the coast.\p"
	.string "It has been silent for years. So who\n"
	.string "keeps calling it at night?$"

SignalPlatform_Tech_After:
	.string "Look at her turn! I only read about\n"
	.string "this in old books.$"

SignalPlatform_Worker::
	lock
	faceplayer
	goto_if_ge VAR_SIGNAL_STATE, 4, SignalPlatform_WorkerAfter
	msgbox SignalPlatform_Worker_Text, MSGBOX_DEFAULT
	release
	end
SignalPlatform_WorkerAfter:
	msgbox SignalPlatform_Worker_After, MSGBOX_DEFAULT
	release
	end

SignalPlatform_Worker_Text:
	.string "Good news: the generator works.\n"
	.string "Bad news: it is out of fuel.$"

SignalPlatform_Worker_After:
	.string "Power from the buoys. Clever, those\n"
	.string "old builders.$"

SignalPlatform_Astroray::
	lockall
	call SignalPlatform_CheckPower
	goto_if_eq VAR_RESULT, FALSE, SignalPlatform_AstrorayAfraid
	msgbox SignalPlatform_Astroray_Text, MSGBOX_DEFAULT
	waitse
	playmoncry SPECIES_ASTRORAY, CRY_MODE_ENCOUNTER
	delay 40
	waitmoncry
	setwildbattle SPECIES_ASTRORAY, 24, ITEM_NONE
	setflag FLAG_SYS_CTRL_OBJ_DELETE
	dowildbattle
	clearflag FLAG_SYS_CTRL_OBJ_DELETE
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, SignalPlatform_AstrorayStays
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, SignalPlatform_AstrorayStays
	setflag FLAG_SIGNAL_ASTRORAY
	setvar VAR_SIGNAL_STATE, 3
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, SignalPlatform_AstrorayCaught
	removeobject LOCALID_SIGNAL_ASTRORAY
	msgbox SignalPlatform_Astroray_Left, MSGBOX_DEFAULT
	goto SignalPlatform_Recording
SignalPlatform_AstrorayCaught:
	removeobject LOCALID_SIGNAL_ASTRORAY
	goto SignalPlatform_Recording
SignalPlatform_AstrorayStays:
	releaseall
	end
SignalPlatform_AstrorayAfraid:
	waitse
	playmoncry SPECIES_ASTRORAY, CRY_MODE_NORMAL
	msgbox SignalPlatform_Astroray_Afraid, MSGBOX_DEFAULT
	waitmoncry
	releaseall
	end

SignalPlatform_Astroray_Afraid:
	.string "ASTRORAY: …Rrrooo.\p"
	.string "It is staring at the dark buoys.\n"
	.string "It will not leave the console.$"

SignalPlatform_Astroray_Text:
	.string "The blue light wakes it up.\n"
	.string "It turns around, startled!$"

SignalPlatform_Astroray_Left:
	.string "ASTRORAY looked at the lights on the\n"
	.string "water, and glided away after them.$"

SignalPlatform_Console::
	lockall
	goto_if_ge VAR_SIGNAL_STATE, 4, SignalPlatform_ConsoleAfter
	goto_if_eq VAR_SIGNAL_STATE, 3, SignalPlatform_Recording
	msgbox SignalPlatform_Console_Dark, MSGBOX_DEFAULT
	releaseall
	end
SignalPlatform_ConsoleAfter:
	msgbox SignalPlatform_Console_After, MSGBOX_DEFAULT
	releaseall
	end

SignalPlatform_Recording:
	closemessage
	fadescreen FADE_TO_BLACK
	getplayerxy VAR_TEMP_2, VAR_TEMP_3
	setvar VAR_TEMP_4, 20
	call_if_eq VAR_TEMP_2, 20, SignalPlatform_FriendOtherSide
	setobjectxy LOCALID_SIGNAL_FRIEND, VAR_TEMP_4, 25
	turnobject LOCALID_SIGNAL_FRIEND, DIR_NORTH
	call SignalPlatform_ConsoleOn
	special DrawWholeMapView
	delay 30
	playse SE_PC_ON
	delay 30
	fadescreen FADE_FROM_BLACK
	call Friend_FaceHappy
	msgbox SignalPlatform_Rec_Try, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_CLICK
	delay 20
	setvar VAR_SIGNAL_STATE, 4
	setweather WEATHER_SUNNY
	doweather
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, SignalPlatform_CameraUp
	waitmovement LOCALID_CAMERA
	playse SE_M_CHARGE
	delay 110
	applymovement LOCALID_CAMERA, SignalPlatform_CameraDown
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	delay 20
	msgbox SignalPlatform_Rec_Found, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 1
	delay 30
	playse SE_POKENAV_ON
	msgbox SignalPlatform_Rec_Voice1, MSGBOX_DEFAULT
	call Friend_FaceSad
	msgbox SignalPlatform_Rec_Friend1, MSGBOX_DEFAULT
	hidemugshot
	msgbox SignalPlatform_Rec_Voice2, MSGBOX_DEFAULT
	closemessage
	playse SE_POKENAV_OFF
	delay 60
	fadeinbgm 1
	call Friend_FaceSad
	msgbox SignalPlatform_Rec_Friend2, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox SignalPlatform_Rec_Friend3, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	delay 20
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox SignalPlatform_Rec_Prof, MSGBOX_DEFAULT
	call Nexus_HangUp
	call Friend_FaceHappy
	msgbox SignalPlatform_Rec_Friend4, MSGBOX_DEFAULT
	hidemugshot
	releaseall
	end
SignalPlatform_FriendOtherSide:
	setvar VAR_TEMP_4, 21
	return

SignalPlatform_CameraUp:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	walk_right
	step_end

SignalPlatform_CameraDown:
	walk_left
	walk_left
	walk_left
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

SignalPlatform_Console_Dark:
	.string "An old control desk. The screen is\n"
	.string "black.$"

SignalPlatform_Console_After:
	.string "CHANNEL 1: HARBOR. Clear.\n"
	.string "CHANNEL 2: UNKNOWN. Listening…$"

SignalPlatform_Rec_Try:
	.string "It worked! The console has power!\n"
	.string "Let me try the big switch.$"

SignalPlatform_Rec_Found:
	.string "The fog is lifting!\p"
	.string "The console found one saved\n"
	.string "recording.$"

SignalPlatform_Rec_Voice1:
	.string "RECORDING: Is this on? Good.\p"
	.string "Day forty-one. The relays along the\n"
	.string "coast are not broken.\p"
	.string "They are answering somebody.\n"
	.string "And it is not one of us.$"

SignalPlatform_Rec_Friend1:
	.string "…That is my dad.$"

SignalPlatform_Rec_Voice2:
	.string "RECORDING: The strongest echo comes\n"
	.string "from inland, up the river.\p"
	.string "I am going to look. If my kid ever\n"
	.string "hears this: I am okay.\p"
	.string "And finish your vegetables.$"

SignalPlatform_Rec_Friend2:
	.string "He is alright. He is really out\n"
	.string "there.$"

SignalPlatform_Rec_Friend3:
	.string "Up the river. That is a place.\n"
	.string "That is somewhere I can go!$"

SignalPlatform_Rec_Prof:
	.string "PROFESSOR: {PLAYER}! My screens just\n"
	.string "lit up. What did you switch on?\p"
	.string "A second signal rides on that old\n"
	.string "antenna. I have seen it before.\p"
	.string "At the lake, the day the fracture\n"
	.string "opened.\p"
	.string "Bring me the recording at NEBULANE\n"
	.string "HQ. Take your time. Get everyone\l"
	.string "home first.$"

SignalPlatform_Rec_Friend4:
	.string "Tell the HARBOR OFFICE we are safe,\n"
	.string "okay? The crew takes me back.\p"
	.string "And {PLAYER}… thank you.$"

SignalPlatform_HutDoor::
	msgbox SignalPlatform_HutDoor_Text, MSGBOX_SIGN
	end

SignalPlatform_HutDoor_Text:
	.string "Names are scratched into the frame.\n"
	.string "One of them is your friend's last\l"
	.string "name.$"

SignalPlatform_HouseDoor::
	msgbox SignalPlatform_HouseDoor_Text, MSGBOX_SIGN
	end

SignalPlatform_HouseDoor_Text:
	.string "ANTENNA CONTROL\n"
	.string "It is locked, and quite rusty.$"

SignalPlatform_Generator::
	msgbox SignalPlatform_Generator_Text, MSGBOX_SIGN
	end

SignalPlatform_Generator_Text:
	.string "The tank is bone dry.$"

SignalPlatform_Crates::
	msgbox SignalPlatform_Crates_Text, MSGBOX_SIGN
	end

SignalPlatform_Crates_Text:
	.string "Canned berries, best before a very\n"
	.string "long time ago.$"

SignalPlatform_Wreck::
	msgbox SignalPlatform_Wreck_Text, MSGBOX_SIGN
	end

SignalPlatform_Wreck_Text:
	.string "A fishing boat, stuck on the rocks\n"
	.string "for years.\p"
	.string "A KRABBY waves from the window.$"

SignalPlatform_Stone::
	goto_if_eq VAR_RING_STATE, 2, SignalPlatform_StoneSings
SignalPlatform_StoneQuiet:
	lockall
	playse SE_M_CHARGE
	msgbox SignalPlatform_Stone_Text, MSGBOX_DEFAULT
	releaseall
	end

SignalPlatform_Stone_Text:
	.string "A stone, much older than the station.\p"
	.string "A ring is carved into it. It hums\n"
	.string "when you hold the NEXUS DEVICE near.$"

SignalPlatform_Cora::
	trainerbattle_single TRAINER_SIGNAL_CORA, SignalPlatform_Cora_Hi, SignalPlatform_Cora_Lose
	msgbox SignalPlatform_Cora_After, MSGBOX_AUTOCLOSE
	end

SignalPlatform_Cora_Hi:
	.string "Somebody out here with a dry shirt?\n"
	.string "Not for long!$"

SignalPlatform_Cora_Lose:
	.string "Glub.$"

SignalPlatform_Cora_After:
	.string "Blue lights mark the rocks. When\n"
	.string "they burn, I swim a lot faster.$"

SignalPlatform_Reef::
	trainerbattle_single TRAINER_SIGNAL_REEF, SignalPlatform_Reef_Hi, SignalPlatform_Reef_Lose
	msgbox SignalPlatform_Reef_After, MSGBOX_AUTOCLOSE
	end

SignalPlatform_Reef_Hi:
	.string "I swam out from the harbor for a\n"
	.string "little peace and quiet!$"

SignalPlatform_Reef_Lose:
	.string "Loud. That was loud.$"

SignalPlatform_Reef_After:
	.string "There is a stone over there that\n"
	.string "sings. I am not joking.$"

SignalPlatform_StoneSings:
	goto_if_set FLAG_RING_NOTE, SignalPlatform_StoneQuiet
	lockall
	playse SE_M_CHARGE
	msgbox SignalPlatform_Sing_0, MSGBOX_DEFAULT
	closemessage
	playse SE_NOTE_C
	delay 24
	playse SE_NOTE_G
	delay 24
	playse SE_NOTE_E
	delay 24
	playse SE_NOTE_C_HIGH
	delay 50
	playse SE_PIN
	playfanfare MUS_OBTAIN_ITEM
	msgbox SignalPlatform_Sing_1, MSGBOX_DEFAULT
	waitfanfare
	setflag FLAG_RING_NOTE
	releaseall
	end

SignalPlatform_Sing_0:
	.string "You hold the NEXUS DEVICE close to the\n"
	.string "stone. The hum gets louder.\p"
	.string "Then it turns into something else.$"

SignalPlatform_Sing_1:
	.string "The NEXUS DEVICE has recorded the song\n"
	.string "of the stone!$"

