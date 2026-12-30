Tidehaven_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Tidehaven_OnTransition
	.byte 0

Tidehaven_OnTransition:
	call SideQuest_BOTTLEHide
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	call_if_eq VAR_FRIEND_STATE, 2, Tidehaven_FriendHere
	call_if_eq VAR_FRIEND_STATE, 3, Tidehaven_FriendHere
	end

Tidehaven_FriendHere:
	clearflag FLAG_TEMP_12
	return

Tidehaven_Welcome::
	msgbox Tidehaven_Welcome_Text, MSGBOX_NPC
	end

Tidehaven_Welcome_Text:
	.string "Welcome to TIDEHAVEN!\n"
	.string "Boats, fish and very loud birds.$"

Tidehaven_Sailor::
	lock
	faceplayer
	goto_if_ge VAR_TIDEHAVEN_BEACON, 3, Tidehaven_SailorLit
	msgbox Tidehaven_SailorDark_Text, MSGBOX_DEFAULT
	release
	end
Tidehaven_SailorLit:
	msgbox Tidehaven_SailorLit_Text, MSGBOX_DEFAULT
	release
	end

Tidehaven_SailorDark_Text:
	.string "See that lighthouse? Not a flicker\n"
	.string "all week.\p"
	.string "No light, no sailing. Ask at the\n"
	.string "HARBOR OFFICE, they know more.$"

Tidehaven_SailorLit_Text:
	.string "The light is back on!\n"
	.string "We leave with the morning tide.$"

Tidehaven_Fisher::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_GOOD_ROD, Tidehaven_FisherAfter
	msgbox Tidehaven_Fisher_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Tidehaven_FisherNo
	msgbox Tidehaven_Fisher_Yes, MSGBOX_DEFAULT
	giveitem ITEM_GOOD_ROD
	setflag FLAG_RECEIVED_GOOD_ROD
Tidehaven_FisherAfter:
	msgbox Tidehaven_Fisher_After, MSGBOX_DEFAULT
	release
	end
Tidehaven_FisherNo:
	msgbox Tidehaven_Fisher_No, MSGBOX_DEFAULT
	release
	end

Tidehaven_Fisher_Ask:
	.string "Thirty years on this pier.\n"
	.string "Do you like to fish too?$"

Tidehaven_Fisher_Yes:
	.string "Ha! I knew it. You stand like\n"
	.string "a fisher. Take this one.$"

Tidehaven_Fisher_After:
	.string "Stand by the water, use the ROD,\n"
	.string "and wait. Waiting is the best part.$"

Tidehaven_Fisher_No:
	.string "No? Then why are you on my pier?$"

Tidehaven_Loader::
	msgbox Tidehaven_Loader_Text, MSGBOX_NPC
	end

Tidehaven_Loader_Text:
	.string "These crates should be on a boat.\n"
	.string "Instead they are in my way.$"

Tidehaven_Shopper::
	msgbox Tidehaven_Shopper_Text, MSGBOX_NPC
	end

Tidehaven_Shopper_Text:
	.string "Fried CLAMPERL shells? No, no!\n"
	.string "Just the bread, please.$"

Tidehaven_Girl::
	msgbox Tidehaven_Girl_Text, MSGBOX_NPC
	end

Tidehaven_Girl_Text:
	.string "If you throw a coin in and wish for\n"
	.string "a VAPOREON, you get wet.\p"
	.string "I tried.$"

Tidehaven_Boy::
	msgbox Tidehaven_Boy_Text, MSGBOX_NPC
	end

Tidehaven_Boy_Text:
	.string "I'm a KYOGRE! Fear my waves!\n"
	.string "…Splash.$"

Tidehaven_OldMan::
	msgbox Tidehaven_OldMan_Text, MSGBOX_NPC
	end

Tidehaven_OldMan_Text:
	.string "I built half the boats out there.\p"
	.string "The other half sank.$"

Tidehaven_GymGuide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE03_GET, Tidehaven_GymGuideWon
	msgbox Tidehaven_GymGuide_Text, MSGBOX_DEFAULT
	release
	end
