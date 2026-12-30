Meridian_Mart_MapScripts::
	.byte 0

MeriMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart MeriMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
MeriMart_Items:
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

MeriMart_Lady::
	msgbox MeriMart_Lady_Text, MSGBOX_NPC
	end

MeriMart_Lady_Text:
	.string "ULTRA BALLS, finally! In EMBERLINE\n"
	.string "they keep melting the good ones.$"

MeriMart_Old::
	msgbox MeriMart_Old_Text, MSGBOX_NPC
	end

MeriMart_Old_Text:
	.string "I come here for the bread. They do\n"
	.string "not sell bread. I keep hoping.$"

