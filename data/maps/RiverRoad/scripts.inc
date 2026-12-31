@ Chapter 3 starts here. VAR_RIVER_STATE is described in constants/vars.h.
RiverRoad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, RiverRoad_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, RiverRoad_OnFrame
	.byte 0

RiverRoad_OnFrame:
	map_script_2 VAR_RIVER_STATE, 4, RiverRoad_Evening
	map_script_2 VAR_RIVER_STATE, 5, RiverRoad_Morning
	.2byte 0

RiverRoad_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	call_if_eq VAR_RIVER_STATE, 1, RiverRoad_FriendHere
	call_if_eq VAR_RIVER_STATE, 4, RiverRoad_EveningHere
	end

RiverRoad_FriendHere:
	clearflag FLAG_TEMP_12
	return

RiverRoad_EveningHere:
	clearflag FLAG_TEMP_12
	setweather WEATHER_SHADE
	return

RiverRoad_Camp11::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampWalk11
	waitmovement 0
	goto RiverRoad_CampTalk

RiverRoad_CampWalk11:
	walk_right
	walk_right
	step_end

RiverRoad_Camp12::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampWalk12
	waitmovement 0
	goto RiverRoad_CampTalk

RiverRoad_CampWalk12:
	walk_up
	walk_right
	walk_right
	step_end

RiverRoad_Camp13::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampWalk13
	waitmovement 0
	goto RiverRoad_CampTalk

RiverRoad_CampWalk13:
	walk_up
	walk_up
	walk_right
	walk_right
	step_end

RiverRoad_Camp14::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampWalk14
	waitmovement 0
	goto RiverRoad_CampTalk

RiverRoad_CampWalk14:
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	step_end

RiverRoad_Camp15::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampWalk15
	waitmovement 0
	goto RiverRoad_CampTalk

RiverRoad_CampWalk15:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	step_end

RiverRoad_Camp16::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampWalk16
	waitmovement 0
	goto RiverRoad_CampTalk

RiverRoad_CampWalk16:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	step_end

RiverRoad_Camp17::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampWalk17
	waitmovement 0
	goto RiverRoad_CampTalk

RiverRoad_CampWalk17:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_right
	walk_right
	step_end

RiverRoad_Friend::
	lock
	faceplayer
	goto_if_eq VAR_RIVER_STATE, 1, RiverRoad_CampTalk
	call Friend_FaceHappy
	msgbox RiverRoad_Friend_Later, MSGBOX_DEFAULT
	hidemugshot
	release
	end

RiverRoad_CampTalk:
	call Friend_FaceHappy
	msgbox RiverRoad_Friend_Hi, MSGBOX_DEFAULT
	call Friend_Face
	msgbox RiverRoad_Friend_Mill, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox RiverRoad_Friend_Battle, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, RiverRoad_FriendKai
	trainerbattle_earlyrival TRAINER_FRIEND_MIA_3, RIVAL_BATTLE_HEAL_AFTER, Friend_Lose3, Friend_Win3
	goto RiverRoad_FriendDone
RiverRoad_FriendKai:
	trainerbattle_earlyrival TRAINER_FRIEND_KAI_3, RIVAL_BATTLE_HEAL_AFTER, Friend_Lose3, Friend_Win3
RiverRoad_FriendDone:
	special HealPlayerParty
	setvar VAR_RIVER_STATE, 2
	setflag FLAG_MISSION_SURVEYOR_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 9
	call Friend_FaceHappy
	msgbox RiverRoad_Friend_Stew, MSGBOX_DEFAULT
	call Friend_Face
	msgbox RiverRoad_Friend_Go, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadedefaultbgm
	releaseall
	end

RiverRoad_Fire::
	lockall
	goto_if_lt VAR_RIVER_STATE, 2, RiverRoad_FireLook
	msgbox RiverRoad_Fire_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RiverRoad_FireNo
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox RiverRoad_Fire_Rested, MSGBOX_DEFAULT
RiverRoad_FireNo:
	releaseall
	end
