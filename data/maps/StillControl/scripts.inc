StillControl_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Control_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Control_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Control_OnFrame
	.byte 0

Control_OnTransition:
	setflag FLAG_TEMP_11
	setflag FLAG_TEMP_12
	setflag FLAG_TEMP_13
	call_if_eq VAR_CROWN_STATE, 13, Control_ShowBoth
	call_if_eq VAR_CROWN_STATE, 14, Control_ShowBoth
	call_if_eq VAR_CROWN_STATE, 14, Control_HeStepsAside
	end
Control_ShowBoth:
	clearflag FLAG_TEMP_11
	clearflag FLAG_TEMP_13
	return
Control_HeStepsAside:
	setobjectxyperm LOCALID_SEVRIN, 6, 8
	return

Control_OnLoad:
	call_if_ge VAR_CROWN_STATE, 15, Control_AllOff
	end
Control_AllOff:
	call Control_Off0
	call Control_Off1
	call Control_Off2
	return
Control_Off0:
	setmetatile 3, 7, 0x64, FALSE
	setmetatile 3, 8, 0x65, TRUE
	return
Control_Off1:
	setmetatile 13, 7, 0x64, FALSE
	setmetatile 13, 8, 0x65, TRUE
	return
Control_Off2:
	setmetatile 8, 6, 0x64, FALSE
	setmetatile 8, 7, 0x65, TRUE
	return

Control_OnFrame:
	map_script_2 VAR_CROWN_STATE, 12, Control_Scene
	map_script_2 VAR_CROWN_STATE, 13, Control_Again
	.2byte 0

Control_Scene:
	lockall
	hidefollower
	callnative Script_PickLuminexForAwakening
	goto_if_eq VAR_RESULT, FALSE, Control_WithoutIt
	applymovement LOCALID_PLAYER, Control_Up4
	waitmovement 0
	delay 30
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox Control_0, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadeoutbgm 1
	delay 30
	playse SE_PC_OFF
	setvar VAR_0x8004, 0
	special SetWallScreen
	special PortalFlash
	playse SE_M_THUNDER_WAVE
	playbgm MUS_SEALED_CHAMBER, FALSE
	delay 30
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Control_CamUp
	waitmovement LOCALID_CAMERA
	setvar VAR_0x8004, 1
	special SetWallScreen
	playse SE_M_ICY_WIND
	delay 110
	mugshot MUGSHOT_STRANGER
	msgbox Control_1, MSGBOX_DEFAULT
	hidemugshot
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox Control_2, MSGBOX_DEFAULT
	hidemugshot
	mugshot MUGSHOT_STRANGER
	msgbox Control_3, MSGBOX_DEFAULT
	hidemugshot
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox Control_4, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setvar VAR_0x8004, 2
	special SetWallScreen
	playse SE_M_THUNDER_WAVE
	delay 60
	setvar VAR_0x8004, 3
	special SetWallScreen
	applymovement LOCALID_CAMERA, Control_CamDown
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	playse SE_WARP_IN
	special PortalFlash
	clearflag FLAG_TEMP_11
	addobject LOCALID_SEVRIN
	delay 60
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox Control_5, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_ANGRY
	msgbox Control_6, MSGBOX_DEFAULT
	hidemugshot
	msgbox Control_7, MSGBOX_DEFAULT
	closemessage
	playse SE_BALL_OPEN
	clearflag FLAG_TEMP_12
	addobject LOCALID_CONTROL_LUMINEX
	delay 30
	setvar VAR_0x8004, LOCALID_CONTROL_LUMINEX
	special Luminex_FieldOn
	playse SE_M_CHARGE
	delay 50
	playmoncry SPECIES_LUMINEX, CRY_MODE_ENCOUNTER
	waitmoncry
	setvar VAR_0x8004, 0
	special SetWallScreen
	special PortalFlash
	playse SE_M_EARTHQUAKE
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 24
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox Control_8, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox Control_9, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	delay 30
	playse SE_M_CHARGE
	special PortalFlash
	msgbox Control_10, MSGBOX_DEFAULT
	closemessage
	special Luminex_FieldOff
	setflag FLAG_TEMP_12
	removeobject LOCALID_CONTROL_LUMINEX
	setvar VAR_CROWN_STATE, 13
	call EventScript_OmnexionAwakening
	lockall
	clearflag FLAG_TEMP_13
	addobject LOCALID_CONTROL_OMNEXION
	playbgm MUS_SEALED_CHAMBER, FALSE
	delay 40
	playmoncry SPECIES_OMNEXION, CRY_MODE_ENCOUNTER
	waitmoncry
	msgbox Control_11, MSGBOX_DEFAULT
	closemessage
	playse SE_M_CHARGE
	delay 40
	playse SE_FAILURE
	delay 40
	msgbox Control_12, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox Control_13, MSGBOX_DEFAULT
	hidemugshot
	msgbox Control_14, MSGBOX_DEFAULT
	goto Control_Battle
