Tidehaven_Mart_MapScripts::
	.byte 0

TideMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart TideMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
TideMart_Items:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

TideMart_Fisher::
	msgbox TideMart_Fisher_Text, MSGBOX_NPC
	end

TideMart_Fisher_Text:
	.string "NET BALLS are great for WATER\n"
	.string "and BUG types. Trust a fisherman.$"

TideMart_Girl::
	msgbox TideMart_Girl_Text, MSGBOX_NPC
	end

TideMart_Girl_Text:
	.string "Mom sent me for salt.\n"
	.string "We live next to the SEA!$"