RiverRoad_FireLook:
	msgbox RiverRoad_Fire_Look, MSGBOX_DEFAULT
	releaseall
	end

RiverRoad_Friend_Hi:
	.string "{PLAYER}! Over here! Mind the soup.\p"
	.string "You made it! Do you like my camp?\n"
	.string "I only fell in the river once.$"

RiverRoad_Friend_Mill:
	.string "I found out something. WILLOWMERE is\n"
	.string "just down this road, and an old\l"
	.string "surveyor lives in its mill.\p"
	.string "He and my dad worked together. For\n"
	.string "years! I never even heard his name.$"

RiverRoad_Friend_Battle:
	.string "I want to go and ask him. But my\n"
	.string "hands are shaking a little.\p"
	.string "Battle me first? It always helps.$"

Friend_Lose3:
	.string "Okay. My hands are fine now!$"

Friend_Win3:
	.string "Ha! And I did it on an empty stomach!$"

RiverRoad_Friend_Stew:
	.string "Good battle! Your team earned some\n"
	.string "soup. Mine too.\p"
	.string "You can always rest at this fire. I\n"
	.string "will leave the wood here.$"

RiverRoad_Friend_Go:
	.string "Go on ahead. I will pack up and meet\n"
	.string "you at the mill in WILLOWMERE.\p"
	.string "It is the big thing that spins.$"

RiverRoad_Friend_Later:
	.string "Tent pegs. I had six. Now I have\n"
	.string "five. Go ahead, I will catch up!$"

RiverRoad_Fire_Ask:
	.string "The campfire crackles softly.\n"
	.string "Sit down and rest for a while?$"

RiverRoad_Fire_Rested:
	.string "Everyone feels warm and rested.$"

RiverRoad_Fire_Look:
	.string "A campfire, and a pot of soup that\n"
	.string "smells better than it looks.$"

RiverRoad_Tent::
	msgbox RiverRoad_Tent_Text, MSGBOX_SIGN
	end

RiverRoad_Tent_Text:
	.string "A sleeping bag, a stack of maps, and\n"
	.string "one single sock.$"

@ after the Gym: soup, mountains, and a noise nobody can explain
RiverRoad_Evening::
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	delay 40
	call Friend_FaceHappy
	msgbox RiverRoad_Evening_1, MSGBOX_DEFAULT
	hidemugshot
	msgbox RiverRoad_Evening_2, MSGBOX_DEFAULT
	call Friend_Face
	msgbox RiverRoad_Evening_3, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox RiverRoad_Evening_4, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	delay 40
	playse SE_POKENAV_CALL
	delay 12
	playse SE_THUNDER2
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox RiverRoad_Evening_5, MSGBOX_DEFAULT
	call RiverRoad_FriendSurprised
	msgbox RiverRoad_Evening_6, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	delay 20
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR
	msgbox RiverRoad_Evening_7, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_HAPPY
	msgbox RiverRoad_Evening_8, MSGBOX_DEFAULT
	call Nexus_HangUp
	delay 30
	call Friend_Face
	msgbox RiverRoad_Evening_9, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox RiverRoad_Evening_10, MSGBOX_DEFAULT
	hidemugshot
	giveitem ITEM_LEFTOVERS
	closemessage
	special HealPlayerParty
	setvar VAR_RIVER_STATE, 5
	setflag FLAG_MISSION_ROOTS_DONE
	fadescreen FADE_TO_BLACK
	removeobject LOCALID_RIVER_FRIEND
	playfanfare MUS_HEAL
	waitfanfare
	warp MAP_RIVER_ROAD, 52, 11
	waitstate
	releaseall
	end

RiverRoad_Morning::
	lockall
	setvar VAR_RIVER_STATE, 6
	delay 30
	msgbox RiverRoad_Evening_11, MSGBOX_DEFAULT
	releaseall
	end

