@ The professor's control room. VAR_NEBULANE_HQ_STATE: 0 first visit, 1 Nexus Device received.
NebulaneBase_HQ_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, NebulaneHQ_OnFrame
	.byte 0

NebulaneHQ_OnFrame:
	map_script_2 VAR_NEBULANE_HQ_STATE, 0, NebulaneHQ_Briefing
	.2byte 0

NebulaneHQ_Briefing::
	lockall
	delay 20
	applymovement LOCALID_PLAYER, NebulaneHQ_PlayerIn
	waitmovement LOCALID_PLAYER
	delay 20
	playse SE_PIN
	applymovement 1, Common_Movement_ExclamationMark
	waitmovement 1
	delay 30
	applymovement 1, NebulaneHQ_ProfessorComes
	waitmovement 1
	delay 10
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextWelcome, MSGBOX_DEFAULT
	closemessage
	applymovement 1, NebulaneHQ_LookUp
	waitmovement 1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, NebulaneHQ_CameraUp
	waitmovement LOCALID_CAMERA
	delay 40
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox NebulaneHQ_TextAsk, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextWalls, MSGBOX_DEFAULT
	closemessage
	delay 20
	applymovement LOCALID_CAMERA, NebulaneHQ_CameraDown
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	applymovement 1, NebulaneHQ_LookDown
	waitmovement 1
	delay 10
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextHome, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextGift, MSGBOX_DEFAULT
	closemessage
	delay 10
	giveitem ITEM_NEXUS_DEVICE
	goto_if_eq VAR_RESULT, FALSE, NebulaneHQ_NoRoom
	setflag FLAG_NEXUS_DEVICE
	setflag FLAG_MISSION_EVERMERE_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 1
	setvar VAR_NEBULANE_HQ_STATE, 1
	delay 10
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextDevice, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextGate, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox NebulaneHQ_TextHero, MSGBOX_DEFAULT
	releaseall
	end
NebulaneHQ_NoRoom:
	@ Key item pocket full: he keeps it and offers it again when spoken to.
	setvar VAR_NEBULANE_HQ_STATE, 2
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextNoRoom, MSGBOX_DEFAULT
	releaseall
	end

NebulaneHQ_PlayerIn:
	walk_up
	walk_up
	walk_up
	walk_up
	step_end
NebulaneHQ_ProfessorComes:
	face_down
	delay_16
	walk_right
	walk_right
	walk_right
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_left
	walk_left
	walk_left
	face_down
	step_end
NebulaneHQ_CameraUp:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end
NebulaneHQ_CameraDown:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end
NebulaneHQ_LookUp:
	face_up
	step_end
NebulaneHQ_LookDown:
	face_down
	step_end

NebulaneHQ_Professor::
	lock
	faceplayer
	goto_if_eq VAR_NEBULANE_HQ_STATE, 2, NebulaneHQ_GiveAgain
	mugshot MUGSHOT_PROFESSOR
	goto_if_eq VAR_SIGNAL_STATE, 5, NebulaneHQ_Recording
	goto_if_eq VAR_SIGNAL_STATE, 6, NebulaneHQ_RecordingAfter
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 2, NebulaneHQ_RiftResolved
	goto_if_set FLAG_MISSION_ANCHOR_DONE, NebulaneHQ_CalibrateRift
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 1, NebulaneHQ_FractureFound
	msgbox NebulaneHQ_TextReminder, MSGBOX_DEFAULT
	release
	end
@ The recording from the Signal Platform
NebulaneHQ_Recording:
	msgbox NebulaneHQ_TextRec1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_POKENAV_ON
	delay 60
	playse SE_POKENAV_OFF
	delay 20
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox NebulaneHQ_TextRec2, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox NebulaneHQ_TextRec3, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextRec4, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	giveitem ITEM_RARE_CANDY, 2
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setvar VAR_SIGNAL_STATE, 6
	setflag FLAG_MISSION_RECORDING_DONE
	playfanfare MUS_LEVEL_UP
	message NebulaneHQ_TextRecDone
	waitfanfare
	waitbuttonpress
	release
	end
NebulaneHQ_RecordingAfter:
	msgbox NebulaneHQ_TextRecAfter, MSGBOX_DEFAULT
	release
	end
NebulaneHQ_TextRec1:
	.string "PROFESSOR: You brought it? Let me\n"
	.string "hear it.$"

