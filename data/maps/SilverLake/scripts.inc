SilverLake_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SLake_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, SLake_OnFrame
	.byte 0

SLake_OnTransition:
	setrespawn HEAL_LOCATION_SILVER_LAKE
	setflag FLAG_TEMP_2
	setflag FLAG_TEMP_3
	setflag FLAG_TEMP_4
	call_if_set FLAG_SILVER_MAST_1, SLake_ShowMast1
	call_if_set FLAG_SILVER_MAST_2, SLake_ShowMast2
	call_if_set FLAG_SILVER_MAST_3, SLake_ShowMast3
	setflag FLAG_HIDE_SILVER_GYARADOS
	call_if_eq VAR_SILVER_STATE, 5, SLake_ShowGyarados
	goto_if_ge VAR_SILVER_STATE, 6, SLake_Sunny
	end
SLake_Sunny:
	setflag FLAG_HIDE_SILVER_GRUNTS
	savebgm MUS_SILVER_SUN
	end
SLake_ShowMast1:
	clearflag FLAG_TEMP_2
	return
SLake_ShowMast2:
	clearflag FLAG_TEMP_3
	return
SLake_ShowMast3:
	clearflag FLAG_TEMP_4
	return
SLake_ShowGyarados:
	clearflag FLAG_HIDE_SILVER_GYARADOS
	return

SLake_OnFrame:
	map_script_2 VAR_SILVER_STATE, 2, SLake_Arrive
	.2byte 0

SLake_Arrive::
	lockall
	setvar VAR_SILVER_STATE, 3
	delay 40
	applymovement LOCALID_PLAYER, KSaf_LookAround
	waitmovement LOCALID_PLAYER
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox SLake_0, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER
	msgbox SLake_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	releaseall
	end

SLake_0:
	.string "Rain. A lake. And a gate as tall as a\n"
	.string "house, right in the water!$"

SLake_1:
	.string "Everything here is so neat and so\n"
	.string "bright. Like a cartridge that somebody\l"
	.string "took very good care of.\p"
	.string "The rope hangs right behind me. That is\n"
	.string "new. The knot really holds!$"

SLake_Cape::
	lock
	faceplayer
	goto_if_ge VAR_SILVER_STATE, 6, SLake_CapeSunny
	goto_if_eq VAR_SILVER_STATE, 5, SLake_CapeGo
	goto_if_eq VAR_SILVER_STATE, 4, SLake_CapeWait
	msgbox SLake_Cape_0, MSGBOX_DEFAULT
	msgbox SLake_Cape_1, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER
	msgbox SLake_Cape_2, MSGBOX_DEFAULT
	hidemugshot
	msgbox SLake_Cape_3, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	delay 20
	playse SE_CLICK
	delay 20
	playfanfare MUS_OBTAIN_ITEM
	msgbox SLake_Radio, MSGBOX_DEFAULT
	waitfanfare
	setvar VAR_SILVER_STATE, 4
	msgbox SLake_Cape_4, MSGBOX_DEFAULT
	release
	end
SLake_CapeWait:
	msgbox SLake_Cape_4, MSGBOX_DEFAULT
	release
	end
SLake_CapeGo:
	msgbox SLake_Cape_5, MSGBOX_DEFAULT
	release
	end
SLake_CapeSunny:
	msgbox SLake_Cape_6, MSGBOX_DEFAULT
	giveitem ITEM_DRAGON_SCALE
	msgbox SLake_Cape_7, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_M_WING_ATTACK
	setflag FLAG_HIDE_SILVER_CAPE
	removeobject LOCALID_SLAKE_CAPE
	delay 30
	fadescreen FADE_FROM_BLACK
	release
	end

SLake_Cape_0:
	.string "A MAN IN A CAPE: Another visitor who\n"
	.string "does not mind the rain. Good.\p"
	.string "The lake is angry. A GYARADOS, red as\n"
	.string "that gate, has been thrashing in it\l"
	.string "for three days.$"