RiverRoad_FriendSurprised:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, RiverRoad_FriendSurprisedGirl
	call_if_eq VAR_RESULT, FEMALE, RiverRoad_FriendSurprisedBoy
	return
RiverRoad_FriendSurprisedGirl:
	mugshot MUGSHOT_GIRL, MUGSHOT_SURPRISED
	return
RiverRoad_FriendSurprisedBoy:
	mugshot MUGSHOT_BOY, MUGSHOT_SURPRISED
	return

RiverRoad_Evening_1:
	.string "Careful, it is hot! The farmers gave\n"
	.string "me half a field of vegetables.\p"
	.string "And you brought a BADGE to dinner.\n"
	.string "That beats carrots.$"

RiverRoad_Evening_2:
	.string "You eat until the pot is empty.\n"
	.string "The river turns gold, then blue.$"

RiverRoad_Evening_3:
	.string "See that ridge? The mark on my\n"
	.string "dad's map is somewhere behind it.\p"
	.string "He sat by this same river once. I\n"
	.string "like that.$"

RiverRoad_Evening_4:
	.string "Remember when you jumped into the\n"
	.string "lake to catch a MAGIKARP?\p"
	.string "And the MAGIKARP won?$"

RiverRoad_Evening_5:
	.string "NEXUS DEVICE: …kssh… …kssh… …$"

RiverRoad_Evening_6:
	.string "Mine did it too! Both of them, at\n"
	.string "the very same second!$"

RiverRoad_Evening_7:
	.string "PROFESSOR: {PLAYER}? So you heard\n"
	.string "it as well.\p"
	.string "I have seen a noise like that once\n"
	.string "before. A long time ago.$"

RiverRoad_Evening_8:
	.string "PROFESSOR: There's nothing you need\n"
	.string "to leave your journey for right now.\p"
	.string "Enjoy the valley. We will look into\n"
	.string "the reading here.$"

RiverRoad_Evening_9:
	.string "…He sounded calm. Too calm?\n"
	.string "Never mind. I am just tired.$"

RiverRoad_Evening_10:
	.string "Here, take the rest of the soup.\n"
	.string "Yes, these are my LEFTOVERS.\p"
	.string "Tomorrow I am off to look at that\n"
	.string "mountain road. Race you there!$"

RiverRoad_Evening_11:
	.string "Morning. Your friend left early, but\n"
	.string "the fire is still warm.$"

RiverRoad_Rowan::
	trainerbattle_single TRAINER_RIVER_ROWAN, RiverRoad_Rowan_Hi, RiverRoad_Rowan_Lose
	msgbox RiverRoad_Rowan_After, MSGBOX_AUTOCLOSE
	end

RiverRoad_Rowan_Hi:
	.string "Shh! There is a COMBEE in that bush.\n"
	.string "…Now it is gone. Battle me!$"

RiverRoad_Rowan_Lose:
	.string "Stung!$"

RiverRoad_Rowan_After:
	.string "COMBEE love WILLOWMERE. All those\n"
	.string "flowers, and nobody shoos them.$"

RiverRoad_Poppy::
	trainerbattle_single TRAINER_RIVER_POPPY, RiverRoad_Poppy_Hi, RiverRoad_Poppy_Lose
	msgbox RiverRoad_Poppy_After, MSGBOX_AUTOCLOSE
	end

RiverRoad_Poppy_Hi:
	.string "Picnic rule number one: whoever walks\n"
	.string "past has to battle!$"

RiverRoad_Poppy_Lose:
	.string "Rule number two: I share my cake.$"

RiverRoad_Poppy_After:
	.string "The stone bridge is great for a\n"
	.string "picnic. Until a cart comes.$"

RiverRoad_Gus::
	trainerbattle_single TRAINER_RIVER_GUS, RiverRoad_Gus_Hi, RiverRoad_Gus_Lose
	msgbox RiverRoad_Gus_After, MSGBOX_AUTOCLOSE
	end

RiverRoad_Gus_Hi:
	.string "River fish, sea fish, they all end up\n"
	.string "here. Like you!$"

