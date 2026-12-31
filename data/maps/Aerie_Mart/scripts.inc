Aerie_Mart_MapScripts::
	.byte 0

AerieMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart AerieMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
AerieMart_Items:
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

AerieMart_Lady::
	msgbox AerieMart_Lady_Text, MSGBOX_NPC
	end

AerieMart_Lady_Text:
	.string "Everything comes up in a basket on a\n"
	.string "rope. Eggs cost extra.$"

AerieMart_Old::
	msgbox AerieMart_Old_Text, MSGBOX_NPC
	end

AerieMart_Old_Text:
	.string "I came for a hat. I have bought eleven\n"
	.string "hats here. The valley must look lovely.$"

