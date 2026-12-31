@ Temporary Hoenn roster for encounter timing and map testing only.
EvermereStarterGrove_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EvermereStarterGrove_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, EvermereStarterGrove_OnLoad
	.byte 0

EvermereStarterGrove_OnTransition:
	setflag FLAG_TEMP_1
	setflag FLAG_TEMP_2
	setflag FLAG_TEMP_3
	call_if_eq VAR_EVERMERE_CHAPTER1, 3, EvermereStarterGrove_Mist
	call_if_set FLAG_SYS_POKEMON_GET, EvermereStarterGrove_DisableEncounter
	end

EvermereStarterGrove_Mist:
	setvar VAR_TEMP_8, 16
	savebgm MUS_SEALED_CHAMBER
	return

EvermereStarterGrove_DisableEncounter:
	setvar VAR_TEMP_0, 1
	return

EvermereStarterGrove_OnLoad:
    goto_if_ne VAR_EVERMERE_CHAPTER1, 3, EvermereStarterGrove_LoadCleared
    goto_if_eq VAR_TEMP_0, 1, EvermereStarterGrove_LoadActive
EvermereStarterGrove_LoadCleared:
    setvar VAR_TEMP_5, 0
    call EvermereStarterGrove_ClearPortal
    end
EvermereStarterGrove_LoadActive:
    @ Saved after emergence: restore the active portal, not bare grass.
    call EvermereStarterGrove_ShowPortal
    setvar VAR_TEMP_5, 5
    end

EvermereStarterGrove_ClearPortal:
	setmetatile 16, 9, 0, FALSE
	setmetatile 17, 9, 0, FALSE
	setmetatile 18, 9, 0, FALSE
	setmetatile 16, 10, 0, FALSE
	setmetatile 17, 10, 0, FALSE
	setmetatile 18, 10, 0, FALSE
	return

EvermereStarterGrove_Leave::
	lockall
	playse SE_EXIT
	warp MAP_LITTLEROOT_TOWN, 9, 6
	waitstate
	releaseall
	end

EvermereStarterGrove_Emerge::
    lockall
    goto_if_ne VAR_EVERMERE_CHAPTER1, 3, EvermereStarterGrove_TooEarly
    setvar VAR_TEMP_0, 1
    setvar VAR_TEMP_5, 0
    fadeoutbgm 1
    setvar VAR_0x8004, 1
    setvar VAR_0x8005, 1
    setvar VAR_0x8006, 12
    setvar VAR_0x8007, 4
    special ShakeCamera
    waitstate
    playse SE_M_THUNDERBOLT2
    special PortalFlash
    call EvermereStarterGrove_ShowPortal
    special DrawWholeMapView
    setvar VAR_0x8004, 3
    setvar VAR_0x8005, 3
    setvar VAR_0x8006, 24
    setvar VAR_0x8007, 3
    special ShakeCamera
    playse SE_WARP_IN
    call EvermereStarterGrove_OpenPortal
    waitstate
    playbgm MUS_SEALED_CHAMBER, TRUE
	delay 30
	mugshot MUGSHOT_MYSTERY
	msgbox EvermereStarterGrove_TextVoice1, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	delay 30
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox EvermereStarterGrove_TextWho, MSGBOX_DEFAULT
	mugshot MUGSHOT_MYSTERY
	msgbox EvermereStarterGrove_TextVoice2, MSGBOX_DEFAULT
	closemessage
	delay 16
	clearflag FLAG_TEMP_1
	addobject 1
	applymovement 1, EvermereStarterGrove_Left
	waitmovement 1
	setobjectxyperm 1, 15, 11
	playmoncry SPECIES_ASTROBUD, CRY_MODE_NORMAL
	waitmoncry
	delay 12
	clearflag FLAG_TEMP_2
	addobject 2
	applymovement 2, EvermereStarterGrove_Right
	waitmovement 2
	setobjectxyperm 2, 19, 11
	playmoncry SPECIES_CINDRITE, CRY_MODE_NORMAL
	waitmoncry
	delay 12
	clearflag FLAG_TEMP_3
	addobject 3
	applymovement 3, EvermereStarterGrove_Down
	waitmovement 3
	setobjectxyperm 3, 17, 12
	playmoncry SPECIES_DEWLUNE, CRY_MODE_NORMAL
	waitmoncry
	delay 20
	mugshot MUGSHOT_MYSTERY
	msgbox EvermereStarterGrove_TextChoose, MSGBOX_DEFAULT
	releaseall
	end

