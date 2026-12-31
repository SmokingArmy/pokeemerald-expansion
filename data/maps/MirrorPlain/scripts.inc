MirrorPlain_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MPlain_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, MPlain_OnFrame
	.byte 0

MPlain_OnTransition:
	setflag FLAG_TEMP_2
	setflag FLAG_TEMP_3
	call_if_eq VAR_RING_STATE, 5, RingHQ_ShowMPlainFriend
	call_if_ge VAR_RING_STATE, 10, MPlain_NoTwo
	goto_if_ge VAR_RING_STATE, 10, MPlain_TransitionEnd
	clearflag FLAG_TEMP_2
MPlain_TransitionEnd:
	end
MPlain_NoTwo:
	return
RingHQ_ShowMPlainFriend:
	clearflag FLAG_TEMP_3
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	return

MPlain_OnFrame:
	map_script_2 VAR_RING_STATE, 5, MPlain_Arrive
	map_script_2 VAR_TEMP_1, 0, MPlain_Enter
	.2byte 0

MPlain_FollowGirl:
	createfollowernpc OBJ_EVENT_GFX_RIVAL_MAY_NORMAL, FNPC_ALL, MPlain_FriendTalk, PARTNER_FRIEND_MIA
	return
MPlain_FollowBoy:
	createfollowernpc OBJ_EVENT_GFX_RIVAL_BRENDAN_NORMAL, FNPC_ALL, MPlain_FriendTalk, PARTNER_FRIEND_KAI
	return

@ Every time: the friend is there as long as the two of you are looking
MPlain_Enter::
	setvar VAR_TEMP_1, 1
	goto_if_ge VAR_RING_STATE, 8, MPlain_EnterEnd
	goto_if_lt VAR_RING_STATE, 6, MPlain_EnterEnd
	checkfollowernpc
	goto_if_eq VAR_RESULT, TRUE, MPlain_EnterEnd
	checkplayergender
	call_if_eq VAR_RESULT, MALE, MPlain_FollowGirl
	call_if_eq VAR_RESULT, FEMALE, MPlain_FollowBoy
	callnative UpdateFollowingPokemon
MPlain_EnterEnd:
	end

MPlain_Arrive::
	lockall
	setvar VAR_TEMP_1, 1
	delay 50
	applymovement LOCALID_PLAYER, KSaf_LookAround
	waitmovement LOCALID_PLAYER
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox MPlain_0, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setvar VAR_RING_STATE, 6
	applymovement LOCALID_MPLAIN_FRIEND, MPlain_FriendLooks
	waitmovement LOCALID_MPLAIN_FRIEND
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement LOCALID_PLAYER
	call Friend_FaceHappy
	msgbox MPlain_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_PIN
	delay 20
	call Friend_FaceSet
	msgbox MPlain_2, MSGBOX_DEFAULT
	msgbox MPlain_3, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, MPlain_ArriveBoy
	setfollowernpc LOCALID_MPLAIN_FRIEND, FNPC_ALL, MPlain_FriendTalk, PARTNER_FRIEND_MIA
	goto MPlain_ArriveEnd
MPlain_ArriveBoy:
	setfollowernpc LOCALID_MPLAIN_FRIEND, FNPC_ALL, MPlain_FriendTalk, PARTNER_FRIEND_KAI
MPlain_ArriveEnd:
	callnative UpdateFollowingPokemon
	releaseall
	end
MPlain_FriendLooks:
	jump_in_place_down
	walk_in_place_faster_right
	delay_16
	walk_in_place_faster_left
	step_end

MPlain_FriendTalk::
	lock
	faceplayer
	goto_if_ge VAR_RING_STATE, 7, MPlain_FriendTalk2
	call Friend_FaceSet
	msgbox MPlain_4, MSGBOX_DEFAULT
	hidemugshot
	release
	end
MPlain_FriendTalk2:
	call Friend_FaceHappy
	msgbox MPlain_5, MSGBOX_DEFAULT
	hidemugshot
	release
	end

MPlain_0:
	.string "The sky is… under my feet?$"

MPlain_1:
	.string "Whoa. WHOA. It is water! As flat as a\n"
	.string "mirror, and as deep as my socks!$"

MPlain_2:
	.string "Wait. Look there, in the salt! Boots,\n"
	.string "with a worn left heel. And paws, right\l"
	.string "next to them!\p"
	.string "That is Dad! That is Dad and BISCUIT!$"

MPlain_3:
	.string "But there are others, too. We follow\n"
	.string "only the boots with the paws.\p"
	.string "And stay close. It all looks the same\n"
	.string "out here.$"

MPlain_4:
	.string "One pair of boots and four paws. That\n"
	.string "is all we need to look for.$"

