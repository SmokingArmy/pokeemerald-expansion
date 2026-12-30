DrescoCity_MapScripts::
	.byte 0

DrescoCity_RoadClosed::
	lockall
	msgbox DrescoCity_Text_RoadClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, DrescoCity_Movement_StepBack
	waitmovement 0
	releaseall
	end
DrescoCity_Movement_StepBack:
	walk_left
	step_end
DrescoCity_Text_RoadClosed:
	.string "The road is closed for repairs.\n"
	.string "ROUTE 102 is through the GATE.$"
DrescoCity_Npc0::
	msgbox DrescoCity_TextNpc0, MSGBOX_NPC
	end
DrescoCity_TextNpc0:
	.string "You lost? Everybody gets lost their\n"
	.string "first day in DRESCO.$"
DrescoCity_Npc1::
	msgbox DrescoCity_TextNpc1, MSGBOX_NPC
	end
DrescoCity_TextNpc1:
	.string "They say this city never sleeps.\n"
	.string "My upstairs neighbor sure does not!$"
DrescoCity_Npc2::
	msgbox DrescoCity_TextNpc2, MSGBOX_NPC
	end
DrescoCity_TextNpc2:
	.string "Next bucket wins! You want in?$"
DrescoCity_Npc3::
	msgbox DrescoCity_TextNpc3, MSGBOX_NPC
	end
DrescoCity_TextNpc3:
	.string "He says “next bucket wins” every\n"
	.string "single time.$"
DrescoCity_Npc4::
	msgbox DrescoCity_TextNpc4, MSGBOX_NPC
	end
DrescoCity_TextNpc4:
	.string "Nobody has opened that red door in\n"
	.string "years. So why is a light on upstairs?$"
DrescoCity_Npc5::
	msgbox DrescoCity_TextNpc5, MSGBOX_NPC
	end
DrescoCity_TextNpc5:
	.string "The GYM is always packed on\n"
	.string "weekends.$"
DrescoCity_Npc6::
	msgbox DrescoCity_TextNpc6, MSGBOX_NPC
	end
DrescoCity_TextNpc6:
	.string "Best sandwich on the block, right\n"
	.string "behind me. Trust me.$"
DrescoCity_Npc7::
	msgbox DrescoCity_TextNpc7, MSGBOX_NPC
	end
DrescoCity_TextNpc7:
	.string "You can catch more than old boots\n"
	.string "out here. Sometimes.$"
DrescoCity_Npc8::
	msgbox DrescoCity_TextNpc8, MSGBOX_NPC
	end
DrescoCity_TextNpc8:
	.string "I walk to the water every evening.\n"
	.string "It clears my head.$"
DrescoCity_Npc9::
	msgbox DrescoCity_TextNpc9, MSGBOX_NPC
	end
DrescoCity_TextNpc9:
	.string "Watch the cars! They never stop for\n"
	.string "anybody.$"

DrescoCity_GymClosed::
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 0, DrescoCity_GymStillClosed
	lockall
	warp MAP_DRESCO_CITY_GYM, 8, 15
	waitstate
	releaseall
	end
DrescoCity_GymStillClosed:
	msgbox DrescoCity_TextGymClosed, MSGBOX_SIGN
	end
DrescoCity_TextGymClosed:
	.string "DRESCO CITY GYM\n"
	.string "Closed until further notice.$"