EvermereStarterGrove_Left:
	walk_left
	walk_left
	face_down
	step_end
EvermereStarterGrove_Right:
	walk_right
	walk_right
	face_down
	step_end
EvermereStarterGrove_Down:
	walk_down
	face_down
	step_end
EvermereStarterGrove_ReturnLeft:
	walk_right
	walk_right
	step_end
EvermereStarterGrove_ReturnRight:
	walk_left
	walk_left
	step_end
EvermereStarterGrove_ReturnDown:
	walk_up
	step_end

EvermereStarterGrove_ChooseAstrobud::
	lockall
	goto_if_ne VAR_EVERMERE_CHAPTER1, 3, EvermereStarterGrove_End
	goto_if_ne VAR_TEMP_0, 1, EvermereStarterGrove_End
	goto_if_set FLAG_SYS_POKEMON_GET, EvermereStarterGrove_End
	mugshot MUGSHOT_MYSTERY
	msgbox EvermereStarterGrove_TextAstrobud, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EvermereStarterGrove_End
	givemon SPECIES_ASTROBUD, 5
	goto_if_ne VAR_RESULT, MON_GIVEN_TO_PARTY, EvermereStarterGrove_NoRoom
	setvar VAR_STARTER_MON, 0
	setvar VAR_TEMP_4, 1
	goto EvermereStarterGrove_Complete

EvermereStarterGrove_ChooseCindrite::
	lockall
	goto_if_ne VAR_EVERMERE_CHAPTER1, 3, EvermereStarterGrove_End
	goto_if_ne VAR_TEMP_0, 1, EvermereStarterGrove_End
	goto_if_set FLAG_SYS_POKEMON_GET, EvermereStarterGrove_End
	mugshot MUGSHOT_MYSTERY
	msgbox EvermereStarterGrove_TextCindrite, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EvermereStarterGrove_End
	givemon SPECIES_CINDRITE, 5
	goto_if_ne VAR_RESULT, MON_GIVEN_TO_PARTY, EvermereStarterGrove_NoRoom
	setvar VAR_STARTER_MON, 1
	setvar VAR_TEMP_4, 2
	goto EvermereStarterGrove_Complete

EvermereStarterGrove_ChooseDewlune::
	lockall
	goto_if_ne VAR_EVERMERE_CHAPTER1, 3, EvermereStarterGrove_End
	goto_if_ne VAR_TEMP_0, 1, EvermereStarterGrove_End
	goto_if_set FLAG_SYS_POKEMON_GET, EvermereStarterGrove_End
	mugshot MUGSHOT_MYSTERY
	msgbox EvermereStarterGrove_TextDewlune, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EvermereStarterGrove_End
	givemon SPECIES_DEWLUNE, 5
	goto_if_ne VAR_RESULT, MON_GIVEN_TO_PARTY, EvermereStarterGrove_NoRoom
	setvar VAR_STARTER_MON, 2
	setvar VAR_TEMP_4, 3
	goto EvermereStarterGrove_Complete

EvermereStarterGrove_NoRoom:
	msgbox EvermereStarterGrove_TextNoRoom, MSGBOX_DEFAULT
	goto EvermereStarterGrove_End

EvermereStarterGrove_Complete:
	removeobject VAR_TEMP_4
	call_if_ne VAR_TEMP_4, 1, EvermereStarterGrove_SendLeft
	call_if_ne VAR_TEMP_4, 2, EvermereStarterGrove_SendRight
	call_if_ne VAR_TEMP_4, 3, EvermereStarterGrove_SendDown
	setflag FLAG_TEMP_1
	setflag FLAG_TEMP_2
	setflag FLAG_TEMP_3
	setflag FLAG_SYS_POKEMON_GET
	setflag FLAG_RESCUED_BIRCH
	setflag FLAG_HIDE_ROUTE_101_BIRCH_STARTERS_BAG
	setflag FLAG_HIDE_ROUTE_101_BIRCH_ZIGZAGOON_BATTLE
	setflag FLAG_HIDE_ROUTE_101_BIRCH
	setvar VAR_ROUTE101_STATE, 3
	setvar VAR_EVERMERE_CHAPTER1, 4
	playse SE_WARP_OUT
	call EvermereStarterGrove_ClosePortal
	special EndPortalStorm
	setweather WEATHER_SUNNY
	doweather
	savebgm MUS_DUMMY
	fadedefaultbgm
	call EvermereStarterGrove_ClearPortal
	special DrawWholeMapView
	delay 110
	mugshot MUGSHOT_MYSTERY
	msgbox EvermereStarterGrove_TextComplete, MSGBOX_DEFAULT
	closemessage
	playse SE_PC_OFF
	delay 40
	mugshot MUGSHOT_PLAYER, MUGSHOT_NEUTRAL
	msgbox EvermereStarterGrove_TextRedDoor, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
	msgbox EvermereStarterGrove_TextHero, MSGBOX_DEFAULT
