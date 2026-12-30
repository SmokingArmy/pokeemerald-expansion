Willowmere_Mart_MapScripts::
	.byte 0

WillowMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart WillowMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
WillowMart_Items:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_NEST_BALL
	.2byte ITEM_QUICK_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

WillowMart_Camper::
	msgbox WillowMart_Camper_Text, MSGBOX_NPC
	end

WillowMart_Camper_Text:
	.string "NEST BALLS work best on young wild\n"
	.string "POKéMON. Do not wait too long!$"

WillowMart_Old::
	msgbox WillowMart_Old_Text, MSGBOX_NPC
	end

WillowMart_Old_Text:
	.string "They sell carrots in little bags now.\n"
	.string "I grow them, and I buy them back.$"

