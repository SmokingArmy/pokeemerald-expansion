Tidehaven_House2_MapScripts::
	.byte 0

TideHouse2_Kid::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_CHESTO_BERRY_ROUTE_104, TideHouse2_KidAfter
	msgbox TideHouse2_Kid_Text, MSGBOX_DEFAULT
	giveitem ITEM_SHELL_BELL
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_RECEIVED_CHESTO_BERRY_ROUTE_104
TideHouse2_KidAfter:
	msgbox TideHouse2_Kid_After, MSGBOX_DEFAULT
	release
	end

TideHouse2_Kid_Text:
	.string "I made this from shells!\n"
	.string "You can have it. I have eleven.$"

TideHouse2_Kid_After:
	.string "It goes ding when you battle!$"

TideHouse2_Dad::
	msgbox TideHouse2_Dad_Text, MSGBOX_NPC
	end

TideHouse2_Dad_Text:
	.string "She fills the house with shells.\n"
	.string "I step on one every night.$"

