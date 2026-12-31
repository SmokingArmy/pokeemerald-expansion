Crownreach_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Crown_OnTransition
	.byte 0

Crown_OnTransition:
	call_if_eq VAR_CROWN_STATE, 1, Crown_GymMission
	setflag FLAG_TEMP_2
	setflag FLAG_TEMP_3
	call_if_eq VAR_CROWN_STATE, 0, Crown_ShowFriend
	end
Crown_GymMission:
	setflag FLAG_MISSION_DRAGYM_ACTIVE
	return
Crown_ShowFriend:
	clearflag FLAG_TEMP_2
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	return

Crown_ToRoad::
	lockall
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_SUMMIT_ROAD, 24, 5
	waitstate
	releaseall
	end

Crown_AtTheGate::
	lockall
	applymovement LOCALID_CROWN_FRIEND, Common_Movement_ExclamationMark
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	goto Crown_FriendTalk

Crown_Friend::
	lockall
	faceplayer
Crown_FriendTalk:
	call Friend_FaceHappy
	msgbox Crown_Friend_0, MSGBOX_DEFAULT
	call Friend_Face
	msgbox Crown_Friend_1, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox Crown_Friend_2, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, Crown_FriendKai
	trainerbattle_earlyrival TRAINER_CROWN_MIA_4, RIVAL_BATTLE_HEAL_AFTER, Crown_Friend_Lose, Crown_Friend_Win
	goto Crown_FriendDone
Crown_FriendKai:
	trainerbattle_earlyrival TRAINER_CROWN_KAI_4, RIVAL_BATTLE_HEAL_AFTER, Crown_Friend_Lose, Crown_Friend_Win
Crown_FriendDone:
	special HealPlayerParty
	setvar VAR_CROWN_STATE, 1
	setflag FLAG_MISSION_CROWN_DONE
	setflag FLAG_MISSION_DRAGYM_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 31
	call Friend_FaceHappy
	msgbox Crown_Friend_3, MSGBOX_DEFAULT
	call Friend_Face
	msgbox Crown_Friend_4, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_TEMP_2
	removeobject LOCALID_CROWN_FRIEND
	playse SE_EXIT
	delay 30
	fadescreen FADE_FROM_BLACK
	fadedefaultbgm
	releaseall
	end

Crown_Friend_0:
	.string "There you are! Did the GOLEMs get you?\n"
	.string "They got me. FIVE times!$"

Crown_Friend_1:
	.string "I beat the GYM here yesterday. Eight\n"
	.string "badges. I looked at them all night and\l"
	.string "could not sleep.\p"
	.string "And then I thought: they are not worth\n"
	.string "much until I know one thing.$"

Crown_Friend_2:
	.string "Since EVERMERE, we have always been on\n"
	.string "the same side. Today we are not. Show\l"
	.string "me everything, {PLAYER}!$"

Crown_Friend_Lose:
	.string "…Everything. Wow.$"

Crown_Friend_Win:
	.string "Do not hold back because it is me!$"

Crown_Friend_3:
	.string "That was the best battle of my life!\n"
	.string "And I LOST it! Why am I so happy?$"

Crown_Friend_4:
	.string "I am going ahead to train for the\n"
	.string "LEAGUE. Get that badge, and then we\l"
	.string "both walk in there. Promise?\p"
	.string "And if HE shows up again, you call me.\n"
	.string "First me. Then the PROFESSOR. Okay?$"

