Northveil_House_MapScripts::
	.byte 0

NorthHouse_Mum::
	goto_if_set FLAG_OUTFIT_FROST_NOVA, NorthHouse_MumAfter
	goto_if_set FLAG_MISSION_FROST_DONE, NorthHouse_MumCoat
	msgbox NorthHouse_Mum_0, MSGBOX_NPC
	end
NorthHouse_MumCoat:
	lock
	faceplayer
	msgbox NorthHouse_Mum_1, MSGBOX_DEFAULT
	setflag FLAG_OUTFIT_FROST_NOVA
	bufferstring STR_VAR_1, NorthHouse_CoatName
	call Outfit_Received
	msgbox NorthHouse_Mum_2, MSGBOX_DEFAULT
	release
	end
NorthHouse_MumAfter:
	msgbox NorthHouse_Mum_2, MSGBOX_NPC
	end

NorthHouse_Mum_1:
	.string "You were out on the ice? In THOSE\n"
	.string "clothes? Oh no. Not from my house.\p"
	.string "I sewed this for my sister. She moved\n"
	.string "to the coast and has no use for it.$"

NorthHouse_Mum_2:
	.string "Wool, down and a real fur collar. Now\n"
	.string "the wind can say what it likes.$"

NorthHouse_CoatName:
	.string "FROST NOVA$"

NorthHouse_Mum_0:
	.string "Three men came through in spring. Black\n"
	.string "coats, good boots. They bought all the\l"
	.string "rope in town and paid with new coins.\p"
	.string "Not one of them said please.$"

NorthHouse_Girl::
	msgbox NorthHouse_Girl_0, MSGBOX_NPC
	end

NorthHouse_Girl_0:
	.string "One of the men dropped a button. I keep\n"
	.string "it in my box. It has a door on it.$"