Tidehaven_GymGuideWon:
	msgbox Tidehaven_GymGuideWon_Text, MSGBOX_DEFAULT
	release
	end

Tidehaven_GymGuide_Text:
	.string "CAPTAIN DELMAR is back in port, so\n"
	.string "the GYM is open!\p"
	.string "He loves WATER types. Bring\n"
	.string "something that likes WATER for lunch!$"

Tidehaven_GymGuideWon_Text:
	.string "You beat the CAPTAIN? They will sing\n"
	.string "songs about you on the docks!$"

Tidehaven_Swimmer::
	msgbox Tidehaven_Swimmer_Text, MSGBOX_NPC
	end

Tidehaven_Swimmer_Text:
	.string "Dark clouds never stay here long.\n"
	.string "The wind takes them out to sea.$"

Tidehaven_Dock::
	msgbox Tidehaven_Dock_Text, MSGBOX_NPC
	end

Tidehaven_Dock_Text:
	.string "That crane lifts a whole boat.\n"
	.string "I only push the button.$"

Tidehaven_Lady::
	lock
	faceplayer
	goto_if_set FLAG_MISSION_BOTTLE_DONE, Tidehaven_LadyAfter
	goto_if_set FLAG_BOTTLE_ALL, Tidehaven_LadyTell
	goto_if_set FLAG_MISSION_BOTTLE_ACTIVE, Tidehaven_LadyWait
	goto Tidehaven_LadyQuest

Tidehaven_Lady_Text:
	.string "Sand in my shoes, sand in my bed,\n"
	.string "sand in my soup. I love it here.$"

Tidehaven_Runner::
	msgbox Tidehaven_Runner_Text, MSGBOX_NPC
	end

Tidehaven_Runner_Text:
	.string "From the pier to the woods and\n"
	.string "back! Ten times a day!$"

Tidehaven_Wingull::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_WINGULL, CRY_MODE_NORMAL
	msgbox Tidehaven_Wingull_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Tidehaven_Wingull_Text:
	.string "WINGULL: Kaaaw!$"

Tidehaven_SignTown::
	msgbox Tidehaven_SignTown_Text, MSGBOX_SIGN
	end

Tidehaven_SignTown_Text:
	.string "TIDEHAVEN\n"
	.string "Where every road meets the sea.$"

Tidehaven_SignGym::
	msgbox Tidehaven_SignGym_Text, MSGBOX_SIGN
	end

Tidehaven_SignGym_Text:
	.string "TIDEHAVEN POKéMON GYM\n"
	.string "Make waves!$"

Tidehaven_StallFood::
	lockall
	message gText_HowMayIServeYou
	waitmessage
	pokemart Tidehaven_FoodItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	releaseall
	end

	.align 2
Tidehaven_FoodItems:
	.2byte ITEM_FRESH_WATER
	.2byte ITEM_SODA_POP
	.2byte ITEM_LEMONADE
	.2byte ITEM_ORAN_BERRY
	pokemartlistend

Tidehaven_StallShell::
	lockall
	message gText_HowMayIServeYou
	waitmessage
	pokemart Tidehaven_ShellItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	releaseall
	end

	.align 2
Tidehaven_ShellItems:
	.2byte ITEM_HEART_SCALE
	.2byte ITEM_SHOAL_SHELL
	.2byte ITEM_DEEP_SEA_SCALE
	.2byte ITEM_DEEP_SEA_TOOTH
	pokemartlistend

Tidehaven_FriendScene::
	lockall
	playse SE_PIN
	applymovement LOCALID_TIDEHAVEN_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	delay 20
	call Friend_FaceHappy
	msgbox Tidehaven_Friend_Badge, MSGBOX_DEFAULT
	call Friend_Face
	msgbox Tidehaven_Friend_Clue, MSGBOX_DEFAULT
	call Friend_FaceSet
	setvar VAR_FRIEND_STATE, 3
	goto Tidehaven_FriendAsk

