Route103Coast_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CoastRoute_OnTransition
	.byte 0

CoastRoute_OnTransition:
	call SideQuest_BOTTLEHide
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	call_if_eq VAR_FRIEND_STATE, 0, CoastRoute_FriendHere
	setflag FLAG_TEMP_11
	call_if_eq VAR_TIDEHAVEN_BEACON, 1, CoastRoute_LensHere
	end

CoastRoute_FriendHere:
	clearflag FLAG_TEMP_12
	return

CoastRoute_LensHere:
	clearflag FLAG_TEMP_11
	return

CoastRoute_Lens::
	lockall
	msgbox CoastRoute_Lens_Text1, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message CoastRoute_Lens_Text2
	waitfanfare
	waitbuttonpress
	setvar VAR_TIDEHAVEN_BEACON, 2
	removeobject VAR_LAST_TALKED
	msgbox CoastRoute_Lens_Text3, MSGBOX_DEFAULT
	releaseall
	end

CoastRoute_Lens_Text1:
	.string "A crate, washed up on the sand.\n"
	.string "The label says TIDEHAVEN LIGHT.$"

CoastRoute_Lens_Text2:
	.string "{PLAYER} found the lighthouse LENS!$"

CoastRoute_Lens_Text3:
	.string "Not a scratch on it. The keeper\n"
	.string "in TIDEHAVEN needs this back.$"

CoastRoute_Dale::
	trainerbattle_single TRAINER_COAST_DALE, CoastRoute_Dale_Hi, CoastRoute_Dale_Lose
	msgbox CoastRoute_Dale_After, MSGBOX_AUTOCLOSE
	end

CoastRoute_Dale_Hi:
	.string "Hey! You came down from the lake!\n"
	.string "Then you must be strong!$"

CoastRoute_Dale_Lose:
	.string "Yep. Strong.$"

CoastRoute_Dale_After:
	.string "This road goes all the way to the\n"
	.string "sea. You can smell the salt.$"

CoastRoute_Wren::
	trainerbattle_single TRAINER_COAST_WREN, CoastRoute_Wren_Hi, CoastRoute_Wren_Lose
	msgbox CoastRoute_Wren_After, MSGBOX_AUTOCLOSE
	end

CoastRoute_Wren_Hi:
	.string "I dared myself to battle the next\n"
	.string "person who walked by. Hi!$"

CoastRoute_Wren_Lose:
	.string "A dare is a dare!$"

CoastRoute_Wren_After:
	.string "MAREEP hates sand in its wool.\n"
	.string "I have to brush it every night.$"

CoastRoute_Bram::
	trainerbattle_single TRAINER_COAST_BRAM, CoastRoute_Bram_Hi, CoastRoute_Bram_Lose
	msgbox CoastRoute_Bram_After, MSGBOX_AUTOCLOSE
	end

CoastRoute_Bram_Hi:
	.string "Shore leave is boring, sailor!\n"
	.string "Give me a proper battle!$"

CoastRoute_Bram_Lose:
	.string "Man overboard!$"

CoastRoute_Bram_After:
	.string "My ship is stuck in port. No light\n"
	.string "at night, so nobody sails.$"

CoastRoute_Ollie::
	trainerbattle_single TRAINER_COAST_OLLIE, CoastRoute_Ollie_Hi, CoastRoute_Ollie_Lose
	msgbox CoastRoute_Ollie_After, MSGBOX_AUTOCLOSE
	end

CoastRoute_Ollie_Hi:
	.string "Shh! You're scaring the fish!\n"
	.string "Now you owe me a battle!$"

CoastRoute_Ollie_Lose:
	.string "They all got away…$"

CoastRoute_Ollie_After:
	.string "The creek is good. The sea is\n"
	.string "better. Try both.$"

CoastRoute_Finn::
	trainerbattle_single TRAINER_COAST_FINN, CoastRoute_Finn_Hi, CoastRoute_Finn_Lose
	msgbox CoastRoute_Finn_After, MSGBOX_AUTOCLOSE
	end

