@ The lake south of Evermere. VAR_EVERMERE_RIFT_STATE: 0 not seen, 1 the rift is open on the hill, 2 sealed.
@ Objects 8 POOCHYENA (temp 1), 9 LOOMI (temp 2), 10 FIZLI (temp 3); the last two came through the rift.
.set LOCALID_LAKE_POOCHYENA, 8

EvermereLakeside_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EvermereLakeside_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, EvermereLakeside_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, EvermereLakeside_OnFrame
	.byte 0

EvermereLakeside_OnTransition:
	setvar VAR_TEMP_6, 0
	call_if_eq VAR_EVERMERE_RIFT_STATE, 2, EvermereLakeside_QueueChapterEnd
	setflag FLAG_TEMP_1
	setflag FLAG_TEMP_2
	setflag FLAG_TEMP_3
	call_if_eq VAR_EVERMERE_RIFT_STATE, 1, EvermereLakeside_RiftIsOpen
	end
EvermereLakeside_QueueChapterEnd:
	call_if_unset FLAG_CHAPTER1_COMPLETE, EvermereLakeside_SetChapterEnd
	return
EvermereLakeside_SetChapterEnd:
	setvar VAR_TEMP_6, 1
	return
EvermereLakeside_OnFrame:
	map_script_2 VAR_TEMP_6, 1, EvermereLakeside_ChapterEnd
	.2byte 0
EvermereLakeside_ChapterEnd:
	lockall
	setvar VAR_TEMP_6, 0
	setflag FLAG_CHAPTER1_COMPLETE
	mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
	msgbox RiftPocket_TextHome, MSGBOX_DEFAULT
	releaseall
	end
EvermereLakeside_RiftIsOpen:
	clearflag FLAG_TEMP_2
	clearflag FLAG_TEMP_3
	setvar VAR_TEMP_8, 16
	savebgm MUS_SEALED_CHAMBER
	return

EvermereLakeside_OnLoad:
	goto_if_ne VAR_EVERMERE_RIFT_STATE, 1, EvermereLakeside_End
	setvar VAR_TEMP_5, 5
	call EvermereLakeside_ShowRift
	end
EvermereLakeside_ShowRift:
	setmetatile 30, 6, 708, TRUE
	setmetatile 31, 6, 709, TRUE
	setmetatile 32, 6, 710, TRUE
	setmetatile 30, 7, 711, TRUE
	setmetatile 31, 7, 714, TRUE
	setmetatile 32, 7, 715, TRUE
	return

@ ---- the rift opens as the player reaches the top of the stairs
EvermereLakeside_RiftScene::
	goto_if_unset FLAG_NEXUS_DEVICE, EvermereLakeside_End
	goto_if_ne VAR_EVERMERE_RIFT_STATE, 0, EvermereLakeside_End
	lockall
	setvar VAR_TEMP_5, 0
	fadeoutbgm 2
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 12
	setvar VAR_0x8007, 4
	special ShakeCamera
	waitstate
	delay 16
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox EvermereLakeside_TextShake, MSGBOX_DEFAULT
	closemessage
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, EvermereLakeside_CameraUp
	waitmovement LOCALID_CAMERA
	special StartPortalStorm
	delay 8
	doweather
	delay 40
	playse SE_M_THUNDERBOLT2
	special PortalFlash
	call EvermereLakeside_ShowRift
	special DrawWholeMapView
	setvar VAR_0x8004, 3
	setvar VAR_0x8005, 3
	setvar VAR_0x8006, 24
	setvar VAR_0x8007, 3
	special ShakeCamera
	playse SE_WARP_IN
	call EvermereStarterGrove_OpenPortal
	waitstate
	playbgm MUS_SEALED_CHAMBER, TRUE
	delay 40
	applymovement LOCALID_CAMERA, EvermereLakeside_CameraDown
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	playse SE_PIN
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement LOCALID_PLAYER
	delay 40
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox EvermereLakeside_TextRift, MSGBOX_DEFAULT
	closemessage
	@ A local POOCHYENA was too close to it.
	clearflag FLAG_TEMP_1
	addobject LOCALID_LAKE_POOCHYENA
	playmoncry SPECIES_POOCHYENA, CRY_MODE_ENCOUNTER
	applymovement LOCALID_LAKE_POOCHYENA, EvermereLakeside_MovePanic
	waitmovement LOCALID_LAKE_POOCHYENA
	waitmoncry
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox EvermereLakeside_TextPoochyena, MSGBOX_DEFAULT
	closemessage
	getplayerxy VAR_0x8008, VAR_0x8009
	call_if_eq VAR_0x8008, 28, EvermereLakeside_ChargeLeft
	call_if_eq VAR_0x8008, 29, EvermereLakeside_ChargeMiddle
	call_if_eq VAR_0x8008, 30, EvermereLakeside_ChargeRight
	playmoncry SPECIES_POOCHYENA, CRY_MODE_ENCOUNTER
	setwildbattle SPECIES_POOCHYENA, 9
	dowildbattle
	@ Losing sends the player home and the scene starts over; every other result goes on.
	setvar VAR_EVERMERE_RIFT_STATE, 1
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, EvermereLakeside_Caught
	delay 20
	msgbox EvermereLakeside_TextCalm, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LAKE_POOCHYENA, EvermereLakeside_MoveLeave
	waitmovement LOCALID_LAKE_POOCHYENA
