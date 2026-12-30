SkybreakIsles_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SIsl_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, SIsl_OnLoad
	map_script MAP_SCRIPT_ON_FRAME_TABLE, SIsl_OnFrame
	.byte 0

SIsl_OnTransition:
	setflag FLAG_HIDE_SKY_GUARD
	call_if_eq VAR_SKY_STATE, 3, SIsl_GuardIsHere
	call_if_unset FLAG_SKY_FIRST_LOOK, SIsl_WantsLook
	end
SIsl_GuardIsHere:
	goto_if_set FLAG_SKY_GUARD_DONE, SIsl_Return
	clearflag FLAG_HIDE_SKY_GUARD
SIsl_Return:
	return
SIsl_WantsLook:
	setvar VAR_TEMP_1, 1
	return

SIsl_OnLoad:
	call_if_set FLAG_SKY_LAMP_1, SIsl_Lit1
	call_if_set FLAG_SKY_LAMP_2, SIsl_Lit2
	call_if_set FLAG_SKY_LAMP_3, SIsl_Lit3
	call_if_set FLAG_SKY_LAMP_4, SIsl_Lit4
	end

SIsl_OnFrame:
	map_script_2 VAR_TEMP_1, 1, SIsl_FirstLook
	.2byte 0

SIsl_FirstLook::
	lockall
	setvar VAR_TEMP_1, 0
	setflag FLAG_SKY_FIRST_LOOK
	delay 30
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox SIsl_Look_0, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER
	msgbox SIsl_Look_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	releaseall
	end

SIsl_Look_0:
	.string "I am flying. I am really flying!$"

SIsl_Look_1:
	.string "A ring of storm clouds, further south.\n"
	.string "That must hide the big island.\p"
	.string "There are four islands around it, and\n"
	.string "each of them has something like a lamp.$"

SIsl_Lamp1::
	lockall
	goto_if_set FLAG_SKY_LAMP_1, SIsl_LampBurns
	msgbox SIsl_Lamp_Look, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FLAMETHROWER
	delay 30
	setflag FLAG_SKY_LAMP_1
	call SIsl_Lit1
	special DrawWholeMapView
	playse SE_M_MORNING_SUN
	delay 40
	call SIsl_CountLamps
	goto_if_lt VAR_0x8004, 4, SIsl_LampMore
	call SIsl_StormStarts
	applymovement LOCALID_CAMERA, SIsl_PanTo1
	waitmovement LOCALID_CAMERA
	call SIsl_StormBreaks
	applymovement LOCALID_CAMERA, SIsl_PanBack1
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	goto SIsl_StormGone

SIsl_Lit1:
	setmetatile 11, 15, 699, TRUE
	setmetatile 11, 16, 700, TRUE
	return

SIsl_PanTo1:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end
SIsl_PanBack1:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	step_end

SIsl_Lamp2::
	lockall
	goto_if_set FLAG_SKY_LAMP_2, SIsl_LampBurns
	msgbox SIsl_Lamp_Look, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FLAMETHROWER
	delay 30
	setflag FLAG_SKY_LAMP_2
	call SIsl_Lit2
	special DrawWholeMapView
	playse SE_M_MORNING_SUN
	delay 40
	call SIsl_CountLamps
	goto_if_lt VAR_0x8004, 4, SIsl_LampMore
	call SIsl_StormStarts
	applymovement LOCALID_CAMERA, SIsl_PanTo2
	waitmovement LOCALID_CAMERA
	call SIsl_StormBreaks
	applymovement LOCALID_CAMERA, SIsl_PanBack2
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	goto SIsl_StormGone

SIsl_Lit2:
	setmetatile 51, 16, 701, TRUE
	setmetatile 51, 17, 702, TRUE
	return

SIsl_PanTo2:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end
SIsl_PanBack2:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	step_end

