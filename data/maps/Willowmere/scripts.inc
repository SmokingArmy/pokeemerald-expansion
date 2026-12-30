Willowmere_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Willowmere_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Willowmere_OnLoad
	.byte 0

Willowmere_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	setflag FLAG_TEMP_15
	setflag FLAG_TEMP_16
	setvar VAR_TEMP_8, 0
	call_if_unset FLAG_MISSION_TRAIL_DONE, Willowmere_HungryHere
	call_if_set FLAG_MISSION_TRAIL_DONE, Willowmere_FedHere
	call_if_eq VAR_RIVER_STATE, 3, Willowmere_AfterGym
	call_if_ge VAR_RIVER_STATE, 5, Willowmere_GuardAside
	end

Willowmere_GuardAside:
	setobjectxyperm LOCALID_WILLOWMERE_GUARD, 68, 21
	setobjectmovementtype LOCALID_WILLOWMERE_GUARD, MOVEMENT_TYPE_FACE_DOWN
	return

Willowmere_HungryHere:
	clearflag FLAG_TEMP_15
	return

Willowmere_FedHere:
	clearflag FLAG_TEMP_16
	return

Willowmere_AfterGym:
	goto_if_unset FLAG_BADGE04_GET, Willowmere_NotYet
	clearflag FLAG_TEMP_12
	setvar VAR_TEMP_8, 1
Willowmere_NotYet:
	return

Willowmere_OnLoad:
	call_if_set FLAG_TRAIL_BOWL_1, Willowmere_Full1
	call_if_set FLAG_TRAIL_BOWL_2, Willowmere_Full2
	call_if_set FLAG_TRAIL_BOWL_3, Willowmere_Full3
	call_if_set FLAG_TRAIL_BOWL_4, Willowmere_Full4
	end

Willowmere_Full1:
	setmetatile 61, 41, 409, TRUE
	return

Willowmere_Full2:
	setmetatile 58, 26, 409, TRUE
	return

Willowmere_Full3:
	setmetatile 38, 23, 409, TRUE
	return

Willowmere_Full4:
	setmetatile 21, 19, 409, TRUE
	return

Willowmere_Bowl1::
	lockall
	goto_if_set FLAG_TRAIL_BOWL_1, Willowmere_BowlFull
	goto_if_unset FLAG_MISSION_TRAIL_ACTIVE, Willowmere_BowlEmpty
	setflag FLAG_TRAIL_BOWL_1
	call Willowmere_Full1
	goto Willowmere_BowlFill

Willowmere_Bowl2::
	lockall
	goto_if_set FLAG_TRAIL_BOWL_2, Willowmere_BowlFull
	goto_if_unset FLAG_MISSION_TRAIL_ACTIVE, Willowmere_BowlEmpty
	setflag FLAG_TRAIL_BOWL_2
	call Willowmere_Full2
	goto Willowmere_BowlFill

Willowmere_Bowl3::
	lockall
	goto_if_set FLAG_TRAIL_BOWL_3, Willowmere_BowlFull
	goto_if_unset FLAG_MISSION_TRAIL_ACTIVE, Willowmere_BowlEmpty
	setflag FLAG_TRAIL_BOWL_3
	call Willowmere_Full3
	goto Willowmere_BowlFill

Willowmere_Bowl4::
	lockall
	goto_if_set FLAG_TRAIL_BOWL_4, Willowmere_BowlFull
	goto_if_unset FLAG_MISSION_TRAIL_ACTIVE, Willowmere_BowlEmpty
	setflag FLAG_TRAIL_BOWL_4
	call Willowmere_Full4
	goto Willowmere_BowlFill

Willowmere_BowlFill:
	playse SE_BERRY_BLENDER
	special DrawWholeMapView
	addvar VAR_TRAIL_COUNT, 1
	delay 20
	goto_if_ge VAR_TRAIL_COUNT, 4, Willowmere_BowlAll
	setvar VAR_TEMP_1, 4
	copyvar VAR_TEMP_2, VAR_TRAIL_COUNT
	subvar VAR_TEMP_1, VAR_TEMP_2
	buffernumberstring STR_VAR_1, VAR_TEMP_1
	msgbox Willowmere_Bowl_Left, MSGBOX_DEFAULT
	releaseall
	end
