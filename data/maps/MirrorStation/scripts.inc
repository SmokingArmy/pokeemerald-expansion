MirrorStation_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, MStat_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, MStat_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, MStat_OnFrame
	.byte 0

MStat_OnLoad:
	call_if_ge VAR_RING_STATE, 10, MStat_Mended
	end
MStat_Mended:
	setmetatile 29, 14, 388, FALSE
	setmetatile 30, 14, 389, FALSE
	setmetatile 31, 14, 390, FALSE
	setmetatile 32, 14, 391, FALSE
	setmetatile 29, 15, 392, FALSE
	setmetatile 32, 15, 393, FALSE
	setmetatile 29, 16, 394, TRUE
	setmetatile 32, 16, 395, TRUE
	setmetatile 29, 17, 396, TRUE
	setmetatile 32, 17, 397, TRUE
	return

MStat_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_2
	goto_if_ge VAR_RING_STATE, 10, MStat_TransitionEnd
	clearflag FLAG_TEMP_2
	goto_if_lt VAR_RING_STATE, 8, MStat_TransitionEnd
	setobjectxyperm LOCALID_MSTAT_FRIEND, 26, 21
	setobjectmovementtype LOCALID_MSTAT_FRIEND, MOVEMENT_TYPE_FACE_RIGHT
	setobjectmovementtype LOCALID_MSTAT_DAD, MOVEMENT_TYPE_FACE_LEFT
MStat_TransitionEnd:
	end

MStat_OnFrame:
	map_script_2 VAR_RING_STATE, 6, MStat_TooSoon
	map_script_2 VAR_RING_STATE, 7, MStat_Found
	.2byte 0

@ Somebody slipped past the two on the plain: back to it
MStat_TooSoon::
	lockall
	fadescreen FADE_TO_WHITE
	warpsilent MAP_MIRROR_PLAIN, 20, 24
	waitstate
	releaseall
	end

MStat_Found::
	lockall
	setvar VAR_RING_STATE, 8
	fadeoutbgm 1
	delay 40
	call Friend_FaceSet
	msgbox MStat_0, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playmoncry SPECIES_STOUTLAND, CRY_MODE_NORMAL
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, MStat_CameraUp
	waitmovement LOCALID_CAMERA
	waitmoncry
	applymovement LOCALID_MSTAT_DOG, MStat_DogHops
	waitmovement LOCALID_MSTAT_DOG
	msgbox MStat_1, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MSTAT_FRIEND, MStat_FriendRuns
	waitmovement LOCALID_MSTAT_FRIEND
	applymovement LOCALID_MSTAT_DAD, Common_Movement_ExclamationMark
	waitmovement LOCALID_MSTAT_DAD
	applymovement LOCALID_MSTAT_DAD, Common_Movement_FaceLeft
	waitmovement LOCALID_MSTAT_DAD
	delay 60
	msgbox MStat_2, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox MStat_3, MSGBOX_DEFAULT
	hidemugshot
	msgbox MStat_4, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox MStat_5, MSGBOX_DEFAULT
	hidemugshot
	msgbox MStat_6, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_MIRROR_HOME, TRUE
	applymovement LOCALID_MSTAT_FRIEND, MStat_Hug
	waitmovement LOCALID_MSTAT_FRIEND
	applymovement LOCALID_MSTAT_FRIEND, MStat_Heart
	applymovement LOCALID_MSTAT_DOG, MStat_DogHops
	waitmovement 0
	delay 90
	applymovement LOCALID_CAMERA, MStat_CameraDown
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	applymovement LOCALID_PLAYER, MStat_PlayerComes
	waitmovement LOCALID_PLAYER
	applymovement LOCALID_MSTAT_DAD, Common_Movement_FacePlayer
	applymovement LOCALID_MSTAT_FRIEND, Common_Movement_FacePlayer
	waitmovement 0
	msgbox MStat_7, MSGBOX_DEFAULT
	msgbox MStat_8, MSGBOX_DEFAULT
	msgbox MStat_9, MSGBOX_DEFAULT
	closemessage
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox MStat_10, MSGBOX_DEFAULT
	call Nexus_HangUp
	msgbox MStat_11, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox MStat_12, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playfanfare MUS_OBTAIN_ITEM
	msgbox MStat_13, MSGBOX_DEFAULT
	waitfanfare
	msgbox MStat_14, MSGBOX_DEFAULT
	setvar VAR_RING_STATE, 9
	releaseall
	end