MPlain_5:
	.string "West! He went west! Come on, come on,\n"
	.string "come on!$"

@ The edges of a plain (src/mirror_world.c). VAR_0x8004: which one, VAR_0x8005: where you start on it
Mirror_EventScript_Right::
	lockall
	goto_if_eq VAR_0x8004, 0, MPlain_ToStation
	playse SE_M_MOONLIGHT
	fadescreen FADE_TO_WHITE
	goto_if_eq VAR_0x8004, 1, MPlain_ToLast
	warpsilent MAP_MIRROR_PLAIN, 20, 56
	waitstate
	releaseall
	end
MPlain_ToLast:
	warpsilent MAP_MIRROR_PLAIN, 20, 24
	waitstate
	releaseall
	end
MPlain_ToStation:
	call_if_eq VAR_RING_STATE, 7, MPlain_LetGo
	playse SE_M_MOONLIGHT
	fadescreen FADE_TO_WHITE
	warpsilent MAP_MIRROR_STATION, 23, 31
	waitstate
	releaseall
	end
MPlain_LetGo:
	destroyfollowernpc
	return

Mirror_EventScript_Lost::
	lockall
	playse SE_M_MOONLIGHT
	fadescreen FADE_TO_WHITE
	copyvar VAR_0x8009, VAR_0x8005
	delay 10
	goto_if_ge VAR_RING_STATE, 8, MPlain_LostQuiet
	fadescreen FADE_FROM_WHITE
	call Friend_FaceSet
	random 3
	call_if_eq VAR_RESULT, 0, MPlain_LostA
	call_if_eq VAR_RESULT, 1, MPlain_LostB
	call_if_eq VAR_RESULT, 2, MPlain_LostC
	hidemugshot
	closemessage
	fadescreen FADE_TO_WHITE
MPlain_LostQuiet:
	warpsilent MAP_MIRROR_PLAIN, 20, VAR_0x8009
	waitstate
	releaseall
	end
MPlain_LostA:
	msgbox MPlain_L0, MSGBOX_DEFAULT
	return
MPlain_LostB:
	msgbox MPlain_L1, MSGBOX_DEFAULT
	return
MPlain_LostC:
	msgbox MPlain_L2, MSGBOX_DEFAULT
	return

Mirror_EventScript_Around::
	lockall
	playse SE_M_MOONLIGHT
	fadescreen FADE_TO_WHITE
	copyvar VAR_0x8008, VAR_0x8004
	copyvar VAR_0x8009, VAR_0x8005
	warpsilent MAP_MIRROR_STATION, VAR_0x8008, VAR_0x8009
	waitstate
	releaseall
	end

MPlain_L0:
	.string "Hey… those are OUR footprints! We\n"
	.string "walked in a circle!$"

MPlain_L1:
	.string "There is the same tin again. That was\n"
	.string "the wrong trail.$"

MPlain_L2:
	.string "Nothing. Only sky. Back to the salt, I\n"
	.string "say. One pair of boots, four paws!$"

@ Two people who have been out here too long
MPlain_Two::
	lockall
	playbgm MUS_ENCOUNTER_COOL, FALSE
	@ They come down the plain to wherever you are; nobody may slip past them
	getplayerxy VAR_0x8004, VAR_0x8005
	removeobject LOCALID_MPLAIN_VERN
	removeobject LOCALID_MPLAIN_IDA
	clearflag FLAG_TEMP_2
	subvar VAR_0x8005, 5
	setobjectxyperm LOCALID_MPLAIN_VERN, VAR_0x8004, VAR_0x8005
	addvar VAR_0x8004, 1
	setobjectxyperm LOCALID_MPLAIN_IDA, VAR_0x8004, VAR_0x8005
	addobject LOCALID_MPLAIN_VERN
	addobject LOCALID_MPLAIN_IDA
	applymovement LOCALID_MPLAIN_VERN, Common_Movement_ExclamationMark
	applymovement LOCALID_MPLAIN_IDA, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_MPLAIN_VERN, MPlain_VernComes
	applymovement LOCALID_MPLAIN_IDA, MPlain_IdaComes
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	msgbox MPlain_6, MSGBOX_DEFAULT
	msgbox MPlain_7, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox MPlain_8, MSGBOX_DEFAULT
	hidemugshot
	msgbox MPlain_9, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox MPlain_10, MSGBOX_DEFAULT
	hidemugshot
	msgbox MPlain_11, MSGBOX_DEFAULT
	msgbox MPlain_12, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox MPlain_13, MSGBOX_DEFAULT
	hidemugshot
	closemessage
