KantoSilph_11F_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, KS11_OnLoad
	map_script MAP_SCRIPT_ON_TRANSITION, KS11_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, KS11_OnFrame
	.byte 0

KS11_OnTransition:
	setflag FLAG_HIDE_KANTO_RED_LATE
	goto_if_ne VAR_KANTO_STATE, 8, KS11_NoRed
	clearflag FLAG_HIDE_KANTO_RED_LATE
KS11_NoRed:
	end

KS11_OnLoad:
	call_if_unset FLAG_KANTO_11F_DOOR, KS_Close11FDoor
	end

KS11_Door::
	lockall
	goto_if_set FLAG_KANTO_11F_DOOR, KS_DoorEnd
	goto_if_unset FLAG_KANTO_CARD_KEY, KS_NeedKey
	msgbox KS_KeyText, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_KANTO_11F_DOOR
	playse SE_UNLOCK
	call KS_Open11FDoor
	special DrawWholeMapView
	waitse
	releaseall
	end

KS11_Trigger0::
	lockall
	setvar VAR_TEMP_1, 0
	goto KS11_Fight
KS11_Trigger1::
	lockall
	setvar VAR_TEMP_1, 1
KS11_Fight:
	playse SE_PIN
	applymovement LOCALID_KS11_GIOVANNI, KS11_BossTurns
	waitmovement LOCALID_KS11_GIOVANNI
	msgbox KS11_0, MSGBOX_DEFAULT
	msgbox KS11_1, MSGBOX_DEFAULT
	closemessage
	call_if_eq VAR_TEMP_1, 0, KS11_Come0
	call_if_eq VAR_TEMP_1, 1, KS11_Come1
	msgbox KS11_2, MSGBOX_DEFAULT
	closemessage
	setvar VAR_LAST_TALKED, LOCALID_KS11_GIOVANNI
	trainerbattle_no_intro TRAINER_KANTO_GIOVANNI, KS11_3
	msgbox KS11_4, MSGBOX_DEFAULT
	msgbox KS11_5, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	setvar VAR_KANTO_STATE, 4
	removeobject LOCALID_KS11_GIOVANNI
	setflag FLAG_HIDE_KANTO_ROCKETS
	setflag FLAG_HIDE_KANTO_GUARD
	setflag FLAG_HIDE_KANTO_RED
	delay 40
	fadescreen FADE_FROM_BLACK
	msgbox KS11_6, MSGBOX_DEFAULT
	releaseall
	end

KS11_Come0:
	applymovement LOCALID_KS11_GIOVANNI, KS11_BossDown4
	waitmovement LOCALID_KS11_GIOVANNI
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	applymovement LOCALID_KS11_GIOVANNI, Common_Movement_FaceLeft
	waitmovement LOCALID_KS11_GIOVANNI
	return
KS11_Come1:
	applymovement LOCALID_KS11_GIOVANNI, KS11_BossDown3
	waitmovement LOCALID_KS11_GIOVANNI
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement LOCALID_PLAYER
	return
KS11_BossTurns:
	face_down
	delay_16
	step_end
KS11_BossDown4:
	walk_down
KS11_BossDown3:
	walk_down
	walk_down
	walk_down
	step_end

KS11_Boss::
	end

KS11_President::
	lock
	faceplayer
	goto_if_lt VAR_KANTO_STATE, 4, KS11_PresAfraid
	goto_if_set FLAG_KANTO_MASTER_BALL, KS11_PresHome
	msgbox KS11_7, MSGBOX_DEFAULT
	msgbox KS11_8, MSGBOX_DEFAULT
	giveitem ITEM_MASTER_BALL
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_KANTO_MASTER_BALL
	msgbox KS11_9, MSGBOX_DEFAULT
KS11_PresHome:
	msgbox KS11_10, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KS11_NotYet
	closemessage
	lockall
	setvar VAR_KANTO_STATE, 8
	warp MAP_KANTO_SILPH_11F, 7, 14
	waitstate
	releaseall
	end

KS11_OnFrame:
	map_script_2 VAR_KANTO_STATE, 8, KS11_Home
	.2byte 0

KS11_Home:
	lockall
	setvar VAR_KANTO_STATE, 4
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement LOCALID_PLAYER
	delay 20
	fadeoutbgm 2
	playse SE_PC_LOGIN
	playbgm MUS_SEALED_CHAMBER, FALSE
	delay 40
	msgbox KS11_11, MSGBOX_DEFAULT
	closemessage
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 16
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	playse SE_M_THUNDERBOLT2
	special PortalFlash
	setvar VAR_0x8004, 11
	setvar VAR_0x8005, 14
	setvar VAR_0x8006, 0
	special RiftOpen
	playse SE_WARP_IN
	delay 60
	msgbox KS11_12, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, KS11_Wait
	waitmovement LOCALID_PLAYER
	delay 20
	msgbox KS11_13, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement LOCALID_PLAYER
	delay 20
	playse SE_M_HYPER_BEAM2
	special RiftPull
	playse SE_WARP_OUT
	setvar VAR_KANTO_STATE, 5
	fadescreen FADE_TO_WHITE
	delay 30
	warpsilent MAP_NEBULANE_BASE_HQ, 21, 7
	waitstate
	releaseall
	end
