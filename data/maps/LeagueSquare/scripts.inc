LeagueSquare_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, League_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, League_OnFrame
	.byte 0

League_OnTransition:
	setflag FLAG_TEMP_2
	call_if_eq VAR_LEAGUE_STATE, 0, League_ShowFriend
	call_if_ge VAR_LEAGUE_STATE, 1, League_FriendWatches
	end
League_FriendWatches:
	call League_ShowFriend
	setobjectxyperm LOCALID_LEAGUE_FRIEND, 26, 39
	setobjectmovementtype LOCALID_LEAGUE_FRIEND, MOVEMENT_TYPE_FACE_LEFT
	return
League_ShowFriend:
	clearflag FLAG_TEMP_2
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	return

League_OnFrame:
	map_script_2 VAR_LEAGUE_STATE, 0, League_Arrive
	.2byte 0

League_Arrive:
	lockall
	delay 40
	applymovement LOCALID_LEAGUE_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_LEAGUE_FRIEND, League_FriendDown
	waitmovement 0
	call Friend_FaceHappy
	msgbox League_Friend_0, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
	msgbox League_Friend_1, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox League_Friend_2, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, League_FriendKai
	trainerbattle_earlyrival TRAINER_LEAGUE_MIA, RIVAL_BATTLE_HEAL_AFTER, League_Friend_Lose, League_Friend_Win
	goto League_FriendDone
League_FriendKai:
	trainerbattle_earlyrival TRAINER_LEAGUE_KAI, RIVAL_BATTLE_HEAL_AFTER, League_Friend_Lose, League_Friend_Win
League_FriendDone:
	special HealPlayerParty
	setvar VAR_LEAGUE_STATE, 1
	call Friend_Face
	msgbox League_Friend_3, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox League_Friend_4, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_LEAGUE_FRIEND, League_FriendAway
	waitmovement 0
	fadedefaultbgm
	releaseall
	end
League_FriendDown:
	walk_down
	walk_down
	walk_down
	step_end
League_FriendAway:
	walk_right
	walk_right
	walk_up
	walk_up
	face_left
	step_end

League_Friend::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_FriendLit
	call Friend_FaceSet
	msgbox League_Friend_5, MSGBOX_DEFAULT
	hidemugshot
	release
	end
League_FriendLit:
	call Friend_FaceHappy
	msgbox League_Friend_6, MSGBOX_DEFAULT
	hidemugshot
	release
	end

League_Bowl::
	lockall
	goto_if_ge VAR_LEAGUE_STATE, 2, League_BowlBurns
	msgbox League_Bowl_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, League_BowlNo
	closemessage
	fadeoutbgm 1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, League_CamUp
	waitmovement LOCALID_CAMERA
	delay 30
	setvar VAR_LEAGUE_STATE, 2
	playse SE_M_FLAMETHROWER
	special PortalFlash
	delay 70
	playbgm MUS_VICTORY_LEAGUE, FALSE
	msgbox League_Bowl_1, MSGBOX_DEFAULT
	msgbox League_Bowl_2, MSGBOX_DEFAULT
	closemessage
	delay 160
	applymovement LOCALID_CAMERA, League_CamDown
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	fadedefaultbgm
	releaseall
	end
League_CamUp:
	walk_slow_up
	walk_slow_up
	walk_slow_up
	step_end
League_CamDown:
	walk_down
	walk_down
	walk_down
	step_end
League_BowlNo:
	closemessage
	releaseall
	end
League_BowlBurns:
	msgbox League_Bowl_3, MSGBOX_DEFAULT
	releaseall
	end

League_Hall::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	goto_if_ge VAR_LEAGUE_STATE, 2, League_GoIn
	call League_HallShut
	closemessage
	applymovement LOCALID_PLAYER, League_StepBack
	waitmovement 0
	releaseall
	end
League_HallShut:
	msgbox League_Hall_0, MSGBOX_DEFAULT
	return
League_HallSoon:
	msgbox League_Hall_1, MSGBOX_DEFAULT
	return
League_StepBack:
	walk_down
	face_up
	step_end

League_Guard::
	lock
	faceplayer
	call_if_lt VAR_LEAGUE_STATE, 2, League_HallShut
	call_if_ge VAR_LEAGUE_STATE, 2, League_HallSoon
	release
	end

League_ToHalls::
	lockall
	playse SE_EXIT
	callnative Torch_Fill
	fadescreen FADE_TO_BLACK
	warpsilent MAP_CHAMPION_HALLS, 22, 6
	waitstate
	releaseall
	end

