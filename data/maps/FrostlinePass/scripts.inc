FrostlinePass_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Frost_OnLoad
	.byte 0

Frost_OnLoad:
	callnative Frostline_DrawCracks
	end

Frost_ToAerie::
	lockall
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_AERIE, 35, 10
	waitstate
	releaseall
	end

Frost_ToNorthveil::
	lockall
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_NORTHVEIL, 30, 51
	waitstate
	releaseall
	end

Frost_Push:
	callnative Frostline_PushSnowball
	goto_if_eq VAR_RESULT, 0, Frost_Stuck
	playse SE_M_ROCK_THROW
	applymovement VAR_LAST_TALKED, gSnowballPath
	waitmovement VAR_LAST_TALKED
	goto_if_eq VAR_RESULT, 1, Frost_Rolled
	playse SE_M_ICY_WIND
	removeobject VAR_LAST_TALKED
	callnative Frostline_FillCrack
	special DrawWholeMapView
	delay 24
	msgbox Frost_Filled_0, MSGBOX_DEFAULT
	releaseall
	end
Frost_Rolled:
	copyobjectxytoperm VAR_LAST_TALKED
	playse SE_M_SAND_TOMB
	releaseall
	end
Frost_Stuck:
	msgbox Frost_Stuck_0, MSGBOX_DEFAULT
	releaseall
	end

Frost_Ball1::
	lockall
	goto Frost_Push

Frost_Heap1::
	lockall
	goto_if_set FLAG_FROST_CRACK_1, Frost_HeapDone
	msgbox Frost_Heap_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Frost_HeapEnd
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_M_SAND_TOMB
	removeobject LOCALID_SNOWBALL_1
	clearflag FLAG_FROST_CRACK_1
	setobjectxyperm LOCALID_SNOWBALL_1, 30, 61
	addobject LOCALID_SNOWBALL_1
	delay 20
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Frost_Ball2::
	lockall
	goto Frost_Push

Frost_Heap2::
	lockall
	goto_if_set FLAG_FROST_CRACK_2, Frost_HeapDone
	msgbox Frost_Heap_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Frost_HeapEnd
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_M_SAND_TOMB
	removeobject LOCALID_SNOWBALL_2
	clearflag FLAG_FROST_CRACK_2
	setobjectxyperm LOCALID_SNOWBALL_2, 22, 50
	addobject LOCALID_SNOWBALL_2
	delay 20
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Frost_Ball3::
	lockall
	goto Frost_Push

Frost_Heap3::
	lockall
	goto_if_set FLAG_FROST_CRACK_3, Frost_HeapDone
	msgbox Frost_Heap_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Frost_HeapEnd
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_M_SAND_TOMB
	removeobject LOCALID_SNOWBALL_3
	clearflag FLAG_FROST_CRACK_3
	setobjectxyperm LOCALID_SNOWBALL_3, 40, 34
	addobject LOCALID_SNOWBALL_3
	delay 20
	fadescreen FADE_FROM_BLACK
	releaseall
	end

Frost_HeapDone:
	msgbox Frost_Heap_1, MSGBOX_DEFAULT
Frost_HeapEnd:
	releaseall
	end

Frost_Filled_0:
	.string "Flump! The snowball fills the crack.\n"
	.string "You can walk across!$"

Frost_Stuck_0:
	.string "The snowball does not move that way.$"

Frost_Heap_0:
	.string "A heap of fresh snow. Roll a new ball\n"
	.string "and start again?$"

Frost_Heap_1:
	.string "A heap of fresh snow. You have made\n"
	.string "enough snowballs. For now.$"

Frost_Girl::
	msgbox Frost_Girl_0, MSGBOX_NPC
	end

Frost_Girl_0:
	.string "See that big snowball? Give it a push!\n"
	.string "It rolls until something stops it.\p"
	.string "If it falls into a crack, you can walk\n"
	.string "over it! If it gets stuck, make a new\l"
	.string "one from the heap.$"

Frost_Swinub::
	lock
	faceplayer
	playmoncry SPECIES_SWINUB, CRY_MODE_NORMAL
	msgbox Frost_Swinub_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Frost_Swinub_0:
	.string "SWINUB smells something tasty under the\n"
	.string "snow. It has smelled it for an hour.$"

Frost_Delibird::
	lock
	faceplayer
	playmoncry SPECIES_DELIBIRD, CRY_MODE_NORMAL
	msgbox Frost_Delibird_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Frost_Delibird_0:
	.string "DELIBIRD holds its bag shut. You are\n"
	.string "too early, or too late.$"

Frost_Item1::
	finditem ITEM_NEVER_MELT_ICE
	end

Frost_Item2::
	finditem ITEM_ICE_STONE
	end

Frost_Nils::
	trainerbattle_single TRAINER_FROST_NILS, Frost_Nils_In, Frost_Nils_Out
	msgbox Frost_Nils_After, MSGBOX_AUTOCLOSE
	end

Frost_Nils_In:
	.string "I sleep in a tent. In the snow. On\n"
	.string "purpose!$"

Frost_Nils_Out:
	.string "My nose is cold AND I lost.$"

Frost_Nils_After:
	.string "My sleeping bag is frozen. I use it as\n"
	.string "a sled now.$"

Frost_Bjorn::
	trainerbattle_single TRAINER_FROST_BJORN, Frost_Bjorn_In, Frost_Bjorn_Out
	msgbox Frost_Bjorn_After, MSGBOX_AUTOCLOSE
	end

Frost_Bjorn_In:
	.string "Where are you off to in such light\n"
	.string "shoes?$"

Frost_Bjorn_Out:
	.string "Light shoes, heavy hands!$"

Frost_Bjorn_After:
	.string "Rocks stop a snowball. So think first\n"
	.string "where the next rock is.$"

Frost_Ingrid::
	trainerbattle_single TRAINER_FROST_INGRID, Frost_Ingrid_In, Frost_Ingrid_Out
	msgbox Frost_Ingrid_After, MSGBOX_AUTOCLOSE
	end

Frost_Ingrid_In:
	.string "Cold? This is a warm day. You should\n"
	.string "see February.$"

Frost_Ingrid_Out:
	.string "Hm! You are warmer than you look.$"

Frost_Ingrid_After:
	.string "They say the lake in NORTHVEIL glows at\n"
	.string "night. I used to think it was the moon.$"

Frost_Ole::
	trainerbattle_single TRAINER_FROST_OLE, Frost_Ole_In, Frost_Ole_Out
	msgbox Frost_Ole_After, MSGBOX_AUTOCLOSE
	end

Frost_Ole_In:
	.string "Excuse me. Is this the way to the\n"
	.string "beach?$"

Frost_Ole_Out:
	.string "That is a no, then.$"

Frost_Ole_After:
	.string "I followed the signs! One of them must\n"
	.string "have turned in the wind.$"

Frost_Torvald::
	trainerbattle_single TRAINER_FROST_TORVALD, Frost_Torvald_In, Frost_Torvald_Out
	msgbox Frost_Torvald_After, MSGBOX_AUTOCLOSE
	end

Frost_Torvald_In:
	.string "Sixty winters I have walked here. Never\n"
	.string "one like this. It does not end.$"

Frost_Torvald_Out:
	.string "You stand well on snow, child.$"

Frost_Torvald_After:
	.string "Snow should melt in summer. Something\n"
	.string "down there wants it cold.$"