Crown_Bell::
	lockall
	msgbox Crown_Bell_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Crown_BellNo
	msgbox Crown_Bell_1, MSGBOX_DEFAULT
	closemessage
	special StartBellGame
	waitstate
	goto_if_eq VAR_RESULT, FALSE, Crown_BellNo
	playse SE_M_HEAL_BELL
	delay 34
	playse SE_M_HEAL_BELL
	delay 34
	playse SE_M_HEAL_BELL
	delay 60
	msgbox Crown_Bell_2, MSGBOX_DEFAULT
	goto_if_set FLAG_CROWN_BELL, Crown_BellEnd
	closemessage
	delay 30
	playmoncry SPECIES_DRAGONAIR, CRY_MODE_NORMAL
	fadescreen FADE_TO_WHITE
	clearflag FLAG_TEMP_3
	addobject LOCALID_CROWN_DRAGONAIR
	fadescreen FADE_FROM_WHITE
	waitmoncry
	applymovement LOCALID_PLAYER, Common_Movement_FacePlayer
	msgbox Crown_Bell_3, MSGBOX_DEFAULT
	setflag FLAG_CROWN_BELL
Crown_BellEnd:
	releaseall
	end
Crown_BellNo:
	closemessage
	releaseall
	end

Crown_Dragonair::
	lock
	faceplayer
	playmoncry SPECIES_DRAGONAIR, CRY_MODE_NORMAL
	msgbox Crown_Dragonair_0, MSGBOX_YESNO
	waitmoncry
	goto_if_eq VAR_RESULT, NO, Crown_DragonairNo
	closemessage
	setwildbattle SPECIES_DRAGONAIR, 54, ITEM_DRAGON_SCALE
	dowildbattle
	setflag FLAG_TEMP_3
	removeobject LOCALID_CROWN_DRAGONAIR
	release
	end
Crown_DragonairNo:
	closemessage
	release
	end

Crown_Guard::
	lock
	faceplayer
	goto_if_set FLAG_BADGE08_GET, Crown_GuardWon
	msgbox Crown_Guard_0, MSGBOX_DEFAULT
	release
	end
Crown_GuardWon:
	msgbox Crown_Guard_1, MSGBOX_DEFAULT
	release
	end

Crown_Bell_0:
	.string "A bell, as big as a SNORLAX. A rope\n"
	.string "hangs down from it. Pull?$"

Crown_Bell_1:
	.string "Pull with A each time it swings out\n"
	.string "far to the LEFT. Five good pulls in a\l"
	.string "row, and it will ring.\p"
	.string "Let go with B.$"

Crown_Bell_2:
	.string "The sound rolls down the mountain,\n"
	.string "over the clouds and out to the sea.$"

Crown_Bell_3:
	.string "Something long and blue has come down\n"
	.string "out of the sky. It is listening.$"

Crown_Dragonair_0:
	.string "DRAGONAIR looks at you. It wants to\n"
	.string "know how strong the one is who rang.\p"
	.string "Battle it?$"

Crown_Guard_0:
	.string "You come to challenge the DRAGON GYM.\n"
	.string "It is an honour.\p"
	.string "Do you hear the drums? The old dragon\n"
	.string "is awake. Speak softly, and wipe your\l"
	.string "shoes before you step on its back.$"

Crown_Guard_1:
	.string "You walked over the back of the old\n"
	.string "dragon, and it let you. Not many can\l"
	.string "say that.$"

Crown_BellWoman::
	msgbox Crown_BellWoman_0, MSGBOX_NPC
	end

Crown_BellWoman_0:
	.string "My mother rang it, and her mother, and\n"
	.string "now I am too short for the rope.\p"
	.string "They say the dragons used to come when\n"
	.string "it rang. Give it a try, will you? You\l"
	.string "have strong arms.$"

Crown_Boy::
	msgbox Crown_Boy_0, MSGBOX_NPC
	end

Crown_Boy_0:
	.string "I am going to be a dragon when I grow\n"
	.string "up! …Or a baker.$"

Crown_Woman::
	msgbox Crown_Woman_0, MSGBOX_NPC
	end

Crown_Woman_0:
	.string "The wall is nine hundred years old. It\n"
	.string "has never been attacked. Nobody ever\l"
	.string "made it up the stairs.$"

Crown_Man::
	msgbox Crown_Man_0, MSGBOX_NPC
	end

Crown_Man_0:
	.string "Beyond the mountain lies the POKéMON\n"
	.string "LEAGUE. You can see its lights from the\l"
	.string "blue pagoda on clear nights.$"