NebulaneHQ_TextRec2:
	.string "PROFESSOR: …I know that voice.\p"
	.string "He wrote to me, years ago. He said\n"
	.string "the old relays were listening.\p"
	.string "I told him it was only noise.$"

NebulaneHQ_TextRec3:
	.string "{PLAYER}: Then we find him.$"

NebulaneHQ_TextRec4:
	.string "PROFESSOR: We will. The echo leads up\n"
	.string "the river, but that road is closed\l"
	.string "for repairs right now.\p"
	.string "I will call you when it opens. Rest,\n"
	.string "train, see the world.\p"
	.string "Not everything is an emergency. Even\n"
	.string "up here I forget that sometimes.$"

NebulaneHQ_TextRecDone:
	.string "Mission complete:\n"
	.string "A VOICE ON THE LINE$"

NebulaneHQ_TextRecAfter:
	.string "PROFESSOR: I keep an ear on that\n"
	.string "signal. When the river road opens,\l"
	.string "you will be the first to know.$"

NebulaneHQ_FractureFound:
	msgbox NebulaneHQ_TextFound, MSGBOX_DEFAULT
	release
	end
NebulaneHQ_TextFound:
	.string "PROFESSOR: I'm watching the fracture\n"
	.string "at the lake. It's holding.\p"
	.string "Win the DRESCO GYM badge and I can\n"
	.string "lock onto it from here.$"
NebulaneHQ_GiveAgain:
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextGift, MSGBOX_DEFAULT
	closemessage
	giveitem ITEM_NEXUS_DEVICE
	goto_if_eq VAR_RESULT, FALSE, NebulaneHQ_NoRoom
	setflag FLAG_NEXUS_DEVICE
	setflag FLAG_MISSION_EVERMERE_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 1
	setvar VAR_NEBULANE_HQ_STATE, 1
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextDevice, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextGate, MSGBOX_DEFAULT
	release
	end

NebulaneHQ_Portal::
	lockall
	msgbox NebulaneHQ_TextPortal, MSGBOX_DEFAULT
NebulaneHQ_End:
	releaseall
	end

@ Cosmic research. VAR_COSMIC_RESEARCH counts the kinds caught (src/pokedex.c); rewards at 1, 3 and 6.
NebulaneHQ_Tech1::
	lock
	faceplayer
	goto_if_eq VAR_NEBULANE_HQ_STATE, 2, NebulaneHQ_Tech1Plain
	goto_if_set FLAG_MISSION_COSMIC_DONE, NebulaneHQ_CosmicAfter
	goto_if_set FLAG_MISSION_COSMIC_ACTIVE, NebulaneHQ_CosmicCheck
	msgbox NebulaneHQ_TextCosmic1, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextCosmic2, MSGBOX_DEFAULT
	closemessage
	playfanfare MUS_OBTAIN_ITEM
	setflag FLAG_MISSION_COSMIC_ACTIVE
	msgbox NebulaneHQ_TextCosmicMission, MSGBOX_DEFAULT
	waitfanfare
	closemessage
NebulaneHQ_CosmicCheck:
	goto_if_unset FLAG_COSMIC_REWARD_1, NebulaneHQ_CosmicFirst
	goto_if_unset FLAG_COSMIC_REWARD_2, NebulaneHQ_CosmicThird
	goto_if_lt VAR_COSMIC_RESEARCH, 6, NebulaneHQ_CosmicWait
	msgbox NebulaneHQ_TextSix1, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox NebulaneHQ_TextSix2, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextSix3, MSGBOX_DEFAULT
	closemessage
	giveitem ITEM_LIFE_ORB
	goto_if_eq VAR_RESULT, FALSE, NebulaneHQ_CosmicFull
	setflag FLAG_MISSION_COSMIC_DONE
	release
	end
NebulaneHQ_CosmicFirst:
	goto_if_lt VAR_COSMIC_RESEARCH, 1, NebulaneHQ_CosmicWait
	msgbox NebulaneHQ_TextOne1, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextOne2, MSGBOX_DEFAULT
	closemessage
	giveitem ITEM_DUSK_BALL, 5
	goto_if_eq VAR_RESULT, FALSE, NebulaneHQ_CosmicFull
	closemessage
	setflag FLAG_COSMIC_REWARD_1
	goto NebulaneHQ_CosmicCheck
