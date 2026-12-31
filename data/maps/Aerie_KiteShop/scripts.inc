Aerie_KiteShop_MapScripts::
	.byte 0

AerieKite_Maker::
	lock
	faceplayer
	goto_if_set FLAG_AERIE_KITE, AerieKite_After
	msgbox AerieKite_0, MSGBOX_DEFAULT
	giveitem ITEM_AIR_BALLOON
	goto_if_eq VAR_RESULT, FALSE, AerieKite_Full
	setflag FLAG_AERIE_KITE
AerieKite_After:
	msgbox AerieKite_1, MSGBOX_DEFAULT
	release
	end
AerieKite_Full:
	msgbox AerieKite_2, MSGBOX_DEFAULT
	release
	end

AerieKite_0:
	.string "KITE MAKER: Paper, glue, a little hope!\n"
	.string "That is all a kite is.\p"
	.string "You came over the bridge on foot? With\n"
	.string "THAT hair? Here, take this. It is not a\l"
	.string "kite, but it knows how to fly.$"

AerieKite_1:
	.string "KITE MAKER: A man bought a kite here\n"
	.string "for his kid once. Two of them, in fact.\l"
	.string "He said: one to use, and one to lose.$"

AerieKite_2:
	.string "KITE MAKER: Your BAG is full! Balloons\n"
	.string "need space. That is the whole point.$"

AerieKite_Emolga::
	lock
	faceplayer
	playmoncry SPECIES_EMOLGA, CRY_MODE_NORMAL
	msgbox AerieKite_Emolga_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

AerieKite_Emolga_0:
	.string "EMOLGA tests every kite by sitting on\n"
	.string "it.$"

