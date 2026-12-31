@ Chapter 4. VAR_MOUNTAIN_STATE is described in constants/vars.h.
MountainRoad_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MountainRoad_OnTransition
	.byte 0

MountainRoad_OnTransition:
	setflag FLAG_TEMP_11
	call_if_eq VAR_RING_STATE, 2, Mountain_ShowFeather
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_TEMP_12
	call_if_eq VAR_MOUNTAIN_STATE, 0, MountainRoad_FriendHere
	call_if_ge VAR_MOUNTAIN_STATE, 1, MountainRoad_CaveOpen
	end

MountainRoad_FriendHere:
	clearflag FLAG_TEMP_12
	return

MountainRoad_CaveOpen:
	setobjectxyperm LOCALID_MOUNTAIN_LAMP, 71, 14
	setobjectmovementtype LOCALID_MOUNTAIN_LAMP, MOVEMENT_TYPE_FACE_LEFT
	return

MountainRoad_Halt16::
	lockall
	goto MountainRoad_HaltScene
MountainRoad_Halt17::
	lockall
MountainRoad_HaltScene:
	applymovement LOCALID_MOUNTAIN_FRIEND, Common_Movement_ExclamationMark
	playse SE_PIN
	waitmovement 0
	call Friend_FaceHappy
	msgbox MountainRoad_1, MSGBOX_DEFAULT
	hidemugshot
	msgbox MountainRoad_2, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox MountainRoad_3, MSGBOX_DEFAULT
	hidemugshot
	msgbox MountainRoad_4, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox MountainRoad_5, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_MOUNTAIN_FRIEND, MountainRoad_FriendLeaves
	waitmovement 0
	removeobject LOCALID_MOUNTAIN_FRIEND
	setflag FLAG_TEMP_12
	setflag FLAG_MISSION_RAIL_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 12
	setvar VAR_MOUNTAIN_STATE, 1
	setobjectxyperm LOCALID_MOUNTAIN_LAMP, 71, 14
	setobjectmovementtype LOCALID_MOUNTAIN_LAMP, MOVEMENT_TYPE_FACE_LEFT
	setobjectxy LOCALID_MOUNTAIN_LAMP, 71, 14
	releaseall
	end

MountainRoad_FriendLeaves:
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	step_end

MountainRoad_Friend::
	lock
	faceplayer
	call Friend_FaceHappy
	msgbox MountainRoad_1, MSGBOX_DEFAULT
	hidemugshot
	goto MountainRoad_HaltScene

MountainRoad_Bram::
	lock
	faceplayer
	goto_if_eq VAR_MOUNTAIN_STATE, 0, MountainRoad_HaltScene
	goto_if_ge VAR_MOUNTAIN_STATE, 6, MountainRoad_BramRide
	msgbox MountainRoad_Bram_After, MSGBOX_DEFAULT
	release
	end

MountainRoad_BramRide:
	msgbox MountainRoad_Bram_Ride, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MountainRoad_BramNo
	closemessage
	playse SE_RG_SS_ANNE_HORN
	delay 60
	fadescreen FADE_TO_BLACK
	playse SE_TRUCK_MOVE
	delay 90
	playse SE_TRUCK_STOP
	delay 60
	warpsilent MAP_EMBERLINE_STATION, 6, 8
	waitstate
	release
	end
MountainRoad_BramNo:
	msgbox MountainRoad_Bram_No, MSGBOX_DEFAULT
	release
	end

MountainRoad_Lamp::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 1, MountainRoad_LampOpen
	msgbox MountainRoad_Lamp_Closed, MSGBOX_DEFAULT
	release
	end
MountainRoad_LampOpen:
	msgbox MountainRoad_Lamp_Open, MSGBOX_DEFAULT
	release
	end

MountainRoad_Bather::
	lock
	faceplayer
	msgbox MountainRoad_Bather_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MountainRoad_BatherNo
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox MountainRoad_Bather_Done, MSGBOX_DEFAULT
	release
	end
MountainRoad_BatherNo:
	msgbox MountainRoad_Bather_No, MSGBOX_DEFAULT
	release
	end

MountainRoad_Psyduck::
	lock
	playmoncry SPECIES_PSYDUCK, CRY_MODE_NORMAL
	msgbox MountainRoad_Psyduck_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

