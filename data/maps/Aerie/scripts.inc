Aerie_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Aerie_OnTransition
	.byte 0

Aerie_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	call_if_eq VAR_WIND_STATE, 2, Aerie_FirstTime
	clearflag FLAG_TEMP_2
	call_if_ge VAR_WIND_STATE, 5, Aerie_FriendGone
	end
Aerie_FriendGone:
	setflag FLAG_TEMP_2
	return
Aerie_FirstTime:
	setvar VAR_WIND_STATE, 3
	return

Aerie_ToWindward::
	lockall
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_WINDWARD, 76, 8
	waitstate
	releaseall
	end

@ The way to the Gym
Aerie_Bridge::
	lockall
	goto_if_ge VAR_WIND_STATE, 4, Aerie_BridgeOpen
	msgbox Aerie_Bridge_0, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Aerie_StepNorth
	waitmovement 0
	releaseall
	end
Aerie_BridgeOpen:
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_AERIE_PEAK, 8, 8
	waitstate
	releaseall
	end
Aerie_StepNorth:
	walk_up
	step_end

Aerie_Friend::
	lock
	goto_if_ge VAR_WIND_STATE, 4, Aerie_FriendAgain
	call Friend_FaceSet
	msgbox Aerie_Friend_0, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	faceplayer
	applymovement LOCALID_AERIE_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	call Friend_FaceHappy
	msgbox Aerie_Friend_1, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox Aerie_Friend_2, MSGBOX_DEFAULT
	msgbox Aerie_Friend_3, MSGBOX_DEFAULT
	hidemugshot
	setvar VAR_WIND_STATE, 4
	setflag FLAG_MISSION_WIND_DONE
	setflag FLAG_MISSION_SKYGYM_ACTIVE
	release
	end
Aerie_FriendAgain:
	faceplayer
	call Friend_FaceHappy
	msgbox Aerie_Friend_4, MSGBOX_DEFAULT
	hidemugshot
	release
	end

Aerie_Harp::
	lockall
	msgbox Aerie_Harp_0, MSGBOX_DEFAULT
	closemessage
	playse SE_NOTE_C
	delay 26
	playse SE_NOTE_G
	delay 26
	playse SE_NOTE_E
	delay 26
	playse SE_NOTE_C_HIGH
	delay 60
	msgbox Aerie_Harp_1, MSGBOX_DEFAULT
	releaseall
	end

Aerie_Bridge_0:
	.string "The bridge sways far out over the\n"
	.string "valley. On the other side something\l"
	.string "golden shines between the clouds.\p"
	.string "“GYM closed. The LEADER is out, looking\n"
	.string "for a better wind.”$"

Aerie_Friend_0:
	.string "Shh. Listen. It plays by itself.$"

Aerie_Friend_1:
	.string "{PLAYER}! You are LATE! That is one bowl\n"
	.string "of noodles! Two, because I had to wait!$"

Aerie_Friend_2:
	.string "Do you hear those four notes? That is\n"
	.string "what the stone sang. And the band in\l"
	.string "the ring.\p"
	.string "Dad says the people who built the first\n"
	.string "rings came from up here.$"

Aerie_Friend_3:
	.string "I will take on the GYM here, too. And\n"
	.string "this time I am not looking for anybody.\l"
	.string "Just… for me.$"

Aerie_Friend_4:
	.string "The GYM is open! The rope man took the\n"
	.string "sign down. You go first. I still have\l"
	.string "to calm down my knees.$"

Aerie_Harp_0:
	.string "A harp as tall as a house. The wind\n"
	.string "runs its fingers over the strings.$"

Aerie_Harp_1:
	.string "You know this song. You have heard it\n"
	.string "in a stone.$"

Aerie_KiteBoy::
	msgbox Aerie_KiteBoy_0, MSGBOX_NPC
	end

Aerie_KiteBoy_0:
	.string "The yellow one is mine! No, that one!\n"
	.string "No, now it is THAT one!$"

