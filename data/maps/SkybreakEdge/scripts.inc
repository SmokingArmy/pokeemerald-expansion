SkybreakEdge_MapScripts::
	.byte 0

SEdge_North::
	lockall
	fadescreen FADE_TO_BLACK
	warpsilent MAP_VERDANT_EXPANSE, 20, 46
	waitstate
	end

@ The jet pack
Skybreak_EventScript_TakeOff::
	lockall
	setfieldeffectargument 0, 0
	dofieldeffect FLDEFF_USE_SURF
	releaseall
	end

Skybreak_EventScript_CloudsBelow::
	msgbox Skybreak_CloudsBelow, MSGBOX_SIGN
	end

Skybreak_EventScript_Storm::
	msgbox Skybreak_Storm, MSGBOX_SIGN
	end

Skybreak_EventScript_ToIsles::
	lockall
	fadescreen FADE_TO_WHITE
	warpsilent MAP_SKYBREAK_ISLES, 32, 3
	waitstate
	end

Skybreak_EventScript_ToEdge::
	lockall
	fadescreen FADE_TO_WHITE
	warpsilent MAP_SKYBREAK_EDGE, 28, 27
	waitstate
	end

Skybreak_CloudsBelow:
	.string "Clouds, far below. Then more clouds.\p"
	.string "The next island is much too far for a\n"
	.string "jump.$"

Skybreak_Storm:
	.string "The storm pushes you back! There is no\n"
	.string "way through this wind.$"

SEdge_Tessa::
	lock
	faceplayer
	goto_if_set FLAG_JET_PACK, SEdge_TessaAfter
	msgbox SEdge_Tessa_0, MSGBOX_DEFAULT
	msgbox SEdge_Tessa_1, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox SEdge_Tessa_2, MSGBOX_DEFAULT
	hidemugshot
	msgbox SEdge_Tessa_3, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FLAMETHROWER
	delay 24
	playfanfare MUS_OBTAIN_TMHM
	msgbox SEdge_Tessa_Got, MSGBOX_DEFAULT
	waitfanfare
	setflag FLAG_JET_PACK
	setvar VAR_SKY_STATE, 2
	msgbox SEdge_Tessa_4, MSGBOX_DEFAULT
	msgbox SEdge_Tessa_5, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_SEDGE_TESSA, Common_Movement_FaceDown
	waitmovement LOCALID_SEDGE_TESSA
	release
	end
SEdge_TessaAfter:
	goto_if_ge VAR_SKY_STATE, 4, SEdge_TessaDone
	goto_if_eq VAR_SKY_STATE, 3, SEdge_TessaStorm
	msgbox SEdge_Tessa_6, MSGBOX_DEFAULT
	release
	end
SEdge_TessaStorm:
	msgbox SEdge_Tessa_7, MSGBOX_DEFAULT
	release
	end
SEdge_TessaDone:
	msgbox SEdge_Tessa_8, MSGBOX_DEFAULT
	release
	end

SEdge_Tessa_0:
	.string "TESSA: Careful, that is the edge! I am\n"
	.string "TESSA. I build things for the survey\l"
	.string "team. Things that float, mostly.\p"
	.string "You want to reach the big island? So\n"
	.string "do we. We tried a rope. Then a longer\l"
	.string "rope.$"

SEdge_Tessa_1:
	.string "TESSA: But I have this. Two engines,\n"
	.string "one on each side. I made it to swim\l"
	.string "with.\p"
	.string "The first time I turned it on in the\n"
	.string "lake, it left the lake.$"

SEdge_Tessa_2:
	.string "It… left the lake?$"

SEdge_Tessa_3:
	.string "TESSA: Straight up! So it is not for\n"
	.string "swimming. It is a JET PACK.\p"
	.string "I am afraid of heights. I found that\n"
	.string "out on the same day. Here, take it!$"

SEdge_Tessa_Got:
	.string "{PLAYER} put on the JET PACK!$"

SEdge_Tessa_4:
	.string "TESSA: Stand at the edge, look at the\n"
	.string "sky and press A. Steer as if you were\l"
	.string "walking.\p"
	.string "To land, just fly onto the grass.$"

