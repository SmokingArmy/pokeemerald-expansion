StillHouse_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, House_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, House_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, House_OnFrame
	.byte 0

House_OnTransition:
	call_if_ge VAR_CROWN_STATE, 12, House_NoLuminex
	call House_HideMons
	end
House_NoLuminex:
	setflag FLAG_TEMP_15
	return
House_HideMons:
	call_if_ge VAR_HOUSE_PIECES, 1, House_HideMon0
	call_if_ge VAR_HOUSE_PIECES, 2, House_HideMon1
	call_if_ge VAR_HOUSE_PIECES, 3, House_HideMon2
	call_if_ge VAR_HOUSE_PIECES, 4, House_HideMon3
	return
House_HideMon0:
	setflag FLAG_TEMP_11
	return
House_HideMon1:
	setflag FLAG_TEMP_12
	return
House_HideMon2:
	setflag FLAG_TEMP_13
	return
House_HideMon3:
	setflag FLAG_TEMP_14
	return

House_OnLoad:
	callnative House_DrawPieces
	call_if_eq VAR_HOUSE_PIECES, 4, House_BarsOpen
	call_if_ge VAR_CROWN_STATE, 12, House_DoorOpen
	end
House_BarsOpen:
	setmetatile 15, 14, 0x2C, FALSE
	setmetatile 16, 14, 0x2F, FALSE
	setmetatile 17, 14, 0x31, FALSE
	return
House_DoorOpen:
	setmetatile 15, 1, 0xFB, TRUE
	setmetatile 16, 1, 0xFC, TRUE
	setmetatile 17, 1, 0xFD, TRUE
	setmetatile 15, 2, 0x101, TRUE
	setmetatile 16, 2, 0x102, FALSE
	setmetatile 17, 2, 0x103, TRUE
	return

House_OnFrame:
	map_script_2 VAR_CROWN_STATE, 10, House_Arrive
	.2byte 0

House_Arrive:
	lockall
	setvar VAR_CROWN_STATE, 11
	delay 40
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox House_Arrive_0, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	releaseall
	end

House_Luminex::
	lockall
	playmoncry SPECIES_LUMINEX, CRY_MODE_WEAK
	waitmoncry
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox House_Luminex_0, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_CLICK
	delay 20
	playse SE_PC_OFF
	special Luminex_FieldOff
	setvar VAR_CROWN_STATE, 12
	delay 30
	playmoncry SPECIES_LUMINEX, CRY_MODE_NORMAL
	applymovement LOCALID_HOUSE_LUMINEX, House_Hop
	waitmovement 0
	waitmoncry
	msgbox House_Luminex_1, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
	msgbox House_Luminex_2, MSGBOX_DEFAULT
	hidemugshot
House_TakeBack:
	callnative Luminex_GiveBack
	goto_if_eq VAR_RESULT, TRUE, House_Together
	msgbox House_Luminex_3, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special ChoosePartyMon
	waitstate
	lockall
	goto_if_ge VAR_0x8004, PARTY_SIZE, House_TakeBack
	callnative Luminex_MakeRoom
	goto_if_eq VAR_RESULT, TRUE, House_TakeBack
	msgbox House_Luminex_4, MSGBOX_DEFAULT
	setvar VAR_CROWN_STATE, 11
	releaseall
	end
House_Together:
	closemessage
	setflag FLAG_TEMP_15
	removeobject LOCALID_HOUSE_LUMINEX
	playfanfare MUS_OBTAIN_ITEM
	message House_Luminex_5
	waitmessage
	waitfanfare
	closemessage
	special HealPlayerParty
	delay 20
	playse SE_M_CHARGE
	delay 30
	call House_DoorOpen
	special DrawWholeMapView
	playse SE_DOOR
	delay 30
	msgbox House_Luminex_6, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox House_Luminex_7, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	releaseall
	end
House_Hop:
	jump_in_place_down
	jump_in_place_down
	step_end

House_Anchor0::
	lockall
	goto_if_ge VAR_HOUSE_PIECES, 1, House_AnchorEnd
	msgbox House_Anchor_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, House_AnchorEnd
	closemessage
	playse SE_CLICK
	delay 20
	goto_if_ne VAR_HOUSE_PIECES, 0, House_Wrong
	addvar VAR_HOUSE_PIECES, 1
	playmoncry SPECIES_SNORUNT, CRY_MODE_NORMAL
	waitmoncry
	call House_Home
	msgbox House_Gone0, MSGBOX_DEFAULT
	goto_if_eq VAR_HOUSE_PIECES, 4, House_AllHome
	closemessage
	releaseall
	end

