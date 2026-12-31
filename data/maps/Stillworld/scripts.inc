Stillworld_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Still_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Still_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, Still_OnFrame
	.byte 0

Still_OnLoad:
	call_if_set FLAG_STILL_POWER, Still_Open
	end
Still_Open:
	setmetatile 29, 29, 0x12B, FALSE
	setmetatile 30, 29, 0x122, FALSE
	setmetatile 31, 29, 0x12F, FALSE
	return

Still_OnFrame:
	map_script_2 VAR_CROWN_STATE, 8, Still_Arrive
	map_script_2 VAR_CROWN_STATE, 15, Still_Turns
	.2byte 0

Still_Arrive:
	lockall
	setvar VAR_CROWN_STATE, 9
	delay 60
	msgbox Still_Arrive_0, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox Still_Arrive_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	delay 20
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox Still_Arrive_2, MSGBOX_DEFAULT
	call Nexus_HangUp
	releaseall
	end

@ A searchlight has found you
Still_EventScript_Seen::
	lockall
	playse SE_PC_OFF
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	playse SE_M_THUNDER_WAVE
	addvar VAR_STILL_SEEN, 1
	call_if_eq VAR_STILL_SEEN, 1, Still_SeenFirst
	closemessage
	fadescreen FADE_TO_BLACK
	warpsilent MAP_STILLWORLD, 30, 49
	waitstate
	releaseall
	end
Still_SeenFirst:
	msgbox Still_Seen_0, MSGBOX_DEFAULT
	return

Still_Box::
	lockall
	goto_if_set FLAG_STILL_POWER, Still_BoxOff
	msgbox Still_Box_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Still_BoxEnd
	closemessage
	playse SE_CLICK
	delay 20
	playse SE_PC_OFF
	setflag FLAG_STILL_POWER
	call Still_Open
	special DrawWholeMapView
	delay 40
	msgbox Still_Box_1, MSGBOX_DEFAULT
Still_BoxEnd:
	releaseall
	end
Still_BoxOff:
	msgbox Still_Box_2, MSGBOX_DEFAULT
	releaseall
	end

Still_Home::
	lockall
	msgbox Still_Home_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Still_HomeNo
	closemessage
	playse SE_WARP_OUT
	fadescreen FADE_TO_WHITE
	warpsilent MAP_CORRUPTED_WORLD, 61, 12
	waitstate
	releaseall
	end
Still_HomeNo:
	closemessage
	applymovement LOCALID_PLAYER, Still_StepUp
	waitmovement 0
	releaseall
	end
Still_StepUp:
	walk_up
	step_end

Still_Door::
	lockall
	delay 20
	playse SE_M_CHARGE
	msgbox Still_Door_0, MSGBOX_DEFAULT
	goto_if_ge VAR_CROWN_STATE, 10, Still_DoorEnd
	closemessage
	playmoncry SPECIES_LUMINEX, CRY_MODE_ENCOUNTER
	waitmoncry
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox Still_Door_1, MSGBOX_DEFAULT
	hidemugshot
	setvar VAR_CROWN_STATE, 10
Still_DoorEnd:
	msgbox Still_Door_2, MSGBOX_DEFAULT
	closemessage
	playse SE_M_CHARGE
	delay 30
	playse SE_DOOR
	fadescreen FADE_TO_BLACK
	warpsilent MAP_STILL_HOUSE, 16, 46
	waitstate
	releaseall
	end

Still_Arrive_0:
	.string "No wind. No sound. Not even your own\n"
	.string "steps.$"

Still_Arrive_1:
	.string "The sea… It stands still. In the middle\n"
	.string "of a wave!$"

Still_Arrive_2:
	.string "{PLAYER}? The clocks say… no. That can\n"
	.string "not be. This planet does not TURN.\p"
	.string "Something has taken its spin. All of\n"
	.string "it. Be careful. And find LUMINEX.$"