Willowmere_BowlAll:
	playfanfare MUS_OBTAIN_ITEM
	message Willowmere_Bowl_All
	waitfanfare
	waitbuttonpress
	releaseall
	end
Willowmere_BowlFull:
	msgbox Willowmere_Bowl_Full, MSGBOX_DEFAULT
	releaseall
	end
Willowmere_BowlEmpty:
	msgbox Willowmere_Bowl_Empty, MSGBOX_DEFAULT
	releaseall
	end

Willowmere_Bowl_Left:
	.string "{PLAYER} filled the bowl with apples.\n"
	.string "Bowls still empty: {STR_VAR_1}$"

Willowmere_Bowl_All:
	.string "The last bowl is full! The trail runs\n"
	.string "all the way to the willow grove.\p"
	.string "Better tell the farmer.$"

Willowmere_Bowl_Full:
	.string "Red apples, piled high.$"

Willowmere_Bowl_Empty:
	.string "An empty wooden bowl. It smells\n"
	.string "like apples.$"

Willowmere_Farmer::
	lock
	faceplayer
	goto_if_set FLAG_MISSION_TRAIL_DONE, Willowmere_FarmerAfter
	goto_if_set FLAG_MISSION_TRAIL_ACTIVE, Willowmere_FarmerWait
	msgbox Willowmere_Farmer_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Willowmere_FarmerNo
	setflag FLAG_MISSION_TRAIL_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 11
	msgbox Willowmere_Farmer_Yes, MSGBOX_DEFAULT
	release
	end
Willowmere_FarmerNo:
	msgbox Willowmere_Farmer_No, MSGBOX_DEFAULT
	release
	end
Willowmere_FarmerWait:
	goto_if_ge VAR_TRAIL_COUNT, 4, Willowmere_Parade
	msgbox Willowmere_Farmer_Wait, MSGBOX_DEFAULT
	release
	end

Willowmere_Parade:
	msgbox Willowmere_Farmer_Look, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_WILLOWMERE_FARMER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement LOCALID_WILLOWMERE_HUNGRY_1, Common_Movement_ExclamationMark
	applymovement LOCALID_WILLOWMERE_HUNGRY_2, Common_Movement_ExclamationMark
	applymovement LOCALID_WILLOWMERE_HUNGRY_3, Common_Movement_ExclamationMark
	waitmovement 0
	waitse
	playmoncry SPECIES_PACHIRISU, CRY_MODE_NORMAL
	delay 20
	applymovement LOCALID_WILLOWMERE_HUNGRY_1, Willowmere_March1
	applymovement LOCALID_WILLOWMERE_HUNGRY_2, Willowmere_March2
	applymovement LOCALID_WILLOWMERE_HUNGRY_3, Willowmere_March3
	waitmovement 0
	waitmoncry
	removeobject LOCALID_WILLOWMERE_HUNGRY_1
	removeobject LOCALID_WILLOWMERE_HUNGRY_2
	removeobject LOCALID_WILLOWMERE_HUNGRY_3
	faceplayer
	setflag FLAG_MISSION_TRAIL_DONE
	msgbox Willowmere_Farmer_Thanks, MSGBOX_DEFAULT
	giveitem ITEM_MIRACLE_SEED
	giveitem ITEM_SITRUS_BERRY, 5
	setflag FLAG_ORCHARD_THANKS
Willowmere_FarmerAfter:
	msgbox Willowmere_Farmer_After, MSGBOX_DEFAULT
	release
	end

Willowmere_March1:
	jump_in_place_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

Willowmere_March2:
	jump_in_place_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

Willowmere_March3:
	jump_in_place_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

Willowmere_Farmer_Ask:
	.string "See those three? They nibble on every\n"
	.string "apple before I can pick it.\p"
	.string "I cannot be mad at them. They are\n"
	.string "hungry, that is all.\p"
	.string "There is fruit for them in the willow\n"
	.string "grove, past the POKéMON CENTER. They\l"
	.string "just do not know it. Can you help?$"