Tidehaven_Friend::
	lock
	faceplayer
	call Friend_FaceSet
	msgbox Tidehaven_Friend_Again, MSGBOX_DEFAULT
Tidehaven_FriendAsk:
	msgbox Tidehaven_Friend_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Tidehaven_FriendLater
	closemessage
	checkplayergender
	goto_if_eq VAR_RESULT, FEMALE, Tidehaven_FriendKai
	trainerbattle_earlyrival TRAINER_FRIEND_MIA_2, RIVAL_BATTLE_HEAL_AFTER, Friend_Lose2, Friend_Win2
	goto Tidehaven_FriendDone
Tidehaven_FriendKai:
	trainerbattle_earlyrival TRAINER_FRIEND_KAI_2, RIVAL_BATTLE_HEAL_AFTER, Friend_Lose2, Friend_Win2
Tidehaven_FriendDone:
	special HealPlayerParty
	setvar VAR_FRIEND_STATE, 4
	call Friend_FaceHappy
	msgbox Tidehaven_Friend_Bye, MSGBOX_DEFAULT
	hidemugshot
	giveitem ITEM_RARE_CANDY
	closemessage
	applymovement LOCALID_TIDEHAVEN_FRIEND, Tidehaven_FriendLeaves
	waitmovement 0
	removeobject LOCALID_TIDEHAVEN_FRIEND
	releaseall
	end

Tidehaven_FriendLater:
	msgbox Tidehaven_Friend_Later, MSGBOX_DEFAULT
	releaseall
	end

Tidehaven_FriendLeaves:
	walk_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

Tidehaven_Friend_Badge:
	.string "{PLAYER}! I heard the whole GYM\n"
	.string "cheering from out here.\p"
	.string "That's the TIDE BADGE, right?\n"
	.string "You did it!$"

Tidehaven_Friend_Clue:
	.string "I went through the harbor log.\n"
	.string "My dad's name is in it.\p"
	.string "He boarded a ship here weeks ago.\n"
	.string "Where it was headed is smudged.\p"
	.string "So he was here. That's more than I\n"
	.string "knew yesterday.$"

Tidehaven_Friend_Again:
	.string "I keep reading that page over and\n"
	.string "over. I need to clear my head.$"

Tidehaven_Friend_Ask:
	.string "Battle me again? I trained all the\n"
	.string "way down the beach.$"

Tidehaven_Friend_Later:
	.string "Okay. I'll be right here, staring\n"
	.string "at the sea.$"

Friend_Lose2:
	.string "Every time! How do you do that?$"

Friend_Win2:
	.string "Ha! The beach training paid off!$"

Tidehaven_Friend_Bye:
	.string "That was just what I needed.\p"
	.string "I'll follow the coast and ask about\n"
	.string "that ship. You go chase your BADGES.\p"
	.string "And take this. We'll meet again\n"
	.string "down the road!$"

@ Side quest: letters from the sea
SideQuest_BOTTLEHide::
	goto_if_set FLAG_MISSION_BOTTLE_ACTIVE, SideQuest_Return
	setflag FLAG_BOTTLE_1
	setflag FLAG_BOTTLE_2
	setflag FLAG_BOTTLE_3
	return

SideQuest_Return::
	return
SideQuest_BottleCount::
	goto_if_unset FLAG_BOTTLE_1, SideQuest_Return
	goto_if_unset FLAG_BOTTLE_2, SideQuest_Return
	goto_if_unset FLAG_BOTTLE_3, SideQuest_Return
	setflag FLAG_BOTTLE_ALL
	msgbox SideQuest_BottleAll, MSGBOX_DEFAULT
	return

SideQuest_BottleAll:
	.string "That was the last bottle. The lady in\n"
	.string "TIDEHAVEN will want to hear this.$"

SeaBottle_1::
	lockall
	msgbox SeaBottle_1_0, MSGBOX_DEFAULT
	closemessage
	playse SE_SELECT
	removeobject VAR_LAST_TALKED
	setflag FLAG_BOTTLE_1
	call SideQuest_BottleCount
	releaseall
	end