MountainRoad_Wooper::
	lock
	playmoncry SPECIES_WOOPER, CRY_MODE_NORMAL
	msgbox MountainRoad_Wooper_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

MountainRoad_Numel::
	lock
	playmoncry SPECIES_NUMEL, CRY_MODE_NORMAL
	msgbox MountainRoad_Numel_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

@ ---- the prospector and his geodes. VAR_GEODE_COUNT counts the ones he has opened
MountainRoad_Pim::
	lock
	faceplayer
	goto_if_set FLAG_MISSION_GEODE_DONE, MountainRoad_PimDone
	call_if_unset FLAG_MISSION_GEODE_ACTIVE, MountainRoad_PimHello
	setvar VAR_0x8004, 0
	call_if_set FLAG_GEODE_1, Geode_Count
	call_if_set FLAG_GEODE_2, Geode_Count
	call_if_set FLAG_GEODE_3, Geode_Count
	call_if_set FLAG_GEODE_4, Geode_Count
	goto_if_eq VAR_0x8004, VAR_GEODE_COUNT, MountainRoad_PimNothing
	msgbox MountainRoad_Pim_Open, MSGBOX_DEFAULT
	closemessage
	playse SE_M_ROCK_THROW
	delay 20
	playse SE_M_ROCK_THROW
	delay 20
	playse SE_BREAKABLE_DOOR
	delay 24
	addvar VAR_GEODE_COUNT, 1
	call_if_eq VAR_GEODE_COUNT, 1, MountainRoad_Pim1
	call_if_eq VAR_GEODE_COUNT, 2, MountainRoad_Pim2
	call_if_eq VAR_GEODE_COUNT, 3, MountainRoad_Pim3
	goto_if_eq VAR_GEODE_COUNT, 4, MountainRoad_Pim4
	release
	end
MountainRoad_Pim1:
	giveitem ITEM_HARD_STONE
	return
MountainRoad_Pim2:
	giveitem ITEM_STAR_PIECE
	return
MountainRoad_Pim3:
	giveitem ITEM_MOON_STONE
	return
MountainRoad_Pim4:
	msgbox MountainRoad_Pim_Last, MSGBOX_DEFAULT
	giveitem ITEM_OLD_AMBER
	setflag FLAG_MISSION_GEODE_DONE
	goto MountainRoad_PimDone
MountainRoad_PimHello:
	msgbox MountainRoad_Pim_Hello, MSGBOX_DEFAULT
	setflag FLAG_MISSION_GEODE_ACTIVE
	return
MountainRoad_PimNothing:
	msgbox MountainRoad_Pim_Nothing, MSGBOX_DEFAULT
	release
	end
MountainRoad_PimDone:
	msgbox MountainRoad_Pim_Done, MSGBOX_DEFAULT
	release
	end
Geode_Count::
	addvar VAR_0x8004, 1
	return
Geode_NewMission::
	msgbox Geode_New, MSGBOX_DEFAULT
	setflag FLAG_MISSION_GEODE_ACTIVE
	return

Geode_1::
	lock
	playse SE_M_ROCK_THROW
	delay 16
	msgbox Geode_Found, MSGBOX_DEFAULT
	removeobject VAR_LAST_TALKED
	setflag FLAG_GEODE_1
	call_if_unset FLAG_MISSION_GEODE_ACTIVE, Geode_NewMission
	release
	end

Geode_2::
	lock
	playse SE_M_ROCK_THROW
	delay 16
	msgbox Geode_Found, MSGBOX_DEFAULT
	removeobject VAR_LAST_TALKED
	setflag FLAG_GEODE_2
	call_if_unset FLAG_MISSION_GEODE_ACTIVE, Geode_NewMission
	release
	end

Geode_3::
	lock
	playse SE_M_ROCK_THROW
	delay 16
	msgbox Geode_Found, MSGBOX_DEFAULT
	removeobject VAR_LAST_TALKED
	setflag FLAG_GEODE_3
	call_if_unset FLAG_MISSION_GEODE_ACTIVE, Geode_NewMission
	release
	end