Willowmere_Farmer_Yes:
	.string "You can? Take this basket of apples!\p"
	.string "I put out four wooden bowls between\n"
	.string "here and the grove. Fill them, and\l"
	.string "their noses will do the rest.$"

Willowmere_Farmer_No:
	.string "I understand. I will count apples and\n"
	.string "sigh a little.$"

Willowmere_Farmer_Wait:
	.string "Four bowls: one right here, one near\n"
	.string "the canal, one below the mill, and\l"
	.string "one on the way to the grove.$"

Willowmere_Farmer_Look:
	.string "All four? Wait. Look at their noses!$"

Willowmere_Farmer_Thanks:
	.string "There they go! In a line, too. Like\n"
	.string "little customers.\p"
	.string "You are welcome in my orchard any\n"
	.string "time. Here, take these.$"

Willowmere_Farmer_After:
	.string "They come by on Sundays and leave\n"
	.string "nuts on my doorstep. I think it is\l"
	.string "rent.$"

Willowmere_Hungry::
	lock
	faceplayer
	playse SE_BALL_BOUNCE_1
	msgbox Willowmere_Hungry_Text, MSGBOX_DEFAULT
	release
	end

Willowmere_Fed::
	lock
	faceplayer
	playse SE_BALL_BOUNCE_1
	msgbox Willowmere_Fed_Text, MSGBOX_DEFAULT
	release
	end

Willowmere_Miltank::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_MILTANK, CRY_MODE_NORMAL
	msgbox Willowmere_Miltank_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Willowmere_Hungry_Text:
	.string "It is staring at an apple. The apple\n"
	.string "is already half gone.$"

Willowmere_Fed_Text:
	.string "Its cheeks are full. It looks very\n"
	.string "pleased with itself.$"

Willowmere_Miltank_Text:
	.string "MILTANK: Moooh!$"

Willowmere_FriendScene::
	lockall
	setvar VAR_TEMP_8, 2
	playse SE_PIN
	applymovement LOCALID_WILLOWMERE_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_WILLOWMERE_FRIEND, Common_Movement_FacePlayer
	waitmovement 0
	goto Willowmere_FriendTalk

Willowmere_Friend::
	lock
	faceplayer
Willowmere_FriendTalk:
	call Friend_FaceHappy
	msgbox Willowmere_Friend_Badge, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox Willowmere_Friend_Notes, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox Willowmere_Friend_Dinner, MSGBOX_YESNO
	hidemugshot
	goto_if_eq VAR_RESULT, NO, Willowmere_FriendLater
	closemessage
	setvar VAR_RIVER_STATE, 4
	warp MAP_RIVER_ROAD, 52, 11
	waitstate
	releaseall
	end
Willowmere_FriendLater:
	msgbox Willowmere_Friend_Later, MSGBOX_DEFAULT
	releaseall
	end

Willowmere_Friend_Badge:
	.string "{PLAYER}! You have dirt on your nose\n"
	.string "and a BADGE in your hand.\p"
	.string "So it went well!$"

Willowmere_Friend_Notes:
	.string "I read the notebook twice. Dad drew\n"
	.string "the station up there very carefully.\p"
	.string "And next to it: “Check it yourself.\n"
	.string "Trust the ground, not the paper.”$"

Willowmere_Friend_Dinner:
	.string "But the road is closed, and I am\n"
	.string "starving. Dinner at the camp?$"

Willowmere_Friend_Later:
	.string "Okay, but hurry! I can hear my own\n"
	.string "stomach. Can you?$"

Willowmere_Welcome::
	msgbox Willowmere_Welcome_Text, MSGBOX_NPC
	end

Willowmere_Welcome_Text:
	.string "Welcome to WILLOWMERE! If you ate it\n"
	.string "today, it probably grew here.$"

Willowmere_WellGirl::
	msgbox Willowmere_WellGirl_Text, MSGBOX_NPC
	end

Willowmere_WellGirl_Text:
	.string "A man fixed our well last month. He\n"
	.string "drew it first, from all sides!\p"
	.string "Then he left without saying bye.$"