League_Dragonite::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_DRAGONITE, CRY_MODE_NORMAL
	msgbox League_Dragonite_0, MSGBOX_YESNO
	waitmoncry
	goto_if_eq VAR_RESULT, NO, League_DragoniteNo
	closemessage
	playse SE_M_FLY
	fadescreen FADE_TO_BLACK
	warpsilent MAP_CROWNREACH, 34, 17
	waitstate
League_DragoniteNo:
	release
	end

League_Friend_0:
	.string "You made it! I was up here at sunrise.\n"
	.string "I walked into the lake. Do not laugh.$"

League_Friend_1:
	.string "I am not laughing. Your shoes are\n"
	.string "making a noise, that is all.$"

League_Friend_2:
	.string "We started out as two kids who had the\n"
	.string "same strange dream. Now we stand here\l"
	.string "with eight badges each.\p"
	.string "Before they take us apart in there: one\n"
	.string "more time. Just you and me!$"

League_Friend_Lose:
	.string "Okay. OKAY. Now I know who has to go in\n"
	.string "first.$"

League_Friend_Win:
	.string "Again! You are not going in there like\n"
	.string "that!$"

League_Friend_3:
	.string "You know what? I thought it would hurt.\n"
	.string "It does not.\p"
	.string "I will try next year. This year I want\n"
	.string "to sit in the front row and scream your\l"
	.string "name.$"

League_Friend_4:
	.string "See that bowl? Nobody has lit it for\n"
	.string "nine years. Go on. They are all\l"
	.string "watching!$"

League_Friend_5:
	.string "The BOWL, {PLAYER}! In the middle! You\n"
	.string "cannot miss it, it is as big as a\l"
	.string "SNORLAX!$"

League_Friend_6:
	.string "Did you hear them? They were shouting\n"
	.string "for YOU! I started it, by the way.$"

League_Bowl_0:
	.string "The great bowl of the LEAGUE. It is\n"
	.string "cold, and full of old leaves.\p"
	.string "Light it with the flame you carried all\n"
	.string "the way up here?$"

League_Bowl_1:
	.string "For a moment it is so quiet that you\n"
	.string "can hear the leaves fall.$"

League_Bowl_2:
	.string "And then the whole mountain is\n"
	.string "shouting.$"

League_Bowl_3:
	.string "The great flame. You carried that. You.$"

League_Hall_0:
	.string "GUARD: The doors stay shut until the\n"
	.string "great bowl burns. That is how it has\l"
	.string "always been.$"

League_Hall_1:
	.string "GUARD: What a flame! The doors are\n"
	.string "open. Four of them, one after the\l"
	.string "other. And then ELARA.\p"
	.string "There is a nurse inside. Use her. I did\n"
	.string "not, back then.$"

League_Dragonite_0:
	.string "DRAGONITE waits with folded wings. Fly\n"
	.string "back to CROWNREACH?$"

League_Marigold::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_Marigold_Lit
	msgbox League_Marigold_0, MSGBOX_DEFAULT
	release
	end
League_Marigold_Lit:
	msgbox League_Marigold_1, MSGBOX_DEFAULT
	release
	end

League_Marigold_0:
	.string "MARIGOLD: The girls at home are looking\n"
	.string "after the beehives. I would not have\l"
	.string "missed this for all the honey.$"

League_Marigold_1:
	.string "MARIGOLD: I am not crying. That is\n"
	.string "pollen.$"

League_Delmar::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_Delmar_Lit
	msgbox League_Delmar_0, MSGBOX_DEFAULT
	release
	end
League_Delmar_Lit:
	msgbox League_Delmar_1, MSGBOX_DEFAULT
	release
	end

League_Delmar_0:
	.string "DELMAR: You once swam against my\n"
	.string "current. A flame should be easy.$"

League_Delmar_1:
	.string "DELMAR: Good fire. I say that as a man\n"
	.string "of water.$"

League_Asher::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_Asher_Lit
	msgbox League_Asher_0, MSGBOX_DEFAULT
	release
	end
League_Asher_Lit:
	msgbox League_Asher_1, MSGBOX_DEFAULT
	release
	end

League_Asher_0:
	.string "ASHER: If the bowl does not light, call\n"
	.string "me. I have a furnace on wheels.$"

League_Asher_1:
	.string "ASHER: THAT is a fire! Look at it! LOOK\n"
	.string "AT IT!$"

League_Vesper::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_Vesper_Lit
	msgbox League_Vesper_0, MSGBOX_DEFAULT
	release
	end
League_Vesper_Lit:
	msgbox League_Vesper_1, MSGBOX_DEFAULT
	release
	end