Geode_4::
	lock
	playse SE_M_ROCK_THROW
	delay 16
	msgbox Geode_Found, MSGBOX_DEFAULT
	removeobject VAR_LAST_TALKED
	setflag FLAG_GEODE_4
	call_if_unset FLAG_MISSION_GEODE_ACTIVE, Geode_NewMission
	release
	end

Geode_Found:
	.string "{PLAYER} picked up a GEODE!\n"
	.string "Something glitters in the crack.$"

Geode_New:
	.string "Someone with a good hammer could\n"
	.string "open it. A prospector, maybe?$"

MountainRoad_1:
	.string "There you are, {PLAYER}! Look at the\n"
	.string "size of this engine!$"

MountainRoad_2:
	.string "BRAM: Pretty, is she not? And she\n"
	.string "has not moved for three days.\p"
	.string "Something knocked out the power on\n"
	.string "the line, and a safety relay is gone.\p"
	.string "No relay, no signals. No signals, no\n"
	.string "trains.$"

MountainRoad_3:
	.string "Three days? That was the night we\n"
	.string "camped at the river, {PLAYER}.\p"
	.string "When both our devices made that\n"
	.string "noise!$"

MountainRoad_4:
	.string "BRAM: A noise? Tell it to the crew\n"
	.string "in EMBERLINE. They know the line.\p"
	.string "The tunnel is boarded up, but the\n"
	.string "CRYSTAL CAVERN goes right through.$"

MountainRoad_5:
	.string "Dad's map goes that way too! I will\n"
	.string "run ahead and ask around.\p"
	.string "Last one in EMBERLINE buys the\n"
	.string "noodles!$"

MountainRoad_Bram_After:
	.string "The cave is up those rocks, past the\n"
	.string "hot spring. Look for the lamp girl.\p"
	.string "I stay with the engine. She gets\n"
	.string "lonely.$"

MountainRoad_Lamp_Closed:
	.string "Hold on! Nobody goes in before BRAM\n"
	.string "says so.\p"
	.string "He is down by the big orange engine.\n"
	.string "You cannot miss it.$"

MountainRoad_Lamp_Open:
	.string "The CRYSTAL CAVERN! No lamp needed,\n"
	.string "the walls do the glowing.\p"
	.string "There is an old mine cart inside. It\n"
	.string "still runs. Mostly.$"

MountainRoad_Bather_Ask:
	.string "Ahhh… The best bath in the world,\n"
	.string "and it is free.\p"
	.string "Your POKéMON look tired. Shall they\n"
	.string "hop in for a while?$"

MountainRoad_Bather_Done:
	.string "Look at those faces! Pink and happy.\p"
	.string "Come by any time. The mountain keeps\n"
	.string "it warm for you.$"

MountainRoad_Bather_No:
	.string "Well, the water is not going\n"
	.string "anywhere.$"

MountainRoad_Psyduck_Text:
	.string "PSYDUCK looks relaxed. The headache\n"
	.string "seems to be gone!$"

MountainRoad_Wooper_Text:
	.string "WOOPER is blowing bubbles.$"

MountainRoad_Numel_Text:
	.string "NUMEL has one foot in the water and\n"
	.string "is thinking about the other three.$"

MountainRoad_Pim_Hello:
	.string "PIM, prospector! Forty years of\n"
	.string "rocks, and never bored.\p"
	.string "I am after GEODES. Plain outside,\n"
	.string "a treasure inside.\p"
	.string "Bring me any you find and I will\n"
	.string "crack them. What is in it is yours.$"

MountainRoad_Pim_Open:
	.string "You have a GEODE! Hold it still and\n"
	.string "mind your fingers…$"

MountainRoad_Pim_Nothing:
	.string "There should be four around here.\p"
	.string "Look in quiet corners. And one lies\n"
	.string "in the CRYSTAL CAVERN, by the water.$"

MountainRoad_Pim_Last:
	.string "Well, I never… That is no stone in\n"
	.string "there. That is AMBER.\p"
	.string "Forty years, and you find it in one\n"
	.string "walk. Take it!$"

MountainRoad_Pim_Done:
	.string "Something old is sleeping in that\n"
	.string "AMBER. There is a woman in\n"
	.string "EMBERLINE who bakes stones awake.\p"
	.string "PETRA in EMBERLINE bakes old stones\n"
	.string "until they wake up. Show it to her!$"