Aerie_Lookout::
	msgbox Aerie_Lookout_0, MSGBOX_NPC
	end

Aerie_Lookout_0:
	.string "Look down. See how the valley moves\n"
	.string "slower than your feet? That is how you\l"
	.string "know that you are high up.\p"
	.string "Forty years, and I still get a tickle\n"
	.string "in my knees.$"

Aerie_Woman::
	msgbox Aerie_Woman_0, MSGBOX_NPC
	end

Aerie_Woman_0:
	.string "Laundry dries in four minutes here. The\n"
	.string "trick is to find it again.$"

Aerie_Ropes::
	msgbox Aerie_Ropes_0, MSGBOX_NPC
	end

Aerie_Ropes_0:
	.string "I check every knot on this bridge,\n"
	.string "every morning. Nine hundred and twelve.\p"
	.string "Nine hundred and eleven are fine.$"

Aerie_Elder::
	msgbox Aerie_Elder_0, MSGBOX_NPC
	end

Aerie_Elder_0:
	.string "Our LEADER? A fine flyer. Never on\n"
	.string "time. Never on the ground, either.$"

Aerie_Girl::
	msgbox Aerie_Girl_0, MSGBOX_NPC
	end

Aerie_Girl_0:
	.string "I dropped a marble once. We heard it\n"
	.string "land the next day!$"

Aerie_Swablu::
	lock
	faceplayer
	playmoncry SPECIES_SWABLU, CRY_MODE_NORMAL
	msgbox Aerie_Swablu_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Aerie_Swablu_0:
	.string "SWABLU sits on your head for a moment.\n"
	.string "It is as light as a hat.$"

Aerie_Pidove::
	lock
	faceplayer
	playmoncry SPECIES_PIDOVE, CRY_MODE_NORMAL
	msgbox Aerie_Pidove_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Aerie_Pidove_0:
	.string "PIDOVE looks at your shoes. No crumbs.\n"
	.string "It looks at you.$"

Aerie_Wooloo::
	lock
	faceplayer
	playmoncry SPECIES_WOOLOO, CRY_MODE_NORMAL
	msgbox Aerie_Wooloo_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Aerie_Wooloo_0:
	.string "There is a string around WOOLOO, and at\n"
	.string "the other end there is a tree. Good.$"

Aerie_Hawlucha::
	lock
	faceplayer
	playmoncry SPECIES_HAWLUCHA, CRY_MODE_NORMAL
	msgbox Aerie_Hawlucha_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Aerie_Hawlucha_0:
	.string "HAWLUCHA spreads its wings and poses.\n"
	.string "It would like you to clap.$"

Aerie_Altaria::
	lock
	faceplayer
	playmoncry SPECIES_ALTARIA, CRY_MODE_NORMAL
	msgbox Aerie_Altaria_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Aerie_Altaria_0:
	.string "ALTARIA hums along with the harp, one\n"
	.string "note lower.$"

Aerie_Sign::
	msgbox Aerie_Sign_0, MSGBOX_SIGN
	end

Aerie_Sign_0:
	.string "AERIE TOWN\n"
	.string "“Mind the edge.”$"

Aerie_Item1::
	finditem ITEM_PP_UP
	end

Aerie_NorthBridge::
	lockall
	goto_if_eq VAR_FROST_STATE, 0, Aerie_NorthShut
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_FROSTLINE_PASS, 28, 69
	waitstate
	releaseall
	end
Aerie_NorthShut:
	msgbox Aerie_NorthShut_0, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Aerie_StepSouth
	waitmovement 0
	releaseall
	end
Aerie_StepSouth:
	walk_down
	step_end

Aerie_NorthShut_0:
	.string "“To FROSTLINE PASS. Bring a scarf.”\p"
	.string "Snow lies on the last planks. There is\n"
	.string "nothing up there for you. Not yet.$"

