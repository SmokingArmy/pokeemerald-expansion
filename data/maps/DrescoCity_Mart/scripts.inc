DrescoCity_Mart_MapScripts::
	.byte 0

DrescoMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	goto_if_set FLAG_BADGE01_GET, DrescoMart_Big
	pokemart DrescoMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end
DrescoMart_Big:
	pokemart DrescoMart_ItemsBadge
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
DrescoMart_Items:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

	.align 2
DrescoMart_ItemsBadge:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_QUICK_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REVIVE
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

DrescoMart_Woman::
	msgbox DrescoMart_Woman_Text, MSGBOX_NPC
	end

DrescoMart_Woman_Text:
	.string "City prices! …Oh. It is the same as\n"
	.string "everywhere. Never mind.$"

DrescoMart_Boy::
	msgbox DrescoMart_Boy_Text, MSGBOX_NPC
	end

DrescoMart_Boy_Text:
	.string "After you beat the GYM they sell more\n"
	.string "things. My brother told me.$"