Willowmere_Gardener::
	msgbox Willowmere_Gardener_Text, MSGBOX_NPC
	end

Willowmere_Gardener_Text:
	.string "Cabbages in front, sprouts behind.\n"
	.string "They argue if you mix them.$"

Willowmere_Runner::
	msgbox Willowmere_Runner_Text, MSGBOX_NPC
	end

Willowmere_Runner_Text:
	.string "I run to the barn and back until the\n"
	.string "bread is done!$"

Willowmere_MillLady::
	msgbox Willowmere_MillLady_Text, MSGBOX_NPC
	end

Willowmere_MillLady_Text:
	.string "The mill has turned every day of my\n"
	.string "life. If it stops, I am late.\p"
	.string "Old HOLLIS lives inside. He measured\n"
	.string "half the world and forgets his hat.$"

Willowmere_Pond::
	msgbox Willowmere_Pond_Text, MSGBOX_NPC
	end

Willowmere_Pond_Text:
	.string "There is something big in this pond.\n"
	.string "It splashed me. On purpose!$"

Willowmere_GymFan::
	msgbox Willowmere_GymFan_Text, MSGBOX_NPC
	end

Willowmere_GymFan_Text:
	.string "MARIGOLD talks to every plant in the\n"
	.string "GYM. They all have names!\p"
	.string "The tall one is called TALL ONE.$"

Willowmere_Road::
	lock
	faceplayer
	goto_if_ge VAR_RIVER_STATE, 5, Willowmere_RoadSoon
	msgbox Willowmere_Road_Text, MSGBOX_DEFAULT
	release
	end
Willowmere_RoadSoon:
	msgbox Willowmere_Road_Soon, MSGBOX_DEFAULT
	release
	end

Willowmere_Road_Text:
	.string "Sorry, the mountain road is closed.\n"
	.string "Half a hill came down on it.\p"
	.string "We are clearing the rocks. The big\n"
	.string "ones take a while.$"

Willowmere_Road_Soon:
	.string "The road is open again! Up you go.\p"
	.string "Watch out for the steam vents. And\n"
	.string "the train is stuck, so it is a walk.$"

Willowmere_SignTown::
	msgbox Willowmere_SignTown_Text, MSGBOX_SIGN
	end

Willowmere_SignTown_Text:
	.string "WILLOWMERE\n"
	.string "Everything here has roots.$"

Willowmere_SignGym::
	msgbox Willowmere_SignGym_Text, MSGBOX_SIGN
	end

Willowmere_SignGym_Text:
	.string "WILLOWMERE POKéMON GYM\n"
	.string "LEADER: MARIGOLD\l"
	.string "“Patience, water, sunshine!”$"

Willowmere_SignFields::
	msgbox Willowmere_SignFields_Text, MSGBOX_SIGN
	end

Willowmere_SignFields_Text:
	.string "Please walk around the vegetables.\n"
	.string "They were here first.$"

Willowmere_Well::
	msgbox Willowmere_Well_Text, MSGBOX_SIGN
	end

Willowmere_Well_Text:
	.string "The water is cold and clear. A coin\n"
	.string "glitters at the bottom.$"

Willowmere_StallBread::
	lockall
	message gText_HowMayIServeYou
	waitmessage
	pokemart Willowmere_StallBreadItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	releaseall
	end

	.align 2
Willowmere_StallBreadItems:
	.2byte ITEM_FRESH_WATER
	.2byte ITEM_LEMONADE
	.2byte ITEM_MOOMOO_MILK
	.2byte ITEM_SWEET_HEART
	.2byte ITEM_ORAN_BERRY
	pokemartlistend

Willowmere_StallSeeds::
	lockall
	message gText_HowMayIServeYou
	waitmessage
	pokemart Willowmere_StallSeedsItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	releaseall
	end

	.align 2
Willowmere_StallSeedsItems:
	.2byte ITEM_PECHA_BERRY
	.2byte ITEM_CHERI_BERRY
	.2byte ITEM_LEPPA_BERRY
	.2byte ITEM_ABSORB_BULB
	.2byte ITEM_HEAL_POWDER
	.2byte ITEM_ENERGY_ROOT
	pokemartlistend