EvermereLakeside_Caught:
	setflag FLAG_TEMP_1
	removeobject LOCALID_LAKE_POOCHYENA
	clearflag FLAG_TEMP_2
	clearflag FLAG_TEMP_3
	delay 30
	playse SE_POKENAV_CALL
	delay 60
	playse SE_POKENAV_CALL
	delay 60
	playse SE_POKENAV_ON
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox EvermereLakeside_TextCall1, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox EvermereLakeside_TextCall2, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox EvermereLakeside_TextCall3, MSGBOX_DEFAULT
	closemessage
	playse SE_PC_OFF
	delay 20
	setflag FLAG_MISSION_EVERMERE_DONE
	setflag FLAG_MISSION_ANCHOR_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 2
	playfanfare MUS_OBTAIN_ITEM
	message EvermereLakeside_TextMission
	waitfanfare
	waitmessage
	waitbuttonpress
	closemessage
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox EvermereLakeside_TextHero, MSGBOX_DEFAULT
	releaseall
	end
EvermereLakeside_ChargeLeft:
	applymovement LOCALID_LAKE_POOCHYENA, EvermereLakeside_MoveCharge28
	waitmovement LOCALID_LAKE_POOCHYENA
	return
EvermereLakeside_ChargeMiddle:
	applymovement LOCALID_LAKE_POOCHYENA, EvermereLakeside_MoveCharge29
	waitmovement LOCALID_LAKE_POOCHYENA
	return
EvermereLakeside_ChargeRight:
	applymovement LOCALID_LAKE_POOCHYENA, EvermereLakeside_MoveCharge30
	waitmovement LOCALID_LAKE_POOCHYENA
	return

EvermereLakeside_CameraUp:
	walk_up
	walk_up
	walk_up
	step_end
EvermereLakeside_CameraDown:
	walk_down
	walk_down
	walk_down
	step_end
EvermereLakeside_MovePanic:
	face_left
	delay_8
	face_right
	delay_8
	face_left
	delay_8
	jump_in_place_down
	delay_8
	step_end
EvermereLakeside_MoveCharge28:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_down
	walk_fast_down
	step_end
EvermereLakeside_MoveCharge29:
	walk_fast_left
	walk_fast_left
	walk_fast_down
	walk_fast_down
	step_end
EvermereLakeside_MoveCharge30:
	walk_fast_left
	walk_fast_down
	walk_fast_down
	step_end
@ Off to the east, around the flowers and out of sight.
EvermereLakeside_MoveLeave:
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

EvermereLakeside_RiftSign::
	lockall
	goto_if_ne VAR_EVERMERE_RIFT_STATE, 1, EvermereLakeside_Release
	goto_if_set FLAG_RIFT_GATE_READY, EvermereLakeside_EnterPocket
	msgbox EvermereLakeside_TextTouch, MSGBOX_DEFAULT
	goto EvermereLakeside_Release
EvermereLakeside_EnterPocket:
	msgbox EvermereLakeside_TextEnterPocket, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EvermereLakeside_Release
	closemessage
	warp MAP_EVERMERE_RIFT_POCKET, 10, 19
	waitstate
EvermereLakeside_Release:
	releaseall
	end
EvermereLakeside_End:
	end

@ The road south is not built yet.
EvermereLakeside_SouthClosed::
	lockall
	goto_if_set FLAG_CHAPTER1_COMPLETE, EvermereLakeside_SouthReady
	mugshot MUGSHOT_PLAYER, MUGSHOT_NEUTRAL
	msgbox EvermereLakeside_TextSouth, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, EvermereTown_Movement_BridgeStepBack
	waitmovement LOCALID_PLAYER
	releaseall
	end