MPlain_Choose:
	getpartysize
	goto_if_le VAR_RESULT, 3, MPlain_Fight
	special SavePlayerParty
	fadescreen FADE_TO_BLACK
	special ChooseHalfPartyForBattle
	goto_if_ne VAR_RESULT, 0, MPlain_Fight
	special LoadPlayerParty
	goto MPlain_Choose
MPlain_Fight:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, MPlain_FightMia
	call_if_eq VAR_RESULT, FEMALE, MPlain_FightKai
	switch VAR_RESULT
	case 1, MPlain_Won
	fadescreen FADE_TO_BLACK
	destroyfollowernpc
	special SetCB2WhiteOut
	waitstate
	end
MPlain_FightMia:
	multi_2_vs_2 TRAINER_MIRROR_VERN, MPlain_Vern_Lose, TRAINER_MIRROR_IDA, MPlain_Ida_Lose, PARTNER_FRIEND_MIA
	return
MPlain_FightKai:
	multi_2_vs_2 TRAINER_MIRROR_VERN, MPlain_Vern_Lose, TRAINER_MIRROR_IDA, MPlain_Ida_Lose, PARTNER_FRIEND_KAI
	return
MPlain_Won:
	setvar VAR_RING_STATE, 7
	special HealPlayerParty
	msgbox MPlain_14, MSGBOX_DEFAULT
	msgbox MPlain_15, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox MPlain_16, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadedefaultbgm
	releaseall
	end
MPlain_VernComes:
	walk_fast_down
	walk_fast_down
	walk_fast_down
	step_end
MPlain_IdaComes:
	walk_fast_down
	walk_fast_down
	walk_fast_down
	step_end
MPlain_Vern::
	msgbox MPlain_17, MSGBOX_NPC
	end
MPlain_Ida::
	msgbox MPlain_18, MSGBOX_NPC
	end

MPlain_6:
	.string "VERN: People! PEOPLE! IDA, do you see\n"
	.string "them, too?$"

MPlain_7:
	.string "IDA: I see them. On Tuesday I also saw\n"
	.string "a sandwich that sang.$"

MPlain_8:
	.string "You two made all those boot prints!\n"
	.string "What are you doing here?$"

MPlain_9:
	.string "VERN: Work! Find a man, they said. Ask\n"
	.string "him for a few numbers, they said.\p"
	.string "There were ten of us, all in step. The\n"
	.string "others got called back. We were at the\l"
	.string "end of the line.$"

MPlain_10:
	.string "That man is my DAD. Who sent you?$"

MPlain_11:
	.string "IDA: A voice on the phone. It never\n"
	.string "gives a name. It only says: he knows\l"
	.string "the road, and I want the road.$"

MPlain_12:
	.string "VERN: And we quit! Three weeks of\n"
	.string "water! But one thing I miss, more than\l"
	.string "a chair…\p"
	.string "A BATTLE! Two against two! Please?$"

MPlain_13:
	.string "{PLAYER}? Side by side?\p"
	.string "I have waited for that since ROUTE\n"
	.string "103!$"

MPlain_Vern_Lose:
	.string "VERN: That was BEAUTIFUL!$"

MPlain_Ida_Lose:
	.string "IDA: I feel like a person again!$"

MPlain_14:
	.string "IDA: The tracks with the dog go west.\n"
	.string "There are lights at night, and it\l"
	.string "smells of soup.$"

MPlain_15:
	.string "VERN: We never went. We would have had\n"
	.string "to say sorry.\p"
	.string "Your POKéMON look tired. Here, take\n"
	.string "the rest of our medicine.$"

MPlain_16:
	.string "Lights… and SOUP. {PLAYER}, that is\n"
	.string "HIM!$"

MPlain_17:
	.string "VERN: When you find the way out, would\n"
	.string "you shout? Loudly?$"

MPlain_18:
	.string "IDA: The sandwich was in tune. I want\n"
	.string "you to know that.$"

MPlain_Tin1::
	msgbox MPlain_Tin1_0, MSGBOX_SIGN
	end

MPlain_Tin1_0:
	.string "A soup tin. Tomato. Somebody has set it\n"
	.string "down with great care.\p"
	.string "The lid points east.$"

MPlain_Tin2::
	msgbox MPlain_Tin2_0, MSGBOX_SIGN
	end

MPlain_Tin2_0:
	.string "A soup tin. Mushroom. A dog has licked\n"
	.string "it very clean.\p"
	.string "The lid points north.$"

MPlain_Tin3::
	msgbox MPlain_Tin3_0, MSGBOX_SIGN
	end

MPlain_Tin3_0:
	.string "A soup tin. Tomato again. It is still a\n"
	.string "little sticky!\p"
	.string "The lid points west.$"

MPlain_Item1::
	finditem ITEM_STAR_PIECE
	end

