Crownreach_Mart_MapScripts::
	.byte 0

CrownMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart CrownMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
CrownMart_Items:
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

CrownMart_Lady::
	msgbox CrownMart_Lady_Text, MSGBOX_NPC
	end

CrownMart_Lady_Text:
	.string "This was a temple once. We kept the\n"
	.string "roof and the quiet. Well, the roof.$"

CrownMart_Old::
	msgbox CrownMart_Old_Text, MSGBOX_NPC
	end

CrownMart_Old_Text:
	.string "Stock up before the LEAGUE! Four great\n"
	.string "trainers in a row, and no shop between\l"
	.string "them.$"