SIsl_Lamp3::
	lockall
	goto_if_set FLAG_SKY_LAMP_3, SIsl_LampBurns
	msgbox SIsl_Lamp_Look, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FLAMETHROWER
	delay 30
	setflag FLAG_SKY_LAMP_3
	call SIsl_Lit3
	special DrawWholeMapView
	playse SE_M_MORNING_SUN
	delay 40
	call SIsl_CountLamps
	goto_if_lt VAR_0x8004, 4, SIsl_LampMore
	call SIsl_StormStarts
	applymovement LOCALID_CAMERA, SIsl_PanTo3
	waitmovement LOCALID_CAMERA
	call SIsl_StormBreaks
	applymovement LOCALID_CAMERA, SIsl_PanBack3
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	goto SIsl_StormGone

SIsl_Lit3:
	setmetatile 11, 37, 703, TRUE
	setmetatile 11, 38, 704, FALSE
	return

SIsl_PanTo3:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	step_end
SIsl_PanBack3:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	step_end

SIsl_Lamp4::
	lockall
	goto_if_set FLAG_SKY_LAMP_4, SIsl_LampBurns
	msgbox SIsl_Lamp_Look, MSGBOX_DEFAULT
	closemessage
	playse SE_M_FLAMETHROWER
	delay 30
	setflag FLAG_SKY_LAMP_4
	call SIsl_Lit4
	special DrawWholeMapView
	playse SE_M_MORNING_SUN
	delay 40
	call SIsl_CountLamps
	goto_if_lt VAR_0x8004, 4, SIsl_LampMore
	call SIsl_StormStarts
	applymovement LOCALID_CAMERA, SIsl_PanTo4
	waitmovement LOCALID_CAMERA
	call SIsl_StormBreaks
	applymovement LOCALID_CAMERA, SIsl_PanBack4
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	goto SIsl_StormGone

SIsl_Lit4:
	setmetatile 53, 37, 705, TRUE
	setmetatile 53, 38, 706, FALSE
	return

SIsl_PanTo4:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_down
	step_end
SIsl_PanBack4:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	step_end

SIsl_LampBurns:
	msgbox SIsl_Lamp_Burns, MSGBOX_DEFAULT
	releaseall
	end
SIsl_CountLamps:
	setvar VAR_0x8004, 0
	call_if_set FLAG_SKY_LAMP_1, SIsl_PlusOne
	call_if_set FLAG_SKY_LAMP_2, SIsl_PlusOne
	call_if_set FLAG_SKY_LAMP_3, SIsl_PlusOne
	call_if_set FLAG_SKY_LAMP_4, SIsl_PlusOne
	return
SIsl_PlusOne:
	addvar VAR_0x8004, 1
	return
SIsl_LampMore:
	setvar VAR_0x8005, 4
	subvar VAR_0x8005, VAR_0x8004
	buffernumberstring STR_VAR_1, VAR_0x8005
	msgbox SIsl_Lamp_More, MSGBOX_DEFAULT
	releaseall
	end
SIsl_StormStarts:
	msgbox SIsl_Lamp_All, MSGBOX_DEFAULT
	closemessage
	special SpawnCameraObject
	return
SIsl_StormBreaks:
	delay 20
	playse SE_THUNDER
	delay 50
	playse SE_M_GUST
	special SkyStormBreak
	delay 90
	setvar VAR_SKY_STATE, 3
	applymovement LOCALID_CAMERA, SIsl_PanUp
	waitmovement LOCALID_CAMERA
	delay 20
	clearflag FLAG_HIDE_SKY_GUARD
	addobject LOCALID_SISL_GUARD
	delay 20
	playmoncry SPECIES_CORVIKNIGHT, CRY_MODE_NORMAL
	waitmoncry
	delay 20
	return
SIsl_PanUp:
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
SIsl_StormGone:
	delay 10
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox SIsl_Gone_0, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	releaseall
	end

SIsl_Lamp_Look:
	.string "A stone lamp, older than the grass. A\n"
	.string "small bowl on top, burned black.\p"
	.string "You hold the JET PACK against it…$"

SIsl_Lamp_Burns:
	.string "The flame is blue and perfectly still.\n"
	.string "Even the wind leaves it alone.$"

SIsl_Lamp_More:
	.string "The lamp burns! And the wind just got\n"
	.string "a little weaker.\p"
	.string "Lamps still dark: {STR_VAR_1}$"

SIsl_Lamp_All:
	.string "The last lamp burns! The wind holds\n"
	.string "its breath…$"

