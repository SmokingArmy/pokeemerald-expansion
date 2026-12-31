ChampionHalls_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Vic_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Vic_OnLoad
	.byte 0

Vic_OnTransition:
	callnative Torch_Enter
	end
Vic_OnLoad:
	callnative Torch_DrawBowls
	callnative Torch_CountBowls
	call_if_eq VAR_RESULT, 7, Vic_Open
	end
Vic_Open:
	setmetatile 21, 2, 0xDB, TRUE
	setmetatile 22, 2, 0xDC, TRUE
	setmetatile 23, 2, 0xDD, TRUE
	setmetatile 21, 3, 0xE1, TRUE
	setmetatile 22, 3, 0xE2, TRUE
	setmetatile 23, 3, 0xE3, TRUE
	setmetatile 21, 4, 0xE4, TRUE
	setmetatile 22, 4, 0xE5, FALSE
	setmetatile 23, 4, 0xE6, TRUE
	return

Vic_Flame::
	lockall
	goto_if_ne VAR_TORCH, 0, Vic_FlameMore
	callnative Torch_CountBowls
	goto_if_ne VAR_RESULT, 0, Vic_FlameMore
	msgbox Vic_Flame_0, MSGBOX_DEFAULT
	closemessage
	callnative Torch_Fill
	playse SE_M_FLAME_WHEEL
	delay 40
	msgbox Vic_Flame_1, MSGBOX_DEFAULT
	releaseall
	end
Vic_FlameMore:
	callnative Torch_Fill
	playse SE_M_FLAME_WHEEL
	msgbox Vic_Flame_2, MSGBOX_DEFAULT
	releaseall
	end

Vic_Bowl1::
	lockall
	goto_if_set FLAG_VICTORY_BOWL_1, Vic_Refill
	goto_if_eq VAR_TORCH, 0, Vic_TorchOut
	setflag FLAG_VICTORY_BOWL_1
	setvar VAR_0x8007, 1
	callnative Torch_Fill
	callnative Torch_DrawBowls
	special DrawWholeMapView
	playse SE_M_FLAME_WHEEL
	delay 30
	msgbox Vic_Bowl1_0, MSGBOX_DEFAULT
	goto Vic_Lit

Vic_Bowl2::
	lockall
	goto_if_set FLAG_VICTORY_BOWL_2, Vic_Refill
	goto_if_eq VAR_TORCH, 0, Vic_TorchOut
	setflag FLAG_VICTORY_BOWL_2
	setvar VAR_0x8007, 2
	callnative Torch_Fill
	callnative Torch_DrawBowls
	special DrawWholeMapView
	playse SE_M_FLAME_WHEEL
	delay 30
	msgbox Vic_Bowl2_0, MSGBOX_DEFAULT
	goto Vic_Lit

Vic_Bowl3::
	lockall
	goto_if_set FLAG_VICTORY_BOWL_3, Vic_Refill
	goto_if_eq VAR_TORCH, 0, Vic_TorchOut
	setflag FLAG_VICTORY_BOWL_3
	setvar VAR_0x8007, 3
	callnative Torch_Fill
	callnative Torch_DrawBowls
	special DrawWholeMapView
	playse SE_M_FLAME_WHEEL
	delay 30
	msgbox Vic_Bowl3_0, MSGBOX_DEFAULT
	goto Vic_Lit

Vic_Bowl4::
	lockall
	goto_if_set FLAG_VICTORY_BOWL_4, Vic_Refill
	goto_if_eq VAR_TORCH, 0, Vic_TorchOut
	setflag FLAG_VICTORY_BOWL_4
	setvar VAR_0x8007, 4
	callnative Torch_Fill
	callnative Torch_DrawBowls
	special DrawWholeMapView
	playse SE_M_FLAME_WHEEL
	delay 30
	msgbox Vic_Bowl4_0, MSGBOX_DEFAULT
	goto Vic_Lit

Vic_Bowl5::
	lockall
	goto_if_set FLAG_VICTORY_BOWL_5, Vic_Refill
	goto_if_eq VAR_TORCH, 0, Vic_TorchOut
	setflag FLAG_VICTORY_BOWL_5
	setvar VAR_0x8007, 5
	callnative Torch_Fill
	callnative Torch_DrawBowls
	special DrawWholeMapView
	playse SE_M_FLAME_WHEEL
	delay 30
	msgbox Vic_Bowl5_0, MSGBOX_DEFAULT
	goto Vic_Lit

Vic_Bowl6::
	lockall
	goto_if_set FLAG_VICTORY_BOWL_6, Vic_Refill
	goto_if_eq VAR_TORCH, 0, Vic_TorchOut
	setflag FLAG_VICTORY_BOWL_6
	setvar VAR_0x8007, 6
	callnative Torch_Fill
	callnative Torch_DrawBowls
	special DrawWholeMapView
	playse SE_M_FLAME_WHEEL
	delay 30
	msgbox Vic_Bowl6_0, MSGBOX_DEFAULT
	goto Vic_Lit