KS11_NotYet:
	msgbox KS11_14, MSGBOX_DEFAULT
	release
	end
KS11_PresAfraid:
	msgbox KS11_15, MSGBOX_DEFAULT
	release
	end
KS11_Wait:
	face_left
	step_end

KS11_0:
	.string "So you are the one who made my people\n"
	.string "count POKéMON.$"

KS11_1:
	.string "I am GIOVANNI. TEAM ROCKET is mine.\n"
	.string "Soon SILPH CO. will be as well.\p"
	.string "But you are not from SAFFRON. You are\n"
	.string "not even from this WORLD, are you?$"

KS11_2:
	.string "A man told me about doors like yours.\n"
	.string "He gave no name, and he cast a cold\l"
	.string "kind of shadow.\p"
	.string "I did not believe him. Now I do. That\n"
	.string "device will look good on my arm!$"

KS11_3:
	.string "What? Beaten by a child from nowhere?$"

KS11_4:
	.string "GIOVANNI: Hm. If every world has one\n"
	.string "like you, I do not want the others.\p"
	.string "One is quite enough trouble.$"

KS11_5:
	.string "GIOVANNI: TEAM ROCKET! We are leaving!\p"
	.string "And you. The man without a name asked\n"
	.string "me where the oldest doors are.\l"
	.string "Think about who else wants to know.$"

KS11_6:
	.string "The black uniforms are gone from every\n"
	.string "floor.$"

KS11_7:
	.string "PRESIDENT: You saved us all! And I do\n"
	.string "not even know where to send the thank\l"
	.string "you card.\p"
	.string "Another universe? I run a company that\n"
	.string "sells balls with animals in them. I\l"
	.string "can believe anything.$"

KS11_8:
	.string "PRESIDENT: This is what he came for.\n"
	.string "There is only this one. Take it far\l"
	.string "away from here, please. Very far.$"

KS11_9:
	.string "PRESIDENT: The MASTER BALL. It catches\n"
	.string "any wild POKéMON. It never fails.$"

KS11_10:
	.string "PRESIDENT: Your device needs power? It\n"
	.string "can have the whole building!\p"
	.string "Shall we send you home?$"

KS11_11:
	.string "NEXUS DEVICE: Charging. 20… 60…\n"
	.string "100 percent.\p"
	.string "Home universe found. Opening rift.$"

KS11_12:
	.string "PRESIDENT: Oh my. That is going to\n"
	.string "need a new carpet.$"

KS11_13:
	.string "The boy in the red cap stands in the\n"
	.string "door. He looks at the rift. He looks\l"
	.string "at you.\p"
	.string "…He tips his cap.$"

KS11_14:
	.string "PRESIDENT: Take your time. We are not\n"
	.string "going anywhere.$"

KS11_15:
	.string "PRESIDENT: H-help! This man wants the\n"
	.string "secret of our newest BALL!$"

KS11_Secretary::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KS11_Secretary_Later
	msgbox KS11_Secretary_1, MSGBOX_DEFAULT
	release
	end
KS11_Secretary_Later:
	msgbox KS11_Secretary_2, MSGBOX_DEFAULT
	release
	end

KS11_Secretary_1:
	.string "Please be careful! He is the head of\n"
	.string "all of them!$"

KS11_Secretary_2:
	.string "I have cancelled all his appointments.$"

KS11_Grunt::
	trainerbattle_single TRAINER_KANTO_ELEVEN, KS11_Grunt_In, KS11_Grunt_Out
	msgbox KS11_Grunt_After, MSGBOX_AUTOCLOSE
	end

KS11_Grunt_In:
	.string "This is the BOSS's own way up! Only he\n"
	.string "knows about the pad!\p"
	.string "And me. And everybody who guards it.\n"
	.string "And now you.$"

KS11_Grunt_Out:
	.string "The BOSS will not like this!$"

KS11_Grunt_After:
	.string "He is in the office. He is not in a\n"
	.string "good mood. He never is.$"

KS11_Item::
	finditem ITEM_PP_MAX
	end

KS11_Sign::
	msgbox KS11_Sign_Text, MSGBOX_SIGN
	end

KS11_Sign_Text:
	.string "SILPH CO. HEAD OFFICE\n"
	.string "11F$"

KS_Open11FDoor:
	setmetatile 5, 16, METATILE_SilphCo_Floor_ShadeFull, 0
	setmetatile 6, 16, METATILE_SilphCo_Floor, 0
	setmetatile 5, 17, METATILE_SilphCo_Floor_ShadeFull, 0
	setmetatile 6, 17, METATILE_SilphCo_Floor, 0
	setmetatile 6, 18, METATILE_SilphCo_Floor, 0
	return

KS_Close11FDoor:
	setmetatile 5, 16, METATILE_SilphCo_HorizontalBarrier_TopLeft, 1
	setmetatile 6, 16, METATILE_SilphCo_HorizontalBarrier_TopRight, 1
	setmetatile 5, 17, METATILE_SilphCo_HorizontalBarrier_BottomLeft, 1
	setmetatile 6, 17, METATILE_SilphCo_HorizontalBarrier_BottomRight, 1
	setmetatile 6, 18, METATILE_SilphCo_Floor_ShadeFull, 0
	return