SIsl_Gone_0:
	.string "The storm is gone! And there was\n"
	.string "something on those stairs.$"

SIsl_Guard::
	lock
	playmoncry SPECIES_CORVIKNIGHT, CRY_MODE_ENCOUNTER
	msgbox SIsl_Guard_0, MSGBOX_DEFAULT
	waitmoncry
	msgbox SIsl_Guard_1, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SIsl_GuardNo
	closemessage
	setwildbattle SPECIES_CORVIKNIGHT, 47, ITEM_SHARP_BEAK
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, SIsl_GuardNo
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, SIsl_GuardNo
	setflag FLAG_SKY_GUARD_DONE
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, SIsl_GuardCaught
	msgbox SIsl_Guard_2, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_CORVIKNIGHT, CRY_MODE_NORMAL
	applymovement LOCALID_SISL_GUARD, SIsl_FliesOff
	waitmovement LOCALID_SISL_GUARD
	waitmoncry
SIsl_GuardCaught:
	removeobject LOCALID_SISL_GUARD
	setflag FLAG_HIDE_SKY_GUARD
	release
	end
SIsl_GuardNo:
	msgbox SIsl_Guard_3, MSGBOX_DEFAULT
	release
	end
SIsl_FliesOff:
	slide_up
	slide_up
	slide_up
	slide_up
	slide_up
	slide_up
	slide_up
	step_end

SIsl_Guard_0:
	.string "A CORVIKNIGHT as dark as the storm. It\n"
	.string "does not move from the stairs.$"

SIsl_Guard_1:
	.string "It lowers its head and spreads its\n"
	.string "iron wings. It wants to know who you\l"
	.string "are. Battle it?$"

SIsl_Guard_2:
	.string "CORVIKNIGHT looks at you for a long\n"
	.string "time. Then it bows.$"

SIsl_Guard_3:
	.string "CORVIKNIGHT waits. It has time.$"

@ The door of the temple stays shut. What the friend's father left stands in front of it.
SIsl_Door::
	lockall
	goto_if_ge VAR_SKY_STATE, 4, SIsl_DoorAfter
	msgbox SIsl_Door_0, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	delay 30
	msgbox SIsl_Door_1, MSGBOX_DEFAULT
	msgbox SIsl_Door_2, MSGBOX_DEFAULT
	msgbox SIsl_Door_3, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER
	msgbox SIsl_Door_4, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_FaceDown
	waitmovement LOCALID_PLAYER
	delay 30
	msgbox SIsl_Door_5, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox SIsl_Door_6, MSGBOX_DEFAULT
	hidemugshot
	giveitem ITEM_RARE_CANDY, 3
	setvar VAR_SKY_STATE, 4
	setflag FLAG_MISSION_SKY_DONE
	releaseall
	end
SIsl_DoorAfter:
	msgbox SIsl_Door_7, MSGBOX_DEFAULT
	releaseall
	end

SIsl_Door_0:
	.string "A stone door without a handle. In front\n"
	.string "of it stands a soup tin with a lid.\p"
	.string "There is a logbook inside.$"

SIsl_Door_1:
	.string "LOGBOOK: Day 212. The lamps work. When\n"
	.string "I put them out, the storm comes back\l"
	.string "and keeps everybody else away.\p"
	.string "The hut man's soup is excellent.$"

SIsl_Door_2:
	.string "LOGBOOK: Day 219. The door tells of a\n"
	.string "road between worlds. Half an address\l"
	.string "opens THREE doors, not one.\p"
	.string "Two are wrong. I listened at all of\n"
	.string "them. The right one sounds like rain.$"

SIsl_Door_3:
	.string "LOGBOOK: Day 220. If my kid reads this:\n"
	.string "I am fine. I eat well. I am sorry about\l"
	.string "the birthday. Both birthdays.\p"
	.string "Do not follow me until you can fly.$"

SIsl_Door_4:
	.string "He was here. And he was all right.\p"
	.string "Three doors… the PROFESSOR has to\n"
	.string "hear this.$"

SIsl_Door_5:
	.string "There are boot prints in the moss.\n"
	.string "Many, and all in step. They end at the\l"
	.string "door, and they are older than yours.$"