Vic_Bowl7::
	lockall
	goto_if_set FLAG_VICTORY_BOWL_7, Vic_Refill
	goto_if_eq VAR_TORCH, 0, Vic_TorchOut
	setflag FLAG_VICTORY_BOWL_7
	setvar VAR_0x8007, 7
	callnative Torch_Fill
	callnative Torch_DrawBowls
	special DrawWholeMapView
	playse SE_M_FLAME_WHEEL
	delay 30
	msgbox Vic_Bowl7_0, MSGBOX_DEFAULT
	goto Vic_Lit

Vic_Lit:
	callnative Torch_CountBowls
	goto_if_eq VAR_RESULT, 7, Vic_AllLit
	goto_if_eq VAR_RESULT, 6, Vic_OneLeft
	closemessage
	releaseall
	end
Vic_OneLeft:
	msgbox Vic_OneLeft_0, MSGBOX_DEFAULT
	closemessage
	releaseall
	end
Vic_AllLit:
	closemessage
	delay 20
	playse SE_M_EARTHQUAKE
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 20
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	call Vic_Open
	special DrawWholeMapView
	playse SE_DOOR
	delay 20
	msgbox Vic_AllLit_0, MSGBOX_DEFAULT
	closemessage
	releaseall
	end
Vic_Refill:
	callnative Torch_Fill
	playse SE_M_FLAME_WHEEL
	msgbox Vic_Refill_0, MSGBOX_DEFAULT
	releaseall
	end
Vic_TorchOut:
	msgbox Vic_TorchOut_0, MSGBOX_DEFAULT
	releaseall
	end

Vic_Door::
	lockall
	msgbox Vic_Door_0, MSGBOX_DEFAULT
	releaseall
	end

Vic_Out::
	lockall
	msgbox Vic_Out_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Vic_OutNo
	closemessage
	playse SE_M_FLY
	fadescreen FADE_TO_BLACK
	warpsilent MAP_CROWNREACH, 34, 17
	waitstate
	releaseall
	end
Vic_OutNo:
	closemessage
	applymovement LOCALID_PLAYER, Still_StepUp
	waitmovement 0
	releaseall
	end

Vic_Healer::
	lock
	faceplayer
	msgbox Vic_Healer_0, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	callnative Torch_Fill
	setrespawn HEAL_LOCATION_VICTORY_ROAD
	fadescreen FADE_FROM_BLACK
	msgbox Vic_Healer_1, MSGBOX_DEFAULT
	release
	end

Vic_Bowl1_0:
	.string "The first bowl burns. HALVARD, a\n"
	.string "miller, was the first of them all. He\l"
	.string "came on foot, with one POOCHYENA.$"

Vic_Bowl2_0:
	.string "The second bowl burns. ESME won it, and\n"
	.string "gave it back the next day. She only\l"
	.string "wanted to know.$"

Vic_Bowl3_0:
	.string "The third bowl burns. The twins RUI and\n"
	.string "RAN held the title together. Nobody\l"
	.string "dared to argue.$"

Vic_Bowl4_0:
	.string "The fourth bowl burns. OSWIN lost here\n"
	.string "eleven times. The twelfth time he\l"
	.string "stayed nineteen years.$"

Vic_Bowl5_0:
	.string "The fifth bowl burns. LIV never spoke a\n"
	.string "word in battle. Her team always knew.$"

Vic_Bowl6_0:
	.string "The sixth bowl burns. BARTO was the\n"
	.string "worst cook in the world, and the best\l"
	.string "CHAMPION this LEAGUE ever had.$"

Vic_Bowl7_0:
	.string "The seventh bowl burns. There is only\n"
	.string "one name under it: ELARA. She is still\l"
	.string "up there.$"

Vic_Flame_0:
	.string "The eternal flame. It has burned since\n"
	.string "the first CHAMPION. A bundle of torches\l"
	.string "lies next to it.$"

Vic_Flame_1:
	.string "You carry the flame. It lights your\n"
	.string "way, but it burns down with every step.\p"
	.string "Seven bowls wait in the dark. Light\n"
	.string "one, and your torch is good as new.$"

Vic_Flame_2:
	.string "Your torch burns bright again.$"

Vic_OneLeft_0:
	.string "Six of seven. One bowl is still dark.$"

Vic_AllLit_0:
	.string "All seven burn! At the far end of the\n"
	.string "halls, something golden opens its\l"
	.string "wings.$"

Vic_Refill_0:
	.string "The flame jumps over. Your torch is as\n"
	.string "good as new.$"

Vic_TorchOut_0:
	.string "A cold bowl. And your torch is out.\p"
	.string "Go back to a bowl that burns and light\n"
	.string "it again. Nobody is in a hurry here.$"