NebulaneHQ_CosmicThird:
	goto_if_lt VAR_COSMIC_RESEARCH, 3, NebulaneHQ_CosmicWait
	msgbox NebulaneHQ_TextThree1, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextThree2, MSGBOX_DEFAULT
	closemessage
	giveitem ITEM_MOON_STONE
	goto_if_eq VAR_RESULT, FALSE, NebulaneHQ_CosmicFull
	closemessage
	setflag FLAG_COSMIC_REWARD_2
	goto NebulaneHQ_CosmicCheck
NebulaneHQ_CosmicWait:
	buffernumberstring STR_VAR_1, VAR_COSMIC_RESEARCH
	msgbox NebulaneHQ_TextCosmicWait, MSGBOX_DEFAULT
	release
	end
NebulaneHQ_CosmicFull:
	msgbox NebulaneHQ_TextCosmicFull, MSGBOX_DEFAULT
	release
	end
NebulaneHQ_CosmicAfter:
	msgbox NebulaneHQ_TextCosmicAfter, MSGBOX_DEFAULT
	release
	end
NebulaneHQ_Tech1Plain:
	msgbox NebulaneHQ_TextTech1, MSGBOX_DEFAULT
	release
	end

NebulaneHQ_Starcurl::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_STARCURL, CRY_MODE_NORMAL
	msgbox NebulaneHQ_TextStarcurl, MSGBOX_DEFAULT
	waitmoncry
	release
	end
NebulaneHQ_Tech2::
	msgbox NebulaneHQ_TextTech2, MSGBOX_NPC
	end
NebulaneHQ_Crystal::
	msgbox NebulaneHQ_TextCrystal, MSGBOX_SIGN
	end
NebulaneHQ_Plant::
	msgbox NebulaneHQ_TextPlant, MSGBOX_SIGN
	end
NebulaneHQ_Star::
	msgbox NebulaneHQ_TextStar, MSGBOX_SIGN
	end
NebulaneHQ_Books::
	msgbox NebulaneHQ_TextBooks, MSGBOX_SIGN
	end
NebulaneHQ_Monitor::
	msgbox NebulaneHQ_TextMonitor, MSGBOX_SIGN
	end
NebulaneHQ_Reactor::
	msgbox NebulaneHQ_TextReactor, MSGBOX_SIGN
	end
NebulaneHQ_Robot::
	msgbox NebulaneHQ_TextRobot, MSGBOX_SIGN
	end
NebulaneHQ_Desk::
	msgbox NebulaneHQ_TextDesk, MSGBOX_SIGN
	end
NebulaneHQ_Table::
	msgbox NebulaneHQ_TextTable, MSGBOX_SIGN
	end

NebulaneHQ_Server::
	msgbox NebulaneHQ_TextServer, MSGBOX_SIGN
	end
NebulaneHQ_Cells::
	msgbox NebulaneHQ_TextCells, MSGBOX_SIGN
	end
NebulaneHQ_Crates::
	msgbox NebulaneHQ_TextCrates, MSGBOX_SIGN
	end
NebulaneHQ_Porygon::
	lock
	faceplayer
	playmoncry SPECIES_PORYGON, CRY_MODE_NORMAL
	msgbox NebulaneHQ_TextPorygon, MSGBOX_DEFAULT
	waitmoncry
	release
	end
NebulaneHQ_Pod::
	lockall
	msgbox NebulaneHQ_TextPod, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NebulaneHQ_End
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	callnative UpdateFollowingPokemon
	fadescreen FADE_FROM_BLACK
	msgbox NebulaneHQ_TextHealed, MSGBOX_DEFAULT
	releaseall
	end

NebulaneHQ_TextWelcome:
	.string "PROFESSOR: {PLAYER}! You made it.\p"
	.string "No recording this time. It's good\n"
	.string "to finally meet you.$"
NebulaneHQ_TextAsk:
	.string "{PLAYER}: Is that…my planet?$"
NebulaneHQ_TextWalls:
	.string "PROFESSOR: That's home. I watch\n"
	.string "over it from here.\p"
	.string "Walls stand between our world and\n"
	.string "the others. They're cracking.\p"
	.string "Small fractures open near towns,\n"
	.string "and POKéMON slip through them.\p"
	.string "Someone may be causing it.\n"
	.string "I can't prove that yet.$"
NebulaneHQ_TextHome:
	.string "PROFESSOR: My sensors just found\n"
	.string "one. It's close to EVERMERE.\p"
	.string "Your world needs you more than\n"
	.string "this place does right now.$"
NebulaneHQ_TextGift:
	.string "PROFESSOR: Take this NEXUS DEVICE.\p"
	.string "With it, we can stay in contact\n"
	.string "even when you're back home.$"
