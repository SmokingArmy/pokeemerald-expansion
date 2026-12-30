KantoSaffron_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KSaf_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, KSaf_OnFrame
	.byte 0

KSaf_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_SAFFRON
	end

KSaf_OnFrame:
	map_script_2 VAR_KANTO_STATE, 2, KSaf_Arrive
	.2byte 0

KSaf_Arrive::
	lockall
	setvar VAR_KANTO_STATE, 3
	delay 30
	applymovement LOCALID_PLAYER, KSaf_LookAround
	waitmovement LOCALID_PLAYER
	delay 20
	playse SE_PC_LOGIN
	msgbox KSaf_0, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox KSaf_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_PIN
	applymovement LOCALID_KSAF_YOUNGSTER, Common_Movement_ExclamationMark
	waitmovement LOCALID_KSAF_YOUNGSTER
	applymovement LOCALID_KSAF_YOUNGSTER, KSaf_BoyComes
	waitmovement LOCALID_KSAF_YOUNGSTER
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement LOCALID_PLAYER
	msgbox KSaf_2, MSGBOX_DEFAULT
	msgbox KSaf_3, MSGBOX_DEFAULT
	msgbox KSaf_4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KSAF_YOUNGSTER, KSaf_BoyGoes
	waitmovement LOCALID_KSAF_YOUNGSTER
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox KSaf_5, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	copyobjectxytoperm LOCALID_KSAF_YOUNGSTER
	releaseall
	end

KSaf_LookAround:
	face_left
	delay_16
	face_right
	delay_16
	face_up
	delay_16
	step_end

KSaf_BoyComes:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	step_end

KSaf_BoyGoes:
	walk_right
	walk_right
	walk_right
	walk_right
	face_left
	step_end

KSaf_Guard::
	lock
	faceplayer
	msgbox KSaf_Guard_In, MSGBOX_DEFAULT
	closemessage
	trainerbattle_no_intro TRAINER_KANTO_GUARD, KSaf_Guard_Out
	msgbox KSaf_Guard_After, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_KSAF_GUARD, KSaf_GuardRuns
	waitmovement LOCALID_KSAF_GUARD
	removeobject LOCALID_KSAF_GUARD
	setflag FLAG_HIDE_KANTO_GUARD
	release
	end

KSaf_GuardRuns:
	walk_fast_right
	walk_fast_right
	walk_fast_down
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

KSaf_0:
	.string "NEXUS DEVICE: UNKNOWN UNIVERSE.\n"
	.string "No signal. Power: 3 percent.\p"
	.string "A strong source of power is close:\n"
	.string "the top floor of the tall building.$"

KSaf_1:
	.string "Unknown… universe? This is not our\n"
	.string "world at all!$"

KSaf_2:
	.string "Whoa! You fell out of the SKY!\p"
	.string "And what are you wearing? Is that what\n"
	.string "people put on in CELADON now?$"

KSaf_3:
	.string "This is SAFFRON CITY. You picked a bad\n"
	.string "day. TEAM ROCKET has locked every gate.\p"
	.string "They took over SILPH CO., the big tower\n"
	.string "over there. Nobody gets in or out!$"

KSaf_4:
	.string "ME? I am hiding. In the middle of the\n"
	.string "street. It works better than you think.$"

KSaf_5:
	.string "The top of that tower has the power I\n"
	.string "need to open the rift again.\p"
	.string "So the way home goes right through\n"
	.string "TEAM ROCKET.$"

KSaf_Guard_In:
	.string "Stop! SILPH CO. is closed. It belongs\n"
	.string "to TEAM ROCKET now.\p"
	.string "And what is that glowing thing on your\n"
	.string "arm? The BOSS will want that!$"

KSaf_Guard_Out:
	.string "Those POKéMON! That one is not one of\n"
	.string "the hundred and fifty!$"

KSaf_Guard_After:
	.string "I counted them! A HUNDRED AND FIFTY!\p"
	.string "Go in, then! See if I care! I am going\n"
	.string "home to look it up!$"

