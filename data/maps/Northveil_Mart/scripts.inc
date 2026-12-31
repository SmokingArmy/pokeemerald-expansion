Northveil_Mart_MapScripts::
	.byte 0

NorthMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart NorthMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
NorthMart_Items:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_DUSK_BALL
	.2byte ITEM_TIMER_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_X_SP_DEF
	pokemartlistend

NorthMart_Lady::
	msgbox NorthMart_Lady_Text, MSGBOX_NPC
	end

NorthMart_Lady_Text:
	.string "Ice cream is half price! It is always\n"
	.string "half price. Nobody wants it.$"

NorthMart_Old::
	msgbox NorthMart_Old_Text, MSGBOX_NPC
	end

NorthMart_Old_Text:
	.string "I need one glove. The left one. The\n"
	.string "right one is on a snowman.$"

