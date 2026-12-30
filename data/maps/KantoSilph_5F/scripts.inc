KantoSilph_5F_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KS5_OnLoad
	.byte 0

KS5_OnLoad:
	call_if_unset FLAG_KANTO_5F_DOOR_1, KS_Close5FDoor1
	call_if_unset FLAG_KANTO_5F_DOOR_2, KS_Close5FDoor2
	call_if_unset FLAG_KANTO_5F_DOOR_3, KS_Close5FDoor3
	end

KS_DoorEnd:
	releaseall
	end
KS_NeedKey:
	msgbox KS_NeedText, MSGBOX_DEFAULT
	releaseall
	end

KS_NeedText:
	.string "The door is shut. It wants to see a\n"
	.string "CARD KEY.$"

KS_KeyText:
	.string "The CARD KEY opened the door!$"

KS5_Door1::
	lockall
	goto_if_set FLAG_KANTO_5F_DOOR_1, KS_DoorEnd
	goto_if_unset FLAG_KANTO_CARD_KEY, KS_NeedKey
	msgbox KS_KeyText, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_KANTO_5F_DOOR_1
	playse SE_UNLOCK
	call KS_Open5FDoor1
	special DrawWholeMapView
	waitse
	releaseall
	end

KS5_Door2::
	lockall
	goto_if_set FLAG_KANTO_5F_DOOR_2, KS_DoorEnd
	goto_if_unset FLAG_KANTO_CARD_KEY, KS_NeedKey
	msgbox KS_KeyText, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_KANTO_5F_DOOR_2
	playse SE_UNLOCK
	call KS_Open5FDoor2
	special DrawWholeMapView
	waitse
	releaseall
	end

KS5_Door3::
	lockall
	goto_if_set FLAG_KANTO_5F_DOOR_3, KS_DoorEnd
	goto_if_unset FLAG_KANTO_CARD_KEY, KS_NeedKey
	msgbox KS_KeyText, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_KANTO_5F_DOOR_3
	playse SE_UNLOCK
	call KS_Open5FDoor3
	special DrawWholeMapView
	waitse
	releaseall
	end

KS5_Key::
	lock
	giveitem ITEM_CARD_KEY
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	closemessage
	setflag FLAG_KANTO_CARD_KEY
	setflag FLAG_HIDE_KANTO_CARD_KEY
	removeobject VAR_LAST_TALKED
	msgbox KS5_KeyText, MSGBOX_DEFAULT
	release
	end

KS5_KeyText:
	.string "It opens the doors in this building.\p"
	.string "A sticky note: “SERVICE PAD, 5F WEST.\n"
	.string "For the PRESIDENT only!”$"

KS5_Item1::
	finditem ITEM_UP_GRADE
	end

KS5_Item2::
	finditem ITEM_MAX_REVIVE
	end

KS5_GruntA::
	trainerbattle_single TRAINER_KANTO_FIVE_A, KS5_GruntA_In, KS5_GruntA_Out
	msgbox KS5_GruntA_After, MSGBOX_AUTOCLOSE
	end

KS5_GruntA_In:
	.string "Hey! No costumes on this floor!$"

KS5_GruntA_Out:
	.string "Beaten by a costume!$"

KS5_GruntA_After:
	.string "Someone dropped the CARD KEY down\n"
	.string "here. The BOSS is going to blow up.$"

KS5_Sci::
	trainerbattle_single TRAINER_KANTO_SCIENTIST, KS5_Sci_In, KS5_Sci_Out
	msgbox KS5_Sci_After, MSGBOX_AUTOCLOSE
	end

KS5_Sci_In:
	.string "TEAM ROCKET pays me double. And you\n"
	.string "look like an interesting sample!$"

KS5_Sci_Out:
	.string "Fascinating! Ouch! Fascinating!$"

KS5_Sci_After:
	.string "PORYGON was made in this building. By\n"
	.string "hand! Well, by mouse.$"

KS5_GruntB::
	trainerbattle_single TRAINER_KANTO_FIVE_B, KS5_GruntB_In, KS5_GruntB_Out
	msgbox KS5_GruntB_After, MSGBOX_AUTOCLOSE
	end

KS5_GruntB_In:
	.string "The rooms on this side are private.\n"
	.string "The BOSS uses the warp pad back there.\l"
	.string "And I just told you that.$"

KS5_GruntB_Out:
	.string "I talk too much!$"

KS5_GruntB_After:
	.string "The door behind me needs a CARD KEY.\n"
	.string "See? I did it again.$"

KS5_Worker::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KS5_Worker_Later
	msgbox KS5_Worker_1, MSGBOX_DEFAULT
	release
	end
KS5_Worker_Later:
	msgbox KS5_Worker_2, MSGBOX_DEFAULT
	release
	end

KS5_Worker_1:
	.string "They want our newest BALL. It catches\n"
	.string "anything. It never fails.\p"
	.string "The PRESIDENT would rather eat it.$"

KS5_Worker_2:
	.string "You did it! Your clothes make sense to\n"
	.string "me now. You are a superhero.$"

