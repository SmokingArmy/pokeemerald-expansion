BlueCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BCen_OnTransition
	.byte 0

BCen_OnTransition:
	setrespawn HEAL_LOCATION_BLUE_TOWN
	call BlueWorld_Flags
	goto_if_ge VAR_BLUE_STATE, 6, BCen_InColor
	end
BCen_InColor:
	setmaplayoutindex LAYOUT_BLUE_CENTER_COLOR
	savebgm MUS_BLUE_COLOR
	end

BCen_Counter::
	lockall
	goto BCen_Heal
BCen_Nurse::
	lock
	faceplayer
BCen_Heal:
	msgbox BCen_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BCen_No
	closemessage
	playse SE_CLICK
	delay 16
	playse SE_CLICK
	delay 16
	playse SE_CLICK
	delay 20
	special HealPlayerParty
	playfanfare MUS_HEAL
	waitfanfare
	msgbox BCen_1, MSGBOX_DEFAULT
	releaseall
	end
BCen_No:
	msgbox BCen_2, MSGBOX_DEFAULT
	releaseall
	end

BCen_0:
	.string "Welcome to our POKéMON CENTER! We heal\n"
	.string "POKéMON back to perfect… oh.\p"
	.string "Oh my. Yours are glitches too. Well, a\n"
	.string "patient is a patient. May I?$"

BCen_1:
	.string "Beep, beep, beep! All better.\n"
	.string "I did not know how to fix the colors.\l"
	.string "I left them in.$"

BCen_2:
	.string "Come back any time, dear. Try not to\n"
	.string "flicker.$"

BCen_Boy::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 6, BCen_Boy_Later
	msgbox BCen_Boy_1, MSGBOX_DEFAULT
	release
	end
BCen_Boy_Later:
	msgbox BCen_Boy_2, MSGBOX_DEFAULT
	release
	end

BCen_Boy_1:
	.string "I link my game with my friend by a\n"
	.string "cable. It is almost two feet long!\p"
	.string "What do you mean, “no cable”?$"

BCen_Boy_2:
	.string "My cable is PURPLE. I have to tell\n"
	.string "everybody.$"

BCen_Man::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 6, BCen_Man_Later
	msgbox BCen_Man_1, MSGBOX_DEFAULT
	release
	end
BCen_Man_Later:
	msgbox BCen_Man_2, MSGBOX_DEFAULT
	release
	end

BCen_Man_1:
	.string "They say batteries hold the world\n"
	.string "together. When it gets dim, save\l"
	.string "quickly.$"

BCen_Man_2:
	.string "It is so bright now! How long will the\n"
	.string "batteries last?$"