MountainRoad_Passenger::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 6, MountainRoad_PassengerAfter
	msgbox MountainRoad_Passenger_Text, MSGBOX_DEFAULT
	release
	end

MountainRoad_StationDoor::
	msgbox MountainRoad_StationDoor_Text, MSGBOX_SIGN
	end

MountainRoad_StationDoor_Text:
	.string "MOUNTAIN HALT\n"
	.string "EMBERLINE RAILWAY\p"
	.string "“Waiting room closed. Back when the\n"
	.string "train is.”$"

MountainRoad_Train::
	msgbox MountainRoad_Train_Text, MSGBOX_SIGN
	end

MountainRoad_Train_Text:
	.string "A huge orange engine. The nameplate\n"
	.string "says “OLD PUMPKIN”.\p"
	.string "It is still a little warm.$"

MountainRoad_Dozer::
	msgbox MountainRoad_Dozer_Text, MSGBOX_SIGN
	end

MountainRoad_Dozer_Text:
	.string "The key is still in it. Better not.$"

MountainRoad_Wren::
	trainerbattle_single TRAINER_MOUNTAIN_WREN, MountainRoad_Wren_Hi, MountainRoad_Wren_Lose
	msgbox MountainRoad_Wren_After, MSGBOX_AUTOCLOSE
	end

MountainRoad_Wren_Hi:
	.string "My sandwich, my blanket, my view!\n"
	.string "You may stay if you win.$"

MountainRoad_Wren_Lose:
	.string "Fine. Half a sandwich.$"

MountainRoad_Wren_After:
	.string "SKIDDO finds the best picnic spots.\n"
	.string "It also finds the sandwiches.$"

MountainRoad_Grant::
	trainerbattle_single TRAINER_MOUNTAIN_GRANT, MountainRoad_Grant_Hi, MountainRoad_Grant_Lose
	msgbox MountainRoad_Grant_After, MSGBOX_AUTOCLOSE
	end

MountainRoad_Grant_Hi:
	.string "I came up here to look at rocks. But\n"
	.string "I like battles just as much!$"

MountainRoad_Grant_Lose:
	.string "Cracked like a pebble!$"

MountainRoad_Grant_After:
	.string "Round rocks roll. Flat rocks slide.\n"
	.string "That is all I know.$"

MountainRoad_Tor::
	trainerbattle_single TRAINER_MOUNTAIN_TOR, MountainRoad_Tor_Hi, MountainRoad_Tor_Lose
	msgbox MountainRoad_Tor_After, MSGBOX_AUTOCLOSE
	end

MountainRoad_Tor_Hi:
	.string "Thin air, hard ground. Perfect for\n"
	.string "training! Come at me!$"

MountainRoad_Tor_Lose:
	.string "Hah! What a punch!$"

MountainRoad_Tor_After:
	.string "Up here I lifted a stone every day.\n"
	.string "Now the path is clear. You are\l"
	.string "welcome.$"

MountainRoad_Axel::
	trainerbattle_single TRAINER_MOUNTAIN_AXEL, MountainRoad_Axel_Hi, MountainRoad_Axel_Lose
	msgbox MountainRoad_Axel_After, MSGBOX_AUTOCLOSE
	end

MountainRoad_Axel_Hi:
	.string "The line is dead, so I have time.\n"
	.string "Time for a battle!$"

MountainRoad_Axel_Lose:
	.string "And now I have a headache too.$"

MountainRoad_Axel_After:
	.string "Lamps burst, wires hummed, and then\n"
	.string "nothing. All in one second.$"

MountainRoad_Digby::
	trainerbattle_single TRAINER_MOUNTAIN_DIGBY, MountainRoad_Digby_Hi, MountainRoad_Digby_Lose
	msgbox MountainRoad_Digby_After, MSGBOX_AUTOCLOSE
	end

MountainRoad_Digby_Hi:
	.string "Shhh! There are old bones under this\n"
	.string "grass. Or roots. Battle?$"

MountainRoad_Digby_Lose:
	.string "Dug my own hole…$"

MountainRoad_Digby_After:
	.string "It was roots.$"

MountainRoad_Bram_Ride:
	.string "She purrs again! Listen to her!\p"
	.string "I heard who found that relay. For you\n"
	.string "the ride is free, always.\p"
	.string "Up to EMBERLINE?$"