EvermereStarterGrove_End:
	releaseall
	end

EvermereStarterGrove_SendLeft:
	applymovement 1, EvermereStarterGrove_ReturnLeft
	waitmovement 1
	removeobject 1
	return
EvermereStarterGrove_SendRight:
	applymovement 2, EvermereStarterGrove_ReturnRight
	waitmovement 2
	removeobject 2
	return
EvermereStarterGrove_SendDown:
	applymovement 3, EvermereStarterGrove_ReturnDown
	waitmovement 3
	removeobject 3
	return

EvermereStarterGrove_TextVoice1:
    .string "???: …hello? Can you…hear me?$"
EvermereStarterGrove_TextWho:
    .string "{PLAYER}: Who said that?!$"
EvermereStarterGrove_TextVoice2:
    .string "???: The signal is weak. I don't\n"
    .string "have long.\p"
    .string "A storm is coming. You can't face it\n"
    .string "alone.\p"
    .string "So I'm sending you help!$"
EvermereStarterGrove_TextChoose:
    .string "???: Three partners made it through.\p"
    .string "Walk up to the one you want to\n"
    .string "travel with.$"
EvermereStarterGrove_TextAstrobud:
	.string "???: ASTROBUD, a sprout of\n"
	.string "starlight. Take it with you?$"
EvermereStarterGrove_TextCindrite:
	.string "???: CINDRITE, born from a cinder.\n"
	.string "Take it with you?$"
EvermereStarterGrove_TextDewlune:
	.string "???: DEWLUNE, a drop of moonlight.\n"
	.string "Take it with you?$"
EvermereStarterGrove_TextComplete:
	.string "???: Good. Keep it close.\p"
	.string "When you find the red door…open…$"
EvermereStarterGrove_TextRedDoor:
	.string "{PLAYER}: The voice is gone…\n"
	.string "What red door?$"
EvermereStarterGrove_TextHero:
	.string "{PLAYER}: Looks like it's you and\n"
	.string "me now, partner!$"
EvermereStarterGrove_TextNoRoom:
	.string "There is no room for a partner.$"

EvermereStarterGrove_ShowPortal:
	setmetatile 16, 9, 708, TRUE
	setmetatile 17, 9, 709, TRUE
	setmetatile 18, 9, 710, TRUE
	setmetatile 16, 10, 711, TRUE
	setmetatile 17, 10, 714, TRUE
	setmetatile 18, 10, 715, TRUE
    return
EvermereStarterGrove_OpenPortal:
    setvar VAR_TEMP_5, 1
    delay 8
    setvar VAR_TEMP_5, 2
    delay 8
    setvar VAR_TEMP_5, 3
    delay 8
    setvar VAR_TEMP_5, 4
    delay 8
    setvar VAR_TEMP_5, 5
    delay 16
    return
EvermereStarterGrove_ClosePortal:
    setvar VAR_TEMP_5, 4
    delay 8
    setvar VAR_TEMP_5, 3
    delay 8
    setvar VAR_TEMP_5, 2
    delay 8
    setvar VAR_TEMP_5, 1
    delay 8
    setvar VAR_TEMP_5, 0
    delay 8
    return
EvermereStarterGrove_TooEarly:
    mugshot MUGSHOT_PLAYER, MUGSHOT_NEUTRAL
    msgbox EvermereStarterGrove_TextTooEarly, MSGBOX_DEFAULT
    warp MAP_LITTLEROOT_TOWN, 9, 6
    waitstate
    releaseall
    end
EvermereStarterGrove_TextTooEarly:
    .string "It's quiet here. I should head back.$"

