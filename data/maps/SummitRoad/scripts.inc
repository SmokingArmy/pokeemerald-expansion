SummitRoad_MapScripts::
	.byte 0

Summit_ToNorthveil::
	lockall
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_NORTHVEIL, 3, 35
	waitstate
	releaseall
	end

Summit_ToCrownreach::
	lockall
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_CROWNREACH, 38, 59
	waitstate
	releaseall
	end

Summit_EventScript_Hit::
	lockall
	hidefollower
	playse SE_M_STRENGTH
	callnative Summit_Tumble
	applymovement LOCALID_PLAYER, gTumblePath
	waitmovement 0
	playse SE_M_ROCK_THROW
	delay 20
	goto_if_set FLAG_SUMMIT_TUMBLED, Summit_HitEnd
	setflag FLAG_SUMMIT_TUMBLED
	msgbox Summit_Hit_0, MSGBOX_DEFAULT
Summit_HitEnd:
	releaseall
	end

Summit_Hit_0:
	.string "All the way down again! Nothing broken.\p"
	.string "The wall beside the steps has niches.\n"
	.string "A stone that rolls cannot get you in\l"
	.string "there.$"

Summit_Old::
	msgbox Summit_Old_0, MSGBOX_NPC
	end

Summit_Old_0:
	.string "A thousand steps! I counted them once.\n"
	.string "Then a GOLEM came, and I counted them\l"
	.string "again on my back.\p"
	.string "They roll for fun, you know. Watch\n"
	.string "where they come from, and step into a\l"
	.string "niche in the wall when it gets tight.$"

Summit_Tea::
	msgbox Summit_Tea_0, MSGBOX_NPC
	end

Summit_Tea_0:
	.string "I carry tea up to CROWNREACH each day.\n"
	.string "Uphill it is hot. By the time I arrive,\l"
	.string "it is just right.$"

Summit_Golem::
	lock
	faceplayer
	playmoncry SPECIES_GOLEM, CRY_MODE_NORMAL
	msgbox Summit_Golem_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Summit_Golem_0:
	.string "GOLEM is waiting for its turn. It\n"
	.string "cannot stand still, it is so excited.$"

Summit_Geodude::
	lock
	faceplayer
	playmoncry SPECIES_GEODUDE, CRY_MODE_NORMAL
	msgbox Summit_Geodude_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Summit_Geodude_0:
	.string "GEODUDE is not allowed to roll yet. It\n"
	.string "is watching very closely.$"

Summit_Swablu::
	lock
	faceplayer
	playmoncry SPECIES_SWABLU, CRY_MODE_NORMAL
	msgbox Summit_Swablu_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Summit_Swablu_0:
	.string "SWABLU sits down on your head for a\n"
	.string "moment. Warm.$"

Summit_Meditite::
	lock
	faceplayer
	playmoncry SPECIES_MEDITITE, CRY_MODE_NORMAL
	msgbox Summit_Meditite_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Summit_Meditite_0:
	.string "MEDITITE has not moved since Monday.$"

Summit_Item1::
	finditem ITEM_DRAGON_FANG
	end

Summit_Item2::
	finditem ITEM_DRAGON_SCALE
	end

Summit_Sora::
	trainerbattle_single TRAINER_CROWN_SORA, Summit_Sora_In, Summit_Sora_Out
	msgbox Summit_Sora_After, MSGBOX_AUTOCLOSE
	end

Summit_Sora_In:
	.string "Dragons live for a thousand years. So\n"
	.string "they are never in a hurry. Watch!$"

Summit_Sora_Out:
	.string "That was quick after all.$"

Summit_Sora_After:
	.string "The GYM up there is a DRAGON GYM. You\n"
	.string "would do well to eat something first.$"

Summit_Gunnar::
	trainerbattle_single TRAINER_CROWN_GUNNAR, Summit_Gunnar_In, Summit_Gunnar_Out
	msgbox Summit_Gunnar_After, MSGBOX_AUTOCLOSE
	end

Summit_Gunnar_In:
	.string "I run up. I roll down. I run up. Legs\n"
	.string "like tree trunks!$"

Summit_Gunnar_Out:
	.string "Tree trunks can fall, I see.$"

Summit_Gunnar_After:
	.string "Do not fight the stone. Go around it.\n"
	.string "That holds for most things.$"

Summit_Aiko::
	trainerbattle_single TRAINER_CROWN_AIKO, Summit_Aiko_In, Summit_Aiko_Out
	msgbox Summit_Aiko_After, MSGBOX_AUTOCLOSE
	end

Summit_Aiko_In:
	.string "I have seven badges, too. Let us see\n"
	.string "whose seven are better!$"

Summit_Aiko_Out:
	.string "Yours. Yours are better.$"

Summit_Aiko_After:
	.string "I will be at the LEAGUE as well. Keep\n"
	.string "a place for me!$"

Summit_Petrus::
	trainerbattle_single TRAINER_CROWN_PETRUS, Summit_Petrus_In, Summit_Petrus_Out
	msgbox Summit_Petrus_After, MSGBOX_AUTOCLOSE
	end

Summit_Petrus_In:
	.string "These columns are older than the road.\n"
	.string "And the road is older than the maps!$"

Summit_Petrus_Out:
	.string "I should have stayed with columns.$"

Summit_Petrus_After:
	.string "Nobody knows who built the steps. They\n"
	.string "are far too big for people.$"

Summit_Magnus::
	trainerbattle_single TRAINER_CROWN_MAGNUS, Summit_Magnus_In, Summit_Magnus_Out
	msgbox Summit_Magnus_After, MSGBOX_AUTOCLOSE
	end

Summit_Magnus_In:
	.string "Three hundred trainers have passed me\n"
	.string "this year. Four have come back with the\l"
	.string "badge.$"

Summit_Magnus_Out:
	.string "Make it five.$"

Summit_Magnus_After:
	.string "Go on. When you hear the bell of\n"
	.string "CROWNREACH, you are nearly there.$"

