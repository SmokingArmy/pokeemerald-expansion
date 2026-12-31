Northveil_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, North_OnTransition
	.byte 0

North_OnTransition:
	call_if_eq VAR_FROST_STATE, 1, North_FirstTime
	end
North_FirstTime:
	setvar VAR_FROST_STATE, 2
	return

North_ToPass::
	lockall
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_FROSTLINE_PASS, 28, 6
	waitstate
	releaseall
	end

North_Light1::
	lockall
	delay 20
	msgbox North_Light1_0, MSGBOX_DEFAULT
	closemessage
	playse SE_M_BUBBLE
	setvar VAR_FROST_STATE, 3
	delay 70
	msgbox North_Light1_1, MSGBOX_DEFAULT
	releaseall
	end

North_Light2::
	lockall
	delay 20
	msgbox North_Light2_0, MSGBOX_DEFAULT
	closemessage
	playse SE_M_BUBBLE
	setvar VAR_FROST_STATE, 4
	delay 70
	msgbox North_Light2_1, MSGBOX_DEFAULT
	releaseall
	end

North_Light3::
	lockall
	hidefollower
	delay 20
	msgbox North_Light3_0, MSGBOX_DEFAULT
	closemessage
	playse SE_M_ICY_WIND
	setvar VAR_FROST_STATE, 5
	delay 80
	msgbox North_Light3_1, MSGBOX_DEFAULT
	closemessage
	delay 20
	call Nexus_Ring
	msgbox North_Light3_2, MSGBOX_DEFAULT
	playse SE_M_THUNDER_WAVE
	delay 40
	msgbox North_Voice_0, MSGBOX_DEFAULT
	msgbox North_Voice_1, MSGBOX_DEFAULT
	msgbox North_Voice_2, MSGBOX_DEFAULT
	playse SE_PC_OFF
	delay 60
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox North_Prof_0, MSGBOX_DEFAULT
	msgbox North_Prof_1, MSGBOX_DEFAULT
	msgbox North_Prof_2, MSGBOX_DEFAULT
	setflag FLAG_MISSION_FROST_DONE
	call Nexus_HangUp
	releaseall
	end

North_Light1_0:
	.string "The wind has swept the ice clean here.\n"
	.string "It is as clear as a window.\p"
	.string "Something blue shines below. It looks\n"
	.string "like it is looking at you.$"

North_Light1_1:
	.string "It swims away under the ice!$"

North_Light2_0:
	.string "There it is again. It goes round in a\n"
	.string "circle. Twice. Like a dog that wants\l"
	.string "you to come along.$"

North_Light2_1:
	.string "Off it goes!$"

North_Light3_0:
	.string "The light stands still. It has been\n"
	.string "waiting for you.$"

North_Light3_1:
	.string "Now you see it. A ring. It lies on the\n"
	.string "bottom of the lake, as big as a house,\l"
	.string "and it is not broken.\p"
	.string "The blue light sinks into it, and the\n"
	.string "ring begins to hum.$"

North_Light3_2:
	.string "NEXUS: RING 0. NOT ON ANY LIST.\p"
	.string "NEXUS: INCOMING CALL. SENDER: NOT ON\n"
	.string "ANY LIST.$"

North_Voice_0:
	.string "???: So somebody looked down at last.\p"
	.string "???: They always look up, you know. At\n"
	.string "the stars. So I put it under a lake.$"

North_Voice_1:
	.string "???: You are the child with the four-\n"
	.string "legged one. No, do not say anything.\l"
	.string "I can hear it breathe.$"

North_Voice_2:
	.string "???: Take good care of it for me.$"

North_Prof_0:
	.string "{PLAYER}. I heard that. Do not answer\n"
	.string "it. Do not touch the ring.$"

North_Prof_1:
	.string "I know that voice. I had hoped I never\n"
	.string "would again.$"

North_Prof_2:
	.string "Come to HQ, as soon as you can. And\n"
	.string "{PLAYER}? Keep your partner close.$"