House_Mon0::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SNORUNT, CRY_MODE_NORMAL
	msgbox House_Mon0_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

House_Plaque0::
	lockall
	goto_if_ge VAR_HOUSE_PIECES, 1, House_PlaqueEmpty
	msgbox House_Plaque0_0, MSGBOX_DEFAULT
	releaseall
	end

House_Anchor1::
	lockall
	goto_if_ge VAR_HOUSE_PIECES, 2, House_AnchorEnd
	msgbox House_Anchor_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, House_AnchorEnd
	closemessage
	playse SE_CLICK
	delay 20
	goto_if_ne VAR_HOUSE_PIECES, 1, House_Wrong
	addvar VAR_HOUSE_PIECES, 1
	playmoncry SPECIES_MEOWTH, CRY_MODE_NORMAL
	waitmoncry
	call House_Home
	msgbox House_Gone1, MSGBOX_DEFAULT
	goto_if_eq VAR_HOUSE_PIECES, 4, House_AllHome
	closemessage
	releaseall
	end

House_Mon1::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_MEOWTH, CRY_MODE_NORMAL
	msgbox House_Mon1_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

House_Plaque1::
	lockall
	goto_if_ge VAR_HOUSE_PIECES, 2, House_PlaqueEmpty
	msgbox House_Plaque1_0, MSGBOX_DEFAULT
	releaseall
	end

House_Anchor2::
	lockall
	goto_if_ge VAR_HOUSE_PIECES, 3, House_AnchorEnd
	msgbox House_Anchor_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, House_AnchorEnd
	closemessage
	playse SE_CLICK
	delay 20
	goto_if_ne VAR_HOUSE_PIECES, 2, House_Wrong
	addvar VAR_HOUSE_PIECES, 1
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
	waitmoncry
	call House_Home
	msgbox House_Gone2, MSGBOX_DEFAULT
	goto_if_eq VAR_HOUSE_PIECES, 4, House_AllHome
	closemessage
	releaseall
	end

House_Mon2::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_KRABBY, CRY_MODE_NORMAL
	msgbox House_Mon2_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

House_Plaque2::
	lockall
	goto_if_ge VAR_HOUSE_PIECES, 3, House_PlaqueEmpty
	msgbox House_Plaque2_0, MSGBOX_DEFAULT
	releaseall
	end

House_Anchor3::
	lockall
	goto_if_ge VAR_HOUSE_PIECES, 4, House_AnchorEnd
	msgbox House_Anchor_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, House_AnchorEnd
	closemessage
	playse SE_CLICK
	delay 20
	goto_if_ne VAR_HOUSE_PIECES, 3, House_Wrong
	addvar VAR_HOUSE_PIECES, 1
	playmoncry SPECIES_ZIGZAGOON, CRY_MODE_NORMAL
	waitmoncry
	call House_Home
	msgbox House_Gone3, MSGBOX_DEFAULT
	goto_if_eq VAR_HOUSE_PIECES, 4, House_AllHome
	closemessage
	releaseall
	end

House_Mon3::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_ZIGZAGOON, CRY_MODE_NORMAL
	msgbox House_Mon3_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

House_Plaque3::
	lockall
	goto_if_ge VAR_HOUSE_PIECES, 4, House_PlaqueEmpty
	msgbox House_Plaque3_0, MSGBOX_DEFAULT
	releaseall
	end

House_AnchorEnd:
	closemessage
	releaseall
	end
House_PlaqueEmpty:
	msgbox House_PlaqueEmpty_0, MSGBOX_DEFAULT
	releaseall
	end
House_Home:
	playse SE_WARP_IN
	fadescreen FADE_TO_WHITE
	call_if_eq VAR_HOUSE_PIECES, 1, House_GoMon0
	call_if_eq VAR_HOUSE_PIECES, 2, House_GoMon1
	call_if_eq VAR_HOUSE_PIECES, 3, House_GoMon2
	call_if_eq VAR_HOUSE_PIECES, 4, House_GoMon3
	callnative House_DrawPieces
	special DrawWholeMapView
	delay 20
	fadescreen FADE_FROM_WHITE
	return
House_GoMon0:
	setflag FLAG_TEMP_11
	removeobject LOCALID_HOUSE_MON0
	return
