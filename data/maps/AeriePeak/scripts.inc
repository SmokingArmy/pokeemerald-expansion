AeriePeak_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Peak_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Peak_OnFrame
	.byte 0

Peak_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_2
	call_if_ge VAR_WIND_STATE, 5, Peak_FriendHere
	end
Peak_FriendHere:
	clearflag FLAG_TEMP_2
	return

Peak_OnFrame:
	map_script_2 VAR_WIND_STATE, 5, Peak_FriendScene
	.2byte 0

Peak_FriendScene::
	lockall
	delay 20
	applymovement LOCALID_PEAK_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, Peak_WalkToFriend
	waitmovement 0
	call Friend_FaceHappy
	msgbox Peak_Friend_1, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox Peak_Friend_2, MSGBOX_DEFAULT
	msgbox Peak_Friend_3, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox Peak_Friend_4, MSGBOX_DEFAULT
	hidemugshot
	setvar VAR_WIND_STATE, 6
	setflag FLAG_MISSION_SKYGYM_DONE
	releaseall
	end
Peak_WalkToFriend:
	walk_down
	walk_down
	step_end

Peak_Friend::
	lock
	faceplayer
	call Friend_FaceHappy
	msgbox Peak_Friend_5, MSGBOX_DEFAULT
	hidemugshot
	release
	end

Peak_Friend_1:
	.string "There you are! I went up right behind\n"
	.string "you. Look! LOOK! It is shaped like a\l"
	.string "kite!$"

Peak_Friend_2:
	.string "It took me two tries. The first time I\n"
	.string "flew into the wrong deck and said hello\l"
	.string "to a very surprised DRAGON TAMER.\p"
	.string "Seven badges, {PLAYER}. Each! One more,\n"
	.string "and the LEAGUE has to let us in.$"

Peak_Friend_3:
	.string "LARK told me something odd. From her\n"
	.string "deck she can see all the way north.\p"
	.string "The snow up there did not melt this\n"
	.string "summer. And at night there is a light\l"
	.string "under the ice. A blue one.$"

Peak_Friend_4:
	.string "That is a problem for warm socks. First\n"
	.string "I go home and show DAD this badge.\l"
	.string "He will want to take it apart!$"

Peak_Friend_5:
	.string "Seven! I keep counting them. Still\n"
	.string "seven!$"

Peak_ToAerie::
	lockall
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_AERIE, 51, 31
	waitstate
	releaseall
	end

Peak_Elder::
	msgbox Peak_Elder_0, MSGBOX_NPC
	end

Peak_Elder_0:
	.string "They pulled it up here in a hundred and\n"
	.string "eight pieces. The left wing arrived a\l"
	.string "year after the right one.$"

Peak_Boy::
	msgbox Peak_Boy_0, MSGBOX_NPC
	end

Peak_Boy_0:
	.string "When I am big I will fly without a\n"
	.string "kite. Mum says I have to finish my soup\l"
	.string "first.$"

Peak_Altaria::
	lock
	faceplayer
	playmoncry SPECIES_ALTARIA, CRY_MODE_NORMAL
	msgbox Peak_Altaria_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Peak_Altaria_0:
	.string "ALTARIA looks at the clouds and hums.\n"
	.string "It is waiting for one it likes.$"

Peak_Swablu::
	lock
	faceplayer
	playmoncry SPECIES_SWABLU, CRY_MODE_NORMAL
	msgbox Peak_Swablu_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Peak_Swablu_0:
	.string "SWABLU polishes the golden wing with\n"
	.string "its cotton. It has a long way to go.$"