@ Runs once, the first time the player comes downstairs after setting the clock.
EvermereChapter1_OnFrame:
    map_script_2 VAR_LITTLEROOT_INTRO_STATE, 6, EvermereChapter1_MomCallsOver
    map_script_2 VAR_TEMP_9, 1, RingHome_Scene
    .2byte 0

EvermereChapter1_MomCallsOver:
    lockall
    delay 20
    playse SE_PIN
    applymovement 1, Common_Movement_ExclamationMark
    waitmovement 0
    applymovement 1, Common_Movement_Delay48
    waitmovement 0
    applymovement LOCALID_PLAYER, EvermereChapter1_PlayerComesDown
    applymovement 1, EvermereChapter1_MomWalksOver
    waitmovement 0
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMom, MSGBOX_DEFAULT
    closemessage
    setvar VAR_LITTLEROOT_INTRO_STATE, 7
    call_if_eq VAR_EVERMERE_CHAPTER1, 0, EvermereChapter1_StartErrand
    applymovement 1, EvermereChapter1_MomWalksBack
    waitmovement 0
    releaseall
    end
EvermereChapter1_StartErrand:
    setvar VAR_EVERMERE_CHAPTER1, 1
    call EvermereChapter1_MomShoes
    closemessage
    return
EvermereChapter1_PlayerComesDown:
    walk_down
    walk_down
    walk_down
    walk_in_place_faster_right
    step_end
EvermereChapter1_MomWalksOver:
    walk_left
    walk_left
    walk_left
    walk_left
    walk_left
    walk_left
    step_end
EvermereChapter1_MomWalksBack:
    walk_right
    walk_right
    walk_right
    walk_right
    walk_right
    walk_right
    walk_in_place_faster_down
    step_end

EvermereChapter1_Mom::
    lock
    faceplayer
    goto_if_eq VAR_CROWN_STATE, 17, HomeMom_Scene
    goto_if_set FLAG_SYS_POKEMON_GET, EvermereChapter1_MomAfter
    goto_if_unset FLAG_SET_WALL_CLOCK, EvermereChapter1_MomClock
    goto_if_eq VAR_EVERMERE_CHAPTER1, 1, EvermereChapter1_MomRepeat
    goto_if_eq VAR_EVERMERE_CHAPTER1, 2, EvermereChapter1_MomStoreReminder
    goto_if_ge VAR_EVERMERE_CHAPTER1, 3, EvermereChapter1_MomReturnReminder
    setvar VAR_LITTLEROOT_INTRO_STATE, 7
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMom, MSGBOX_DEFAULT
    setvar VAR_EVERMERE_CHAPTER1, 1
    call EvermereChapter1_MomShoes
    release
    end
EvermereChapter1_MomShoes:
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomShoes, MSGBOX_DEFAULT
    hidemugshot
    playfanfare MUS_OBTAIN_ITEM
    message EvermereChapter1_TextGotShoes
    waitmessage
    waitfanfare
    setflag FLAG_SYS_B_DASH
    setflag FLAG_RECEIVED_RUNNING_SHOES
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomRun, MSGBOX_DEFAULT
    return
EvermereChapter1_TextMomShoes:
    .string "MOM: Wait, your RUNNING SHOES!\n"
    .string "You always forget them.$"
EvermereChapter1_TextGotShoes:
    .string "{PLAYER} put on the RUNNING SHOES!$"
EvermereChapter1_TextMomRun:
    .string "MOM: Hold the B BUTTON to run.\n"
    .string "Just not in the house, please!$"
EvermereChapter1_MomRepeat:
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomFriendReminder, MSGBOX_DEFAULT
    release
    end
EvermereChapter1_MomStoreReminder:
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomStoreReminder, MSGBOX_DEFAULT
    release
    end
EvermereChapter1_MomReturnReminder:
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomReturnReminder, MSGBOX_DEFAULT
    release
    end
EvermereChapter1_MomClock:
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextClock, MSGBOX_DEFAULT
    release
    end
EvermereChapter1_MomAfter:
    goto_if_eq VAR_EVERMERE_CHAPTER1, 4, EvermereChapter1_MomErrandDone
    mugshot MUGSHOT_MOM
    call_if_eq VAR_EVERMERE_RIFT_STATE, 0, EvermereChapter1_MomSaysAfter
    call_if_eq VAR_EVERMERE_RIFT_STATE, 1, EvermereChapter1_MomSaysRift
    call_if_ge VAR_EVERMERE_RIFT_STATE, 2, EvermereChapter1_MomSaysSafe
    closemessage
    call Common_EventScript_OutOfCenterPartyHeal
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomHealed, MSGBOX_DEFAULT
    release
    end