Crown_Girl::
	msgbox Crown_Girl_0, MSGBOX_NPC
	end

Crown_Girl_0:
	.string "The black tower has five roofs. The\n"
	.string "LEADER lives under the top one. Because\l"
	.string "of the view!$"

Crown_Dratini::
	lock
	faceplayer
	playmoncry SPECIES_DRATINI, CRY_MODE_NORMAL
	msgbox Crown_Dratini_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Crown_Dratini_0:
	.string "DRATINI has shed its skin again. It\n"
	.string "shows you how nice it looks.$"

Crown_Swablu::
	lock
	faceplayer
	playmoncry SPECIES_SWABLU, CRY_MODE_NORMAL
	msgbox Crown_Swablu_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Crown_Swablu_0:
	.string "SWABLU is dusting the wall. With all of\n"
	.string "itself.$"

Crown_Machoke::
	lock
	faceplayer
	playmoncry SPECIES_MACHOKE, CRY_MODE_NORMAL
	msgbox Crown_Machoke_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Crown_Machoke_0:
	.string "MACHOKE carries the shopping of half\n"
	.string "the town up the stairs. It hums.$"

Crown_Statue::
	msgbox Crown_Statue_0, MSGBOX_SIGN
	end

Crown_Statue_0:
	.string "A dragon of stone. Its nose shines. A\n"
	.string "lot of people must have touched it.$"

Crown_Dragonite::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_DRAGONITE, CRY_MODE_NORMAL
	msgbox Crown_Dragonite_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Crown_Keeper::
	lock
	faceplayer
	goto_if_unset FLAG_BADGE08_GET, Crown_KeeperNoBadges
	goto_if_lt VAR_CROWN_STATE, 18, Crown_KeeperStorm
	msgbox Crown_Keeper_2, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Crown_KeeperNo
	msgbox Crown_Keeper_3, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_DRAGONITE, CRY_MODE_NORMAL
	waitmoncry
	playse SE_M_FLY
	setflag FLAG_MISSION_LEAGUE_ACTIVE
	goto_if_ge VAR_LEAGUE_STATE, 1, Crown_KeeperSquare
	setvar VAR_TORCH, 0
	fadescreen FADE_TO_BLACK
	warpsilent MAP_CHAMPION_HALLS, 22, 59
	waitstate
	release
	end
Crown_KeeperSquare:
	fadescreen FADE_TO_BLACK
	warpsilent MAP_LEAGUE_SQUARE, 26, 41
	waitstate
	release
	end
Crown_KeeperNoBadges:
	msgbox Crown_Keeper_0, MSGBOX_DEFAULT
	release
	end
Crown_KeeperStorm:
	msgbox Crown_Keeper_1, MSGBOX_DEFAULT
	release
	end
Crown_KeeperNo:
	msgbox Crown_Keeper_4, MSGBOX_DEFAULT
	release
	end

Crown_Dragonite_0:
	.string "DRAGONITE puts a wing over you to see\n"
	.string "how heavy you are. Not very.$"

Crown_Keeper_0:
	.string "DRAGONITE and I fly people over to the\n"
	.string "LEAGUE. The old road fell into the sea\l"
	.string "of clouds in my grandfather’s time.\p"
	.string "Eight badges and you may climb on.\n"
	.string "Those are the rules, and it can count.$"

Crown_Keeper_1:
	.string "Eight badges! But we are not flying\n"
	.string "today. Look at the sky: it flickers.\p"
	.string "DRAGONITE has never been wrong about\n"
	.string "the weather. Something is not right up\l"
	.string "there. Come back when it is.$"

Crown_Keeper_2:
	.string "Clear sky, good wind, eight badges. I\n"
	.string "have waited a long time to say this:\p"
	.string "Shall we fly you to the LEAGUE?$"

Crown_Keeper_3:
	.string "Hold on to the horns. NOT the ears.$"

Crown_Keeper_4:
	.string "Take your time. It has been standing\n"
	.string "there for a thousand years.$"