@ ---- people by the lake
EvermereLakeside_Fisherman::
	lock
	faceplayer
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 1, EvermereLakeside_Fisherman1
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 2, EvermereLakeside_Fisherman2
	msgbox EvermereLakeside_TextFisher0, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Fisherman1:
	msgbox EvermereLakeside_TextFisher1, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Fisherman2:
	msgbox EvermereLakeside_TextFisher2, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Girl::
	lock
	faceplayer
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 1, EvermereLakeside_Girl1
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 2, EvermereLakeside_Girl2
	msgbox EvermereLakeside_TextGirl0, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Girl1:
	msgbox EvermereLakeside_TextGirl1, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Girl2:
	msgbox EvermereLakeside_TextGirl2, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Granny::
	lock
	faceplayer
	msgbox EvermereLakeside_TextGranny, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EvermereLakeside_GrannyNo
	closemessage
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox EvermereLakeside_TextGrannyDone, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_GrannyNo:
	msgbox EvermereLakeside_TextGrannyNo, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Boy::
	lock
	faceplayer
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 1, EvermereLakeside_Boy1
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 2, EvermereLakeside_Boy2
	msgbox EvermereLakeside_TextBoy0, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Boy1:
	msgbox EvermereLakeside_TextBoy1, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Boy2:
	msgbox EvermereLakeside_TextBoy2, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Stargazer::
	lock
	faceplayer
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 1, EvermereLakeside_Stargazer1
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 2, EvermereLakeside_Stargazer2
	msgbox EvermereLakeside_TextStar0, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Stargazer1:
	msgbox EvermereLakeside_TextStar1, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Stargazer2:
	msgbox EvermereLakeside_TextStar2, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Camper::
	msgbox EvermereLakeside_TextCamper, MSGBOX_NPC
	end
EvermereLakeside_Twin::
	lock
	faceplayer
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 1, EvermereLakeside_Twin1
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 2, EvermereLakeside_Twin2
	msgbox EvermereLakeside_TextTwin0, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Twin1:
	msgbox EvermereLakeside_TextTwin1, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Twin2:
	msgbox EvermereLakeside_TextTwin2, MSGBOX_DEFAULT
	release
	end
EvermereLakeside_Loomi::
	lock
	faceplayer
	playmoncry SPECIES_LOOMI, CRY_MODE_NORMAL
	msgbox EvermereLakeside_TextLoomi, MSGBOX_DEFAULT
	waitmoncry
	release
	end
EvermereLakeside_Fizli::
	lock
	faceplayer
	playmoncry SPECIES_FIZLI, CRY_MODE_NORMAL
	msgbox EvermereLakeside_TextFizli, MSGBOX_DEFAULT
	waitmoncry
	release
	end
EvermereLakeside_SignLake::
	msgbox EvermereLakeside_TextSignLake, MSGBOX_SIGN
	end
EvermereLakeside_SignBlueHouse::
	msgbox EvermereLakeside_TextSignBlue, MSGBOX_SIGN
	end
EvermereLakeside_SignGreenHouse::
	msgbox EvermereLakeside_TextSignGreen, MSGBOX_SIGN
	end

EvermereLakeside_TextShake:
	.string "{PLAYER}: Whoa! The ground…$"
EvermereLakeside_TextRift:
	.string "{PLAYER}: It's just like the one in\n"
	.string "the forest. But this one's wild!$"
EvermereLakeside_TextPoochyena:
	.string "{PLAYER}: POOCHYENA! It got too\n"
	.string "close. It's scared out of its mind!$"
EvermereLakeside_TextCalm:
	.string "POOCHYENA shook its head and blinked.\n"
	.string "It isn't scared anymore.$"
EvermereLakeside_TextCall1:
	.string "PROFESSOR: {PLAYER}! My screens just\n"
	.string "lit up. You found the fracture.\p"
	.string "Its energy drives POKéMON wild.\n"
	.string "You did well to stop that one.$"
EvermereLakeside_TextCall2:
	.string "{PLAYER}: How do we close it?$"
EvermereLakeside_TextCall3:
	.string "PROFESSOR: From up here. But first I\n"
	.string "need to pin down exactly where it is.\p"
	.string "The old anchor in the DRESCO GYM\n"
	.string "can tell me that.\p"
	.string "The fracture will hold for now.\n"
	.string "Go win that badge!$"
