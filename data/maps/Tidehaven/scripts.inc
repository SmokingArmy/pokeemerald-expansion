Tidehaven_MapScripts::
	.byte 0

Tidehaven_Welcome::
	msgbox Tidehaven_Welcome_Text, MSGBOX_NPC
	end

Tidehaven_Welcome_Text:
	.string "Welcome to TIDEHAVEN!\n"
	.string "Boats, fish and very loud birds.$"

Tidehaven_Sailor::
	lock
	faceplayer
	goto_if_ge VAR_TIDEHAVEN_BEACON, 3, Tidehaven_SailorLit
	msgbox Tidehaven_SailorDark_Text, MSGBOX_DEFAULT
	release
	end
Tidehaven_SailorLit:
	msgbox Tidehaven_SailorLit_Text, MSGBOX_DEFAULT
	release
	end

Tidehaven_SailorDark_Text:
	.string "See that lighthouse? Not a flicker\n"
	.string "all week.\p"
	.string "No light, no sailing. Ask at the\n"
	.string "HARBOR OFFICE, they know more.$"

Tidehaven_SailorLit_Text:
	.string "The light is back on!\n"
	.string "We leave with the morning tide.$"

Tidehaven_Fisher::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_GOOD_ROD, Tidehaven_FisherAfter
	msgbox Tidehaven_Fisher_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Tidehaven_FisherNo
	msgbox Tidehaven_Fisher_Yes, MSGBOX_DEFAULT
	giveitem ITEM_GOOD_ROD
	setflag FLAG_RECEIVED_GOOD_ROD
Tidehaven_FisherAfter:
	msgbox Tidehaven_Fisher_After, MSGBOX_DEFAULT
	release
	end
Tidehaven_FisherNo:
	msgbox Tidehaven_Fisher_No, MSGBOX_DEFAULT
	release
	end

Tidehaven_Fisher_Ask:
	.string "Thirty years on this pier.\n"
	.string "Do you like to fish too?$"

Tidehaven_Fisher_Yes:
	.string "Ha! I knew it. You stand like\n"
	.string "a fisher. Take this one.$"

Tidehaven_Fisher_After:
	.string "Stand by the water, use the ROD,\n"
	.string "and wait. Waiting is the best part.$"

Tidehaven_Fisher_No:
	.string "No? Then why are you on my pier?$"

Tidehaven_Loader::
	msgbox Tidehaven_Loader_Text, MSGBOX_NPC
	end

Tidehaven_Loader_Text:
	.string "These crates should be on a boat.\n"
	.string "Instead they are in my way.$"

Tidehaven_Shopper::
	msgbox Tidehaven_Shopper_Text, MSGBOX_NPC
	end

Tidehaven_Shopper_Text:
	.string "Fried CLAMPERL shells? No, no!\n"
	.string "Just the bread, please.$"

Tidehaven_Girl::
	msgbox Tidehaven_Girl_Text, MSGBOX_NPC
	end

Tidehaven_Girl_Text:
	.string "If you throw a coin in and wish for\n"
	.string "a VAPOREON, you get wet.\p"
	.string "I tried.$"

Tidehaven_Boy::
	msgbox Tidehaven_Boy_Text, MSGBOX_NPC
	end

Tidehaven_Boy_Text:
	.string "I'm a KYOGRE! Fear my waves!\n"
	.string "…Splash.$"

Tidehaven_OldMan::
	msgbox Tidehaven_OldMan_Text, MSGBOX_NPC
	end

Tidehaven_OldMan_Text:
	.string "I built half the boats out there.\p"
	.string "The other half sank.$"

Tidehaven_GymGuide::
	msgbox Tidehaven_GymGuide_Text, MSGBOX_NPC
	end

Tidehaven_GymGuide_Text:
	.string "The GYM uses WATER types. The\n"
	.string "LEADER is out at sea right now.\p"
	.string "Come back later. Bring something\n"
	.string "that likes WATER for lunch!$"

Tidehaven_Swimmer::
	msgbox Tidehaven_Swimmer_Text, MSGBOX_NPC
	end

Tidehaven_Swimmer_Text:
	.string "Dark clouds never stay here long.\n"
	.string "The wind takes them out to sea.$"

Tidehaven_Dock::
	msgbox Tidehaven_Dock_Text, MSGBOX_NPC
	end

Tidehaven_Dock_Text:
	.string "That crane lifts a whole boat.\n"
	.string "I only push the button.$"

Tidehaven_Lady::
	msgbox Tidehaven_Lady_Text, MSGBOX_NPC
	end

Tidehaven_Lady_Text:
	.string "Sand in my shoes, sand in my bed,\n"
	.string "sand in my soup. I love it here.$"

Tidehaven_Runner::
	msgbox Tidehaven_Runner_Text, MSGBOX_NPC
	end

Tidehaven_Runner_Text:
	.string "From the pier to the woods and\n"
	.string "back! Ten times a day!$"

Tidehaven_Wingull::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_WINGULL, CRY_MODE_NORMAL
	msgbox Tidehaven_Wingull_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Tidehaven_Wingull_Text:
	.string "WINGULL: Kaaaw!$"

Tidehaven_SignTown::
	msgbox Tidehaven_SignTown_Text, MSGBOX_SIGN
	end

Tidehaven_SignTown_Text:
	.string "TIDEHAVEN\n"
	.string "Where every road meets the sea.$"

Tidehaven_SignGym::
	msgbox Tidehaven_SignGym_Text, MSGBOX_SIGN
	end

Tidehaven_SignGym_Text:
	.string "TIDEHAVEN POKéMON GYM\n"
	.string "Make waves!$"

Tidehaven_GymDoor::
	msgbox Tidehaven_GymDoor_Text, MSGBOX_SIGN
	end

Tidehaven_GymDoor_Text:
	.string "It is locked. A note says:\n"
	.string "“Gone sailing. Back soon!”$"

Tidehaven_StallFood::
	lockall
	message gText_HowMayIServeYou
	waitmessage
	pokemart Tidehaven_FoodItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	releaseall
	end

	.align 2
Tidehaven_FoodItems:
	.2byte ITEM_FRESH_WATER
	.2byte ITEM_SODA_POP
	.2byte ITEM_LEMONADE
	.2byte ITEM_ORAN_BERRY
	pokemartlistend

Tidehaven_StallShell::
	lockall
	message gText_HowMayIServeYou
	waitmessage
	pokemart Tidehaven_ShellItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	releaseall
	end

	.align 2
Tidehaven_ShellItems:
	.2byte ITEM_HEART_SCALE
	.2byte ITEM_SHOAL_SHELL
	.2byte ITEM_DEEP_SEA_SCALE
	.2byte ITEM_DEEP_SEA_TOOTH
	pokemartlistend