Still_Seen_0:
	.string "“UNKNOWN VISITOR. YOU WILL BE BROUGHT\n"
	.string "TO THE ENTRANCE. HAVE A CALM DAY.”$"

Still_Box_0:
	.string "A power box. The label says: “LAMPS AND\n"
	.string "BARRIER. NEVER SWITCH OFF.” Switch it\l"
	.string "off?$"

Still_Box_1:
	.string "The searchlights go dark, and down the\n"
	.string "road something hums and stops.$"

Still_Box_2:
	.string "The box is off. It feels a little\n"
	.string "insulted.$"

Still_Home_0:
	.string "The way back into the CORRUPTED WORLD.\n"
	.string "Leave STILLWORLD?$"

Still_Door_0:
	.string "A round door, black and without a\n"
	.string "handle. In the middle a light turns\l"
	.string "very slowly.$"

Still_Door_1:
	.string "That was LUMINEX! It is in there. Hold\n"
	.string "on! This door will open, and if I have\l"
	.string "to stand here all night!$"

Still_Train::
	lockall
	msgbox Still_Train_0, MSGBOX_DEFAULT
	releaseall
	end

Still_Train_0:
	.string "An old engine. Its last trip was from\n"
	.string "here to nowhere. The seats are still\l"
	.string "full of suitcases.$"

Still_Boarded::
	lockall
	msgbox Still_Boarded_0, MSGBOX_DEFAULT
	releaseall
	end

Still_Boarded_0:
	.string "Boards across the door. A note: “Gone\n"
	.string "to look for a sunrise.”$"

Still_Machine::
	lockall
	msgbox Still_Machine_0, MSGBOX_DEFAULT
	releaseall
	end

Still_Machine_0:
	.string "It drinks the light out of the\n"
	.string "crystals. The ground is ice cold all\l"
	.string "around it.$"

Still_Hall::
	lockall
	msgbox Still_Hall_0, MSGBOX_DEFAULT
	releaseall
	end

Still_Hall_0:
	.string "Rows of beds, all made. Nobody has\n"
	.string "slept here for a long time.$"

Still_Bars::
	lockall
	msgbox Still_Bars_0, MSGBOX_DEFAULT
	releaseall
	end

Still_Bars_0:
	.string "A barrier of light. It bites a little.\n"
	.string "The power has to come from somewhere.$"

Still_Item1::
	finditem ITEM_MAX_REVIVE
	end

Still_Item2::
	finditem ITEM_FULL_RESTORE
	end

Still_Item3::
	finditem ITEM_METAL_COAT
	end

Still_Carbink::
	lock
	faceplayer
	playmoncry SPECIES_CARBINK, CRY_MODE_NORMAL
	msgbox Still_Carbink_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Still_Carbink_0:
	.string "CARBINK holds on to a crystal as if\n"
	.string "somebody wanted to take it away.$"

Still_Oda::
	trainerbattle_single TRAINER_STILL_ODA, Still_Oda_In, Still_Oda_Out
	msgbox Still_Oda_After, MSGBOX_AUTOCLOSE
	end

Still_Oda_In:
	.string "A visitor? We never have visitors! I\n"
	.string "am supposed to… wait, it is written\l"
	.string "here somewhere…$"

Still_Oda_Out:
	.string "It was not written there either.$"

Still_Oda_After:
	.string "I only came for the job. He pays well.\n"
	.string "He never says what it is for.$"

Still_Kester::
	trainerbattle_single TRAINER_STILL_KESTER, Still_Kester_In, Still_Kester_Out
	msgbox Still_Kester_After, MSGBOX_AUTOCLOSE
	end

Still_Kester_In:
	.string "The lamps go left, the lamps go right.\n"
	.string "I look after the lamps. Who looks after\l"
	.string "me?$"

Still_Kester_Out:
	.string "Lights out for me.$"

Still_Kester_After:
	.string "Walk BEHIND a lamp, never in front of\n"
	.string "it. They never look back. Nobody here\l"
	.string "does.$"

