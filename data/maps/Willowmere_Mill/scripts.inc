Willowmere_Mill_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, WillowMill_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, WillowMill_OnFrame
	.byte 0

WillowMill_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	call_if_eq VAR_RIVER_STATE, 2, WillowMill_FriendHere
	call_if_eq VAR_RIVER_STATE, 3, WillowMill_FriendHere
	end
WillowMill_FriendHere:
	goto_if_set FLAG_BADGE04_GET, WillowMill_FriendOut
	clearflag FLAG_TEMP_12
	return
WillowMill_FriendOut:
	goto_if_eq VAR_RIVER_STATE, 3, WillowMill_FriendGone
	clearflag FLAG_TEMP_12
WillowMill_FriendGone:
	return

WillowMill_OnFrame:
	map_script_2 VAR_RIVER_STATE, 2, WillowMill_Scene
	.2byte 0

WillowMill_Scene::
	lockall
	delay 20
	applymovement LOCALID_MILL_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_MILL_FRIEND, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	call Friend_FaceHappy
	msgbox WillowMill_1, MSGBOX_DEFAULT
	hidemugshot
	msgbox WillowMill_2, MSGBOX_DEFAULT
	call Friend_Face
	msgbox WillowMill_3, MSGBOX_DEFAULT
	hidemugshot
	msgbox WillowMill_4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MILL_FRIEND, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	delay 20
	playfanfare MUS_OBTAIN_ITEM
	message WillowMill_5
	waitfanfare
	waitbuttonpress
	call Friend_FaceSad
	msgbox WillowMill_6, MSGBOX_DEFAULT
	hidemugshot
	msgbox WillowMill_7, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MILL_FRIEND, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	call Friend_FaceSet
	msgbox WillowMill_8, MSGBOX_DEFAULT
	hidemugshot
	msgbox WillowMill_9, MSGBOX_DEFAULT
	setflag FLAG_MISSION_SURVEYOR_DONE
	setflag FLAG_MISSION_ROOTS_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 10
	setvar VAR_RIVER_STATE, 3
	call Friend_FaceHappy
	msgbox WillowMill_10, MSGBOX_DEFAULT
	hidemugshot
	releaseall
	end

WillowMill_Friend::
	lock
	faceplayer
	call Friend_FaceSet
	msgbox WillowMill_FriendAfter, MSGBOX_DEFAULT
	hidemugshot
	release
	end

WillowMill_Hollis::
	lock
	faceplayer
	goto_if_ge VAR_RIVER_STATE, 3, WillowMill_HollisAfter
	msgbox WillowMill_Hollis_Before, MSGBOX_DEFAULT
	release
	end
WillowMill_HollisAfter:
	msgbox WillowMill_Hollis_After, MSGBOX_DEFAULT
	release
	end

WillowMill_1:
	.string "{PLAYER}! You found it! This is\n"
	.string "HOLLIS. He knew my dad!$"

WillowMill_2:
	.string "HOLLIS: Knew him? I taught him to\n"
	.string "hold a ruler.\p"
	.string "Best surveyor this valley ever had.\n"
	.string "Terrible singer.$"

WillowMill_3:
	.string "What did you two measure? He never\n"
	.string "told me about it.$"

WillowMill_4:
	.string "HOLLIS: Not roads. The old machines\n"
	.string "the LEAGUE keeps under its GYMS.\p"
	.string "Each one had to stand on one exact\n"
	.string "spot. Not a step to the left.\p"
	.string "“HOLLIS,” he used to say, “it is a\n"
	.string "net. And the machines are the knots.”\p"
	.string "He was here a month ago. He copied my\n"
	.string "oldest map and would not say why.\p"
	.string "But he left something, in case his\n"
	.string "kid came asking.$"

WillowMill_5:
	.string "Your friend was given the FIELD\n"
	.string "NOTES!$"

WillowMill_6:
	.string "…That is his handwriting.\p"
	.string "He even drew my face in the corner.\n"
	.string "He always gets my nose wrong.$"

WillowMill_7:
	.string "HOLLIS: Take your time, kid.$"

WillowMill_8:
	.string "There is a mark up in the mountains.\n"
	.string "A station, and three question marks.\p"
	.string "He was going there. So I am too.$"

WillowMill_9:
	.string "HOLLIS: The mountain road is buried\n"
	.string "under rocks. And the wardens only\l"
	.string "let proven trainers through.\p"
	.string "The GYM is across the canal. Start\n"
	.string "there.$"

WillowMill_10:
	.string "You take the GYM, I take the notes.\n"
	.string "I will find you when I know more!$"

WillowMill_FriendAfter:
	.string "Page forty. He counted his steps from\n"
	.string "here to the ridge. All of them.$"

WillowMill_Hollis_Before:
	.string "HOLLIS: Mind the big wheel. It has\n"
	.string "been turning longer than I have.$"

WillowMill_Hollis_After:
	.string "HOLLIS: Trust the ground, not the\n"
	.string "paper. I taught him that too.\p"
	.string "I hope he remembers it.$"