Control_WithoutIt:
	msgbox Control_Without_0, MSGBOX_DEFAULT
	closemessage
	warp MAP_STILL_HOUSE, 16, 4
	waitstate
	releaseall
	end

Control_Again:
	lockall
	hidefollower
	applymovement LOCALID_PLAYER, Control_Up4
	waitmovement 0
	msgbox Control_Again_0, MSGBOX_DEFAULT
Control_Battle:
	closemessage
	trainerbattle_no_intro TRAINER_SEVRIN, Control_Lose
	setvar VAR_CROWN_STATE, 14
	setvar VAR_TEMP_1, 0
	applymovement LOCALID_SEVRIN, Control_Aside
	waitmovement 0
	msgbox Control_15, MSGBOX_DEFAULT
	closemessage
	playse SE_M_EARTHQUAKE
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 24
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox Control_16, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	releaseall
	end

Control_Up4:
	walk_up
	walk_up
	walk_up
	walk_up
	step_end
Control_CamUp:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end
Control_CamDown:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end
Control_Aside:
	walk_left
	walk_left
	face_down
	step_end

Control_Lever0::
	lockall
	goto_if_ne VAR_CROWN_STATE, 14, Control_LeverQuiet
	goto_if_gt VAR_TEMP_1, 0, Control_LeverQuiet
	goto_if_lt VAR_TEMP_1, 0, Control_LeverNot
	playse SE_CLICK
	call Control_Off0
	special DrawWholeMapView
	setvar VAR_TEMP_1, 1
	delay 24
	playse SE_NOTE_C
	delay 20
	msgbox Control_L0, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

Control_Lever1::
	lockall
	goto_if_ne VAR_CROWN_STATE, 14, Control_LeverQuiet
	goto_if_gt VAR_TEMP_1, 1, Control_LeverQuiet
	goto_if_lt VAR_TEMP_1, 1, Control_LeverNot
	playse SE_CLICK
	call Control_Off1
	special DrawWholeMapView
	setvar VAR_TEMP_1, 2
	delay 24
	playse SE_NOTE_E
	delay 20
	msgbox Control_L1, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

Control_Lever2::
	lockall
	goto_if_ne VAR_CROWN_STATE, 14, Control_LeverQuiet
	goto_if_gt VAR_TEMP_1, 2, Control_LeverQuiet
	goto_if_lt VAR_TEMP_1, 2, Control_LeverNot
	playse SE_CLICK
	call Control_Off2
	special DrawWholeMapView
	setvar VAR_TEMP_1, 3
	delay 24
	playse SE_NOTE_G
	delay 20
	goto Control_Done
	closemessage
	releaseall
	end

Control_LeverQuiet:
	msgbox Control_LQ, MSGBOX_DEFAULT
	releaseall
	end
Control_LeverNot:
	playse SE_FAILURE
	msgbox Control_LN, MSGBOX_DEFAULT
	releaseall
	end

Control_Done:
	playmoncry SPECIES_OMNEXION, CRY_MODE_ROAR_1
	special PortalFlash
	waitmoncry
	setvar VAR_0x8004, 0
	special SetWallScreen
	delay 20
	setvar VAR_0x8004, 3
	special SetWallScreen
	fadeoutbgm 4
	playse SE_PC_OFF
	delay 90
	msgbox Control_17, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_MIRROR_HOME, FALSE
	delay 40
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox Control_18, MSGBOX_DEFAULT
	hidemugshot
	msgbox Control_19, MSGBOX_DEFAULT
	closemessage
	delay 60
	playse SE_M_EARTHQUAKE
	setvar VAR_0x8004, 0
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 40
	setvar VAR_0x8007, 4
	special ShakeCamera
	waitstate
	msgbox Control_20, MSGBOX_DEFAULT
	closemessage
	setvar VAR_CROWN_STATE, 15
	setflag FLAG_MISSION_DARK_DONE
	setflag FLAG_STILL_POWER
	special HealPlayerParty
	fadescreen FADE_TO_WHITE
	warpsilent MAP_STILLWORLD, 8, 20
	waitstate
	releaseall
	end

Control_Sevrin::
	lock
	faceplayer
	msgbox Control_Sevrin_0, MSGBOX_DEFAULT
	release
	end