Still_Rhea::
	trainerbattle_single TRAINER_STILL_RHEA, Still_Rhea_In, Still_Rhea_Out
	msgbox Still_Rhea_After, MSGBOX_AUTOCLOSE
	end

Still_Rhea_In:
	.string "He opened a window into every world,\n"
	.string "for all of us. And you want to shut\l"
	.string "it?$"

Still_Rhea_Out:
	.string "My hands are shaking. Why are they\n"
	.string "shaking?$"

Still_Rhea_After:
	.string "That thing in there cries at night. He\n"
	.string "says it is singing. I do not think it\l"
	.string "is singing.$"

Still_Basil::
	trainerbattle_single TRAINER_STILL_BASIL, Still_Basil_In, Still_Basil_Out
	msgbox Still_Basil_After, MSGBOX_AUTOCLOSE
	end

Still_Basil_In:
	.string "Nobody goes through this door. I have\n"
	.string "stood here for two years. I do not even\l"
	.string "know what for.$"

Still_Basil_Out:
	.string "Two years. And then a child.$"

Still_Basil_After:
	.string "Go on. I will tell him I blinked.$"

Still_OnTransition:
	setflag FLAG_TEMP_11
	call_if_eq VAR_CROWN_STATE, 15, Still_ShowAll
	end
Still_ShowAll:
	clearflag FLAG_TEMP_11
	return

@ The machine has let go of the planet
Still_Turns::
	lockall
	hidefollower
	fadeoutbgm 1
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	delay 90
	msgbox Still_Turns_0, MSGBOX_DEFAULT
	closemessage
	delay 30
	playse SE_M_GUST
	delay 60
	msgbox Still_Turns_1, MSGBOX_DEFAULT
	closemessage
	playbgm MUS_ROUTE101, TRUE
	delay 20
	msgbox Still_Turns_2, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox Still_Turns_3, MSGBOX_DEFAULT
	hidemugshot
	msgbox Still_Turns_4, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox Still_Turns_5, MSGBOX_DEFAULT
	hidemugshot
	msgbox Still_Turns_6, MSGBOX_DEFAULT
	closemessage
	delay 60
	mugshot MUGSHOT_PROFESSOR
	msgbox Still_Turns_7, MSGBOX_DEFAULT
	hidemugshot
	msgbox Still_Turns_8, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_HAPPY
	msgbox Still_Turns_9, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setvar VAR_CROWN_STATE, 16
	playse SE_WARP_OUT
	fadescreen FADE_TO_WHITE
	warpsilent MAP_NEBULANE_BASE_HQ, 21, 9
	waitstate
	releaseall
	end

Still_Door_2:
	.string "NEXUS: LOCK OPEN. YOU ARE WELCOME.$"

Still_Turns_0:
	.string "Something touches your face.$"

Still_Turns_1:
	.string "Wind.\p"
	.string "And down there, slowly, as if it had to\n"
	.string "remember how it goes: a wave.$"

Still_Turns_2:
	.string "IDA: It moves! Child, the sea MOVES! I\n"
	.string "have beans to plant! I have washing to\l"
	.string "hang out!$"

Still_Turns_3:
	.string "There you are, SEVRIN. Twenty years I\n"
	.string "have been looking for you.$"

Still_Turns_4:
	.string "SEVRIN: You locked the gates, old\n"
	.string "friend. You were very proud of it.\p"
	.string "My home was on the other side.$"

Still_Turns_5:
	.string "… You never told us.$"

Still_Turns_6:
	.string "SEVRIN: You never asked.$"

Still_Turns_7:
	.string "Then I am asking now. Which world is\n"
	.string "it? We will look for it. All of us.\p"
	.string "By knocking, SEVRIN. Not with a saw.$"

Still_Turns_8:
	.string "SEVRIN: … It had two moons. And my\n"
	.string "mother left the lamp on at night.$"

Still_Turns_9:
	.string "NEBULANE will look after him, and after\n"
	.string "this place. And you two come with me.\p"
	.string "{PLAYER}? Thank you. Really.$"