EvermereLakeside_TextMission:
	.string "Mission complete:\n"
	.string "TROUBLE AT HOME!$"
EvermereLakeside_TextHero:
	.string "{PLAYER}: Hang on, everyone. I'll be\n"
	.string "back to fix this.$"
EvermereLakeside_TextTouch:
	.string "The air crackles. Something is\n"
	.string "breathing on the other side…\p"
	.string "Better not touch it yet.$"
EvermereLakeside_SouthReady:
	msgbox EvermereLakeside_TextSouthReady, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, EvermereTown_Movement_BridgeStepBack
	waitmovement LOCALID_PLAYER
	releaseall
	end
EvermereLakeside_TextSouthReady:
	.string "The trail is calm again.\n"
	.string "My next adventure will start here.$"
EvermereLakeside_TextSouth:
	.string "This trail goes a long way south.\n"
	.string "I have things to do here first.$"
EvermereLakeside_TextFisher0:
	.string "The fish went quiet this morning.\n"
	.string "They're all hiding on the far side.$"
EvermereLakeside_TextFisher1:
	.string "My line hums when I cast it now.\n"
	.string "What is that thing on the hill?$"
EvermereLakeside_TextFisher2:
	.string "They're biting again! And look at\n"
	.string "that water. Smooth as glass.$"
EvermereLakeside_TextGirl0:
	.string "I saw a purple light on the hill\n"
	.string "last night. Mom says I dreamed it.$"
EvermereLakeside_TextGirl1:
	.string "See? I told Mom the light was real!\p"
	.string "I kind of wish I was wrong…$"
EvermereLakeside_TextGirl2:
	.string "The purple light is gone.\n"
	.string "You can see the real stars again!$"
EvermereLakeside_TextGranny:
	.string "You look worn out, dear. Would you\n"
	.string "like to rest at my house?$"
EvermereLakeside_TextGrannyDone:
	.string "There. You and your POKéMON look\n"
	.string "much better. Come back anytime.$"
EvermereLakeside_TextGrannyNo:
	.string "All right. Mind the hill, dear.$"
EvermereLakeside_TextBoy0:
	.string "That hill is my secret spot.\p"
	.string "It feels weird up there today,\n"
	.string "so I'm staying down here.$"
EvermereLakeside_TextBoy1:
	.string "I'm never going up there again!\p"
	.string "…Okay, maybe one more time.$"
EvermereLakeside_TextBoy2:
	.string "My secret spot is safe again.\n"
	.string "Don't tell anyone about it!$"
EvermereLakeside_TextStar0:
	.string "I came here to read the stars.\p"
	.string "But something on that hill is\n"
	.string "reading me back.$"
EvermereLakeside_TextStar1:
	.string "A door with no house around it.\n"
	.string "Who would build such a thing?$"
EvermereLakeside_TextStar2:
	.string "The stars are calm tonight.\n"
	.string "They seem to know your name.$"
EvermereLakeside_TextCamper:
	.string "The tall grass here is great for\n"
	.string "training. I found a RALTS once!$"
EvermereLakeside_TextTwin0:
	.string "I want a POKéMON friend that\n"
	.string "nobody else has!$"
EvermereLakeside_TextTwin1:
	.string "This little one fell out of the\n"
	.string "purple light. It looks lost.\p"
	.string "I'll take care of it until it can\n"
	.string "go home.$"
EvermereLakeside_TextTwin2:
	.string "LOOMI went home. It waved at me!$"
EvermereLakeside_TextLoomi:
	.string "LOOMI: Loo…mi?\p"
	.string "It keeps looking up at the hill.$"
EvermereLakeside_TextFizli:
	.string "FIZLI: Fzzt!\p"
	.string "It's snacking on the lamp. The light\n"
	.string "flickers with every bite.$"
EvermereLakeside_TextSignLake:
	.string "EVERMERE LAKESIDE\p"
	.string "North: EVERMERE TOWN\n"
	.string "Up the stairs: STARVIEW HILL$"
EvermereLakeside_TextSignBlue:
	.string "LAKE COTTAGE\n"
	.string "Tired travelers welcome!$"
EvermereLakeside_TextSignGreen:
	.string "THE GARDENER'S HOUSE\n"
	.string "Please don't pick the flowers.$"

EvermereLakeside_TextEnterPocket:
	.string "NEXUS: Gate calibrated. The pocket\n"
	.string "is safe to enter. Go through?$"