KSaf_Youngster::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KSaf_Youngster_Later
	msgbox KSaf_Youngster_1, MSGBOX_DEFAULT
	release
	end
KSaf_Youngster_Later:
	msgbox KSaf_Youngster_2, MSGBOX_DEFAULT
	release
	end

KSaf_Youngster_1:
	.string "Still here? The guard at the tower is\n"
	.string "not very bright. Try your luck.\p"
	.string "The POKéMON CENTER is open. TEAM\n"
	.string "ROCKET needs it too.$"

KSaf_Youngster_2:
	.string "They ran! ALL of them! Right past me!\p"
	.string "Not one of them saw me. Middle of the\n"
	.string "street. Told you.$"

KSaf_G1::
	msgbox KSaf_G1_Text, MSGBOX_NPC
	end

KSaf_G1_Text:
	.string "I saw a light in the sky just now. The\n"
	.string "BOSS says I drink too much coffee.$"

KSaf_G2::
	msgbox KSaf_G2_Text, MSGBOX_NPC
	end

KSaf_G2_Text:
	.string "Move along, weirdo. Nice costume.$"

KSaf_G3::
	msgbox KSaf_G3_Text, MSGBOX_NPC
	end

KSaf_G3_Text:
	.string "The GYM LEADER said she saw you coming.\n"
	.string "Then she locked the door. Psychics!$"

KSaf_G4::
	msgbox KSaf_G4_Text, MSGBOX_NPC
	end

KSaf_G4_Text:
	.string "What is that POKéMON of yours? It is\n"
	.string "not on the list. Everything worth\l"
	.string "stealing is on the list.$"

KSaf_G5::
	msgbox KSaf_G5_Text, MSGBOX_NPC
	end

KSaf_G5_Text:
	.string "North gate closed! South gate closed!\n"
	.string "My shoes hurt! Any more questions?$"

KSaf_Lass::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KSaf_Lass_Later
	msgbox KSaf_Lass_1, MSGBOX_DEFAULT
	release
	end
KSaf_Lass_Later:
	msgbox KSaf_Lass_2, MSGBOX_DEFAULT
	release
	end

KSaf_Lass_1:
	.string "Is that thing on your arm a new kind\n"
	.string "of POKéDEX? It is so bright!\p"
	.string "My brother has the red one. He never\n"
	.string "puts it down.$"

KSaf_Lass_2:
	.string "A boy with a red cap came by. He looked\n"
	.string "at the tower, then at your footprints.\p"
	.string "He did not say a word. He never does.$"

KSaf_OldMan::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KSaf_OldMan_Later
	msgbox KSaf_OldMan_1, MSGBOX_DEFAULT
	release
	end
KSaf_OldMan_Later:
	msgbox KSaf_OldMan_2, MSGBOX_DEFAULT
	release
	end

KSaf_OldMan_1:
	.string "In my day people came to SAFFRON by\n"
	.string "train, not from above.$"

KSaf_OldMan_2:
	.string "You did all that? Hah! And I took you\n"
	.string "for a tourist.$"

KSaf_Worker::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KSaf_Worker_Later
	msgbox KSaf_Worker_1, MSGBOX_DEFAULT
	release
	end
KSaf_Worker_Later:
	msgbox KSaf_Worker_2, MSGBOX_DEFAULT
	release
	end

KSaf_Worker_1:
	.string "My wife is at the front desk in there.\n"
	.string "I would go in, but my legs will not.$"

KSaf_Worker_2:
	.string "She called! She is fine! She says a\n"
	.string "kid in funny clothes saved everybody.$"

KSaf_Man::
	msgbox KSaf_Man_Text, MSGBOX_NPC
	end

KSaf_Man_Text:
	.string "A hundred and fifty kinds of POKéMON.\n"
	.string "A clever man in PALLET TOWN wrote them\l"
	.string "all down. Nobody has ever seen more.$"

KSaf_Boy::
	msgbox KSaf_Boy_Text, MSGBOX_NPC
	end