SeaBottle_1_0:
	.string "A letter in a bottle: Day 3. My boat\n"
	.string "lost its mast, but not its captain.\p"
	.string "Whoever finds this: please tell the\n"
	.string "sea to be quiet. I am trying to sleep.$"

SeaBottle_2::
	lockall
	msgbox SeaBottle_2_0, MSGBOX_DEFAULT
	closemessage
	playse SE_SELECT
	removeobject VAR_LAST_TALKED
	setflag FLAG_BOTTLE_2
	call SideQuest_BottleCount
	releaseall
	end

SeaBottle_2_0:
	.string "A letter in a bottle: Day 9. An island!\n"
	.string "It has one palm tree and one WAILMER.\p"
	.string "The WAILMER is a good listener. I told\n"
	.string "it about a girl with sand in her shoes.$"

SeaBottle_3::
	lockall
	msgbox SeaBottle_3_0, MSGBOX_DEFAULT
	closemessage
	playse SE_SELECT
	removeobject VAR_LAST_TALKED
	setflag FLAG_BOTTLE_3
	call SideQuest_BottleCount
	releaseall
	end

SeaBottle_3_0:
	.string "A letter in a bottle: Day 20. A ship!\n"
	.string "I am coming home, ANA.\p"
	.string "I will build you a boat. If it sinks,\n"
	.string "I will build you another one.$"

Tidehaven_LadyQuest:
	msgbox Tidehaven_Lady_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Tidehaven_LadyNo
	setflag FLAG_MISSION_BOTTLE_ACTIVE
	clearflag FLAG_BOTTLE_1
	clearflag FLAG_BOTTLE_2
	clearflag FLAG_BOTTLE_3
	addobject LOCALID_TIDE_BOTTLE_1
	addobject LOCALID_TIDE_BOTTLE_2
	playse SE_PIN
	msgbox Tidehaven_Lady_Yes, MSGBOX_DEFAULT
	release
	end
Tidehaven_LadyNo:
	msgbox Tidehaven_Lady_No, MSGBOX_DEFAULT
	release
	end
Tidehaven_LadyWait:
	msgbox Tidehaven_Lady_Wait, MSGBOX_DEFAULT
	release
	end
Tidehaven_LadyTell:
	msgbox Tidehaven_Lady_Tell, MSGBOX_DEFAULT
	giveitem ITEM_BIG_PEARL
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_MISSION_BOTTLE_DONE
	giveitem ITEM_DIVE_BALL, 5
	msgbox Tidehaven_Lady_After, MSGBOX_DEFAULT
	release
	end
Tidehaven_LadyAfter:
	msgbox Tidehaven_Lady_After, MSGBOX_DEFAULT
	release
	end

Tidehaven_Lady_Ask:
	.string "Sand in my shoes, sand in my soup. I\n"
	.string "love it here.\p"
	.string "But look: an old bottle, with half a\n"
	.string "letter in it! There must be more of\l"
	.string "them on the beaches. Will you look?$"

Tidehaven_Lady_Yes:
	.string "Wonderful! Look here, by the\n"
	.string "lighthouse, and on the long beach of\l"
	.string "ROUTE 103. Read them for me!$"

Tidehaven_Lady_No:
	.string "They have waited for so long. They can\n"
	.string "wait a little more.$"

Tidehaven_Lady_Wait:
	.string "By the palms, by the lighthouse, and\n"
	.string "far down the beach of ROUTE 103. The\l"
	.string "sea likes corners.$"

Tidehaven_Lady_Tell:
	.string "A captain, a WAILMER, and a girl named\n"
	.string "ANA with sand in her shoes…\p"
	.string "ANA was my grandmother. And the old\n"
	.string "man by the harbor says half of his\l"
	.string "boats sank. Oh. OH!\p"
	.string "Those letters were from HIM. Here. I\n"
	.string "have to run to the harbor!$"

Tidehaven_Lady_After:
	.string "He is building a boat for me now. I\n"
	.string "have learned to swim. Just in case.$"