SEdge_Tessa_5:
	.string "TESSA: The islands are to the south.\n"
	.string "There is a storm around the big one\l"
	.string "that never moves. Something keeps it\l"
	.string "there, I am sure of it.$"

SEdge_Tessa_6:
	.string "TESSA: To the edge, and press A! The\n"
	.string "flame is blue. Blue is good. If it ever\l"
	.string "turns green, land.$"

SEdge_Tessa_7:
	.string "TESSA: The storm is gone! I saw it from\n"
	.string "here. Well, I saw it through my\l"
	.string "fingers.$"

SEdge_Tessa_8:
	.string "TESSA: Keep the JET PACK. It has a home\n"
	.string "with you. I am building something for\l"
	.string "the lake again. It has no engine.$"

SEdge_Tent::
	lockall
	msgbox SEdge_Tent_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SEdge_TentNo
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox SEdge_Tent_Done, MSGBOX_DEFAULT
SEdge_TentNo:
	releaseall
	end

SEdge_Tent_Ask:
	.string "The survey team's tent. It is warm and\n"
	.string "smells like soup. Rest for a while?$"

SEdge_Tent_Done:
	.string "You and your POKéMON feel fresh again.$"

SEdge_Camper::
	msgbox SEdge_Camper_Text, MSGBOX_NPC
	end

SEdge_Camper_Text:
	.string "You can rest in our tent any time.\p"
	.string "Only one rule: no jumping on the beds.\n"
	.string "It is a long way down.$"

SEdge_Old::
	lock
	faceplayer
	goto_if_ge VAR_SKY_STATE, 4, SEdge_OldLater
	msgbox SEdge_Old_0, MSGBOX_DEFAULT
	release
	end
SEdge_OldLater:
	msgbox SEdge_Old_1, MSGBOX_DEFAULT
	release
	end

SEdge_Old_0:
	.string "I built my hut at the end of the world\n"
	.string "to have no neighbors.\p"
	.string "Then a man with a tent came by. He\n"
	.string "stayed for soup and asked about the\l"
	.string "old lamps out there. Nice fellow.\p"
	.string "He walked off the edge on a kite. A\n"
	.string "KITE. I have kept soup warm since.$"

SEdge_Old_1:
	.string "So he was well when he left the\n"
	.string "islands? Good.\p"
	.string "Then I can finally let the soup go\n"
	.string "cold.$"

SEdge_Girl::
	msgbox SEdge_Girl_Text, MSGBOX_NPC
	end

SEdge_Girl_Text:
	.string "I dropped a pebble yesterday.\p"
	.string "I am still waiting for the sound.$"

SEdge_Swablu::
	lock
	faceplayer
	playmoncry SPECIES_SWABLU, CRY_MODE_NORMAL
	msgbox SEdge_Swablu_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

SEdge_Swablu_0:
	.string "SWABLU: Blu? Swabluu!\p"
	.string "For a moment you were not sure if it\n"
	.string "was a cloud.$"

SEdge_Scientist::
	msgbox SEdge_Scientist_Text, MSGBOX_NPC
	end

SEdge_Scientist_Text:
	.string "The rock under these islands hums. It\n"
	.string "is the same hum as in that old stone\l"
	.string "up the trail.\p"
	.string "Whoever carved the stone lifted the\n"
	.string "islands. Or the other way around.$"

SEdge_Hut::
	msgbox SEdge_Hut_Text, MSGBOX_SIGN
	end

SEdge_Hut_Text:
	.string "A small sign: PLEASE DO NOT KNOCK.\n"
	.string "Under it, smaller: Soup at six.$"

SEdge_Box::
	msgbox SEdge_Box_Text, MSGBOX_SIGN
	end

SEdge_Box_Text:
	.string "Ropes. A longer rope. A kite with one\n"
	.string "wing. A book: FLYING FOR THE FEARFUL.$"

SEdge_Item::
	finditem ITEM_MAX_REPEL
	end

