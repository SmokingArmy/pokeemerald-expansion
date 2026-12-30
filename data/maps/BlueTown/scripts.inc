BlueTown_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BTown_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, BTown_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, BTown_OnFrame
	.byte 0

BTown_OnTransition:
	setrespawn HEAL_LOCATION_BLUE_TOWN
	call BlueWorld_Flags
	goto_if_ge VAR_BLUE_STATE, 6, BTown_InColor
	end
BTown_InColor:
	setmaplayoutindex LAYOUT_BLUE_TOWN_COLOR
	savebgm MUS_BLUE_COLOR
	end

BTown_OnLoad:
	goto_if_ge VAR_BLUE_STATE, 6, BTown_LoadEnd
	call_if_set FLAG_BLUE_FLOWER_1, BTown_AllRings
BTown_LoadEnd:
	end

BTown_OnFrame:
	map_script_2 VAR_BLUE_STATE, 2, BTown_Arrive
	map_script_2 VAR_BLUE_STATE, 6, BTown_FirstLook
	.2byte 0

BTown_AllRings:
	call BTown_Ring0
	call BTown_Ring1
	call BTown_Ring2
	return

BTown_Flower::
	lockall
	goto_if_lt VAR_BLUE_STATE, 4, BTown_FlowerPlain
	msgbox BTown_FlowerTouch, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_BLUE_FLOWER_1
	clearflag FLAG_BLUE_BLOOM_1
	playse SE_M_MORNING_SUN
	removeobject LOCALID_BTOWN_FLOWER
	addobject LOCALID_BTOWN_BLOOM
	call BTown_Ring0
	special DrawWholeMapView
	playse SE_SELECT
	delay 16
	call BTown_Ring1
	special DrawWholeMapView
	playse SE_SELECT
	delay 16
	call BTown_Ring2
	special DrawWholeMapView
	playse SE_SELECT
	delay 16
	delay 20
	playfanfare MUS_OBTAIN_ITEM
	msgbox BlueWorld_GotFlower, MSGBOX_DEFAULT
	waitfanfare
	call BlueWorld_CountFlowers
	releaseall
	end
BTown_FlowerPlain:
	msgbox BTown_FlowerSee, MSGBOX_DEFAULT
	releaseall
	end
BTown_Bloom::
	msgbox BlueWorld_BloomText, MSGBOX_SIGN
	end
BTown_Ring0:
	setmetatile 22, 13, 166, FALSE
	setmetatile 21, 14, 164, FALSE
	setmetatile 22, 14, 165, FALSE
	setmetatile 23, 14, 93, FALSE
	setmetatile 22, 15, 164, FALSE
	return
BTown_Ring1:
	setmetatile 21, 12, 172, TRUE
	setmetatile 22, 12, 171, TRUE
	setmetatile 23, 12, 172, TRUE
	setmetatile 20, 13, 93, FALSE
	setmetatile 21, 13, 92, FALSE
	setmetatile 23, 13, 165, FALSE
	setmetatile 24, 13, 91, TRUE
	setmetatile 20, 14, 163, FALSE
	setmetatile 24, 14, 90, TRUE
	setmetatile 20, 15, 93, FALSE
	setmetatile 21, 15, 163, FALSE
	setmetatile 23, 15, 163, FALSE
	setmetatile 24, 15, 93, FALSE
	setmetatile 21, 16, 93, FALSE
	setmetatile 22, 16, 163, FALSE
	setmetatile 23, 16, 164, FALSE
	return
BTown_Ring2:
	setmetatile 21, 11, 155, FALSE
	setmetatile 22, 11, 155, FALSE
	setmetatile 23, 11, 170, FALSE
	setmetatile 20, 12, 171, TRUE
	setmetatile 24, 12, 92, FALSE
	setmetatile 19, 13, 155, FALSE
	setmetatile 25, 13, 90, TRUE
	setmetatile 19, 14, 155, FALSE
	setmetatile 25, 14, 91, TRUE
	setmetatile 19, 15, 155, FALSE
	setmetatile 25, 15, 90, TRUE
	setmetatile 20, 16, 92, FALSE
	setmetatile 24, 16, 92, FALSE
	setmetatile 21, 17, 92, FALSE
	setmetatile 22, 17, 93, FALSE
	setmetatile 23, 17, 92, FALSE
	return