House_GoMon1:
	setflag FLAG_TEMP_12
	removeobject LOCALID_HOUSE_MON1
	return
House_GoMon2:
	setflag FLAG_TEMP_13
	removeobject LOCALID_HOUSE_MON2
	return
House_GoMon3:
	setflag FLAG_TEMP_14
	removeobject LOCALID_HOUSE_MON3
	return

House_Wrong:
	playse SE_FAILURE
	delay 20
	goto_if_eq VAR_HOUSE_PIECES, 0, House_WrongFirst
	msgbox House_Wrong_0, MSGBOX_DEFAULT
	closemessage
	setvar VAR_HOUSE_PIECES, 0
	playse SE_WARP_OUT
	fadescreen FADE_TO_WHITE
	callnative House_DrawPieces
	special DrawWholeMapView
	clearflag FLAG_TEMP_11
	addobject LOCALID_HOUSE_MON0
	clearflag FLAG_TEMP_12
	addobject LOCALID_HOUSE_MON1
	clearflag FLAG_TEMP_13
	addobject LOCALID_HOUSE_MON2
	clearflag FLAG_TEMP_14
	addobject LOCALID_HOUSE_MON3
	delay 20
	fadescreen FADE_FROM_WHITE
	releaseall
	end
House_WrongFirst:
	msgbox House_Wrong_1, MSGBOX_DEFAULT
	closemessage
	releaseall
	end

House_AllHome:
	closemessage
	delay 20
	playse SE_PC_OFF
	call House_BarsOpen
	special DrawWholeMapView
	delay 40
	msgbox House_AllHome_0, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_LUMINEX, CRY_MODE_WEAK
	waitmoncry
	releaseall
	end

House_Healer::
	lockall
	msgbox House_Healer_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, House_AnchorEnd
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox House_Healer_1, MSGBOX_DEFAULT
	releaseall
	end

House_Arrive_0:
	.string "What is this place? There is SNOW in\n"
	.string "here. And a beach. Behind glass…$"

House_Luminex_0:
	.string "LUMINEX! I am here. I am getting you\n"
	.string "out of this thing!$"

House_Luminex_1:
	.string "The field goes out like a candle.\p"
	.string "LUMINEX looks at you for a long time.\n"
	.string "Then it runs into your arms.$"

House_Luminex_2:
	.string "You are warm. You are so warm. I am\n"
	.string "never letting go of you again, okay?$"

House_Luminex_3:
	.string "LUMINEX wants to come with you, but\n"
	.string "your team is full. Who goes to the PC?$"

House_Luminex_4:
	.string "The PC is full as well. Make some room\n"
	.string "and come back.$"

House_Luminex_5:
	.string "LUMINEX is back! All that light has\n"
	.string "made it strong.$"

House_Luminex_6:
	.string "“THANK YOU FOR BRINGING IT TO ME. THE\n"
	.string "DOOR IS OPEN.”$"

House_Luminex_7:
	.string "That voice… I am not bringing you\n"
	.string "anything. But we do have to talk.$"

House_Anchor_0:
	.string "An anchor. It holds this piece of a\n"
	.string "world down. Switch it off?$"

House_Gone0:
	.string "A last snowflake, and the forest is\n"
	.string "gone. It is home.$"

House_Gone1:
	.string "The park is gone. Somewhere in NEON\n"
	.string "CITY, people are getting their bench\l"
	.string "back.$"

House_Gone2:
	.string "One wave runs out over the bare floor.\n"
	.string "Then it is gone, too.$"

House_Gone3:
	.string "The smell of grass stays in the air for\n"
	.string "a moment. EVERMERE is whole again.$"

House_Mon0_0:
	.string "SNORUNT has built a small wall of snow\n"
	.string "against the light.$"

House_Mon1_0:
	.string "MEOWTH sits under the lamp and waits\n"
	.string "for a street that is not there.$"

House_Mon2_0:
	.string "KRABBY walks to the edge of the sea,\n"
	.string "bumps into the glass and walks back.$"

House_Mon3_0:
	.string "ZIGZAGOON runs in zigzags until the\n"
	.string "piece is over. Then it starts again.$"

House_Plaque0_0:
	.string "“DAY 305. PIECE FOUR: A FOREST NEAR\n"
	.string "NORTHVEIL. CUT TOOK NINE SECONDS.”\p"
	.string "The cut goes straight through the\n"
	.string "trees.$"