EvermereChapter1_MomSaysAfter:
    goto_if_lt VAR_DRESCO_LAB_STATE, 2, EvermereChapter1_MomSaysWay
    msgbox EvermereChapter1_TextMomAfter, MSGBOX_DEFAULT
    return
EvermereChapter1_MomSaysRift:
    msgbox EvermereChapter1_TextMomRift, MSGBOX_DEFAULT
    return
EvermereChapter1_MomSaysSafe:
    msgbox EvermereChapter1_TextMomSafe, MSGBOX_DEFAULT
    return
EvermereChapter1_TextMomRift:
    .string "MOM: The sky by the lake looks so\n"
    .string "strange. The neighbors are worried.\p"
    .string "If you have to go up there, rest\n"
    .string "first. Please.$"
EvermereChapter1_TextMomSafe:
    .string "MOM: The lake is peaceful again.\n"
    .string "I'm so proud of you, {PLAYER}!$"
EvermereChapter1_TextMomHealed:
    .string "MOM: All rested! Off you go, honey.$"
EvermereChapter1_MomErrandDone:
    call EvermereChapter1_MomScene
    release
    end

@ Set when the player walks into their own house with the groceries and a new partner
EvermereChapter1_MomIsWaiting::
    setvar VAR_TEMP_1, 1
    return

EvermereChapter1_MomMeetsPartner::
    setvar VAR_TEMP_1, 2
    setflag FLAG_SAFE_FOLLOWER_MOVEMENT @ MOM may move without sending the partner back to its ball
    @ The first step in brings the partner out of its ball: give it time before everyone freezes
    delay 60
    lockall
    applymovement 1, Common_Movement_FacePlayer
    waitmovement 0
    call EvermereChapter1_MomScene
    clearflag FLAG_SAFE_FOLLOWER_MOVEMENT
    releaseall
    end

EvermereChapter1_MomScene:
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomErrandDone, MSGBOX_DEFAULT
    closemessage
    delay 20
    playse SE_PIN
    applymovement 1, Common_Movement_ExclamationMark
    waitmovement 0
    applymovement 1, EvermereChapter1_MomJumps
    waitmovement 0
    delay 16
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomWhat, MSGBOX_DEFAULT
    closemessage
    call_if_eq VAR_STARTER_MON, 0, EvermereChapter1_MomSeesAstrobud
    call_if_eq VAR_STARTER_MON, 1, EvermereChapter1_MomSeesCindrite
    call_if_eq VAR_STARTER_MON, 2, EvermereChapter1_MomSeesDewlune
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomNeverSeen, MSGBOX_DEFAULT
    mugshot MUGSHOT_PLAYER, MUGSHOT_NEUTRAL
    msgbox EvermereChapter1_TextTellMom, MSGBOX_DEFAULT
    closemessage
    applymovement 1, Common_Movement_Delay48
    waitmovement 0
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomRedDoor, MSGBOX_DEFAULT
    mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
    msgbox EvermereChapter1_TextTheRedDoor, MSGBOX_DEFAULT
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomDirections, MSGBOX_DEFAULT
    closemessage
    setvar VAR_EVERMERE_CHAPTER1, 5
    setflag FLAG_MISSION_RED_DOOR_ACTIVE
    giveitem ITEM_POKE_BALL, 5
    giveitem ITEM_POTION, 3
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomDex, MSGBOX_DEFAULT
    hidemugshot
    playfanfare MUS_OBTAIN_ITEM
    message EvermereChapter1_TextGotDex
    waitmessage
    waitfanfare
    setflag FLAG_SYS_POKEDEX_GET
    special SetUnlockedPokedexFlags
    special HealPlayerParty
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomGoOn, MSGBOX_DEFAULT
    closemessage
    return
EvermereChapter1_MomSeesAstrobud:
    playmoncry SPECIES_ASTROBUD, CRY_MODE_NORMAL
    waitmoncry
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomAstrobud, MSGBOX_DEFAULT
    return
EvermereChapter1_MomSeesCindrite:
    playmoncry SPECIES_CINDRITE, CRY_MODE_NORMAL
    waitmoncry
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomCindrite, MSGBOX_DEFAULT
    return