SLake_Cape_1:
	.string "People in black suits have hidden three\n"
	.string "masts around the shore. They hum, too\l"
	.string "high for our ears.\p"
	.string "The POKéMON hear nothing else. It\n"
	.string "drives them mad.$"

SLake_Cape_2:
	.string "Then let us switch them off.$"

SLake_Cape_3:
	.string "CAPE: Us? Ha! I like that.\p"
	.string "That strange device of yours, does it\n"
	.string "have a radio? Everybody has a radio.\l"
	.string "Hold still.$"

SLake_Radio:
	.string "The NEXUS DEVICE can hear the masts\n"
	.string "now!$"

SLake_Cape_4:
	.string "CAPE: The more bars, the closer the\n"
	.string "mast. The faster the ticking, the\l"
	.string "better.\p"
	.string "Walk all around the lake. I will watch\n"
	.string "the GYARADOS from here.$"

SLake_Cape_5:
	.string "CAPE: The humming has stopped! And now\n"
	.string "it has seen you.\p"
	.string "Go out on the pier. It has to look\n"
	.string "somebody in the eye before it can calm\l"
	.string "down. It seems to have chosen you.$"

SLake_Cape_6:
	.string "CAPE: The sun! I had forgotten what\n"
	.string "this lake looks like.\p"
	.string "You did not shout, and you did not run.\n"
	.string "Take this. It is not for sale\l"
	.string "anywhere.$"

SLake_Cape_7:
	.string "CAPE: My DRAGONITE hates wet wings. Now\n"
	.string "we can finally fly.\p"
	.string "You are from somewhere else, are you\n"
	.string "not? Safe trip home.$"

SLake_Mast1::
	lockall
	playse SE_PIN
	msgbox SLake_Mast1_0, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_TEMP_2
	addobject LOCALID_SLAKE_MAST_1
	playse SE_M_METRONOME
	delay 40
	msgbox SLake_MastSwitch, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	setflag FLAG_SILVER_MAST_1
	delay 20
	goto SLake_MastCount

SLake_Mast2::
	lockall
	playse SE_PIN
	msgbox SLake_Mast2_0, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_TEMP_3
	addobject LOCALID_SLAKE_MAST_2
	playse SE_M_METRONOME
	delay 40
	msgbox SLake_MastSwitch, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	setflag FLAG_SILVER_MAST_2
	delay 20
	goto SLake_MastCount

SLake_Mast3::
	lockall
	playse SE_PIN
	msgbox SLake_Mast3_0, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_TEMP_4
	addobject LOCALID_SLAKE_MAST_3
	playse SE_M_METRONOME
	delay 40
	msgbox SLake_MastSwitch, MSGBOX_DEFAULT
	closemessage
	playse SE_CLICK
	setflag FLAG_SILVER_MAST_3
	delay 20
	goto SLake_MastCount

SLake_Mast1_0:
	.string "The ticking is loudest right here! This\n"
	.string "tall grass has a cable in it…$"

SLake_Mast2_0:
	.string "The ticking is loudest right here!\n"
	.string "Something hums under the leaves…$"

SLake_Mast3_0:
	.string "The ticking is loudest right here! That\n"
	.string "bush is made of wire and paint…$"

SLake_MastSwitch:
	.string "A steel mast! It has one big switch.\n"
	.string "Somebody wrote on it: DO NOT.\p"
	.string "Click.$"

SLake_MastCount:
	setvar VAR_0x8004, 3
	call_if_set FLAG_SILVER_MAST_1, SLake_OneLess
	call_if_set FLAG_SILVER_MAST_2, SLake_OneLess
	call_if_set FLAG_SILVER_MAST_3, SLake_OneLess
	goto_if_eq VAR_0x8004, 0, SLake_AllOff
	buffernumberstring STR_VAR_1, VAR_0x8004
	msgbox SLake_MastMore, MSGBOX_DEFAULT
	releaseall
	end
SLake_OneLess:
	subvar VAR_0x8004, 1
	return
