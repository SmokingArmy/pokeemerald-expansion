Emberline_Mart_MapScripts::
	.byte 0

EmberMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart EmberMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
EmberMart_Items:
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

EmberMart_Camper::
	msgbox EmberMart_Camper_Text, MSGBOX_NPC
	end

EmberMart_Camper_Text:
	.string "Everything here is a bit warm. Even\n"
	.string "the ice cream. Mostly the ice cream.$"

EmberMart_Old::
	msgbox EmberMart_Old_Text, MSGBOX_NPC
	end

EmberMart_Old_Text:
	.string "BURN HEAL is the best seller. Guess\n"
	.string "why!$"