EvermereChapter1_MomSeesDewlune:
    playmoncry SPECIES_DEWLUNE, CRY_MODE_NORMAL
    waitmoncry
    mugshot MUGSHOT_MOM
    msgbox EvermereChapter1_TextMomDewlune, MSGBOX_DEFAULT
    return
EvermereChapter1_MomJumps:
    jump_in_place_down
    delay_8
    step_end
EvermereChapter1_TextMomWhat:
    .string "MOM: Wait. Sweetie…\n"
    .string "WHAT is THAT behind you?!$"
EvermereChapter1_TextMomAstrobud:
    .string "MOM: It has little STARS on its\n"
    .string "leaves! Actual stars!\p"
    .string "Plants don't do that! I have a\n"
    .string "garden, I would know!$"
EvermereChapter1_TextMomCindrite:
    .string "MOM: It's made of rock… and it's\n"
    .string "ON FIRE!\p"
    .string "Not near the curtains!\n"
    .string "NOT near the curtains!$"
EvermereChapter1_TextMomDewlune:
    .string "MOM: It's glowing! It's just…\n"
    .string "floating there and glowing!\p"
    .string "It looks like a piece of the moon\n"
    .string "followed you home!$"
EvermereChapter1_TextMomNeverSeen:
    .string "MOM: I know every POKéMON around\n"
    .string "EVERMERE. I grew up with them.\p"
    .string "I have never seen one like this.\n"
    .string "Where did you find it?$"
EvermereChapter1_TextTellMom:
    .string "{PLAYER}: It came out of a light in\n"
    .string "the woods. A voice sent it to me.\p"
    .string "Then it said something about a\n"
    .string "red door.$"
EvermereChapter1_TextMomRedDoor:
    .string "MOM: A red door?\p"
    .string "…There's an old building like that\n"
    .string "in DRESCO CITY.\p"
    .string "Everything on that street is grey,\n"
    .string "except for one bright red door.\p"
    .string "It was locked up years ago. Nobody\n"
    .string "remembers who lived there.$"
EvermereChapter1_TextTheRedDoor:
    .string "{PLAYER}: That has to be it!$"
EvermereChapter1_TextMomDirections:
    .string "MOM: I can see it on your face.\n"
    .string "You're going, aren't you?\p"
    .string "Then listen. Go north through\n"
    .string "BELLIN TOWN again.\p"
    .string "Keep going north to ROUTE 102 and\n"
    .string "follow the road west to DRESCO.\p"
    .string "And take these with you.$"
EvermereChapter1_TextMomDex:
    .string "MOM: And one more thing.\p"
    .string "I've kept this in the drawer for the\n"
    .string "day you'd bring a partner home.$"
EvermereChapter1_TextGotDex:
    .string "{PLAYER} received the POKéDEX!\p"
    .string "Every POKéMON you meet gets a page.$"
EvermereChapter1_TextMomGoOn:
    .string "MOM: Come home whenever you need\n"
    .string "a rest, okay?\p"
    .string "And you, little one… take care of\n"
    .string "my kid.$"
EvermereChapter1_NeighborMom::
    goto_if_ge VAR_RING_STATE, 12, RingHome_Mom
    msgbox EvermereChapter1_TextNeighborMom, MSGBOX_NPC
    end
EvermereChapter1_Neighbor::
    lock
    faceplayer
    goto_if_lt VAR_EVERMERE_CHAPTER1, 1, EvermereChapter1_NeighborEarly
    goto_if_ge VAR_EVERMERE_CHAPTER1, 2, EvermereChapter1_NeighborRepeat
    msgbox EvermereChapter1_TextDream, MSGBOX_DEFAULT
    setvar VAR_EVERMERE_CHAPTER1, 2
    setvar VAR_LITTLEROOT_RIVAL_STATE, 3
    setvar VAR_LITTLEROOT_TOWN_STATE, 1
    release
    end
EvermereChapter1_NeighborEarly:
    msgbox EvermereChapter1_TextNeighborEarly, MSGBOX_DEFAULT
    release
    end
EvermereChapter1_NeighborRepeat:
    msgbox EvermereChapter1_TextNeighborRepeat, MSGBOX_DEFAULT
    release
    end
EvermereChapter1_TextClock:
    .string "Honey, set the clock in your room\n"
    .string "before you head out.$"