MStat_CameraUp:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	step_end
MStat_CameraDown:
	walk_left
	walk_left
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end
MStat_PlayerComes:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	walk_right
	face_up
	step_end
MStat_FriendRuns:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_right
	step_end
MStat_Hug:
	walk_slow_right
	step_end
MStat_Heart:
	emote_heart
	step_end
MStat_DogHops:
	jump_in_place_left
	jump_in_place_left
	step_end

MStat_0:
	.string "Lights! Somebody hangs up LIGHTS out\n"
	.string "here!\p"
	.string "And that is our old washing line. I\n"
	.string "would know it anywhere…$"

MStat_1:
	.string "BISCUIT? What is it, old boy? There is\n"
	.string "nobody out h…$"

MStat_2:
	.string "…\p"
	.string "You can fly.$"

MStat_3:
	.string "You wrote: do not follow me until you\n"
	.string "can fly.$"

MStat_4:
	.string "DAD: I wrote that so that you would\n"
	.string "NOT come!\p"
	.string "…I am so glad you came.$"

MStat_5:
	.string "You missed both birthdays, Dad.$"

MStat_6:
	.string "DAD: I know. I counted every day.\p"
	.string "Come here.$"

MStat_7:
	.string "DAD: And {PLAYER} from next door! You\n"
	.string "were this tall. Thank you. I mean it.$"

MStat_8:
	.string "DAD: I came to check an old relay. One\n"
	.string "afternoon, no more. Then somebody shut\l"
	.string "the door behind me.\p"
	.string "From the OTHER side. On purpose.$"

MStat_9:
	.string "DAD: The day before, a voice had called\n"
	.string "me. It wanted a road to every world. No\l"
	.string "keys, no guards, nobody to ask.\p"
	.string "I said no. And it knew exactly where I\n"
	.string "would be.$"

MStat_10:
	.string "PROFESSOR: …A door that nobody has to\n"
	.string "ask for. I have heard that before.\p"
	.string "A long time ago. No. Not now. Now you\n"
	.string "all come home.$"

MStat_11:
	.string "DAD: Home! My ring needs a new band. I\n"
	.string "tried soup tins. Eleven times.\p"
	.string "They hum, but only the wrong songs.$"

MStat_12:
	.string "One to use… and one to lose!$"

MStat_13:
	.string "{PLAYER} took out the second BELL\n"
	.string "BAND!$"

MStat_14:
	.string "DAD: Who casts TWO of them?!\p"
	.string "That smith is a genius! There is the\n"
	.string "ring. Go on, it should be you.$"

MStat_Friend::
	lock
	faceplayer
	call Friend_FaceHappy
	msgbox MStat_15, MSGBOX_DEFAULT
	hidemugshot
	release
	end
MStat_Dad::
	msgbox MStat_16, MSGBOX_NPC
	end
MStat_Dog::
	lock
	faceplayer
	playmoncry SPECIES_STOUTLAND, CRY_MODE_NORMAL
	msgbox MStat_17, MSGBOX_DEFAULT
	waitmoncry
	release
	end

MStat_15:
	.string "He grew TOMATOES. In the sky! That is\n"
	.string "so him.$"

MStat_16:
	.string "DAD: The ring is over there, to the\n"
	.string "north. I will pack my soup.$"

MStat_17:
	.string "BISCUIT leans against your leg with all\n"
	.string "his weight.$"