KS5_WorkerF::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KS5_WorkerF_Later
	msgbox KS5_WorkerF_1, MSGBOX_DEFAULT
	release
	end
KS5_WorkerF_Later:
	msgbox KS5_WorkerF_2, MSGBOX_DEFAULT
	release
	end

KS5_WorkerF_1:
	.string "The monitors all went purple an hour\n"
	.string "ago. Then you turned up.\p"
	.string "I am only saying what I saw.$"

KS5_WorkerF_2:
	.string "The purple light is back on the\n"
	.string "screens. Friend of yours?$"

KS5_Sign::
	msgbox KS5_Sign_Text, MSGBOX_SIGN
	end

KS5_Sign_Text:
	.string "SILPH CO. HEAD OFFICE\n"
	.string "5F$"

KS5_Report::
	msgbox KS5_Report_Text, MSGBOX_SIGN
	end

KS5_Report_Text:
	.string "POKéMON REPORT\n"
	.string "“PORYGON: feels no pain. Likes jokes.”$"

KS5_Report2::
	msgbox KS5_Report2_Text, MSGBOX_SIGN
	end

KS5_Report2_Text:
	.string "A strange report:\n"
	.string "“Energy from nowhere measured above\l"
	.string "the roof. Source: another place?”$"

KS_Open5FDoor1:
	setmetatile 7, 8, METATILE_SilphCo_Wall_LeftEdge, 1
	setmetatile 8, 8, METATILE_SilphCo_Wall_RightEdge, 1
	setmetatile 7, 9, METATILE_SilphCo_Floor_ShadeFull, 0
	setmetatile 8, 9, METATILE_SilphCo_Floor_ShadeFull, 0
	setmetatile 7, 10, METATILE_SilphCo_Floor_WallLeftCorner, 0
	setmetatile 8, 10, METATILE_SilphCo_Floor_WallRightCorner, 0
	return

KS_Close5FDoor1:
	setmetatile 7, 8, METATILE_SilphCo_VerticalBarrier_TopLeft, 1
	setmetatile 8, 8, METATILE_SilphCo_VerticalBarrier_TopRight, 1
	setmetatile 7, 9, METATILE_SilphCo_VerticalBarrier_MidLeft, 1
	setmetatile 8, 9, METATILE_SilphCo_VerticalBarrier_MidRight, 1
	setmetatile 7, 10, METATILE_SilphCo_VerticalBarrier_BottomLeft, 1
	setmetatile 8, 10, METATILE_SilphCo_VerticalBarrier_BottomRight, 1
	return

KS_Open5FDoor2:
	setmetatile 7, 17, METATILE_SilphCo_Wall_LeftEdge, 1
	setmetatile 8, 17, METATILE_SilphCo_Wall_RightEdge, 1
	setmetatile 7, 18, METATILE_SilphCo_Floor_ShadeFull, 0
	setmetatile 8, 18, METATILE_SilphCo_Floor_ShadeFull, 0
	setmetatile 7, 19, METATILE_SilphCo_Floor_WallLeftCorner, 0
	setmetatile 8, 19, METATILE_SilphCo_Floor_WallRightCorner, 0
	return

KS_Close5FDoor2:
	setmetatile 7, 17, METATILE_SilphCo_VerticalBarrier_TopLeft, 1
	setmetatile 8, 17, METATILE_SilphCo_VerticalBarrier_TopRight, 1
	setmetatile 7, 18, METATILE_SilphCo_VerticalBarrier_MidLeft, 1
	setmetatile 8, 18, METATILE_SilphCo_VerticalBarrier_MidRight, 1
	setmetatile 7, 19, METATILE_SilphCo_VerticalBarrier_BottomLeft, 1
	setmetatile 8, 19, METATILE_SilphCo_VerticalBarrier_BottomRight, 1
	return

KS_Open5FDoor3:
	setmetatile 18, 12, METATILE_SilphCo_Wall_LeftEdge, 1
	setmetatile 19, 12, METATILE_SilphCo_Wall_RightEdge, 1
	setmetatile 18, 13, METATILE_SilphCo_Floor_ShadeFull, 0
	setmetatile 19, 13, METATILE_SilphCo_Floor_ShadeFull, 0
	setmetatile 18, 14, METATILE_SilphCo_Floor_WallLeftCorner, 0
	setmetatile 19, 14, METATILE_SilphCo_Floor_WallRightCorner, 0
	return

KS_Close5FDoor3:
	setmetatile 18, 12, METATILE_SilphCo_VerticalBarrier_TopLeft, 1
	setmetatile 19, 12, METATILE_SilphCo_VerticalBarrier_TopRight, 1
	setmetatile 18, 13, METATILE_SilphCo_VerticalBarrier_MidLeft, 1
	setmetatile 19, 13, METATILE_SilphCo_VerticalBarrier_MidRight, 1
	setmetatile 18, 14, METATILE_SilphCo_VerticalBarrier_BottomLeft, 1
	setmetatile 19, 14, METATILE_SilphCo_VerticalBarrier_BottomRight, 1
	return