SIsl_Door_6:
	.string "Somebody was looking for this book. And\n"
	.string "they did not think of the soup tin.$"

SIsl_Door_7:
	.string "The door stays shut. Behind it, very\n"
	.string "far away, something hums.$"

SIsl_Odell::
	trainerbattle_single TRAINER_SKY_ODELL, SIsl_Odell_In, SIsl_Odell_Out
	msgbox SIsl_Odell_After, MSGBOX_AUTOCLOSE
	end

SIsl_Odell_In:
	.string "You came here on an ENGINE? I came the\n"
	.string "honest way. Two SWELLOW and a chair!$"

SIsl_Odell_Out:
	.string "My chair! It is drifting off!$"

SIsl_Odell_After:
	.string "I will wait for the next cloud. They\n"
	.string "come by every few minutes.$"

SIsl_Tamsin::
	trainerbattle_single TRAINER_SKY_TAMSIN, SIsl_Tamsin_In, SIsl_Tamsin_Out
	msgbox SIsl_Tamsin_After, MSGBOX_AUTOCLOSE
	end

SIsl_Tamsin_In:
	.string "Isn't this the best picnic spot ever?\n"
	.string "No ants at all! Winner gets the view!$"

SIsl_Tamsin_Out:
	.string "Oh well. The view is big enough for\n"
	.string "two.$"

SIsl_Tamsin_After:
	.string "That water runs off the edge all day\n"
	.string "and never runs out. I have checked.$"

SIsl_Gus::
	trainerbattle_single TRAINER_SKY_GUS, SIsl_Gus_In, SIsl_Gus_Out
	msgbox SIsl_Gus_After, MSGBOX_AUTOCLOSE
	end

SIsl_Gus_In:
	.string "Forty years I climb mountains. This\n"
	.string "one came to ME! Let us celebrate!$"

SIsl_Gus_Out:
	.string "Ha! Lost at the top of the world!$"

SIsl_Gus_After:
	.string "Do not touch the nest, friend. The\n"
	.string "mother has wings like an anvil.$"

SIsl_Hermit::
	lock
	faceplayer
	goto_if_ge VAR_SKY_STATE, 3, SIsl_HermitLater
	msgbox SIsl_Hermit_0, MSGBOX_DEFAULT
	release
	end
SIsl_HermitLater:
	msgbox SIsl_Hermit_1, MSGBOX_DEFAULT
	release
	end

SIsl_Hermit_0:
	.string "My grandmother lit those lamps every\n"
	.string "evening. A blue flame, she said, or\l"
	.string "they will not take it.\p"
	.string "Four lamps, and the storm goes to bed.\n"
	.string "I never had a blue flame. You do.$"

SIsl_Hermit_1:
	.string "Look at that. The storm went to bed.\n"
	.string "My laundry will finally dry.$"

SIsl_Hut::
	msgbox SIsl_Hut_Text, MSGBOX_SIGN
	end

SIsl_Hut_Text:
	.string "A hut on stilts. The ladder is pulled\n"
	.string "up at night, in case of clouds.$"

SIsl_Nest::
	lockall
	msgbox SIsl_Nest_0, MSGBOX_DEFAULT
	releaseall
	end

SIsl_Nest_0:
	.string "Three eggs, warm to the touch. The\n"
	.string "feathers around them are made of iron.\p"
	.string "You take a careful step back.$"

SIsl_Pond::
	msgbox SIsl_Pond_Text, MSGBOX_SIGN
	end

SIsl_Pond_Text:
	.string "The water is cold and clear. It runs\n"
	.string "over the edge and turns into a cloud.$"

SIsl_Temple::
	msgbox SIsl_Temple_Text, MSGBOX_SIGN
	end

SIsl_Temple_Text:
	.string "Carved eyes look in every direction.\n"
	.string "One star above them has been scratched\l"
	.string "out.$"

SIsl_Item2::
	finditem ITEM_TIMER_BALL
	end

SIsl_Item3::
	finditem ITEM_PRETTY_FEATHER
	end

SIsl_Item4::
	finditem ITEM_PP_UP
	end

