Meridian_FlowerShop_MapScripts::
	.byte 0

MeriFlower_Owner::
	lock
	faceplayer
	goto_if_set FLAG_MERIDIAN_FLOWER, MeriFlower_OwnerAfter
	msgbox MeriFlower_Owner_Text, MSGBOX_DEFAULT
	giveitem ITEM_MIRACLE_SEED
	goto_if_eq VAR_RESULT, FALSE, MeriFlower_OwnerFull
	setflag FLAG_MERIDIAN_FLOWER
MeriFlower_OwnerAfter:
	msgbox MeriFlower_Owner_After, MSGBOX_DEFAULT
	release
	end
MeriFlower_OwnerFull:
	msgbox MeriFlower_Owner_Full, MSGBOX_DEFAULT
	release
	end

MeriFlower_Comfey::
	lock
	faceplayer
	playmoncry SPECIES_COMFEY, CRY_MODE_NORMAL
	msgbox MeriFlower_Comfey_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

MeriFlower_Owner_Text:
	.string "You smell like coal and adventure!\n"
	.string "You came with the train, right?\p"
	.string "Take this seed. It fell from a crate\n"
	.string "for the MUSEUM and grew overnight.$"

MeriFlower_Owner_After:
	.string "Every flower on the boulevard comes\n"
	.string "from this little shop.$"

MeriFlower_Owner_Full:
	.string "No room in your BAG? Seeds are small,\n"
	.string "but not that small.$"

MeriFlower_Comfey_Text:
	.string "COMFEY puts a flower behind your ear.$"

MeriFlower_Boy::
	msgbox MeriFlower_Boy_Text, MSGBOX_NPC
	end

MeriFlower_Boy_Text:
	.string "Flowers for a girl at the café. Or\n"
	.string "is that too much? Too little?\p"
	.string "I have been standing here since ten.$"