CoastRoute_Finn_Hi:
	.string "You found my lookout! Nobody comes\n"
	.string "up here without a fight.$"

CoastRoute_Finn_Lose:
	.string "The view is yours too, then.$"

CoastRoute_Finn_After:
	.string "On a clear night you could see the\n"
	.string "TIDEHAVEN light from here.\p"
	.string "It has been dark all week.$"

CoastRoute_Tuber::
	msgbox CoastRoute_Tuber_Text, MSGBOX_NPC
	end

CoastRoute_Tuber_Text:
	.string "I built a sandcastle with a moat!\n"
	.string "A KRABBY moved in.$"

CoastRoute_Swimmer::
	msgbox CoastRoute_Swimmer_Text, MSGBOX_NPC
	end

CoastRoute_Swimmer_Text:
	.string "Ride a hoverboard over the water\n"
	.string "and you can reach every rock.$"

CoastRoute_Hiker::
	msgbox CoastRoute_Hiker_Text, MSGBOX_NPC
	end

CoastRoute_Hiker_Text:
	.string "ROUTE 103 starts here. Woods first,\n"
	.string "then beach, then TIDEHAVEN.\p"
	.string "Take your time. It is a nice walk.$"

CoastRoute_SignNorth::
	msgbox CoastRoute_SignNorth_Text, MSGBOX_SIGN
	end

CoastRoute_SignNorth_Text:
	.string "ROUTE 103\n"
	.string "{UP_ARROW} EVERMERE   {DOWN_ARROW} TIDEHAVEN$"

CoastRoute_SignBeach::
	msgbox CoastRoute_SignBeach_Text, MSGBOX_SIGN
	end

CoastRoute_SignBeach_Text:
	.string "LONG BEACH\n"
	.string "Please take your trash home.$"

CoastRoute_Friend28::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk28
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk28:
	walk_left
	walk_left
	walk_left
	walk_up
	walk_up
	step_end

CoastRoute_Friend29::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk29
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk29:
	walk_left
	walk_left
	walk_up
	walk_up
	step_end

CoastRoute_Friend30::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk30
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk30:
	walk_left
	walk_up
	walk_up
	step_end

CoastRoute_Friend31::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk31
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk31:
	walk_up
	walk_up
	step_end

CoastRoute_Friend32::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk32
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk32:
	walk_right
	walk_up
	walk_up
	step_end

CoastRoute_Friend33::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk33
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk33:
	walk_right
	walk_right
	walk_up
	walk_up
	step_end

CoastRoute_Friend::
	lock
	faceplayer
	goto CoastRoute_FriendTalk

CoastRoute_FriendTalk:
	call Friend_FaceHappy
	msgbox CoastRoute_Friend_Hi, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox CoastRoute_Friend_Team, MSGBOX_DEFAULT
	closemessage
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, CoastRoute_FriendKai
	trainerbattle_earlyrival TRAINER_FRIEND_MIA_1, RIVAL_BATTLE_HEAL_AFTER, Friend_Lose1, Friend_Win1
	goto CoastRoute_FriendDone
CoastRoute_FriendKai:
	trainerbattle_earlyrival TRAINER_FRIEND_KAI_1, RIVAL_BATTLE_HEAL_AFTER, Friend_Lose1, Friend_Win1
CoastRoute_FriendDone:
	special HealPlayerParty
	setvar VAR_FRIEND_STATE, 1
	call Friend_FaceSad
	msgbox CoastRoute_Friend_Dad, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox CoastRoute_Friend_Bye, MSGBOX_DEFAULT
	hidemugshot
	giveitem ITEM_SUPER_POTION, 3
	closemessage
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendLeaves
	waitmovement 0
	removeobject LOCALID_ROUTE103_FRIEND
	releaseall
	end

CoastRoute_FriendLeaves:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

@ Your friend from next door is the other hero: a girl if you are a boy, a boy if you are a girl
Friend_SetGirl::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_RIVAL_MAY_NORMAL
	return