RiverRoad_Gus_Lose:
	.string "That one was too big for my line…$"

RiverRoad_Gus_After:
	.string "Fish where the river meets the sea.\n"
	.string "You never know what comes up.$"

RiverRoad_Sage::
	trainerbattle_single TRAINER_RIVER_SAGE, RiverRoad_Sage_Hi, RiverRoad_Sage_Lose
	msgbox RiverRoad_Sage_After, MSGBOX_AUTOCLOSE
	end

RiverRoad_Sage_Hi:
	.string "I keep an eye on this road. Let me\n"
	.string "see if you can keep up with me!$"

RiverRoad_Sage_Lose:
	.string "You can. No doubt about it.$"

RiverRoad_Sage_After:
	.string "Someone has been up in the mountains\n"
	.string "at night. I found a lamp and tracks.\p"
	.string "Too far off the road for a hiker.$"

RiverRoad_Cliff::
	trainerbattle_single TRAINER_RIVER_CLIFF, RiverRoad_Cliff_Hi, RiverRoad_Cliff_Lose
	msgbox RiverRoad_Cliff_After, MSGBOX_AUTOCLOSE
	end

RiverRoad_Cliff_Hi:
	.string "I climbed all the way up here to be\n"
	.string "alone! Well… almost alone.$"

RiverRoad_Cliff_Lose:
	.string "Rolled down the hill!$"

RiverRoad_Cliff_After:
	.string "It is not a mountain. But it is MY\n"
	.string "mountain.$"

RiverRoad_OldMan::
	msgbox RiverRoad_OldMan_Text, MSGBOX_NPC
	end

RiverRoad_OldMan_Text:
	.string "My grandfather carried stones for\n"
	.string "this bridge. My father carried more.\p"
	.string "I bring it sandwiches. Every family\n"
	.string "does what it can.$"

RiverRoad_Girl::
	msgbox RiverRoad_Girl_Text, MSGBOX_NPC
	end

RiverRoad_Girl_Text:
	.string "The sunflowers follow the sun all\n"
	.string "day. I tried it too. I got dizzy.$"

RiverRoad_SignBridge::
	msgbox RiverRoad_SignBridge_Text, MSGBOX_SIGN
	end

RiverRoad_SignBridge_Text:
	.string "ROUTE 104, RIVER ROAD\n"
	.string "{LEFT_ARROW} COAST  {RIGHT_ARROW} WILLOWMERE$"

RiverRoad_SignTown::
	msgbox RiverRoad_SignTown_Text, MSGBOX_SIGN
	end

RiverRoad_SignTown_Text:
	.string "WILLOWMERE, just around the bend.\n"
	.string "Honk for fresh bread.$"

RiverRoad_Camp18::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun18
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun18:
	walk_fast_up
	step_end

RiverRoad_Camp19::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun19
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun19:
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp20::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun20
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun20:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp21::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun21
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun21:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp22::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun22
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun22:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp23::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun23
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun23:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp24::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun24
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun24:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp25::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun25
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun25:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp26::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun26
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun26:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp27::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun27
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun27:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp28::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun28
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun28:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp29::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun29
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun29:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp30::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun30
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun30:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp31::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun31
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun31:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp32::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun32
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun32:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp33::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun33
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun33:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp34::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun34
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun34:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp35::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun35
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun35:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp36::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun36
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun36:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp37::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun37
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun37:
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	walk_fast_up
	step_end

RiverRoad_Camp9::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampRun9
	waitmovement 0
	goto RiverRoad_CampTalk

RiverRoad_CampRun9:
	walk_down
	walk_down
	walk_right
	walk_right
	step_end

RiverRoad_Camp10::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampRun10
	waitmovement 0
	goto RiverRoad_CampTalk

RiverRoad_CampRun10:
	walk_down
	walk_right
	walk_right
	step_end

RiverRoad_CampCalled:
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampWalk17
	waitmovement 0
	goto RiverRoad_CampTalk