EvermereChapter1_TextMom:
    .string "MOM: Good morning, sweetie!\n"
    .string "Did you sleep well?\p"
    .string "I need you to pick something up\n"
    .string "from the store for me.\p"
    .string "It's in BELLIN TOWN, just north\n"
    .string "of here, past ROUTE 101.\p"
    .string "I've already spoken to the clerk.\n"
    .string "Just tell them I sent you.\p"
    .string "Come straight home when you're\n"
    .string "finished, okay? Be careful!$"
EvermereChapter1_TextMomFriendReminder:
    .string "MOM: The store is in BELLIN TOWN,\n"
    .string "just north of here.\p"
    .string "Your friend next door is up too,\n"
    .string "if you want to say hi first.$"
EvermereChapter1_TextMomStoreReminder:
    .string "MOM: Don't forget the store!\p"
    .string "The clerk in BELLIN TOWN is\n"
    .string "expecting you.$"
EvermereChapter1_TextMomReturnReminder:
    .string "MOM: Thanks for going to the store,\n"
    .string "sweetie!$"
EvermereChapter1_TextMomErrandDone:
    .string "MOM: There you are, sweetie!\p"
    .string "You got everything from the store?\n"
    .string "Thank you so much!$"
EvermereChapter1_MomSaysWay:
    msgbox EvermereChapter1_TextMomWay, MSGBOX_DEFAULT
    return
EvermereChapter1_TextMomWay:
    .string "MOM: The red door is in DRESCO CITY.\p"
    .string "North to BELLIN TOWN, up to\n"
    .string "ROUTE 102, then west.$"
EvermereChapter1_TextMomAfter:
    .string "MOM: I still can't get over your new\n"
    .string "friend. What a pair you two are!$"
EvermereChapter1_TextNeighborMom:
    .string "Good morning! Your friend is\n"
    .string "upstairs.$"
EvermereChapter1_TextDream:
    .string "I had the strangest dream last night.\p"
    .string "There was a huge screen, and someone\n"
    .string "was standing in the darkness.\p"
    .string "Wait... You saw it too?\p"
    .string "How could we have the same dream?\p"
    .string "I wish we knew what it meant.\p"
    .string "You've got an errand? I'll see you\n"
    .string "when you get back.$"
EvermereChapter1_TextNeighborEarly:
    .string "Hey! Did you just wake up too?$"
EvermereChapter1_TextNeighborRepeat:
    .string "I can't stop thinking about that\n"
    .string "dream.$"

@ ---- the father is home again
RingHome_Transition::
	clearflag FLAG_TEMP_13
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	goto_if_ge VAR_RING_STATE, 12, RingHome_TransitionEnd
	clearflag FLAG_TEMP_14
	setvar VAR_TEMP_9, 1
RingHome_TransitionEnd:
	end

RingHome_Scene::
	lockall
	setvar VAR_TEMP_9, 2
	delay 20
	playmoncry SPECIES_STOUTLAND, CRY_MODE_NORMAL
	applymovement LOCALID_RINGHOME_FRIEND, Common_Movement_FacePlayer
	waitmovement 0
	waitmoncry
	applymovement LOCALID_PLAYER, RingHome_StepIn
	waitmovement 0
	playbgm MUS_MIRROR_HOME, FALSE
	call Friend_FaceHappy
	msgbox RingHome_0, MSGBOX_DEFAULT
	hidemugshot
	msgbox RingHome_1, MSGBOX_DEFAULT
	msgbox RingHome_2, MSGBOX_DEFAULT
	msgbox RingHome_3, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox RingHome_4, MSGBOX_DEFAULT
	hidemugshot
	msgbox RingHome_5, MSGBOX_DEFAULT
	giveitem ITEM_SCOPE_LENS
	msgbox RingHome_6, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox RingHome_7, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox RingHome_8, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setvar VAR_RING_STATE, 12
	setflag FLAG_MISSION_FATHER_DONE
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	special HealPlayerParty
	waitfanfare
	removeobject LOCALID_RINGHOME_GIFT_1
	removeobject LOCALID_RINGHOME_GIFT_2
	setflag FLAG_TEMP_14
	fadescreen FADE_FROM_BLACK
	msgbox RingHome_9, MSGBOX_DEFAULT
	fadedefaultbgm
	releaseall
	end
RingHome_StepIn:
	walk_up
	step_end