NebulaneHQ_TextDevice:
	.string "PROFESSOR: Press START to open it.\p"
	.string "Your missions are inside. I've\n"
	.string "already sent you two.\p"
	.string "The other one is the DRESCO GYM.\n"
	.string "The LEAGUE guards an old machine\l"
	.string "there. I need its signal.\p"
	.string "Win that badge in battle. Nobody\n"
	.string "hands them out over a dream.$"
NebulaneHQ_TextGate:
	.string "PROFESSOR: One more thing. Every\n"
	.string "portal wears the walls thinner.\p"
	.string "So I have just shut mine down.\p"
	.string "From now on, you'll fly. My ship is\n"
	.string "on the launch pad, right here in\l"
	.string "the base. She's yours now.\p"
	.string "My old hangar lies under the lab in\n"
	.string "DRESCO. Land there to get home.$"
NebulaneHQ_TextHero:
	.string "{PLAYER}: Got it. We're going home!$"
NebulaneHQ_TextNoRoom:
	.string "PROFESSOR: Your bag is full. Make\n"
	.string "some room and talk to me again.$"
NebulaneHQ_TextReminder:
	.string "PROFESSOR: Look around EVERMERE,\n"
	.string "and don't forget the DRESCO GYM.\p"
	.string "You're still a TRAINER. Enjoy it!$"
NebulaneHQ_TextPortal:
	.string "The ring is locked. A note says:\n"
	.string "“Closed for good. Take the ship.”$"
NebulaneHQ_TextCosmic1:
	.string "This STARCURL came in through the\n"
	.string "ring gate last night, all alone.\p"
	.string "It used to be a GECURL, the green\n"
	.string "kind that naps in trees. Look at it\l"
	.string "now!$"
NebulaneHQ_TextCosmic2:
	.string "PROFESSOR: It isn't sick. It lived\n"
	.string "beside a rift, and its body changed.\p"
	.string "I call them COSMIC FORMS. Please\n"
	.string "catch the ones you meet for us.$"
NebulaneHQ_TextCosmicMission:
	.string "New mission: COSMIC RESEARCH$"
NebulaneHQ_TextCosmicWait:
	.string "Kinds of COSMIC FORMS on record: {STR_VAR_1}\p"
	.string "Try the GALAXY ROUTE, and any place\n"
	.string "where a rift has been open.$"
NebulaneHQ_TextOne1:
	.string "You caught one! Let me take a\n"
	.string "reading… Its heart beats in time\l"
	.string "with the rifts.$"
NebulaneHQ_TextOne2:
	.string "PROFESSOR: Yet it still knows its\n"
	.string "old home and its old friends.\p"
	.string "The rift changes the body. It does\n"
	.string "not change who they are.$"
NebulaneHQ_TextThree1:
	.string "Three kinds! Each changed in its own\n"
	.string "way. A wing, a shell, a tail…$"
NebulaneHQ_TextThree2:
	.string "PROFESSOR: The energy looks for what\n"
	.string "they do best, and opens it wider.\p"
	.string "Every flock has a few now. A month\n"
	.string "ago there were none.$"
NebulaneHQ_TextSix1:
	.string "All six are on record! I laid the\n"
	.string "places on one map, and…$"
NebulaneHQ_TextSix2:
	.string "PROFESSOR: That's a straight line.\p"
	.string "Rifts tear at random. They don't\n"
	.string "walk from world to world.$"
NebulaneHQ_TextSix3:
	.string "PROFESSOR: Let's keep this between\n"
	.string "us until I'm sure.\p"
	.string "You've done wonderful work. Take\n"
	.string "this with you.$"
NebulaneHQ_TextCosmicFull:
	.string "Your BAG is full. I'll keep your\n"
	.string "reward right here.$"
NebulaneHQ_TextCosmicAfter:
	.string "The PROFESSOR checks that line on\n"
	.string "the map every night.$"
NebulaneHQ_TextStarcurl:
	.string "STARCURL: Kyuru?\p"
	.string "The pieces of its tail drift after\n"
	.string "it, one by one.$"
NebulaneHQ_TextTech1:
	.string "The walls lose a little strength\n"
	.string "every day. We chart it from here.$"
NebulaneHQ_TextTech2:
	.string "The PROFESSOR hasn't slept since\n"
	.string "he saw you in the forest.$"
NebulaneHQ_TextCrystal:
	.string "A crystal from inside a fracture.\n"
	.string "It hums when you come close.$"