Vic_Door_0:
	.string "Two golden wings, shut tight. Seven\n"
	.string "small flames are carved around them.$"

Vic_Out_0:
	.string "DRAGONITE is waiting outside. Fly back\n"
	.string "to CROWNREACH?$"

Vic_Healer_0:
	.string "Sit down for a minute. BLISSEY and I\n"
	.string "sit here for everyone who gets lost.\l"
	.string "So, for everyone.$"

Vic_Healer_1:
	.string "I gave you a new torch, too. Do not\n"
	.string "tell the old man at the gate. He is\l"
	.string "strict.$"

Vic_Blissey::
	lock
	faceplayer
	playmoncry SPECIES_BLISSEY, CRY_MODE_NORMAL
	msgbox Vic_Blissey_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Vic_Blissey_0:
	.string "BLISSEY holds a warm egg against your\n"
	.string "cheek. You feel better already.$"

Vic_Keeper::
	msgbox Vic_Keeper_0, MSGBOX_NPC
	end

Vic_Keeper_0:
	.string "Every CHAMPION walked here. In the\n"
	.string "dark, with one small flame. That is the\l"
	.string "rule.\p"
	.string "Take fire from the great torch, light\n"
	.string "the seven bowls, and carry the flame up\l"
	.string "to the square. They are waiting for it.$"

Vic_Item1::
	finditem ITEM_RARE_CANDY
	end

Vic_Item2::
	finditem ITEM_MAX_ELIXIR
	end

Vic_Item3::
	finditem ITEM_MAX_REVIVE
	end

Vic_Tarik::
	trainerbattle_single TRAINER_VICTORY_TARIK, Vic_Tarik_In, Vic_Tarik_Out
	msgbox Vic_Tarik_After, MSGBOX_AUTOCLOSE
	end

Vic_Tarik_In:
	.string "I followed your light! Mine went out\n"
	.string "an hour ago.$"

Vic_Tarik_Out:
	.string "Can I at least keep walking behind you?$"

Vic_Tarik_After:
	.string "In the dark you hear everything. Mostly\n"
	.string "yourself, being nervous.$"

Vic_Noor::
	trainerbattle_single TRAINER_VICTORY_NOOR, Vic_Noor_In, Vic_Noor_Out
	msgbox Vic_Noor_After, MSGBOX_AUTOCLOSE
	end

Vic_Noor_In:
	.string "My grandmother lit these bowls. My\n"
	.string "mother lit these bowls. Move over!$"

Vic_Noor_Out:
	.string "I will tell them it was the draught.$"

Vic_Noor_After:
	.string "Left first, or right first? They still\n"
	.string "argue about it at every dinner.$"

Vic_Goran::
	trainerbattle_single TRAINER_VICTORY_GORAN, Vic_Goran_In, Vic_Goran_Out
	msgbox Vic_Goran_After, MSGBOX_AUTOCLOSE
	end

Vic_Goran_In:
	.string "I train here without a torch. Fear is\n"
	.string "just a muscle!$"

Vic_Goran_Out:
	.string "It is a very big muscle.$"

Vic_Goran_After:
	.string "Between us? I am sitting next to a bowl\n"
	.string "for a reason.$"

Vic_Paloma::
	trainerbattle_single TRAINER_VICTORY_PALOMA, Vic_Paloma_In, Vic_Paloma_Out
	msgbox Vic_Paloma_After, MSGBOX_AUTOCLOSE
	end

Vic_Paloma_In:
	.string "My birds hate it down here. So we are\n"
	.string "in a hurry. Go!$"

Vic_Paloma_Out:
	.string "Fine, fine, we walk.$"

Vic_Paloma_After:
	.string "There is a lake in the middle of a\n"
	.string "mountain. Birds do not understand it.\l"
	.string "Neither do I.$"

Vic_Einar::
	trainerbattle_single TRAINER_VICTORY_EINAR, Vic_Einar_In, Vic_Einar_Out
	msgbox Vic_Einar_After, MSGBOX_AUTOCLOSE
	end

Vic_Einar_In:
	.string "Forty years ago I stood where you are\n"
	.string "standing. Show me what has changed.$"

Vic_Einar_Out:
	.string "Nothing has changed. Good.$"

Vic_Einar_After:
	.string "I turned round at this very spot. Do\n"
	.string "not turn round.$"

Vic_Selma::
	trainerbattle_single TRAINER_VICTORY_SELMA, Vic_Selma_In, Vic_Selma_Out
	msgbox Vic_Selma_After, MSGBOX_AUTOCLOSE
	end

Vic_Selma_In:
	.string "Hush. Listen to them. Every flame down\n"
	.string "here has a voice. Now let us hear\l"
	.string "yours!$"

Vic_Selma_Out:
	.string "A clear one. And loud.$"

Vic_Selma_After:
	.string "Straight on, then up. When you see\n"
	.string "daylight, stop for a moment. You only\l"
	.string "see it for the first time once.$"

