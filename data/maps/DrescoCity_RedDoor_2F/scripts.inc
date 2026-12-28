DrescoCity_RedDoor_2F_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, RedDoor2F_OnLoad
	.byte 0

RedDoor2F_OnLoad:
	call_if_ge VAR_DRESCO_LAB_STATE, 1, RedDoor2F_SetOpen
	end

RedDoor2F_Bookcase::
	lockall
	goto_if_ge VAR_DRESCO_LAB_STATE, 1, RedDoor2F_BookcaseOpen
	msgbox RedDoor2F_TextBook, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RedDoor2F_End
	closemessage
	playse SE_PIN
	delay 30
	playse SE_SLIDING_DOOR
	call RedDoor2F_Slide1
	special DrawWholeMapView
	delay 10
	call RedDoor2F_Slide2
	special DrawWholeMapView
	delay 10
	call RedDoor2F_Slide3
	special DrawWholeMapView
	delay 10
	call RedDoor2F_SetOpen
	special DrawWholeMapView
	playse SE_TRUCK_DOOR
	delay 20
	setvar VAR_DRESCO_LAB_STATE, 1
	msgbox RedDoor2F_TextOpen, MSGBOX_DEFAULT
RedDoor2F_End:
	releaseall
	end
RedDoor2F_BookcaseOpen:
	releaseall
	end
RedDoor2F_TextBook:
	.string "One book has no dust on it.\n"
	.string "Pull it?$"
RedDoor2F_TextOpen:
	.string "The bookcase slid aside!$"

RedDoor2F_Slide1:
	setmetatile 4, 0, 101, TRUE
	setmetatile 5, 0, 102, TRUE
	setmetatile 6, 0, 103, TRUE
	setmetatile 7, 0, 104, TRUE
	setmetatile 4, 1, 105, TRUE
	setmetatile 5, 1, 106, TRUE
	setmetatile 6, 1, 107, TRUE
	setmetatile 7, 1, 108, TRUE
	setmetatile 2, 2, 109, TRUE
	setmetatile 4, 2, 110, TRUE
	setmetatile 5, 2, 111, TRUE
	setmetatile 6, 2, 112, TRUE
	setmetatile 7, 2, 113, TRUE
	return

RedDoor2F_Slide2:
	setmetatile 5, 0, 114, TRUE
	setmetatile 6, 0, 115, TRUE
	setmetatile 7, 0, 55, TRUE
	setmetatile 8, 0, 56, TRUE
	setmetatile 5, 1, 116, TRUE
	setmetatile 6, 1, 64, TRUE
	setmetatile 7, 1, 65, TRUE
	setmetatile 8, 1, 66, TRUE
	setmetatile 5, 2, 117, TRUE
	setmetatile 6, 2, 75, TRUE
	setmetatile 7, 2, 76, TRUE
	setmetatile 8, 2, 77, TRUE
	return

RedDoor2F_Slide3:
	setmetatile 5, 0, 118, TRUE
	setmetatile 6, 0, 119, TRUE
	setmetatile 7, 0, 120, TRUE
	setmetatile 8, 0, 104, TRUE
	setmetatile 5, 1, 121, TRUE
	setmetatile 6, 1, 122, TRUE
	setmetatile 7, 1, 107, TRUE
	setmetatile 8, 1, 108, TRUE
	setmetatile 5, 2, 123, TRUE
	setmetatile 6, 2, 111, TRUE
	setmetatile 7, 2, 112, TRUE
	setmetatile 8, 2, 113, TRUE
	return

RedDoor2F_SetOpen:
	setmetatile 4, 0, 101, TRUE
	setmetatile 5, 0, 118, TRUE
	setmetatile 6, 0, 124, TRUE
	setmetatile 7, 0, 125, TRUE
	setmetatile 8, 0, 126, TRUE
	setmetatile 9, 0, 127, TRUE
	setmetatile 4, 1, 105, TRUE
	setmetatile 5, 1, 135, FALSE
	setmetatile 6, 1, 136, FALSE
	setmetatile 7, 1, 129, TRUE
	setmetatile 8, 1, 130, TRUE
	setmetatile 9, 1, 131, TRUE
	setmetatile 2, 2, 109, FALSE
	setmetatile 4, 2, 110, TRUE
	setmetatile 5, 2, 123, FALSE
	setmetatile 6, 2, 123, FALSE
	setmetatile 7, 2, 132, TRUE
	setmetatile 8, 2, 133, TRUE
	setmetatile 9, 2, 134, TRUE
	return