RingHome_Dad::
	msgbox RingHome_10, MSGBOX_NPC
	end
RingHome_Dog::
	lock
	faceplayer
	playmoncry SPECIES_STOUTLAND, CRY_MODE_NORMAL
	msgbox RingHome_11, MSGBOX_DEFAULT
	waitmoncry
	release
	end
RingHome_Friend::
	lock
	faceplayer
	call Friend_FaceHappy
	msgbox RingHome_12, MSGBOX_DEFAULT
	hidemugshot
	release
	end
RingHome_Gift::
	msgbox RingHome_13, MSGBOX_SIGN
	end
RingHome_Mom:
	msgbox RingHome_14, MSGBOX_NPC
	end

RingHome_0:
	.string "{PLAYER}! You are just in time. We did\n"
	.string "not cut the cake without you!$"

RingHome_1:
	.string "He walked through that door and said:\n"
	.string "“What is for dinner?”\p"
	.string "I threw a spoon at him. Then I cried.\n"
	.string "Then I threw another one.$"

RingHome_2:
	.string "DAD: She has a wonderful aim.$"

RingHome_3:
	.string "DAD: Now. Two birthdays, two parcels.\n"
	.string "I carried them from world to world.$"

RingHome_4:
	.string "A new KITE! And… two soup tins on a\n"
	.string "string?\p"
	.string "It is a TELEPHONE! You made me a\n"
	.string "telephone!$"

RingHome_5:
	.string "DAD: So that I never miss a call again.\p"
	.string "And there is a third parcel. {PLAYER},\n"
	.string "this one is for you. I looked through\l"
	.string "it every night for a way home.$"

RingHome_6:
	.string "DAD: And then you simply walked into\n"
	.string "the picture.$"

RingHome_7:
	.string "You know, for so long I only thought\n"
	.string "about finding Dad.\p"
	.string "Now he is right there, with cream in\n"
	.string "his beard. And I think… I want to see\l"
	.string "how far I can go. As a TRAINER.$"

RingHome_8:
	.string "So you had better hurry with that next\n"
	.string "BADGE. I am right behind you!$"

RingHome_9:
	.string "You all stayed much too long, and ate\n"
	.string "much too much.$"

RingHome_10:
	.string "DAD: I am officially not allowed to\n"
	.string "check relays before spring.\p"
	.string "Best rule I have ever been given.$"

RingHome_11:
	.string "BISCUIT smells of the sea, of soup, and\n"
	.string "a little of stars.$"

RingHome_12:
	.string "Dad snores. I forgot that he snores. It\n"
	.string "is the best sound in the world.$"

RingHome_13:
	.string "A parcel in paper with small stars. The\n"
	.string "corners have travelled a lot.$"

RingHome_14:
	.string "The table is too small again. I have\n"
	.string "missed that so much.$"

HomeMom_Scene:
	mugshot MUGSHOT_MOM
	msgbox HomeMom_0, MSGBOX_DEFAULT
	hidemugshot
	mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
	msgbox HomeMom_1, MSGBOX_DEFAULT
	hidemugshot
	mugshot MUGSHOT_MOM
	msgbox HomeMom_2, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	mugshot MUGSHOT_MOM
	msgbox HomeMom_3, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setvar VAR_CROWN_STATE, 18
	setflag FLAG_MISSION_HOME_DONE
	setflag FLAG_MISSION_LEAGUE_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 35
	playfanfare MUS_OBTAIN_ITEM
	message HomeMom_4
	waitmessage
	waitfanfare
	closemessage
	release
	end

HomeMom_0:
	.string "{PLAYER}. Four times I called.\p"
	.string "A walk, he says! With THOSE shoes? And\n"
	.string "what is that big, beautiful thing in my\l"
	.string "living room?$"

HomeMom_1:
	.string "That is OMNEXION, MOM. It was a small\n"
	.string "star once. We saved… it is a long\l"
	.string "story.$"

HomeMom_2:
	.string "Then sit down. There is soup. For you\n"
	.string "too, big one. Mind the lamp.$"

HomeMom_3:
	.string "You have come a long way from that trip\n"
	.string "to the store in BELLIN.\p"
	.string "But you are always welcome here. And\n"
	.string "now go and finish what you started. I\l"
	.string "will watch the LEAGUE on TV!$"

HomeMom_4:
	.string "The MULTIVERSE is safe. Only the LEAGUE\n"
	.string "is left.$"

