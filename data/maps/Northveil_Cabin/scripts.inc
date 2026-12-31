Northveil_Cabin_MapScripts::
	.byte 0

NorthCabin_Man::
	msgbox NorthCabin_Man_0, MSGBOX_NPC
	end

NorthCabin_Man_0:
	.string "I dive for a living. In summer. I have\n"
	.string "not been in the water for nine months.\p"
	.string "I did look through the ice once, with a\n"
	.string "lamp. The lamp looked back.$"

NorthCabin_Mon::
	lock
	faceplayer
	playmoncry SPECIES_LOTAD, CRY_MODE_NORMAL
	msgbox NorthCabin_Mon_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

NorthCabin_Mon_0:
	.string "LOTAD waits for spring in the sink.$"

