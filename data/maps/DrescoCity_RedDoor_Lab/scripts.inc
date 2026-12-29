DrescoCity_RedDoor_Lab_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, RedDoorLab_OnLoad
	.byte 0

RedDoorLab_OnLoad:
	call_if_ge VAR_DRESCO_LAB_STATE, 2, RedDoorLab_PortalOn
	end

RedDoorLab_Scene::
	lockall
	applymovement LOCALID_PLAYER, RedDoorLab_FaceUp
	waitmovement LOCALID_PLAYER
	playse SE_PC_ON
	delay 20
	call RedDoorLab_HoloOn
	special DrawWholeMapView
	delay 4
	call RedDoorLab_HoloOff
	special DrawWholeMapView
	delay 12
	call RedDoorLab_HoloOn
	special DrawWholeMapView
	delay 6
	call RedDoorLab_HoloOff
	special DrawWholeMapView
	delay 6
	call RedDoorLab_HoloOn
	special DrawWholeMapView
	delay 30
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox RedDoorLab_TextHolo, MSGBOX_DEFAULT
	closemessage
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, RedDoorLab_CameraUp
	waitmovement LOCALID_CAMERA
	delay 16
	playse SE_WARP_IN
	call RedDoorLab_PortalOn
	special DrawWholeMapView
	delay 8
	call RedDoorLab_PortalOff
	special DrawWholeMapView
	delay 8
	call RedDoorLab_PortalOn
	special DrawWholeMapView
	delay 50
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox RedDoorLab_TextGo, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CAMERA, RedDoorLab_CameraDown
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	closemessage
	playse SE_PC_OFF
	call RedDoorLab_HoloOff
	special DrawWholeMapView
	setvar VAR_DRESCO_LAB_STATE, 2
	setflag FLAG_MISSION_RED_DOOR_DONE
	delay 30
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox RedDoorLab_TextHero, MSGBOX_DEFAULT
	releaseall
	end
RedDoorLab_CameraUp:
	walk_up
	walk_up
	walk_up
	step_end
RedDoorLab_CameraDown:
	walk_down
	walk_down
	walk_down
	step_end
RedDoorLab_FaceUp:
	face_up
	step_end

RedDoorLab_Portal::
	lockall
	goto_if_set FLAG_NEXUS_DEVICE, RedDoorLab_PortalChoice
	msgbox RedDoorLab_TextPortal, MSGBOX_DEFAULT
	closemessage
	warpteleport MAP_GALAXY_ROUTE, 13, 60
	waitstate
	releaseall
	end

RedDoorLab_PortalChoice:
	message RedDoorLab_TextWhere
	waitmessage
	dynmultichoice 14, 5, FALSE, 3, 0, DYN_MULTICHOICE_CB_NONE, RedDoorLab_TextToHQ, RedDoorLab_TextToRoute, RedDoorLab_TextStay
	switch VAR_RESULT
	case 0, RedDoorLab_GoHQ
	case 1, RedDoorLab_GoRoute
	closemessage
	releaseall
	end
RedDoorLab_GoHQ:
	closemessage
	warpteleport MAP_NEBULANE_BASE_HQ, 21, 7
	waitstate
	releaseall
	end
RedDoorLab_GoRoute:
	closemessage
	warpteleport MAP_GALAXY_ROUTE, 13, 60
	waitstate
	releaseall
	end
RedDoorLab_TextWhere:
	.string "The portal hums. Where to?$"
RedDoorLab_TextToHQ:
	.string "PROFESSOR$"
RedDoorLab_TextToRoute:
	.string "GALAXY ROUTE$"
RedDoorLab_TextStay:
	.string "STAY$"

RedDoorLab_TextHolo:
	.string "PROFESSOR: So you found the red\n"
	.string "door. I hoped it would be you.\p"
	.string "Yes. The voice you heard in the\n"
	.string "forest was mine.\p"
	.string "This was my first laboratory. From\n"
	.string "here, I watched the walls between\l"
	.string "dimensions.\p"
	.string "Those walls are wearing thin.\p"
	.string "You have seen it, haven't you?\n"
	.string "In your dream.\p"
	.string "I cannot say more over a recording.\n"
	.string "Someone may be listening.$"
RedDoorLab_TextGo:
	.string "PROFESSOR: This portal leads to the\n"
	.string "GALAXY ROUTE. Follow it to my base.\p"
	.string "Bring your partner.\n"
	.string "I will be waiting.$"
RedDoorLab_TextHero:
	.string "{PLAYER}: So the dream was real…\p"
	.string "All right. I'm going through!$"
RedDoorLab_TextPortal:
	.string "Starlight pours through the portal…$"

RedDoorLab_HoloOn:
	setmetatile 6, 5, 276, FALSE
	setmetatile 7, 5, 277, TRUE
	setmetatile 8, 5, 278, FALSE
	setmetatile 7, 6, 279, TRUE
	setmetatile 6, 7, 280, FALSE
	setmetatile 7, 7, 281, FALSE
	setmetatile 8, 7, 282, FALSE
	return

RedDoorLab_HoloOff:
	setmetatile 6, 5, 198, FALSE
	setmetatile 7, 5, 198, FALSE
	setmetatile 8, 5, 198, FALSE
	setmetatile 7, 6, 217, FALSE
	setmetatile 6, 7, 229, FALSE
	setmetatile 7, 7, 230, FALSE
	setmetatile 8, 7, 231, FALSE
	return

RedDoorLab_PortalOn:
	setmetatile 6, 1, 283, TRUE
	setmetatile 7, 1, 284, TRUE
	setmetatile 8, 1, 285, TRUE
	setmetatile 6, 2, 286, TRUE
	setmetatile 7, 2, 287, TRUE
	setmetatile 8, 2, 288, TRUE
	setmetatile 6, 3, 289, TRUE
	setmetatile 7, 3, 290, FALSE
	setmetatile 8, 3, 291, TRUE
	return

RedDoorLab_PortalOff:
	setmetatile 6, 1, 155, TRUE
	setmetatile 7, 1, 156, TRUE
	setmetatile 8, 1, 157, TRUE
	setmetatile 6, 2, 169, TRUE
	setmetatile 7, 2, 170, TRUE
	setmetatile 8, 2, 171, TRUE
	setmetatile 6, 3, 184, TRUE
	setmetatile 7, 3, 185, FALSE
	setmetatile 8, 3, 186, TRUE
	return

RedDoorLab_Monitor::
	msgbox RedDoorLab_TextMonitor, MSGBOX_SIGN
	end
RedDoorLab_Charts::
	msgbox RedDoorLab_TextCharts, MSGBOX_SIGN
	end
RedDoorLab_Generator::
	msgbox RedDoorLab_TextGenerator, MSGBOX_SIGN
	end
RedDoorLab_Server::
	msgbox RedDoorLab_TextServer, MSGBOX_SIGN
	end
RedDoorLab_TextMonitor:
	.string "A line of light jumps on the screen.\n"
	.string "It beats like a heart.$"
RedDoorLab_TextCharts:
	.string "The charts track the walls between\n"
	.string "dimensions. Every bar is falling.$"
RedDoorLab_TextGenerator:
	.string "The generator hums. Someone has kept\n"
	.string "it running all this time.$"
RedDoorLab_TextServer:
	.string "A small light blinks on the server.\n"
	.string "It holds one last recording.$"