BTown_FlowerSee:
	.string "Small flowers, light and dark. One of\n"
	.string "them leans toward you.$"

BTown_FlowerTouch:
	.string "You touch it with your colorful hand…$"

BlueWorld_Flags:
	setflag FLAG_HIDE_BLUE_COLOR
	setflag FLAG_HIDE_BLUE_CUB
	clearflag FLAG_HIDE_BLUE_GREY
	setflag FLAG_BLUE_BLOOM_1
	setflag FLAG_BLUE_BLOOM_2
	setflag FLAG_BLUE_BLOOM_3
	call_if_set FLAG_BLUE_FLOWER_1, BlueWorld_Bloom1
	call_if_set FLAG_BLUE_FLOWER_2, BlueWorld_Bloom2
	call_if_set FLAG_BLUE_FLOWER_3, BlueWorld_Bloom3
	goto_if_lt VAR_BLUE_STATE, 6, BlueWorld_FlagsEnd
	clearflag FLAG_HIDE_BLUE_COLOR
	setflag FLAG_HIDE_BLUE_GREY
	setflag FLAG_HIDE_BLUE_TOP
	goto_if_set FLAG_BLUE_GIFT, BlueWorld_FlagsEnd
	clearflag FLAG_HIDE_BLUE_CUB
BlueWorld_FlagsEnd:
	return
BlueWorld_Bloom1:
	clearflag FLAG_BLUE_BLOOM_1
	return
BlueWorld_Bloom2:
	clearflag FLAG_BLUE_BLOOM_2
	return
BlueWorld_Bloom3:
	clearflag FLAG_BLUE_BLOOM_3
	return

BlueWorld_CountFlowers:
	goto_if_unset FLAG_BLUE_FLOWER_1, BlueWorld_FlagsEnd
	goto_if_unset FLAG_BLUE_FLOWER_2, BlueWorld_FlagsEnd
	goto_if_unset FLAG_BLUE_FLOWER_3, BlueWorld_FlagsEnd
	msgbox BlueWorld_AllFlowers, MSGBOX_DEFAULT
	return

BTown_Arrive::
	lockall
	setvar VAR_BLUE_STATE, 3
	delay 40
	applymovement LOCALID_PLAYER, KSaf_LookAround
	waitmovement LOCALID_PLAYER
	msgbox BTown_0, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox BTown_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_PIN
	applymovement LOCALID_BTOWN_KID, Common_Movement_ExclamationMark
	waitmovement LOCALID_BTOWN_KID
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement LOCALID_PLAYER
	msgbox BTown_2, MSGBOX_DEFAULT
	msgbox BTown_3, MSGBOX_DEFAULT
	msgbox BTown_4, MSGBOX_DEFAULT
	releaseall
	end

BTown_FirstLook::
	lockall
	setvar VAR_BLUE_STATE, 10
	delay 30
	applymovement LOCALID_BTOWN_OLD, Common_Movement_FaceLeft
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement LOCALID_PLAYER
	msgbox BTown_5, MSGBOX_DEFAULT
	msgbox BTown_6, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

BTown_Fuji::
	lock
	faceplayer
	goto_if_set FLAG_BLUE_GIFT, BTown_FujiHome
	msgbox BTown_7, MSGBOX_DEFAULT
	msgbox BTown_8, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BTown_FujiWait
	givemon SPECIES_DOTBONE, 45, ITEM_THICK_CLUB
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, BTown_FujiFull
	setflag FLAG_BLUE_GIFT
	removeobject LOCALID_BTOWN_CUBONE
	playfanfare MUS_OBTAIN_ITEM
	msgbox BTown_9, MSGBOX_DEFAULT
	waitfanfare