Friend_SetBoy::
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_RIVAL_BRENDAN_NORMAL
	return

Friend_Face::
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_FaceGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_FaceBoy
	return

Friend_FaceGirl:
	mugshot MUGSHOT_GIRL, MUGSHOT_NEUTRAL
	return

Friend_FaceBoy:
	mugshot MUGSHOT_BOY, MUGSHOT_NEUTRAL
	return

Friend_FaceHappy::
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_FaceHappyGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_FaceHappyBoy
	return

Friend_FaceHappyGirl:
	mugshot MUGSHOT_GIRL, MUGSHOT_HAPPY
	return

Friend_FaceHappyBoy:
	mugshot MUGSHOT_BOY, MUGSHOT_HAPPY
	return

Friend_FaceSet::
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_FaceSetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_FaceSetBoy
	return

Friend_FaceSetGirl:
	mugshot MUGSHOT_GIRL, MUGSHOT_DETERMINED
	return

Friend_FaceSetBoy:
	mugshot MUGSHOT_BOY, MUGSHOT_DETERMINED
	return

Friend_FaceSad::
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_FaceSadGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_FaceSadBoy
	return

Friend_FaceSadGirl:
	mugshot MUGSHOT_GIRL, MUGSHOT_SAD
	return

Friend_FaceSadBoy:
	mugshot MUGSHOT_BOY, MUGSHOT_SAD
	return

CoastRoute_Friend_Hi:
	.string "{PLAYER}! I knew you would come down\n"
	.string "this road sooner or later.\p"
	.string "Look at you, out on a real journey.\n"
	.string "And with a partner like that!$"

CoastRoute_Friend_Team:
	.string "I didn't sit around either.\n"
	.string "I caught a team of my own.\p"
	.string "Come on. Neighbors first, trainers\n"
	.string "second. Show me what you've got!$"

Friend_Lose1:
	.string "Wow… you really got strong!$"

Friend_Win1:
	.string "I won? Don't tell your MOM!$"

CoastRoute_Friend_Dad:
	.string "I'm not only here to train.\p"
	.string "My dad works along this coast. He was\n"
	.string "supposed to call days ago.\p"
	.string "He always calls.$"

CoastRoute_Friend_Bye:
	.string "So I'm asking around in TIDEHAVEN.\n"
	.string "Someone there must have seen him.\p"
	.string "Your team is all patched up. And\n"
	.string "take these, for the road.$"

@ ---- the way to the river road
CoastRoute_SignEast::
	msgbox CoastRoute_SignEast_Text, MSGBOX_SIGN
	end

CoastRoute_SignEast_Text:
	.string "{RIGHT_ARROW} RIVER ROAD, WILLOWMERE\n"
	.string "{DOWN_ARROW} LONG BEACH, TIDEHAVEN$"

CoastRoute_RiverGate::
	lockall
	applymovement LOCALID_ROUTE103_RANGER, Common_Movement_FacePlayer
	waitmovement 0
	goto_if_ge VAR_SIGNAL_STATE, 6, CoastRoute_RiverOpen
	msgbox CoastRoute_Ranger_Closed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, CoastRoute_StepBack
	waitmovement 0
	releaseall
	end

CoastRoute_RiverOpen:
	msgbox CoastRoute_Ranger_Open, MSGBOX_DEFAULT
	setvar VAR_RIVER_STATE, 1
	releaseall
	end

CoastRoute_StepBack:
	walk_left
	step_end

CoastRoute_Ranger::
	lock
	faceplayer
	goto_if_ge VAR_RIVER_STATE, 1, CoastRoute_RangerAfter
	goto_if_ge VAR_SIGNAL_STATE, 6, CoastRoute_RiverOpen
	msgbox CoastRoute_Ranger_Closed, MSGBOX_DEFAULT
	release
	end
CoastRoute_RangerAfter:
	msgbox CoastRoute_Ranger_After, MSGBOX_DEFAULT
	release
	end

