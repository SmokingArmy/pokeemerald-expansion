SilverCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SCen_OnTransition
	.byte 0

SCen_OnTransition:
	setrespawn HEAL_LOCATION_SILVER_LAKE
	goto_if_ge VAR_SILVER_STATE, 6, SCen_Sunny
	end
SCen_Sunny:
	savebgm MUS_SILVER_SUN
	end

SCen_Counter::
	lockall
	goto SCen_Heal
SCen_Nurse::
	lock
	faceplayer
SCen_Heal:
	msgbox SCen_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SCen_No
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
	msgbox SCen_1, MSGBOX_DEFAULT
	releaseall
	end
SCen_No:
	msgbox SCen_2, MSGBOX_DEFAULT
	releaseall
	end

SCen_0:
	.string "Welcome to our POKéMON CENTER! Oh, you\n"
	.string "are dripping. And so… detailed.\p"
	.string "Shall I take care of your POKéMON?$"

SCen_1:
	.string "All healthy! I counted their colors. I\n"
	.string "stopped at fifteen.$"

SCen_2:
	.string "We hope to see you again! Dry, maybe.$"

SCen_Girl::
	lock
	faceplayer
	goto_if_ge VAR_SILVER_STATE, 6, SCen_Girl_Later
	msgbox SCen_Girl_1, MSGBOX_DEFAULT
	release
	end
SCen_Girl_Later:
	msgbox SCen_Girl_2, MSGBOX_DEFAULT
	release
	end

SCen_Girl_1:
	.string "My MAREEP does not sleep since the\n"
	.string "humming started. Neither do I.$"

SCen_Girl_2:
	.string "MAREEP sleeps! It has been sleeping for\n"
	.string "an hour. I am so jealous.$"