BTown_FujiHome:
	msgbox BTown_10, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BTown_FujiStay
	closemessage
	lockall
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement LOCALID_PLAYER
	playse SE_M_THUNDERBOLT2
	special PortalFlash
	setvar VAR_0x8004, 14
	setvar VAR_0x8005, 9
	setvar VAR_0x8006, 0
	special RiftOpen
	playse SE_WARP_IN
	delay 70
	msgbox BTown_11, MSGBOX_DEFAULT
	closemessage
	playse SE_M_HYPER_BEAM2
	special RiftPull
	playse SE_WARP_OUT
	setvar VAR_BLUE_STATE, 7
	fadescreen FADE_TO_WHITE
	delay 30
	warpsilent MAP_NEBULANE_BASE_HQ, 21, 7
	waitstate
	releaseall
	end
BTown_FujiWait:
	msgbox BTown_12, MSGBOX_DEFAULT
	release
	end
BTown_FujiFull:
	msgbox BTown_13, MSGBOX_DEFAULT
	release
	end
BTown_FujiStay:
	msgbox BTown_14, MSGBOX_DEFAULT
	release
	end
BTown_Cubone::
	lock
	faceplayer
	playmoncry SPECIES_CUBONE, CRY_MODE_NORMAL
	msgbox BTown_15, MSGBOX_DEFAULT
	waitmoncry
	release
	end
BTown_Snorlax::
	lock
	playmoncry SPECIES_SNORLAX, CRY_MODE_NORMAL
	msgbox BTown_16, MSGBOX_DEFAULT
	waitmoncry
	release
	end

BlueWorld_GotFlower:
	.string "{PLAYER} got a COLORED FLOWER!$"

BlueWorld_BloomText:
	.string "It is in full color. The whole place\n"
	.string "around it looks a bit happier.$"

BlueWorld_AllFlowers:
	.string "That makes three. Now to the top floor\n"
	.string "of the tower, where the GHOST waits.$"

BTown_0:
	.string "NEXUS DEVICE: UNKNOWN UNIVERSE.\n"
	.string "Colors found: 4. Please check screen.$"

BTown_1:
	.string "Is my device broken? No… it is the\n"
	.string "whole WORLD that looks like this!$"

BTown_2:
	.string "EEK! A glitch! A walking glitch!\p"
	.string "What is all that on you? That is not\n"
	.string "light and it is not dark!$"

BTown_3:
	.string "“Colors”? How many of them have you\n"
	.string "got? More than FOUR?!\p"
	.string "Nobody needs more than four.$"

BTown_4:
	.string "Ask the old man in the south house. He\n"
	.string "knows about strange things.\p"
	.string "And do NOT touch me! What if it rubs\n"
	.string "off?!$"

BTown_5:
	.string "OLD MAN: Look. Look at all of it! The\n"
	.string "roof is… what is that one called?\p"
	.string "RED. Good heavens. RED!$"

BTown_6:
	.string "OLD MAN: I am ninety years old, and\n"
	.string "today I found out what a flower is.\p"
	.string "Walk around. Then come and see me, and\n"
	.string "we shall send you home.$"

BTown_7:
	.string "OLD MAN: Her mother is at peace, and\n"
	.string "she knows it. She stopped crying.\p"
	.string "She did not take a single color, you\n"
	.string "know. She likes herself as she was.$"

BTown_8:
	.string "OLD MAN: She has been staring at your\n"
	.string "rift all morning. I think she would\l"
	.string "like to see where it goes.\p"
	.string "Will you take her along?$"

BTown_9:
	.string "DOTBONE joined {PLAYER}!\n"
	.string "It still has just four shades.$"

BTown_10:
	.string "OLD MAN: Your device hums like a\n"
	.string "kettle. The door is ready.\p"
	.string "Do you want to go home now?$"

BTown_11:
	.string "OLD MAN: Thank you, dear glitch.\p"
	.string "…And tell nobody that I cried at the\n"
	.string "sight of a fence.$"

BTown_12:
	.string "OLD MAN: Think about it. She can wait.\n"
	.string "She is good at waiting.$"

BTown_13:
	.string "OLD MAN: You have no room for her?\n"
	.string "Come back when you have.$"

BTown_14:
	.string "OLD MAN: Stay as long as you like. The\n"
	.string "sea is BLUE. Have you seen it? BLUE!$"