KSaf_Boy_Text:
	.string "PIDGEOT carries me everywhere. But he\n"
	.string "will not fly today. He says the sky has\l"
	.string "a hole in it.$"

KSaf_Pidgeot::
	lock
	faceplayer
	playmoncry SPECIES_PIDGEOT, CRY_MODE_NORMAL
	msgbox KSaf_Pidgeot_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

KSaf_Pidgeot_Text:
	.string "PIDGEOT: Pidgeoo!\p"
	.string "It looks up at the place where you\n"
	.string "came from.$"

KSaf_CitySign::
	msgbox KSaf_CitySign_Text, MSGBOX_SIGN
	end

KSaf_CitySign_Text:
	.string "SAFFRON CITY\n"
	.string "A city that shines like gold.$"

KSaf_DojoSign::
	msgbox KSaf_DojoSign_Text, MSGBOX_SIGN
	end

KSaf_DojoSign_Text:
	.string "FIGHTING DOJO$"

KSaf_GymSign::
	msgbox KSaf_GymSign_Text, MSGBOX_SIGN
	end

KSaf_GymSign_Text:
	.string "SAFFRON CITY GYM\n"
	.string "A note: “I already know who you are.\l"
	.string "Come back when you belong here.”$"

KSaf_Product::
	msgbox KSaf_Product_Text, MSGBOX_SIGN
	end

KSaf_Product_Text:
	.string "SILPH CO. proudly shows its newest\n"
	.string "product. The poster has been torn off.$"

KSaf_Tips::
	msgbox KSaf_Tips_Text, MSGBOX_SIGN
	end

KSaf_Tips_Text:
	.string "TRAINER TIPS\p"
	.string "If you get lost, ask somebody for the\n"
	.string "way. This sign is no help at all.$"

KSaf_Tips2::
	msgbox KSaf_Tips2_Text, MSGBOX_SIGN
	end

KSaf_Tips2_Text:
	.string "TRAINER TIPS\p"
	.string "A CARD KEY opens the doors of SILPH CO.\n"
	.string "Please do not drop it on the fifth\l"
	.string "floor. Again.$"

KSaf_SilphSign::
	msgbox KSaf_SilphSign_Text, MSGBOX_SIGN
	end

KSaf_SilphSign_Text:
	.string "SILPH CO.\n"
	.string "HEAD OFFICE\p"
	.string "Somebody painted a big red R on it.$"

KSaf_Psychic::
	msgbox KSaf_Psychic_Text, MSGBOX_SIGN
	end

KSaf_Psychic_Text:
	.string "The house of MR. PSYCHIC\n"
	.string "“You were going to knock.”$"

KSaf_FanClub::
	msgbox KSaf_FanClub_Text, MSGBOX_SIGN
	end

KSaf_FanClub_Text:
	.string "The TRAINER FAN CLUB is closed. A note:\n"
	.string "“We only like trainers we know.”$"

KSaf_Locked::
	msgbox KSaf_Locked_Text, MSGBOX_SIGN
	end

KSaf_Locked_Text:
	.string "It is locked. Somebody whispers behind\n"
	.string "the door.$"

KSaf_Dojo::
	msgbox KSaf_Dojo_Text, MSGBOX_SIGN
	end

KSaf_Dojo_Text:
	.string "Locked. Inside, many people are being\n"
	.string "very brave very quietly.$"

KSaf_Gym::
	msgbox KSaf_Gym_Text, MSGBOX_SIGN
	end

KSaf_Gym_Text:
	.string "The door does not open. You feel that\n"
	.string "somebody behind it is smiling.$"

KSaf_Mart::
	msgbox KSaf_Mart_Text, MSGBOX_SIGN
	end

KSaf_Mart_Text:
	.string "“SOLD OUT. TEAM ROCKET bought all the\n"
	.string "snacks.”$"

KSaf_Gate::
	msgbox KSaf_Gate_Text, MSGBOX_SIGN
	end

KSaf_Gate_Text:
	.string "The gate is locked. A guard sits in\n"
	.string "there. He looks terribly thirsty.$"