MountainRoad_Bram_No:
	.string "Fine by me. I will polish her nose\n"
	.string "once more.$"

MountainRoad_PassengerAfter:
	msgbox MountainRoad_Passenger_After, MSGBOX_DEFAULT
	release
	end

MountainRoad_Passenger_Text:
	.string "I got here early to catch the train.\p"
	.string "That was three days ago. I have read\n"
	.string "my book twice now.$"

MountainRoad_Passenger_After:
	.string "The train is back! And now I want to\n"
	.string "know how my book ends. Again.$"

@ The landing rings (src/jet_pads.c)
JetPad_EventScript_Fly::
	lockall
	msgbox JetPad_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, JetPad_No
	closemessage
	hidefollower
	special JetPadTakeOff
	delay 12
	applymovement LOCALID_PLAYER, gJetPadPath
	waitmovement LOCALID_PLAYER
	delay 6
	special JetPadLand
JetPad_No:
	releaseall
	end
JetPad_EventScript_NoPack::
	msgbox JetPad_Look, MSGBOX_SIGN
	end

JetPad_Ask:
	.string "The steel ring hums. Fly to the other\n"
	.string "ring with the JET PACK?$"

JetPad_Look:
	.string "A steel ring in the ground, humming\n"
	.string "quietly. An arrow on it points straight\l"
	.string "up the cliff.$"

JetLedge_Rufflet::
	lock
	faceplayer
	playmoncry SPECIES_RUFFLET, CRY_MODE_NORMAL
	msgbox JetLedge_Rufflet_0, MSGBOX_YESNO
	waitmoncry
	goto_if_eq VAR_RESULT, NO, JetLedge_RuffletNo
	givemon SPECIES_RUFFLET, 40, ITEM_SHARP_BEAK
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, JetLedge_RuffletFull
	playfanfare MUS_OBTAIN_ITEM
	msgbox JetLedge_Rufflet_1, MSGBOX_DEFAULT
	waitfanfare
	removeobject LOCALID_LEDGE_RUFFLET
	setflag FLAG_JET_RUFFLET
	release
	end
JetLedge_RuffletFull:
	msgbox JetLedge_Rufflet_2, MSGBOX_DEFAULT
JetLedge_RuffletNo:
	release
	end

JetLedge_Rufflet_0:
	.string "A RUFFLET, all alone up here. It looks\n"
	.string "at your JET PACK with shining eyes.\p"
	.string "It wants to come with you. Take it\n"
	.string "along?$"

JetLedge_Rufflet_1:
	.string "RUFFLET joined you! It already sits on\n"
	.string "the engine.$"

JetLedge_Rufflet_2:
	.string "There is no room for it. It decides to\n"
	.string "wait here.$"

JetLedge_Painter::
	msgbox JetLedge_Painter_0, MSGBOX_NPC
	end
JetLedge_Item1::
	finditem ITEM_RARE_CANDY
	end

JetLedge_Painter_0:
	.string "I climbed up here to paint the train\n"
	.string "from above. It took me two days.\p"
	.string "You took two SECONDS. I will paint that\n"
	.string "instead.$"

Mountain_ShowFeather:
	goto_if_set FLAG_RING_FEATHER, Mountain_FeatherGone
	clearflag FLAG_TEMP_11
Mountain_FeatherGone:
	return

Mountain_RingFeather::
	lockall
	playmoncry SPECIES_CORVIKNIGHT, CRY_MODE_WEAK
	msgbox Mountain_Feather_0, MSGBOX_DEFAULT
	waitmoncry
	closemessage
	removeobject VAR_LAST_TALKED
	playfanfare MUS_OBTAIN_ITEM
	msgbox Mountain_Feather_1, MSGBOX_DEFAULT
	waitfanfare
	setflag FLAG_RING_FEATHER
	releaseall
	end

Mountain_Feather_0:
	.string "An iron feather sticks in the rock. It\n"
	.string "is as long as your arm, and it weighs\l"
	.string "nothing at all.\p"
	.string "Far away, something calls back.$"

Mountain_Feather_1:
	.string "{PLAYER} pulled out the IRON FEATHER!$"