SLake_AllOff:
	msgbox SLake_MastAll, MSGBOX_DEFAULT
	closemessage
	setvar VAR_SILVER_STATE, 5
	delay 30
	playmoncry SPECIES_GYARADOS, CRY_MODE_ROAR_1
	setvar VAR_0x8004, 2
	setvar VAR_0x8005, 2
	setvar VAR_0x8006, 20
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	waitmoncry
	clearflag FLAG_HIDE_SILVER_GYARADOS
	msgbox SLake_MastRoar, MSGBOX_DEFAULT
	releaseall
	end
SLake_MastOff::
	msgbox SLake_MastOff_0, MSGBOX_SIGN
	end

SLake_MastMore:
	.string "The humming gets weaker.\n"
	.string "Masts still sending: {STR_VAR_1}$"

SLake_MastAll:
	.string "The last mast is off. For a moment,\n"
	.string "there is only the rain.$"

SLake_MastRoar:
	.string "That came from the lake! From the end\n"
	.string "of the pier!$"

SLake_MastOff_0:
	.string "The mast is off. Its little red lamp\n"
	.string "looks insulted.$"

@ The red one. It stands at the height of the water, so the end of the pier answers for it.
SLake_PierEnd::
	goto_if_eq VAR_SILVER_STATE, 5, SLake_Gyarados
	msgbox SLake_PierEnd_0, MSGBOX_SIGN
	end
SLake_Gyarados::
	lockall
	playmoncry SPECIES_GYARADOS, CRY_MODE_ENCOUNTER
	msgbox SLake_Gyarados_0, MSGBOX_DEFAULT
	waitmoncry
	msgbox SLake_Gyarados_1, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SLake_GyaradosNo
	closemessage
	setwildbattle SPECIES_GYARADOS, 50
	createmon 1, 0, SPECIES_GYARADOS, 50, shinyMode=SHINY_MODE_ALWAYS
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, SLake_GyaradosNo
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, SLake_GyaradosNo
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, SLake_GyaradosCaught
	msgbox SLake_Gyarados_2, MSGBOX_DEFAULT
	closemessage
	playmoncry SPECIES_GYARADOS, CRY_MODE_NORMAL
	applymovement LOCALID_SLAKE_GYARADOS, SLake_SwimsOff
	waitmovement LOCALID_SLAKE_GYARADOS
	waitmoncry
	goto SLake_SunComes
SLake_GyaradosCaught:
	msgbox SLake_Gyarados_3, MSGBOX_DEFAULT
	closemessage
SLake_SunComes:
	removeobject LOCALID_SLAKE_GYARADOS
	setflag FLAG_HIDE_SILVER_GYARADOS
	setflag FLAG_HIDE_SILVER_GRUNTS
	fadeoutbgm 1
	delay 30
	setvar VAR_SILVER_STATE, 6
	playbgm MUS_SILVER_SUN, TRUE
	special SilverCloudsOpen
	waitstate
	delay 30
	mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
	msgbox SLake_Sun_0, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox SLake_Sun_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	releaseall
	end
SLake_GyaradosNo:
	msgbox SLake_Gyarados_4, MSGBOX_DEFAULT
	releaseall
	end
SLake_SwimsOff:
	walk_slow_up
	walk_up
	walk_up
	walk_fast_up
	walk_fast_up
	step_end

SLake_PierEnd_0:
	.string "The end of the pier. The lake is very\n"
	.string "deep here.$"

SLake_Gyarados_0:
	.string "A red GYARADOS towers over the pier.\n"
	.string "Its scales shine like hot iron.$"

SLake_Gyarados_1:
	.string "It is not mad any more. It is proud. It\n"
	.string "wants to see who stopped the noise.\p"
	.string "Face it?$"

SLake_Gyarados_2:
	.string "GYARADOS lowers its great head until it\n"
	.string "almost touches yours.\p"
	.string "Then it turns around, very slowly.$"

SLake_Gyarados_3:
	.string "The red GYARADOS is coming with you.\n"
	.string "The whole lake seems to breathe out.$"

SLake_Gyarados_4:
	.string "GYARADOS waits in the rain.$"

SLake_Sun_0:
	.string "The rain has stopped. Look at all those\n"
	.string "colors!$"