League_Vesper_0:
	.string "VESPER: I looked for tonight in the\n"
	.string "stars. They only said: bring a jacket.$"

League_Vesper_1:
	.string "VESPER: One more star. This time down\n"
	.string "here.$"

League_Lark::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_Lark_Lit
	msgbox League_Lark_0, MSGBOX_DEFAULT
	release
	end
League_Lark_Lit:
	msgbox League_Lark_1, MSGBOX_DEFAULT
	release
	end

League_Lark_0:
	.string "LARK: Wind from the west, very light.\n"
	.string "Perfect for a flame.$"

League_Lark_1:
	.string "LARK: I told the wind to wait outside.\n"
	.string "It is listening, for once.$"

League_Suzu::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_Suzu_Lit
	msgbox League_Suzu_0, MSGBOX_DEFAULT
	release
	end
League_Suzu_Lit:
	msgbox League_Suzu_1, MSGBOX_DEFAULT
	release
	end

League_Suzu_0:
	.string "SUZU: The old dragon slept through your\n"
	.string "battle, you know. For it, that is\l"
	.string "applause.$"

League_Suzu_1:
	.string "SUZU: Breathe slowly. The FOUR can\n"
	.string "smell fear. One of them can, really.$"

League_Ziva::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_Ziva_Lit
	msgbox League_Ziva_0, MSGBOX_DEFAULT
	release
	end
League_Ziva_Lit:
	msgbox League_Ziva_1, MSGBOX_DEFAULT
	release
	end

League_Ziva_0:
	.string "ZIVA: I closed the arcade for this. The\n"
	.string "whole arcade! Do you know what that\l"
	.string "costs?$"

League_Ziva_1:
	.string "ZIVA: Okay, worth it. My gym has more\n"
	.string "lights, though.$"

League_Boy::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_Boy_Lit
	msgbox League_Boy_0, MSGBOX_DEFAULT
	release
	end
League_Boy_Lit:
	msgbox League_Boy_1, MSGBOX_DEFAULT
	release
	end

League_Boy_0:
	.string "Is that the one? Is that really the\n"
	.string "one? They look so NORMAL!$"

League_Boy_1:
	.string "I want to do that, too! With a flame!\n"
	.string "And then WIN!$"

League_Girl::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_Girl_Lit
	msgbox League_Girl_0, MSGBOX_DEFAULT
	release
	end
League_Girl_Lit:
	msgbox League_Girl_1, MSGBOX_DEFAULT
	release
	end

League_Girl_0:
	.string "ELARA has been CHAMPION since before I\n"
	.string "was born. She walked in with a CATERPIE\l"
	.string "on her shoulder.$"

League_Girl_1:
	.string "ELARA stood at the window just now. I\n"
	.string "saw her! She was smiling!$"

League_Granny::
	lock
	faceplayer
	goto_if_ge VAR_LEAGUE_STATE, 2, League_Granny_Lit
	msgbox League_Granny_0, MSGBOX_DEFAULT
	release
	end
League_Granny_Lit:
	msgbox League_Granny_1, MSGBOX_DEFAULT
	release
	end

League_Granny_0:
	.string "I have seen nine of them walk up here\n"
	.string "and turn round. Eat something first,\l"
	.string "dear.$"

League_Granny_1:
	.string "That is the way. Now eat something.$"

League_Stall1::
	msgbox League_Stall1_0, MSGBOX_NPC
	end

League_Stall1_0:
	.string "Roasted berries! Hot! They burn your\n"
	.string "tongue, but you will not regret it!\p"
	.string "For the one with the flame? Oh, no.\n"
	.string "Your money is no good here.$"

League_Stall2::
	msgbox League_Stall2_0, MSGBOX_NPC
	end

League_Stall2_0:
	.string "Flags! Little flags! I painted your\n"
	.string "name on them last night. I hope it is\l"
	.string "spelled right.$"

League_Pikachu::
	lock
	faceplayer
	playmoncry SPECIES_PIKACHU, CRY_MODE_NORMAL
	msgbox League_Pikachu_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

League_Pikachu_0:
	.string "PIKACHU waves a small paper flag.$"

League_Wiggly::
	lock
	faceplayer
	playmoncry SPECIES_WIGGLYTUFF, CRY_MODE_NORMAL
	msgbox League_Wiggly_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

League_Wiggly_0:
	.string "WIGGLYTUFF is practising the song for\n"
	.string "the winner. You feel a little sleepy.$"

League_GoIn:
	playse SE_DOOR
	fadescreen FADE_TO_BLACK
	warpsilent MAP_PALACE_LOBBY, 10, 14
	waitstate
	releaseall
	end
