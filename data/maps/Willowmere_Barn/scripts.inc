Willowmere_Barn_MapScripts::
	.byte 0

WillowBarn_Seeds::
	lock
	faceplayer
	goto_if_set FLAG_WILLOWMERE_SEEDS, WillowBarn_SeedsAfter
	msgbox WillowBarn_Seeds_Text, MSGBOX_DEFAULT
	giveitem ITEM_GRASSY_SEED, 2
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_WILLOWMERE_SEEDS
WillowBarn_SeedsAfter:
	msgbox WillowBarn_Seeds_After, MSGBOX_DEFAULT
	release
	end

WillowBarn_Seeds_Text:
	.string "Welcome to the HARVEST HALL! Every\n"
	.string "seed in the valley passes this desk.\p"
	.string "New faces get two for free.$"

WillowBarn_Seeds_After:
	.string "Give a POKéMON a seed to hold and it\n"
	.string "feels at home anywhere.$"

WillowBarn_Helper::
	msgbox WillowBarn_Helper_Text, MSGBOX_NPC
	end

WillowBarn_Helper_Text:
	.string "Bales in, bales out. I dream about\n"
	.string "hay. It is a soft dream.$"