SLake_Sun_1:
	.string "And there is something on the legs of\n"
	.string "the gate. I could not see it through\l"
	.string "the rain.$"

SLake_Carving::
	lockall
	goto_if_lt VAR_SILVER_STATE, 6, SLake_CarvingRain
	goto_if_set FLAG_SILVER_ADDRESS, SLake_CarvingAgain
	msgbox SLake_Carving_1, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox SLake_Carving_2, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playfanfare MUS_OBTAIN_ITEM
	msgbox SLake_Carving_3, MSGBOX_DEFAULT
	waitfanfare
	setflag FLAG_SILVER_ADDRESS
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox SLake_Carving_4, MSGBOX_DEFAULT
	hidemugshot
	releaseall
	end
SLake_CarvingRain:
	msgbox SLake_Carving_0, MSGBOX_DEFAULT
	releaseall
	end
SLake_CarvingAgain:
	msgbox SLake_Carving_5, MSGBOX_DEFAULT
	releaseall
	end

SLake_Carving_0:
	.string "A leg of the great gate. Rain runs down\n"
	.string "it in sheets. You cannot see much.$"

SLake_Carving_1:
	.string "Somebody has scratched words into the\n"
	.string "red paint. Small, and very neat:\p"
	.string "“For my kid, and for whoever can fly.\n"
	.string "You found the first half. This is the\l"
	.string "second. Sorry about the paint.”$"

SLake_Carving_2:
	.string "One, nine, nine, nine!$"

SLake_Carving_3:
	.string "The NEXUS DEVICE has saved the second\n"
	.string "half of the address!$"

SLake_Carving_4:
	.string "That is it. That is where he is.\p"
	.string "Back to the rope!$"

SLake_Carving_5:
	.string "“…Sorry about the paint.”$"

SLake_Rope::
	lockall
	goto_if_unset FLAG_SILVER_ADDRESS, SLake_RopeWait
	msgbox SLake_Rope_1, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, SLake_RopeNo
	closemessage
	fadeoutbgm 1
	playse SE_M_THUNDERBOLT2
	special PortalFlash
	setvar VAR_0x8004, 20
	setvar VAR_0x8005, 33
	setvar VAR_0x8006, 0
	special RiftOpen
	playse SE_WARP_IN
	delay 60
	playse SE_M_HYPER_BEAM2
	special RiftPull
	playse SE_WARP_OUT
	setvar VAR_SILVER_STATE, 7
	fadescreen FADE_TO_WHITE
	delay 30
	warpsilent MAP_NEBULANE_BASE_HQ, 21, 7
	waitstate
	releaseall
	end
SLake_RopeWait:
	msgbox SLake_Rope_0, MSGBOX_DEFAULT
SLake_RopeNo:
	releaseall
	end

SLake_Rope_0:
	.string "The rope goes straight up into the\n"
	.string "clouds. The knot holds.\p"
	.string "Not yet. You came here to find\n"
	.string "something.$"

SLake_Rope_1:
	.string "Pull on the rope and go home?$"

SLake_Fisher::
	lock
	faceplayer
	goto_if_ge VAR_SILVER_STATE, 6, SLake_Fisher_Later
	msgbox SLake_Fisher_1, MSGBOX_DEFAULT
	release
	end
SLake_Fisher_Later:
	msgbox SLake_Fisher_2, MSGBOX_DEFAULT
	release
	end

SLake_Fisher_1:
	.string "FISHER: No fish. Three days, and no\n"
	.string "fish. The red one scares them.\p"
	.string "Last summer a man sat here with me. He\n"
	.string "had soup in a tin and a broken kite.\l"
	.string "He asked if I could keep a secret.\p"
	.string "I said: only when it rains.$"

SLake_Fisher_2:
	.string "FISHER: Now it does not rain, so I may\n"
	.string "tell you: he scratched something into\l"
	.string "the gate. Both legs. I held the ladder!$"

SLake_Kid::
	lock
	faceplayer
	goto_if_ge VAR_SILVER_STATE, 6, SLake_Kid_Later
	msgbox SLake_Kid_1, MSGBOX_DEFAULT
	release
	end