North_Ship::
	lockall
	msgbox North_Ship_0, MSGBOX_DEFAULT
	releaseall
	end

North_Fisher::
	lock
	faceplayer
	goto_if_ge VAR_FROST_STATE, 5, North_FisherAfter
	msgbox North_Fisher_0, MSGBOX_DEFAULT
	release
	end
North_FisherAfter:
	goto_if_set FLAG_FROST_FISHER, North_FisherEnd
	msgbox North_Fisher_1, MSGBOX_DEFAULT
	giveitem ITEM_DEEP_SEA_SCALE
	goto_if_eq VAR_RESULT, FALSE, North_FisherEnd
	setflag FLAG_FROST_FISHER
North_FisherEnd:
	msgbox North_Fisher_2, MSGBOX_DEFAULT
	release
	end

North_Ship_0:
	.string "A black ship, frozen into the lake. The\n"
	.string "door is iced shut. Someone scratched\l"
	.string "the name off the bow.\p"
	.string "There are boot prints in the snow on\n"
	.string "deck. They only go one way: down.$"

North_Fisher_0:
	.string "Nothing bites since that light came.\n"
	.string "It swims in circles and laughs at me.\p"
	.string "On the ice you slide until something\n"
	.string "stops you. The swept spots are good to\l"
	.string "stand on.$"

North_Fisher_1:
	.string "It has settled down, and look! They are\n"
	.string "biting again! Here, this was on the\l"
	.string "hook this morning.$"

North_Fisher_2:
	.string "Quiet now. Fish have ears, you know.$"

North_Boy::
	msgbox North_Boy_0, MSGBOX_NPC
	end

North_Boy_0:
	.string "I am building the biggest snowman in\n"
	.string "the world! So far I have one foot.$"

North_Woman::
	msgbox North_Woman_0, MSGBOX_NPC
	end

North_Woman_0:
	.string "The path to your own door, every single\n"
	.string "morning. I have arms like a MACHOKE.$"

North_Old::
	msgbox North_Old_0, MSGBOX_NPC
	end

North_Old_0:
	.string "That ship? One night in March the ice\n"
	.string "cracked like thunder. In the morning,\l"
	.string "there it was. In a lake! No river!\p"
	.string "And the snow has not stopped since.$"

North_Shovel::
	msgbox North_Shovel_0, MSGBOX_NPC
	end

North_Shovel_0:
	.string "I shovel from this end to that end. And\n"
	.string "I turn around. That is the whole job.$"

North_Spheal::
	lock
	faceplayer
	playmoncry SPECIES_SPHEAL, CRY_MODE_NORMAL
	msgbox North_Spheal_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

North_Spheal_0:
	.string "SPHEAL claps and rolls away. It comes\n"
	.string "back for the applause.$"

North_Eiscue::
	lock
	faceplayer
	playmoncry SPECIES_EISCUE, CRY_MODE_NORMAL
	msgbox North_Eiscue_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

North_Eiscue_0:
	.string "Is there a face under there? There is!$"

North_Glaceon::
	lock
	faceplayer
	playmoncry SPECIES_GLACEON, CRY_MODE_NORMAL
	msgbox North_Glaceon_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

North_Glaceon_0:
	.string "GLACEON leaves no footprints at all.$"

North_Sign::
	msgbox North_Sign_0, MSGBOX_SIGN
	end

North_Sign_0:
	.string "NORTHVEIL\n"
	.string "“Where the snow comes to rest.”$"

North_West::
	lockall
	goto_if_lt VAR_FROST_STATE, 7, North_WestShut
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_SUMMIT_ROAD, 24, 85
	waitstate
	releaseall
	end
North_WestShut:
	msgbox North_WestShut_0, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, North_StepEast
	waitmovement 0
	releaseall
	end
North_StepEast:
	walk_right
	step_end

North_WestShut_0:
	.string "The rest of the bridge is one long\n"
	.string "icicle. Nobody gets across here until\l"
	.string "it is warmer.$"

