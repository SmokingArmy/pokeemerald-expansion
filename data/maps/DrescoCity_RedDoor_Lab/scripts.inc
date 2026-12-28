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
	msgbox RedDoorLab_TextPortal, MSGBOX_DEFAULT
	closemessage
	warpteleport MAP_GALAXY_ROUTE, 13, 60
	waitstate
	releaseall
	end

RedDoorLab_TextHolo:
	.string "PROFESSOR: So you found it.\n"
	.string "I hoped it would be you.\p"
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
RedDoorLab_TextPortal:
	.string "Starlight pours through the portal…$"

RedDoorLab_HoloOn:
	setmetatile 7, 5, 243, TRUE
	setmetatile 7, 6, 244, TRUE
	setmetatile 6, 7, 245, FALSE
	setmetatile 7, 7, 246, FALSE
	setmetatile 8, 7, 247, FALSE
	return

RedDoorLab_HoloOff:
	setmetatile 7, 5, 192, FALSE
	setmetatile 7, 6, 206, FALSE
	setmetatile 6, 7, 215, FALSE
	setmetatile 7, 7, 216, FALSE
	setmetatile 8, 7, 217, FALSE
	return

RedDoorLab_PortalOn:
	setmetatile 6, 1, 248, TRUE
	setmetatile 7, 1, 249, TRUE
	setmetatile 8, 1, 250, TRUE
	setmetatile 6, 2, 251, TRUE
	setmetatile 7, 2, 252, TRUE
	setmetatile 8, 2, 253, TRUE
	setmetatile 6, 3, 254, TRUE
	setmetatile 7, 3, 255, FALSE
	setmetatile 8, 3, 256, TRUE
	return

RedDoorLab_PortalOff:
	setmetatile 6, 1, 149, TRUE
	setmetatile 7, 1, 150, TRUE
	setmetatile 8, 1, 151, TRUE
	setmetatile 6, 2, 164, TRUE
	setmetatile 7, 2, 165, TRUE
	setmetatile 8, 2, 166, TRUE
	setmetatile 6, 3, 179, TRUE
	setmetatile 7, 3, 180, FALSE
	setmetatile 8, 3, 181, TRUE
	return