SLake_Kid_Later:
	msgbox SLake_Kid_2, MSGBOX_DEFAULT
	release
	end

SLake_Kid_1:
	.string "MAGIKARP cannot do anything! It just\n"
	.string "splashes!\p"
	.string "My dad says: be nice to it anyway. I do\n"
	.string "not know why he looks so nervous.$"

SLake_Kid_2:
	.string "Did you see it? It was SO BIG! I will\n"
	.string "be really, really nice to MAGIKARP now.$"

SLake_Girl::
	lock
	faceplayer
	goto_if_ge VAR_SILVER_STATE, 6, SLake_Girl_Later
	msgbox SLake_Girl_1, MSGBOX_DEFAULT
	release
	end
SLake_Girl_Later:
	msgbox SLake_Girl_2, MSGBOX_DEFAULT
	release
	end

SLake_Girl_1:
	.string "My radio only hums. No music, no lucky\n"
	.string "number, nothing!\p"
	.string "There are people in black suits behind\n"
	.string "the trees. They told me they are\l"
	.string "gardeners.$"

SLake_Girl_2:
	.string "The radio works again! They played a\n"
	.string "song about the rain. Very funny.$"

SLake_West::
	trainerbattle_single TRAINER_SILVER_WEST, SLake_West_In, SLake_West_Out
	msgbox SLake_West_After, MSGBOX_AUTOCLOSE
	end

SLake_West_In:
	.string "Nothing to see here! I am a GARDENER.\n"
	.string "I am watering the lake!$"

SLake_West_Out:
	.string "I am bad at gardening…$"

SLake_West_After:
	.string "There is NO mast further up here.\n"
	.string "Forget that I said mast.$"

SLake_North::
	trainerbattle_single TRAINER_SILVER_NORTH, SLake_North_In, SLake_North_Out
	msgbox SLake_North_After, MSGBOX_AUTOCLOSE
	end

SLake_North_In:
	.string "Hey! Walking around the lake is closed.\n"
	.string "Because of the… rain!$"

SLake_North_Out:
	.string "My perm! Do you know what this rain\n"
	.string "does to a perm?$"

SLake_North_After:
	.string "We only wanted a few strong GYARADOS.\n"
	.string "It was supposed to be blue ones.$"

SLake_East::
	trainerbattle_single TRAINER_SILVER_EAST, SLake_East_In, SLake_East_Out
	msgbox SLake_East_After, MSGBOX_AUTOCLOSE
	end

SLake_East_In:
	.string "What is THAT on your wrist? It has more\n"
	.string "colors than our whole hideout! Hand it\l"
	.string "over!$"

SLake_East_Out:
	.string "It was too bright. I could not see my\n"
	.string "own POKéMON!$"

SLake_East_After:
	.string "The boss will ask who did this. I will\n"
	.string "say it was a very colorful ghost.$"

SLake_Sign::
	msgbox SLake_Sign_Text, MSGBOX_SIGN
	end

SLake_Sign_Text:
	.string "VILLAGE BY THE LAKE\n"
	.string "Fishing, boats, and the great gate.\p"
	.string "Please do not climb the gate. You know\n"
	.string "who you are.$"

SLake_Locked::
	msgbox SLake_Locked_Text, MSGBOX_SIGN
	end

SLake_Locked_Text:
	.string "Locked. From inside comes a radio that\n"
	.string "only hums.$"

SLake_Fence::
	msgbox SLake_Fence_Text, MSGBOX_SIGN
	end

SLake_Fence_Text:
	.string "The road south is under water. A sign\n"
	.string "says: Back soon. Signed, the road.$"

SLake_Lantern::
	msgbox SLake_Lantern_Text, MSGBOX_SIGN
	end

SLake_Lantern_Text:
	.string "A stone lantern. The candle inside is\n"
	.string "dry. Somebody looks after it.$"

SLake_Item1::
	finditem ITEM_MYSTIC_WATER
	end

SLake_Item2::
	finditem ITEM_MAX_REVIVE
	end

