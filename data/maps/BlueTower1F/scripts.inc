BlueTower1F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BT1_OnTransition
	.byte 0

BT1_OnTransition:
	call BlueWorld_Flags
	end

BT1_Medium::
	msgbox BT1_Medium_Text, MSGBOX_NPC
	end

BT1_Medium_Text:
	.string "Welcome to the TOWER. Please be quiet.\n"
	.string "That goes for your jacket, too.\p"
	.string "The stairs are over there on the right.\n"
	.string "Mind the GHOST on the third floor.$"

BT1_Lady::
	msgbox BT1_Lady_Text, MSGBOX_NPC
	end

BT1_Lady_Text:
	.string "My GROWLITHE rests here. He was the\n"
	.string "light one with the dark stripes.\p"
	.string "You say he must have been orange?\n"
	.string "…Orange. It sounds warm. Thank you.$"

BT1_Boy::
	msgbox BT1_Boy_Text, MSGBOX_NPC
	end

BT1_Boy_Text:
	.string "I came to look brave. I have looked\n"
	.string "brave for two hours now. My legs hurt.$"