BTown_15:
	.string "CUBONE: Bone! Bone!$"

BTown_16:
	.string "A sleeping POKéMON blocks the road.\p"
	.string "It has slept through everything since\n"
	.string "the very first day.$"

BTown_Kid::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 6, BTown_Kid_Later
	msgbox BTown_Kid_1, MSGBOX_DEFAULT
	release
	end
BTown_Kid_Later:
	msgbox BTown_Kid_2, MSGBOX_DEFAULT
	release
	end

BTown_Kid_1:
	.string "Do not touch me, glitch!\p"
	.string "…Does it hurt? Having so many?$"

BTown_Kid_2:
	.string "I am ORANGE! No, wait. My HAIR is\n"
	.string "orange! I am the best one!$"

BTown_Lady::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 6, BTown_Lady_Later
	msgbox BTown_Lady_1, MSGBOX_DEFAULT
	release
	end
BTown_Lady_Later:
	msgbox BTown_Lady_2, MSGBOX_DEFAULT
	release
	end

BTown_Lady_1:
	.string "I had my hair done this morning. Dark,\n"
	.string "with a bit of light. The usual.$"

BTown_Lady_2:
	.string "Forty years of haircuts, and I am a\n"
	.string "BRUNETTE! Nobody ever told me!$"

BTown_Shore::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 6, BTown_Shore_Later
	msgbox BTown_Shore_1, MSGBOX_DEFAULT
	release
	end
BTown_Shore_Later:
	msgbox BTown_Shore_2, MSGBOX_DEFAULT
	release
	end

BTown_Shore_1:
	.string "A man surfed up and down along this\n"
	.string "shore all day. Up and down, up and\l"
	.string "down.\p"
	.string "Then he met a thing made of broken\n"
	.string "squares. He says it had no number.\l"
	.string "You are not a cousin of it, are you?$"

BTown_Shore_2:
	.string "The thing with no number swam away. I\n"
	.string "think the new sea was too much for it.$"

BTown_Boy::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 6, BTown_Boy_Later
	msgbox BTown_Boy_1, MSGBOX_DEFAULT
	release
	end
BTown_Boy_Later:
	msgbox BTown_Boy_2, MSGBOX_DEFAULT
	release
	end

BTown_Boy_1:
	.string "Stop! Walk into the wall over there.\p"
	.string "…No? You do not slide through? Then\n"
	.string "what kind of glitch ARE you?$"

BTown_Boy_2:
	.string "So THAT is why they are called REDS\n"
	.string "and BLUES. I always wondered.$"

BTown_Girl::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 6, BTown_Girl_Later
	msgbox BTown_Girl_1, MSGBOX_DEFAULT
	release
	end
BTown_Girl_Later:
	msgbox BTown_Girl_2, MSGBOX_DEFAULT
	release
	end

BTown_Girl_1:
	.string "The road west is closed. You would need\n"
	.string "a flute to wake that one up.\p"
	.string "I play the drums.$"

BTown_Girl_2:
	.string "It opened one eye, saw the colors, and\n"
	.string "went back to sleep. Respect.$"

BTown_Medium::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 6, BTown_Medium_Later
	msgbox BTown_Medium_1, MSGBOX_DEFAULT
	release
	end
BTown_Medium_Later:
	msgbox BTown_Medium_2, MSGBOX_DEFAULT
	release
	end

BTown_Medium_1:
	.string ".$"

BTown_Medium_2:
	.string "The tower is empty today. Nobody has\n"
	.string "been this quiet in there for years.\p"
	.string "I locked it so the peace can settle.$"

BTown_Sign::
	msgbox BTown_Sign_Text, MSGBOX_SIGN
	end

BTown_Sign_Text:
	.string "LAVENDER TOWN\n"
	.string "A town in four shades.\p"
	.string "Under it, in chalk: “What is\n"
	.string "lavender?”$"

BTown_TowerSign::
	msgbox BTown_TowerSign_Text, MSGBOX_SIGN
	end

BTown_TowerSign_Text:
	.string "The TOWER\n"
	.string "May the souls of POKéMON rest here.$"