House_Plaque1_0:
	.string "“DAY 244. PIECE THREE: A PARK IN NEON\n"
	.string "CITY. NOBODY NOTICED.”$"

House_Plaque2_0:
	.string "“DAY 160. PIECE TWO: A BEACH NEAR\n"
	.string "TIDEHAVEN. THE TIDE STILL WORKS.”$"

House_Plaque3_0:
	.string "“DAY 90. PIECE ONE: A GARDEN IN\n"
	.string "EVERMERE.”\p"
	.string "That is five minutes from your front\n"
	.string "door.$"

House_PlaqueEmpty_0:
	.string "The sign is still here. The piece has\n"
	.string "gone home.$"

House_Wrong_0:
	.string "A newer piece is still pulling at it.\n"
	.string "Then everything snaps back into place!$"

House_Wrong_1:
	.string "It flickers and comes back. A newer\n"
	.string "piece is still pulling at it.$"

House_AllHome_0:
	.string "Without the pieces the barrier has\n"
	.string "nothing to stand on. It goes out.$"

House_Healer_0:
	.string "An old healing machine from the colony.\n"
	.string "It still means well. Use it?$"

House_Healer_1:
	.string "Your POKéMON are as good as new!$"

House_Log::
	lockall
	msgbox House_Log_0, MSGBOX_DEFAULT
	releaseall
	end

House_Log_0:
	.string "“NOTE TO ALL: the pieces hang on to\n"
	.string "each other. If you ever have to let one\l"
	.string "go, take the NEWEST first.”\p"
	.string "“If you begin with an old one, the\n"
	.string "newer ones pull it right back. Ask the\l"
	.string "cat.”$"

House_Door::
	lockall
	msgbox House_Door_0, MSGBOX_DEFAULT
	releaseall
	end

House_Door_0:
	.string "The light in the door turns slowly. It\n"
	.string "does not even look at you.$"

House_Bars::
	lockall
	msgbox House_Bars_0, MSGBOX_DEFAULT
	releaseall
	end

House_Bars_0:
	.string "A barrier of light. It hums the same\n"
	.string "tune as the four anchors.$"

House_Desk::
	lockall
	msgbox House_Desk_0, MSGBOX_DEFAULT
	releaseall
	end

House_Desk_0:
	.string "A curve on a screen: “SUBJECT DOES NOT\n"
	.string "COOPERATE.” Somebody has drawn a small\l"
	.string "star next to it.$"

House_Item1::
	finditem ITEM_RARE_CANDY
	end

House_Item2::
	finditem ITEM_MAX_ELIXIR
	end

House_Worker::
	msgbox House_Worker_0, MSGBOX_NPC
	end

House_Worker_0:
	.string "I dust the worlds. That is my job. I\n"
	.string "dust them, and I do not ask.\p"
	.string "But the little one up there… it looks\n"
	.string "at the snow all day. I think it wants\l"
	.string "to see it from the inside.$"

House_Enzo::
	trainerbattle_single TRAINER_HOUSE_ENZO, House_Enzo_In, House_Enzo_Out
	msgbox House_Enzo_After, MSGBOX_AUTOCLOSE
	end

House_Enzo_In:
	.string "Do not lean on the glass! There is an\n"
	.string "ocean behind it!$"

House_Enzo_Out:
	.string "I should have stayed with washing\n"
	.string "machines.$"

House_Enzo_After:
	.string "Day 90, day 160… I was there for all\n"
	.string "of them. It gets easier. That is the\l"
	.string "bad part.$"

House_Marit::
	trainerbattle_single TRAINER_HOUSE_MARIT, House_Marit_In, House_Marit_Out
	msgbox House_Marit_After, MSGBOX_AUTOCLOSE
	end

House_Marit_In:
	.string "He is going to put them all in one\n"
	.string "room. Every world. No more doors!$"

House_Marit_Out:
	.string "It sounded so good when he said it.$"

House_Marit_After:
	.string "No doors means no locks. It also means\n"
	.string "no front door. I never thought of that.$"

House_Jorun::
	trainerbattle_single TRAINER_HOUSE_JORUN, House_Jorun_In, House_Jorun_Out
	msgbox House_Jorun_After, MSGBOX_AUTOCLOSE
	end

House_Jorun_In:
	.string "You are the one from the dream. He\n"
	.string "told us you would come.$"

House_Jorun_Out:
	.string "He did not tell us THAT.$"

House_Jorun_After:
	.string "He never sleeps, you know. He says he\n"
	.string "has slept enough for one life.$"