Control_Omnexion::
	lock
	faceplayer
	playmoncry SPECIES_OMNEXION, CRY_MODE_NORMAL
	msgbox Control_Omnexion_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Control_0:
	.string "I know this room. The light on the\n"
	.string "floor. The screen. I have stood here\l"
	.string "before.\p"
	.string "I DREAMED this.$"

Control_1:
	.string "So… You have come this far.\p"
	.string "Do you really believe you can save the\n"
	.string "MULTIVERSE?$"

Control_2:
	.string "I am not here to save everything. I am\n"
	.string "here to take my partner home.$"

Control_3:
	.string "There are worlds beyond your\n"
	.string "understanding. And still, you dare\l"
	.string "stand in my way?$"

Control_4:
	.string "Then come out of that screen and say it\n"
	.string "to my face!$"

Control_5:
	.string "So it was not only my dream. The ring\n"
	.string "reaches everywhere. Even into sleep.\p"
	.string "My name is SEVRIN. Nobody has said it\n"
	.string "out loud for a very long time.$"

Control_6:
	.string "You stopped a whole planet! You cut a\n"
	.string "garden out of my town!$"

Control_7:
	.string "SEVRIN: And your professor cut the sky\n"
	.string "into rooms, and locked every one.\p"
	.string "Do you know what a closed door sounds\n"
	.string "like, when your home is behind it? I\l"
	.string "have listened to it for twenty years.\p"
	.string "No more doors. Give me the light.$"

Control_8:
	.string "{PLAYER}! The anchors! TIDEHAVEN,\n"
	.string "EMBERLINE, all the lamps are going red!\p"
	.string "If that gate opens, it opens into\n"
	.string "EVERY town at once! Stop it!$"

Control_9:
	.string "LUMINEX! Look at me. Not at him. At\n"
	.string "me! I am right here!$"

Control_10:
	.string "LUMINEX is not looking at the machine.\n"
	.string "It is looking at you.\p"
	.string "And it is not afraid any more.$"

Control_11:
	.string "SEVRIN: At last… A path to any world I\n"
	.string "desire! OMNEXION! OPEN THEM ALL!$"

Control_12:
	.string "OMNEXION does not move.\p"
	.string "SEVRIN: Why does it not listen? It can\n"
	.string "go ANYWHERE! Why would it stay HERE?$"

Control_13:
	.string "Because nobody locked it in.$"

Control_14:
	.string "SEVRIN: … Then come. Let us see how\n"
	.string "far your hope will carry you.$"

Control_Again_0:
	.string "SEVRIN: You again. Most people only\n"
	.string "dream of this room once.$"

Control_Lose:
	.string "So quiet, all of a sudden…$"

Control_15:
	.string "SEVRIN: Twenty years. And it stands\n"
	.string "next to a child and is happy.\p"
	.string "It will not stop, you know. The machine\n"
	.string "does not need me any more.$"

Control_16:
	.string "{PLAYER}! Three levers! LEFT, then\n"
	.string "RIGHT, then the one in the MIDDLE!\p"
	.string "OMNEXION can hold the gate shut that\n"
	.string "long. I think. Hurry!$"

Control_L0:
	.string "One. The floor hums a little lower.$"

Control_L1:
	.string "Two. OMNEXION is trembling, but it\n"
	.string "holds. Now the one in the middle!$"

Control_LQ:
	.string "This lever has nothing more to do.$"

Control_LN:
	.string "NEXUS: NOT THIS ONE YET. LEFT, RIGHT,\n"
	.string "MIDDLE.$"

Control_17:
	.string "The screen goes dark. For the first\n"
	.string "time, it is really quiet in here.$"

Control_18:
	.string "You could open any door there is,\n"
	.string "OMNEXION. But you get to choose.\p"
	.string "And some of them we leave shut. Until\n"
	.string "somebody knocks.$"

Control_19:
	.string "SEVRIN sits down on the floor. He has\n"
	.string "taken his hat off.$"

Control_20:
	.string "The floor trembles. And then, very\n"
	.string "slowly, as if it had been asleep:\p"
	.string "STILLWORLD begins to turn.$"

Control_Sevrin_0:
	.string "SEVRIN: Left, right, middle. I built it\n"
	.string "so that it could be stopped. I never\l"
	.string "told anybody.$"

Control_Omnexion_0:
	.string "OMNEXION holds the gate shut with all\n"
	.string "it has.$"

Control_Without_0:
	.string "Something is missing. You cannot do\n"
	.string "this without LUMINEX.$"

