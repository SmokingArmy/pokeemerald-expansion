Willowmere_Cabin_MapScripts::
	.byte 0

WillowCabin_Baker::
	lock
	faceplayer
	goto_if_set FLAG_WILLOWMERE_BREAD, WillowCabin_BakerAfter
	msgbox WillowCabin_Baker_Text, MSGBOX_DEFAULT
	giveitem ITEM_LUMIOSE_GALETTE, 3
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_WILLOWMERE_BREAD
WillowCabin_BakerAfter:
	msgbox WillowCabin_Baker_After, MSGBOX_DEFAULT
	release
	end

WillowCabin_Baker_Text:
	.string "You came at the right time. These are\n"
	.string "still warm!$"

WillowCabin_Baker_After:
	.string "Flour from the mill, butter from the\n"
	.string "farm. I only stand in the middle.$"

WillowCabin_Kid::
	msgbox WillowCabin_Kid_Text, MSGBOX_NPC
	end

WillowCabin_Kid_Text:
	.string "I am the taster. It is a very serious\n"
	.string "job.$"