CoastRoute_Ranger_Closed:
	.string "Whoa there! The bridge up ahead is\n"
	.string "being repaired. No way across.\p"
	.string "Give us a few days. It is an old\n"
	.string "bridge, and we want it older.$"

CoastRoute_Ranger_Open:
	.string "Good timing! The bridge is done. You\n"
	.string "can walk to WILLOWMERE again.\p"
	.string "Someone your age is camping on the\n"
	.string "far side. Say hi from me.$"

CoastRoute_Ranger_After:
	.string "Follow the road over the bridge.\n"
	.string "You will smell WILLOWMERE before you\l"
	.string "see it. Fresh bread and hay.$"

CoastRoute_RiverEdge::
	lockall
	goto_if_ge VAR_SIGNAL_STATE, 6, CoastRoute_RiverEdgeOpen
	msgbox CoastRoute_RiverEdge_Text, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, CoastRoute_StepBack
	waitmovement 0
	releaseall
	end

CoastRoute_RiverEdgeOpen:
	setvar VAR_RIVER_STATE, 1
	releaseall
	end

CoastRoute_RiverEdge_Text:
	.string "The bridge up ahead is still being\n"
	.string "repaired, and the river runs wild.$"

CoastRoute_Friend22::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk22
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk22:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend23::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk23
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk23:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend24::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk24
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk24:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend25::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk25
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk25:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend26::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk26
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk26:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend27::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk27
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk27:
	walk_fast_left
	walk_fast_left
	walk_fast_left
	walk_fast_up
	walk_fast_up
	walk_fast_up
	face_left
	step_end

CoastRoute_Friend35::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk35
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk35:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend36::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk36
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk36:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend37::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk37
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk37:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend38::
	lockall
	removeobject LOCALID_ROUTE103_FRIEND
	clearflag FLAG_TEMP_12
	setobjectxyperm LOCALID_ROUTE103_FRIEND, 30, 24
	addobject LOCALID_ROUTE103_FRIEND
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk38
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk38:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend39::
	lockall
	removeobject LOCALID_ROUTE103_FRIEND
	clearflag FLAG_TEMP_12
	setobjectxyperm LOCALID_ROUTE103_FRIEND, 31, 24
	addobject LOCALID_ROUTE103_FRIEND
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk39
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk39:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend40::
	lockall
	removeobject LOCALID_ROUTE103_FRIEND
	clearflag FLAG_TEMP_12
	setobjectxyperm LOCALID_ROUTE103_FRIEND, 32, 24
	addobject LOCALID_ROUTE103_FRIEND
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk40
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk40:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend41::
	lockall
	removeobject LOCALID_ROUTE103_FRIEND
	clearflag FLAG_TEMP_12
	setobjectxyperm LOCALID_ROUTE103_FRIEND, 33, 24
	addobject LOCALID_ROUTE103_FRIEND
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk41
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk41:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend42::
	lockall
	removeobject LOCALID_ROUTE103_FRIEND
	clearflag FLAG_TEMP_12
	setobjectxyperm LOCALID_ROUTE103_FRIEND, 34, 24
	addobject LOCALID_ROUTE103_FRIEND
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk42
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk42:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend43::
	lockall
	removeobject LOCALID_ROUTE103_FRIEND
	clearflag FLAG_TEMP_12
	setobjectxyperm LOCALID_ROUTE103_FRIEND, 35, 24
	addobject LOCALID_ROUTE103_FRIEND
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk43
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk43:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend44::
	lockall
	removeobject LOCALID_ROUTE103_FRIEND
	clearflag FLAG_TEMP_12
	setobjectxyperm LOCALID_ROUTE103_FRIEND, 36, 24
	addobject LOCALID_ROUTE103_FRIEND
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk44
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk44:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

CoastRoute_Friend45::
	lockall
	removeobject LOCALID_ROUTE103_FRIEND
	clearflag FLAG_TEMP_12
	setobjectxyperm LOCALID_ROUTE103_FRIEND, 37, 24
	addobject LOCALID_ROUTE103_FRIEND
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk45
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk45:
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	step_end