MStat_Ring::
	lockall
	goto_if_ge VAR_RING_STATE, 10, MStat_RingUse
	goto_if_eq VAR_RING_STATE, 9, MStat_RingMend
	msgbox MStat_18, MSGBOX_DEFAULT
	releaseall
	end
MStat_RingUse:
	msgbox MStat_19, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MStat_RingNo
	closemessage
	playse SE_WARP_OUT
	fadescreen FADE_TO_WHITE
	delay 20
	warpsilent MAP_NEBULANE_BASE_HQ, 21, 7
	waitstate
MStat_RingNo:
	releaseall
	end
MStat_RingMend:
	msgbox MStat_20, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	delay 30
	call MStat_Mended
	special DrawWholeMapView
	playse SE_M_HEAL_BELL
	delay 60
	playse SE_NOTE_C
	delay 20
	playse SE_NOTE_G
	delay 20
	playse SE_NOTE_E
	delay 20
	playse SE_NOTE_C_HIGH
	delay 40
	special PortalFlash
	setvar VAR_0x8004, 30
	setvar VAR_0x8005, 15
	setvar VAR_0x8006, 8
	special RiftOpen
	playse SE_WARP_IN
	delay 80
	msgbox MStat_21, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox MStat_22, MSGBOX_DEFAULT
	hidemugshot
	msgbox MStat_23, MSGBOX_DEFAULT
	closemessage
	setvar VAR_RING_STATE, 10
	playse SE_WARP_OUT
	fadescreen FADE_TO_WHITE
	delay 40
	warpsilent MAP_NEBULANE_BASE_HQ, 21, 7
	waitstate
	releaseall
	end

MStat_18:
	.string "A ring gate, older than the one at the\n"
	.string "BASE. A piece of it is missing.$"

MStat_19:
	.string "The ring hums its old song. Go back to\n"
	.string "the BASE?$"

MStat_20:
	.string "You set the second band into the gap.\p"
	.string "It fits as if it had never been gone.$"

MStat_21:
	.string "DAD: It sings! Listen to that, BISCUIT!\n"
	.string "It really sings!$"

MStat_22:
	.string "Bags? Dog? Dad? Then GO!$"

MStat_23:
	.string "DAD: Wait. The lights. …No. Leave them\n"
	.string "on. Somebody else may get lost here.$"

MStat_Hall::
	msgbox MStat_Hall_0, MSGBOX_SIGN
	end

MStat_Hall_0:
	.string "RELAY STATION 5. The sign is the only\n"
	.string "straight thing left.$"

MStat_Door::
	msgbox MStat_Door_0, MSGBOX_SIGN
	end

MStat_Door_0:
	.string "It is dark inside. A bed made of\n"
	.string "crates, a bowl for a dog, and a\l"
	.string "calendar with two days circled in red.$"

MStat_Scope::
	msgbox MStat_Scope_0, MSGBOX_SIGN
	end

MStat_Scope_0:
	.string "The telescope points down, not up.\p"
	.string "Of course. Down is where the stars are\n"
	.string "the nearest.$"

MStat_Mast::
	msgbox MStat_Mast_0, MSGBOX_SIGN
	end

MStat_Mast_0:
	.string "A radio mast with lamps on it. There is\n"
	.string "a note: “Still nobody. Still trying.”$"

MStat_Kite::
	msgbox MStat_Kite_0, MSGBOX_SIGN
	end

MStat_Kite_0:
	.string "A kite with a mended wing. A name is\n"
	.string "painted on it, in very neat letters.\p"
	.string "It is your friend's.$"

MStat_Garden::
	msgbox MStat_Garden_0, MSGBOX_SIGN
	end

MStat_Garden_0:
	.string "Tomatoes and flowers in soup tins. Each\n"
	.string "tin has a date on it.$"

MStat_Wash::
	msgbox MStat_Wash_0, MSGBOX_SIGN
	end

MStat_Wash_0:
	.string "Two shirts, one sock, and a very small\n"
	.string "coat for a very large dog.$"

MStat_Item1::
	finditem ITEM_COMET_SHARD
	end

