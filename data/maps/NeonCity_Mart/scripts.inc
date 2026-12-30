NeonCity_Mart_MapScripts::
	.byte 0

NeonMart_Clerk::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	goto_if_set FLAG_BADGE03_GET, NeonMart_Better
	pokemart NeonMart_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end
NeonMart_Better:
	pokemart NeonMart_ItemsBetter
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
NeonMart_Items:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_BURN_HEAL
	.2byte ITEM_ICE_HEAL
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

	.align 2
NeonMart_ItemsBetter:
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_SUPER_REPEL
	.2byte ITEM_ESCAPE_ROPE
	pokemartlistend

@ The counter by the glass tubes: things found between the worlds
NeonMart_Cosmic::
	lock
	faceplayer
	msgbox NeonMart_TextCosmic, MSGBOX_DEFAULT
	message gText_HowMayIServeYou
	waitmessage
	pokemart NeonMart_CosmicItems
	msgbox NeonMart_TextCosmicBye, MSGBOX_DEFAULT
	release
	end

	.align 2
NeonMart_CosmicItems:
	.2byte ITEM_DUSK_BALL
	.2byte ITEM_MOON_BALL
	.2byte ITEM_STARDUST
	.2byte ITEM_MOON_STONE
	.2byte ITEM_SUN_STONE
	.2byte ITEM_SHINY_STONE
	.2byte ITEM_DUSK_STONE
	pokemartlistend

NeonMart_Girl::
	msgbox NeonMart_TextGirl, MSGBOX_NPC
	end

NeonMart_Maniac::
	msgbox NeonMart_TextManiac, MSGBOX_NPC
	end

NeonMart_Shelf::
	msgbox NeonMart_TextShelf, MSGBOX_SIGN
	end

NeonMart_Tubes::
	msgbox NeonMart_TextTubes, MSGBOX_SIGN
	end

NeonMart_TextCosmic:
	.string "Welcome to the COSMIC COUNTER!\n"
	.string "All of this fell from the sky.$"

NeonMart_TextCosmicBye:
	.string "If you find something strange out\n"
	.string "there, bring it to me!$"

NeonMart_TextGirl:
	.string "The crystal in that tube hums when a\n"
	.string "POKéMON walks by. Can you hear it?$"

NeonMart_TextManiac:
	.string "POTIONS that taste like starfruit!\n"
	.string "Only in NEON CITY.$"

NeonMart_TextShelf:
	.string "The shelves are packed with goods\n"
	.string "from three different worlds.$"

NeonMart_TextTubes:
	.string "A piece of another world floats\n"
	.string "inside. It gives off a cold light.$"