NebulaneHQ_TextPlant:
	.string "A plant from the GALAXY ROUTE.\n"
	.string "It grows without any sun.$"
NebulaneHQ_TextStar:
	.string "A tiny star floats in the tube.\n"
	.string "The glass is warm.$"
NebulaneHQ_TextBooks:
	.string "“The Walls Between Worlds”\n"
	.string "The PROFESSOR and one more writer.\p"
	.string "The second name is scratched out.\n"
	.string "Only the first letter is left: S.$"
NebulaneHQ_TextMonitor:
	.string "One dot blinks on the map.\n"
	.string "It's right next to EVERMERE.$"
NebulaneHQ_TextReactor:
	.string "This reactor powers the whole base.\n"
	.string "Best not to touch the levers.$"
NebulaneHQ_TextRobot:
	.string "A small robot. It's fast asleep\n"
	.string "on its charger.$"
NebulaneHQ_TextDesk:
	.string "Cold coffee, and a drawing of three\n"
	.string "small POKéMON by a portal.$"
NebulaneHQ_TextTable:
	.string "Your home world turns slowly in\n"
	.string "blue light.$"
NebulaneHQ_TextServer:
	.string "Years of gate logs, sorted by world.\p"
	.string "One old folder is locked.$"
NebulaneHQ_TextCells:
	.string "Energy cells for the ring gate.\n"
	.string "The pink one is almost empty.$"
NebulaneHQ_TextCrates:
	.string "Spare parts, and a box of instant\n"
	.string "noodles.$"
NebulaneHQ_TextPorygon:
	.string "PORYGON: Bzzt?\p"
	.string "It's checking the room for cracks.$"
NebulaneHQ_TextPod:
	.string "A restoring pod with six slots.\n"
	.string "Rest your POKéMON here?$"
NebulaneHQ_TextHealed:
	.string "Your POKéMON are full of energy!$"


NebulaneHQ_CalibrateRift:
	goto_if_set FLAG_RIFT_GATE_READY, NebulaneHQ_CalibrateAgain
	msgbox NebulaneHQ_TextCalibrate, MSGBOX_DEFAULT
	closemessage
	playse SE_PC_LOGIN
	delay 24
	setflag FLAG_RIFT_GATE_READY
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextCalibrateAgain, MSGBOX_DEFAULT
	release
	end
NebulaneHQ_CalibrateAgain:
	msgbox NebulaneHQ_TextCalibrateAgain, MSGBOX_DEFAULT
	release
	end
NebulaneHQ_RiftResolved:
	goto_if_set FLAG_NEXSPARK_RESCUED, NebulaneHQ_ChapterDone
	msgbox NebulaneHQ_TextRescue, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NebulaneHQ_ChapterDone
	closemessage
	givemon SPECIES_NEXSPARK, 10
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, NebulaneHQ_NexsparkNoRoom
	setflag FLAG_NEXSPARK_RESCUED
	msgbox NebulaneHQ_TextNexsparkGift, MSGBOX_DEFAULT
	release
	end
NebulaneHQ_NexsparkNoRoom:
	msgbox NebulaneHQ_TextNexsparkNoRoom, MSGBOX_DEFAULT
	release
	end
NebulaneHQ_ChapterDone:
	msgbox NebulaneHQ_TextChapterDone, MSGBOX_DEFAULT
	release
	end
NebulaneHQ_TextCalibrate:
	.string "PROFESSOR: The League's anchor\n"
	.string "gave us a stable reference.\p"
	.string "I'm tuning your NEXUS DEVICE to\n"
	.string "the fracture's frequency now.$"
NebulaneHQ_TextCalibrateAgain:
	.string "PROFESSOR: Return to the lake.\n"
	.string "Your NEXUS can open a safe gate.\p"
	.string "Find the stabilizer inside, and\n"
	.string "watch for displaced POKéMON.$"
NebulaneHQ_TextRescue:
	.string "PROFESSOR: The NEXSPARK you helped\n"
	.string "has been waiting here for you.\p"
	.string "Would you like to take it along?$"
NebulaneHQ_TextNexsparkGift:
	.string "NEXSPARK joined your adventure!$"
NebulaneHQ_TextNexsparkNoRoom:
	.string "There's no room at the moment.\n"
	.string "I'll look after NEXSPARK here.$"
NebulaneHQ_TextChapterDone:
	.string "PROFESSOR: Evermere is safe.\n"
	.string "Go enjoy your journey for a while.\p"
	.string "I'll call if I find anything new.$"
