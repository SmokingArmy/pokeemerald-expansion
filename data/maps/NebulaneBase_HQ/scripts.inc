@ The professor's control room. VAR_NEBULANE_HQ_STATE: 0 first visit, 1 Nexus Device received.
NebulaneBase_HQ_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KantoHQ_OnTransition
	map_script MAP_SCRIPT_ON_FRAME_TABLE, NebulaneHQ_OnFrame
	.byte 0

NebulaneHQ_OnFrame:
	map_script_2 VAR_NEBULANE_HQ_STATE, 0, NebulaneHQ_Briefing
	map_script_2 VAR_CROWN_STATE, 2, LightHQ_NoCall
	map_script_2 VAR_CROWN_STATE, 3, LightHQ_Call
	map_script_2 VAR_CROWN_STATE, 7, KeyHQ_Scene
	map_script_2 VAR_CROWN_STATE, 16, HomeHQ_Scene
	map_script_2 VAR_CROWN_STATE, 4, LightHQ_Scene
	map_script_2 VAR_FROST_STATE, 5, CrownHQ_Call
	map_script_2 VAR_FROST_STATE, 6, CrownHQ_Scene
	map_script_2 VAR_KANTO_STATE, 5, KantoHQ_Back
	map_script_2 VAR_RING_STATE, 4, RingHQ_Dialling
	map_script_2 VAR_RING_STATE, 10, RingHQ_Back
	map_script_2 VAR_SILVER_STATE, 9, SilverHQ_Dialling
	map_script_2 VAR_SILVER_STATE, 7, SilverHQ_Back
	map_script_2 VAR_BLUE_STATE, 9, BlueHQ_Dialling
	map_script_2 VAR_BLUE_STATE, 7, BlueHQ_Back
	map_script_2 VAR_KANTO_STATE, 7, KantoHQ_Dialling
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
	call NebulaneHQ_GiveCape
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextGate, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox NebulaneHQ_TextHero, MSGBOX_DEFAULT
	releaseall
	end
NebulaneHQ_GiveCape:
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextCape, MSGBOX_DEFAULT
	hidemugshot
	bufferstring STR_VAR_1, NebulaneHQ_TextCapeName
	call Outfit_Received
	return

NebulaneHQ_TextCape:
	.string "PROFESSOR: Oh, and this. My travelling\n"
	.string "cape, helm and all. I wore it on my\l"
	.string "first walk between the worlds.\p"
	.string "It never fit me. It should fit you.$"

NebulaneHQ_TextCapeName:
	.string "NEXUS CAPE$"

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
	goto_if_ge VAR_CROWN_STATE, 16, HomeHQ_Professor
	goto_if_ge VAR_CROWN_STATE, 5, LightHQ_Professor
	goto_if_eq VAR_NEBULANE_HQ_STATE, 2, NebulaneHQ_GiveAgain
	call_if_ge VAR_THALASSA_STATE, 4, KantoHQ_Check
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
	call NebulaneHQ_GiveCape
	mugshot MUGSHOT_PROFESSOR
	msgbox NebulaneHQ_TextGate, MSGBOX_DEFAULT
	release
	end

NebulaneHQ_Portal::
	lockall
	goto_if_ge VAR_CROWN_STATE, 5, LightHQ_Ring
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
	.string "Its MAP can take you back to any\n"
	.string "town you have already seen.\p"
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

@ ---- the jump to Kanto: the professor dials half an address, and something answers
KantoHQ_Check:
	goto_if_ge VAR_RING_STATE, 11, RingHQ_After
	goto_if_ge VAR_RING_STATE, 5, RingHQ_Again
	goto_if_eq VAR_RING_STATE, 3, RingHQ_Dial
	goto_if_ge VAR_RING_STATE, 1, RingHQ_Wait
	goto_if_eq VAR_SILVER_STATE, 1, SilverHQ_Dial
	goto_if_eq VAR_SILVER_STATE, 8, SilverHQ_After
	goto_if_eq VAR_BLUE_STATE, 1, BlueHQ_Dial
	goto_if_eq VAR_BLUE_STATE, 8, BlueHQ_After
	goto_if_le VAR_KANTO_STATE, 1, KantoHQ_Dial
	goto_if_eq VAR_KANTO_STATE, 6, KantoHQ_After
	return

KantoHQ_After:
	mugshot MUGSHOT_PROFESSOR
	msgbox KantoHQ_12, MSGBOX_DEFAULT
	release
	end

KantoHQ_Dial:
	mugshot MUGSHOT_PROFESSOR
	msgbox KantoHQ_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoHQ_Later
	hidemugshot
	closemessage
	lockall
	setvar VAR_KANTO_STATE, 1
	setflag FLAG_CALL_KANTO
	setflag FLAG_MISSION_KANTO_ACTIVE
	setvar VAR_KANTO_STATE, 7
	warp MAP_NEBULANE_BASE_HQ, 21, 7
	waitstate
	releaseall
	end

KantoHQ_OnTransition:
	setflag FLAG_TEMP_12
	setflag FLAG_TEMP_13
	setflag FLAG_TEMP_14
	setflag FLAG_TEMP_15
	call_if_ge VAR_CROWN_STATE, 2, LightHQ_ShowAll
	call_if_eq VAR_FROST_STATE, 5, CrownHQ_ShowAll
	call_if_eq VAR_FROST_STATE, 6, CrownHQ_ShowAll
	call_if_eq VAR_RING_STATE, 3, RingHQ_ShowFriend
	call_if_eq VAR_RING_STATE, 4, RingHQ_ShowFriend
	call_if_eq VAR_RING_STATE, 4, KantoHQ_AtTheRing
	call_if_eq VAR_RING_STATE, 10, RingHQ_ShowAll
	call_if_eq VAR_RING_STATE, 10, KantoHQ_AtTheRing
	call_if_eq VAR_KANTO_STATE, 7, KantoHQ_AtTheRing
	call_if_eq VAR_BLUE_STATE, 9, KantoHQ_AtTheRing
	call_if_eq VAR_SILVER_STATE, 9, KantoHQ_AtTheRing
	call_if_eq VAR_SILVER_STATE, 7, KantoHQ_AtTheRing
	call_if_eq VAR_BLUE_STATE, 7, KantoHQ_AtTheRing
	call_if_eq VAR_KANTO_STATE, 5, KantoHQ_AtTheRing
	end
KantoHQ_AtTheRing:
	setobjectxyperm 1, 18, 7
	setobjectmovementtype 1, MOVEMENT_TYPE_FACE_RIGHT
	return

KantoHQ_Dialling:
	lockall
	setvar VAR_KANTO_STATE, 1
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement LOCALID_PLAYER
	delay 30
	mugshot MUGSHOT_PROFESSOR
	msgbox KantoHQ_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadeoutbgm 2
	playse SE_CLICK
	delay 24
	playse SE_CLICK
	delay 24
	playse SE_CLICK
	delay 40
	playse SE_CLICK
	delay 30
	playse SE_POKENAV_ON
	playbgm MUS_SEALED_CHAMBER, FALSE @ also: a warp cannot start while the music is only paused
	delay 40
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox KantoHQ_2, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setvar VAR_0x8004, 1
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 16
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	playse SE_M_THUNDERBOLT2
	special PortalFlash
	setvar VAR_0x8004, 21
	setvar VAR_0x8005, 4
	setvar VAR_0x8006, 8
	special RiftOpen
	playse SE_WARP_IN
	delay 50
	applymovement 1, KantoHQ_StepBack
	waitmovement 1
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox KantoHQ_3, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement LOCALID_PLAYER
	delay 20
	playse SE_M_HYPER_BEAM2
	special RiftPull
	playse SE_WARP_OUT
	special RiftSaveHealLocation
	setvar VAR_KANTO_STATE, 2
	fadescreen FADE_TO_WHITE
	delay 30
	setvar VAR_0x8004, MAP_KANTO_SAFFRON
	setvar VAR_0x8005, 36
	setvar VAR_0x8006, 33
	special RiftFall
	releaseall
	end

KantoHQ_Later:
	mugshot MUGSHOT_PROFESSOR
	msgbox KantoHQ_4, MSGBOX_DEFAULT
	release
	end

KantoHQ_StepBack:
	lock_facing_direction
	walk_fast_left
	unlock_facing_direction
	step_end

KantoHQ_Back:
	lockall
	setvar VAR_KANTO_STATE, 6
	special RiftRestoreHealLocation
	setvar VAR_0x8004, 21
	setvar VAR_0x8005, 4
	setvar VAR_0x8006, 8
	special RiftOpen
	delay 60
	playse SE_WARP_OUT
	special RiftClose
	delay 40
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement LOCALID_PLAYER
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox KantoHQ_5, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER
	msgbox KantoHQ_6, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox KantoHQ_7, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox KantoHQ_8, MSGBOX_DEFAULT
	msgbox KantoHQ_9, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox KantoHQ_10, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox KantoHQ_11, MSGBOX_DEFAULT
	msgbox KantoHQ_Coat, MSGBOX_DEFAULT
	hidemugshot
	bufferstring STR_VAR_1, KantoHQ_CoatName
	call Outfit_Received
	closemessage
	setflag FLAG_MISSION_KANTO_DONE
	fadedefaultbgm
	releaseall
	end

KantoHQ_0:
	.string "PROFESSOR: There you are. The ring is\n"
	.string "warm and the half address is typed in.\p"
	.string "We only listen. Nobody goes through.\n"
	.string "Shall we?$"

KantoHQ_1:
	.string "PROFESSOR: Seven. Seven. Zero. Dash.\n"
	.string "Three. And then nothing.\p"
	.string "Do stand back a little.$"

KantoHQ_2:
	.string "PROFESSOR: Somebody is answering.\n"
	.string "It really worked!\p"
	.string "No, wait. TWO are answering. Three!\n"
	.string "All at once!$"

KantoHQ_3:
	.string "PROFESSOR: It opened by itself!\n"
	.string "{PLAYER}, get away from the ring!$"

KantoHQ_4:
	.string "PROFESSOR: Of course. The ring has\n"
	.string "waited for years. It can wait.$"

KantoHQ_5:
	.string "PROFESSOR: {PLAYER}! You have been\n"
	.string "gone for eleven minutes!\p"
	.string "Are you hurt? Where were you?$"

KantoHQ_6:
	.string "A city called SAFFRON. There was a\n"
	.string "tower, and a gang all in black.\p"
	.string "And nobody had ever heard of us.\n"
	.string "They all thought I was the odd one.$"

KantoHQ_7:
	.string "PROFESSOR: Eleven minutes here, and\n"
	.string "you beat a whole crime syndicate?\p"
	.string "And I was only gone to get a rope.$"

KantoHQ_8:
	.string "PROFESSOR: Listen. Half an address\n"
	.string "fits more than one universe. It rings\l"
	.string "at every door that starts like that.\p"
	.string "Three doors answered. SAFFRON was one\n"
	.string "of them. It was not the right one.$"

KantoHQ_9:
	.string "PROFESSOR: That leaves two. I have\n"
	.string "locked the ring until I know how to\l"
	.string "open it without losing you again.$"

KantoHQ_10:
	.string "A man in that tower knew about the\n"
	.string "rifts. Somebody had told him.$"

KantoHQ_11:
	.string "PROFESSOR: …Had he a name?\p"
	.string "No? Then keep that between us two for\n"
	.string "now. I do not like it at all.$"

KantoHQ_Coat:
	.string "PROFESSOR: You are shivering. Here,\n"
	.string "take this coat and the scarf.\p"
	.string "I had them woven for people who fall\n"
	.string "through rifts. You are the first one\l"
	.string "who came back to wear them.$"

KantoHQ_CoatName:
	.string "RIFT RUNNER$"

KantoHQ_12:
	.string "PROFESSOR: Two doors left, and one of\n"
	.string "them may lead to your friend's dad.\p"
	.string "I am working on it. With a longer\n"
	.string "rope this time.$"

@ ---- the second door: a world with four shades
BlueHQ_After:
	mugshot MUGSHOT_PROFESSOR
	msgbox BlueHQ_9, MSGBOX_DEFAULT
	release
	end

BlueHQ_Dial:
	mugshot MUGSHOT_PROFESSOR
	msgbox BlueHQ_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoHQ_Later
	hidemugshot
	closemessage
	lockall
	setvar VAR_BLUE_STATE, 9
	warp MAP_NEBULANE_BASE_HQ, 21, 7
	waitstate
	releaseall
	end

BlueHQ_Dialling:
	lockall
	setvar VAR_BLUE_STATE, 1
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement LOCALID_PLAYER
	delay 30
	mugshot MUGSHOT_PROFESSOR
	msgbox BlueHQ_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadeoutbgm 1
	playse SE_CLICK
	delay 20
	playse SE_CLICK
	delay 30
	playbgm MUS_BLUE_TOWN, FALSE
	delay 90
	playse SE_M_THUNDERBOLT2
	special PortalFlash
	setvar VAR_0x8004, 21
	setvar VAR_0x8005, 4
	setvar VAR_0x8006, 8
	special RiftOpen
	playse SE_WARP_IN
	delay 60
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox BlueHQ_2, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement LOCALID_PLAYER
	playse SE_M_HYPER_BEAM2
	special RiftPull
	playse SE_WARP_OUT
	special RiftSaveHealLocation
	setvar VAR_BLUE_STATE, 2
	fadescreen FADE_TO_WHITE
	delay 30
	setvar VAR_0x8004, MAP_BLUE_TOWN
	setvar VAR_0x8005, 13
	setvar VAR_0x8006, 11
	special RiftFall
	releaseall
	end

BlueHQ_Back:
	lockall
	setvar VAR_BLUE_STATE, 8
	special RiftRestoreHealLocation
	setvar VAR_0x8004, 21
	setvar VAR_0x8005, 4
	setvar VAR_0x8006, 8
	special RiftOpen
	delay 60
	playse SE_WARP_OUT
	special RiftClose
	delay 40
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement LOCALID_PLAYER
	mugshot MUGSHOT_PROFESSOR
	msgbox BlueHQ_3, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox BlueHQ_4, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox BlueHQ_5, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER
	msgbox BlueHQ_6, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox BlueHQ_7, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox BlueHQ_8, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setflag FLAG_MISSION_BLUE_DONE
	fadedefaultbgm
	releaseall
	end

BlueHQ_0:
	.string "PROFESSOR: You came! Listen. Beep,\n"
	.string "beep, beep, beep. All day long.\p"
	.string "I have tied the rope to the ring, the\n"
	.string "desk and a rather heavy scientist.\l"
	.string "Shall we open the second door?$"

BlueHQ_1:
	.string "PROFESSOR: Rope tight? Good. If you\n"
	.string "see a man reading a bad book, wave.$"

BlueHQ_2:
	.string "PROFESSOR: It is pulling again! But the\n"
	.string "rope holds! The rope is…\p"
	.string "…untied. Who unties a rope?!$"

BlueHQ_3:
	.string "PROFESSOR: You are back! And look at\n"
	.string "you. You are… so very colorful.$"

BlueHQ_4:
	.string "I am what?$"

BlueHQ_5:
	.string "PROFESSOR: Never mind. The ring showed\n"
	.string "me the other side the whole time. I\l"
	.string "thought my screen was broken.$"

BlueHQ_6:
	.string "They had four shades for everything.\n"
	.string "They were happy with them, mostly.\p"
	.string "A mother there would not leave before\n"
	.string "her child was safe. We helped her.$"

BlueHQ_7:
	.string "PROFESSOR: And one of them came along.\n"
	.string "It walks through my lab as if somebody\l"
	.string "had cut it out of an old newspaper!$"

BlueHQ_8:
	.string "PROFESSOR: So. That is two doors, and\n"
	.string "neither was the right one. One is left.\p"
	.string "It does not beep. It sounds like rain\n"
	.string "on a lake. Give me time to listen.$"

BlueHQ_9:
	.string "PROFESSOR: One door left. Rain on a\n"
	.string "lake, day and night.\p"
	.string "I bought a thicker rope and an umbrella.$"

@ ---- the third door: a lake village in the rain
SilverHQ_After:
	mugshot MUGSHOT_PROFESSOR
	msgbox SilverHQ_9, MSGBOX_DEFAULT
	release
	end

SilverHQ_Dial:
	mugshot MUGSHOT_PROFESSOR
	msgbox SilverHQ_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoHQ_Later
	hidemugshot
	closemessage
	lockall
	setvar VAR_SILVER_STATE, 9
	warp MAP_NEBULANE_BASE_HQ, 21, 7
	waitstate
	releaseall
	end

SilverHQ_Dialling:
	lockall
	setvar VAR_SILVER_STATE, 1
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement LOCALID_PLAYER
	delay 30
	mugshot MUGSHOT_PROFESSOR
	msgbox SilverHQ_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadeoutbgm 1
	playse SE_CLICK
	delay 20
	playse SE_CLICK
	delay 30
	playbgm MUS_SILVER_RAIN, FALSE
	delay 90
	playse SE_M_THUNDERBOLT2
	special PortalFlash
	setvar VAR_0x8004, 21
	setvar VAR_0x8005, 4
	setvar VAR_0x8006, 8
	special RiftOpen
	playse SE_WARP_IN
	delay 60
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox SilverHQ_2, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement LOCALID_PLAYER
	playse SE_M_HYPER_BEAM2
	special RiftPull
	playse SE_WARP_OUT
	special RiftSaveHealLocation
	setvar VAR_SILVER_STATE, 2
	fadescreen FADE_TO_WHITE
	delay 30
	setvar VAR_0x8004, MAP_SILVER_LAKE
	setvar VAR_0x8005, 19
	setvar VAR_0x8006, 35
	special RiftFall
	releaseall
	end

SilverHQ_Back:
	lockall
	setvar VAR_SILVER_STATE, 8
	special RiftRestoreHealLocation
	setvar VAR_0x8004, 21
	setvar VAR_0x8005, 4
	setvar VAR_0x8006, 8
	special RiftOpen
	delay 60
	playse SE_WARP_OUT
	special RiftClose
	delay 40
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement LOCALID_PLAYER
	mugshot MUGSHOT_PROFESSOR
	msgbox SilverHQ_3, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox SilverHQ_4, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox SilverHQ_5, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox SilverHQ_6, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox SilverHQ_7, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox SilverHQ_8, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setflag FLAG_MISSION_SILVER_DONE
	fadedefaultbgm
	releaseall
	end

SilverHQ_0:
	.string "PROFESSOR: There you are! Listen. Rain\n"
	.string "on a lake. Three buckets are full.\p"
	.string "This rope is as thick as my arm. I tied\n"
	.string "it myself. With a book about knots.\l"
	.string "Shall we?$"

SilverHQ_1:
	.string "PROFESSOR: If the knot holds, just pull\n"
	.string "on the rope when you want to go home.$"

SilverHQ_2:
	.string "PROFESSOR: The knot holds! It holds!\n"
	.string "The umbrella does not! Good luck!$"

SilverHQ_3:
	.string "PROFESSOR: The knot! It held! You are\n"
	.string "soaked, and you are smiling. Tell me!$"

SilverHQ_4:
	.string "He was there. He left the rest for us.\n"
	.string "One, nine, nine, nine.$"

SilverHQ_5:
	.string "PROFESSOR: Seven, seven, zero, dash,\n"
	.string "three, one, nine, nine, nine…\p"
	.string "That is it. That is a WHOLE address.\n"
	.string "I have to sit down.$"

SilverHQ_6:
	.string "PROFESSOR: I had somebody on the line\n"
	.string "the whole time. I hope that is okay.$"

SilverHQ_7:
	.string "{PLAYER}! I heard it! I wrote it on my\n"
	.string "hand. On both hands!\p"
	.string "We know where he is. We really know\n"
	.string "where he is.$"

SilverHQ_8:
	.string "PROFESSOR: The ring is burned through.\n"
	.string "Give me a little time to repair it.\p"
	.string "And then we go and bring him home. All\n"
	.string "of us.$"

SilverHQ_9:
	.string "PROFESSOR: 770-31999. I have written it\n"
	.string "on every wall. Let me fix the ring,\l"
	.string "and then we will dial it.$"

@ ---- the whole address
RingHQ_ShowFriend:
	clearflag FLAG_TEMP_12
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	return
RingHQ_ShowAll:
	clearflag FLAG_TEMP_13
	goto RingHQ_ShowFriend

RingHQ_Wait:
	mugshot MUGSHOT_PROFESSOR
	msgbox RingHQ_0, MSGBOX_DEFAULT
	release
	end

RingHQ_Friend::
	lock
	faceplayer
	goto_if_ge VAR_CROWN_STATE, 16, HomeHQ_Friend
	goto_if_ge VAR_CROWN_STATE, 5, LightHQ_Friend
	call Friend_FaceSet
	msgbox RingHQ_1, MSGBOX_DEFAULT
	hidemugshot
	release
	end

RingHQ_Dial:
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox RingHQ_2, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox RingHQ_3, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoHQ_Later
	hidemugshot
	closemessage
	lockall
	setvar VAR_RING_STATE, 4
	setflag FLAG_MISSION_RING_DONE
	setflag FLAG_MISSION_FATHER_ACTIVE
	warp MAP_NEBULANE_BASE_HQ, 21, 7
	waitstate
	releaseall
	end

RingHQ_Dialling:
	lockall
	setvar VAR_RING_STATE, 3
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	applymovement LOCALID_HQ_FRIEND, RingHQ_FriendComes
	waitmovement 0
	call Friend_FaceSet
	msgbox RingHQ_4, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox RingHQ_5, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadeoutbgm 1
	playse SE_CLICK
	delay 24
	playse SE_CLICK
	delay 24
	playse SE_CLICK
	delay 36
	playse SE_CLICK
	delay 60
	playse SE_NOTE_C
	delay 20
	playse SE_NOTE_G
	delay 20
	playse SE_NOTE_E
	delay 20
	playse SE_NOTE_C_HIGH
	delay 40
	special PortalFlash
	setvar VAR_0x8004, 21
	setvar VAR_0x8005, 4
	setvar VAR_0x8006, 8
	special RiftOpen
	playse SE_WARP_IN
	playbgm MUS_MIRROR, FALSE
	delay 90
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox RingHQ_6, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox RingHQ_7, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_HQ_FRIEND, RingHQ_FriendGoes
	waitmovement 0
	playse SE_WARP_OUT
	delay 30
	mugshot MUGSHOT_PROFESSOR
	msgbox RingHQ_8, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_PLAYER, RingHQ_PlayerGoes
	waitmovement 0
	playse SE_WARP_OUT
	setvar VAR_RING_STATE, 5
	fadescreen FADE_TO_WHITE
	delay 30
	warpsilent MAP_MIRROR_PLAIN, 20, 88
	waitstate
	releaseall
	end
RingHQ_FriendComes:
	walk_left
	walk_up
	walk_in_place_faster_up
	step_end
RingHQ_FriendGoes:
	walk_fast_up
	set_invisible
	step_end
RingHQ_PlayerGoes:
	walk_up
	step_end

RingHQ_Again:
	mugshot MUGSHOT_PROFESSOR
	msgbox RingHQ_9, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, KantoHQ_Later
	hidemugshot
	closemessage
	lockall
	playse SE_WARP_OUT
	fadescreen FADE_TO_WHITE
	delay 20
	goto_if_ge VAR_RING_STATE, 8, RingHQ_ToStation
	warpsilent MAP_MIRROR_PLAIN, 20, 88
	waitstate
	releaseall
	end
RingHQ_ToStation:
	warpsilent MAP_MIRROR_STATION, 31, 19
	waitstate
	releaseall
	end

RingHQ_After:
	mugshot MUGSHOT_PROFESSOR
	msgbox RingHQ_10, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RingHQ_Bye
	hidemugshot
	closemessage
	lockall
	playse SE_WARP_OUT
	fadescreen FADE_TO_WHITE
	delay 20
	goto RingHQ_ToStation
RingHQ_Bye:
	msgbox RingHQ_11, MSGBOX_DEFAULT
	release
	end

RingHQ_Back:
	lockall
	setvar VAR_RING_STATE, 11
	applymovement LOCALID_PLAYER, Common_Movement_FaceDown
	waitmovement 0
	setvar VAR_0x8004, 21
	setvar VAR_0x8005, 4
	setvar VAR_0x8006, 8
	special RiftOpen
	delay 50
	playse SE_WARP_OUT
	special RiftClose
	delay 50
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox RingHQ_12, MSGBOX_DEFAULT
	hidemugshot
	msgbox RingHQ_13, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_HAPPY
	msgbox RingHQ_14, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playmoncry SPECIES_STOUTLAND, CRY_MODE_NORMAL
	applymovement LOCALID_HQ_DOG, RingHQ_DogHops
	waitmovement 0
	waitmoncry
	msgbox RingHQ_15, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox RingHQ_16, MSGBOX_DEFAULT
	hidemugshot
	msgbox RingHQ_17, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox RingHQ_18, MSGBOX_DEFAULT
	msgbox RingHQ_19, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadescreen FADE_TO_BLACK
	setflag FLAG_TEMP_12
	setflag FLAG_TEMP_13
	removeobject LOCALID_HQ_FRIEND
	removeobject LOCALID_HQ_DAD
	removeobject LOCALID_HQ_DOG
	playse SE_EXIT
	delay 40
	fadescreen FADE_FROM_BLACK
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_HAPPY
	msgbox RingHQ_20, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadedefaultbgm
	releaseall
	end
RingHQ_DogHops:
	jump_in_place_left
	jump_in_place_left
	step_end

RingHQ_0:
	.string "PROFESSOR: The smith in EMBERLINE is\n"
	.string "our best hope. And our only one.$"

RingHQ_1:
	.string "I could not sleep. I could not eat.\p"
	.string "Okay. I could eat. But I did not enjoy\n"
	.string "it! Show him the band, quick!$"

RingHQ_2:
	.string "PROFESSOR: Is that…? May I hold it? It\n"
	.string "HUMS! Hear that? All by itself!\p"
	.string "And a second one? How odd. You keep\n"
	.string "that. I would only sit on it.$"

RingHQ_3:
	.string "PROFESSOR: It fits like a hat. The\n"
	.string "ring is ready. The address is ready.\p"
	.string "Somebody insisted on coming along. I\n"
	.string "did not even try to say no.\l"
	.string "Shall we dial?$"

RingHQ_4:
	.string "Seven, seven, zero. Three, one, nine,\n"
	.string "nine, nine.\p"
	.string "I said it in my sleep, all week. May I\n"
	.string "press the last one?$"

RingHQ_5:
	.string "PROFESSOR: That one was always yours.$"

RingHQ_6:
	.string "PROFESSOR: Look at that. It does not\n"
	.string "shake. It does not roar.\p"
	.string "For once it is not a hole. It is just…\n"
	.string "a door.$"

RingHQ_7:
	.string "{PLAYER}. Race you.$"

RingHQ_8:
	.string "PROFESSOR: Go, go! I hold the door!\p"
	.string "…And take care of each other.$"

RingHQ_9:
	.string "PROFESSOR: The door is still open, and\n"
	.string "your friend is waiting on the other\l"
	.string "side. Step through?$"

RingHQ_10:
	.string "PROFESSOR: We leave the door to the\n"
	.string "mirror world open now. It is a good\l"
	.string "place to think. Step through?$"

RingHQ_11:
	.string "PROFESSOR: Did you visit them yet, in\n"
	.string "EVERMERE? I hear there is always cake.$"

RingHQ_12:
	.string "PROFESSOR: …You are late for work.$"

RingHQ_13:
	.string "DAD: The traffic was terrible.$"

RingHQ_14:
	.string "PROFESSOR: Ha! Ha ha! Oh, come here,\n"
	.string "you old map!$"

RingHQ_15:
	.string "DAD: These are my notebooks. Every\n"
	.string "anchor, every road, every door I know.\p"
	.string "I kept them so that nobody else would\n"
	.string "find them. Now they should be with\l"
	.string "somebody who closes doors properly.$"

RingHQ_16:
	.string "PROFESSOR: Then we can protect the\n"
	.string "rest of them. All of them. Thank you.\p"
	.string "And the voice that called you… I will\n"
	.string "look into that. Not today.$"

RingHQ_17:
	.string "DAD: No. Not today.$"

RingHQ_18:
	.string "Today we go HOME! All of us! Dad, you\n"
	.string "smell like soup!$"

RingHQ_19:
	.string "{PLAYER}! Come to our house in\n"
	.string "EVERMERE, okay? There will be cake.\p"
	.string "And do not tell Mom! I want to see her\n"
	.string "face!$"

RingHQ_20:
	.string "PROFESSOR: You know, I have opened a\n"
	.string "great many doors in my life.\p"
	.string "I think that was the best one.$"

CrownHQ_ShowAll:
	call RingHQ_ShowAll
	setobjectxyperm 1, 14, 7
	setobjectxyperm LOCALID_HQ_DAD, 15, 7
	setobjectxyperm LOCALID_HQ_FRIEND, 12, 7
	setobjectxyperm LOCALID_HQ_DOG, 16, 7
	setobjectmovementtype 1, MOVEMENT_TYPE_FACE_LEFT
	setobjectmovementtype LOCALID_HQ_DAD, MOVEMENT_TYPE_FACE_LEFT
	setobjectmovementtype LOCALID_HQ_FRIEND, MOVEMENT_TYPE_FACE_RIGHT
	return

@ He calls you over from wherever you came in
CrownHQ_Call:
	lockall
	delay 16
	mugshot MUGSHOT_PROFESSOR
	msgbox CrownHQ_0, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setvar VAR_FROST_STATE, 6
	fadescreen FADE_TO_BLACK
	warpsilent MAP_NEBULANE_BASE_HQ, 13, 7
	waitstate
	releaseall
	end

CrownHQ_Scene:
	lockall
	hidefollower
	setvar VAR_FROST_STATE, 7
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	waitmovement 0
	delay 20
	msgbox CrownHQ_1, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox CrownHQ_2, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox CrownHQ_3, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadeoutbgm 1
	playse SE_PC_OFF
	setvar VAR_0x8004, 0
	special SetWallScreen
	special PortalFlash
	playse SE_M_THUNDER_WAVE
	playbgm MUS_SEALED_CHAMBER, FALSE
	delay 20
	applymovement LOCALID_PLAYER, CrownHQ_LookUp
	applymovement 1, CrownHQ_LookUp
	applymovement LOCALID_HQ_DAD, CrownHQ_LookUp
	applymovement LOCALID_HQ_FRIEND, CrownHQ_LookUp
	applymovement 2, CrownHQ_LookUp
	applymovement 3, CrownHQ_LookUp
	waitmovement 0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, CrownHQ_CameraUp
	waitmovement LOCALID_CAMERA
	delay 50
	setvar VAR_0x8004, 1
	special SetWallScreen
	playse SE_M_ICY_WIND
	delay 100
	msgbox CrownHQ_4, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox CrownHQ_5, MSGBOX_DEFAULT
	hidemugshot
	msgbox CrownHQ_6, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox CrownHQ_7, MSGBOX_DEFAULT
	hidemugshot
	msgbox CrownHQ_8, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_ANGRY
	msgbox CrownHQ_9, MSGBOX_DEFAULT
	hidemugshot
	msgbox CrownHQ_10, MSGBOX_DEFAULT
	closemessage
	setvar VAR_0x8004, 2
	special SetWallScreen
	playse SE_M_THUNDER_WAVE
	delay 60
	setvar VAR_0x8004, 3
	special SetWallScreen
	playse SE_PC_OFF
	delay 50
	applymovement LOCALID_CAMERA, CrownHQ_CameraDown
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	applymovement 1, Common_Movement_FaceLeft
	applymovement LOCALID_HQ_DAD, Common_Movement_FaceLeft
	applymovement LOCALID_HQ_FRIEND, Common_Movement_FaceRight
	waitmovement 0
	msgbox CrownHQ_11, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox CrownHQ_12, MSGBOX_DEFAULT
	msgbox CrownHQ_13, MSGBOX_DEFAULT
	hidemugshot
	msgbox CrownHQ_14, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox CrownHQ_15, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox CrownHQ_16, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox CrownHQ_17, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setflag FLAG_MISSION_CROWN_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 30
	playse SE_PIN
	fadedefaultbgm
	releaseall
	end
CrownHQ_LookUp:
	face_up
	step_end
CrownHQ_CameraUp:
	walk_up
	walk_up
	step_end
CrownHQ_CameraDown:
	walk_down
	walk_down
	step_end

CrownHQ_0:
	.string "{PLAYER}! Good. Up here, quick. We are\n"
	.string "all looking at the same thing.$"

CrownHQ_1:
	.string "DAD: Seven stations out of step, all at\n"
	.string "the same minute. That is no storm.\p"
	.string "DAD: Somebody knocked. On every door at\n"
	.string "once, to see which one is loose.$"

CrownHQ_2:
	.string "I know this work. There was one man who\n"
	.string "calculated like that. The best I ever\l"
	.string "met.\p"
	.string "He built the first gate with me. Then\n"
	.string "he wanted one without a lock.$"

CrownHQ_3:
	.string "And the voice under the ice was HIM?\n"
	.string "Then where is he n…$"

CrownHQ_4:
	.string "???: Good evening. Do not get up.$"

CrownHQ_5:
	.string "…The hat. The eyes. I know him! He was\n"
	.string "in my dream!$"

CrownHQ_6:
	.string "???: Do you know what a gate really is,\n"
	.string "child? A limit. A machine that decides\l"
	.string "where you may go.\p"
	.string "???: I took orders for years. From\n"
	.string "people who were afraid of what lies\l"
	.string "behind their little garden fence.$"

CrownHQ_7:
	.string "The limits are there because worlds\n"
	.string "have to SURVIVE the crossing! You\l"
	.string "cannot simply kick them open!$"

CrownHQ_8:
	.string "???: Then I will take a way that needs\n"
	.string "no machine. One with four legs.\p"
	.string "???: It is still growing, is it not?\n"
	.string "I am patient. I have been patient for\l"
	.string "a very long time.$"

CrownHQ_9:
	.string "You will not touch it!$"

CrownHQ_10:
	.string "???: No. It will come to me by itself.\n"
	.string "They always follow the light.$"

CrownHQ_11:
	.string "DAD: He is gone. I had two of three\n"
	.string "numbers. Four more seconds, and I would\l"
	.string "have known where he sits!$"

CrownHQ_12:
	.string "He knows that. He always could count.$"

CrownHQ_13:
	.string "Listen, {PLAYER}. He cannot come in as\n"
	.string "long as every gate is locked. So we\l"
	.string "lock them. Tonight. All of them.$"

CrownHQ_14:
	.string "DAD: I know where they are. It is my\n"
	.string "handwriting on half of the doors.$"

CrownHQ_15:
	.string "And you do what you set out to do. One\n"
	.string "badge is missing. Be strong when it\l"
	.string "counts, both of you.\p"
	.string "The heat is coming back to NORTHVEIL.\n"
	.string "The ice on the west bridge has gone.\l"
	.string "Behind it, SUMMIT ROAD goes up to\l"
	.string "CROWNREACH.$"

CrownHQ_16:
	.string "Then I will see you up there! And\n"
	.string "{PLAYER}? No going easy on me.$"

CrownHQ_17:
	.string "Never.$"

LightHQ_ShowAll:
	call RingHQ_ShowAll
	setobjectxyperm 1, 19, 8
	setobjectmovementtype 1, MOVEMENT_TYPE_FACE_RIGHT
	setobjectxyperm LOCALID_HQ_DAD, 23, 8
	setobjectmovementtype LOCALID_HQ_DAD, MOVEMENT_TYPE_FACE_LEFT
	setobjectxyperm LOCALID_HQ_FRIEND, 22, 9
	setobjectmovementtype LOCALID_HQ_FRIEND, MOVEMENT_TYPE_FACE_LEFT
	setobjectxyperm LOCALID_HQ_DOG, 24, 7
	return

LightHQ_NoCall:                       @ came before the phone rang
	setflag FLAG_CALL_CROWN
	setflag FLAG_MISSION_LIGHT_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 32
	goto LightHQ_Call

LightHQ_Call:
	lockall
	delay 16
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_HAPPY
	msgbox LightHQ_0, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setvar VAR_CROWN_STATE, 4
	fadescreen FADE_TO_BLACK
	warpsilent MAP_NEBULANE_BASE_HQ, 21, 9
	waitstate
	releaseall
	end

LightHQ_Scene:
	lockall
	hidefollower
	applymovement LOCALID_PLAYER, Common_Movement_FaceLeft
	waitmovement 0
	delay 20
	mugshot MUGSHOT_PROFESSOR
	msgbox LightHQ_1, MSGBOX_DEFAULT
	hidemugshot
	msgbox LightHQ_2, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox LightHQ_3, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox LightHQ_4, MSGBOX_DEFAULT
	callnative Luminex_Find
	call_if_eq VAR_RESULT, 0, LightHQ_FromLab
	hidemugshot
	closemessage
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, CrownHQ_CameraUp
	waitmovement LOCALID_CAMERA
	delay 10
	callnative Luminex_Find
	playse SE_BALL_OPEN
	call_if_le VAR_RESULT, 1, LightHQ_Grow
	call_if_eq VAR_RESULT, 2, LightHQ_ShowLuminex
	delay 30
	mugshot MUGSHOT_PROFESSOR
	msgbox LightHQ_7, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playmoncry SPECIES_LUMINEX, CRY_MODE_NORMAL
	applymovement LOCALID_HQ_LUMINEX, LightHQ_Hop
	waitmovement 0
	waitmoncry
	delay 20
	fadeoutbgm 1
	delay 30
	msgbox LightHQ_8, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_PC_OFF
	special PortalFlash
	setvar VAR_0x8004, 21
	setvar VAR_0x8005, 4
	setvar VAR_0x8006, 8
	special RiftOpen
	playse SE_WARP_IN
	playbgm MUS_SEALED_CHAMBER, FALSE
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	applymovement 1, Common_Movement_ExclamationMark
	applymovement LOCALID_HQ_DAD, Common_Movement_ExclamationMark
	applymovement LOCALID_HQ_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	delay 40
	msgbox LightHQ_9, MSGBOX_DEFAULT
	closemessage
	setvar VAR_0x8004, LOCALID_HQ_LUMINEX
	special Luminex_FieldOn
	playse SE_M_CHARGE
	delay 50
	playmoncry SPECIES_LUMINEX, CRY_MODE_ENCOUNTER
	waitmoncry
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox LightHQ_10, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_HQ_LUMINEX, LightHQ_Pulled
	delay 40
	applymovement LOCALID_PLAYER, LightHQ_Run
	waitmovement 0
	special RemoveCameraObject
	playse SE_WARP_OUT
	special PortalFlash
	special Luminex_FieldOff
	setflag FLAG_TEMP_15
	removeobject LOCALID_HQ_LUMINEX
	delay 10
	special RiftClose
	playse SE_PC_OFF
	delay 90
	mugshot MUGSHOT_PLAYER, MUGSHOT_SAD
	msgbox LightHQ_11, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	delay 50
	callnative Luminex_Take
	setvar VAR_CROWN_STATE, 5
	setflag FLAG_MISSION_LIGHT_DONE
	setflag FLAG_MISSION_DARK_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 33
	copyvar VAR_0x8007, VAR_RESULT
	applymovement 1, LightHQ_ProfUp
	waitmovement 0
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox LightHQ_12, MSGBOX_DEFAULT
	hidemugshot
	msgbox LightHQ_13, MSGBOX_DEFAULT
	call Friend_FaceSad
	msgbox LightHQ_14, MSGBOX_DEFAULT
	hidemugshot
	msgbox LightHQ_15, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox LightHQ_16, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
	msgbox LightHQ_17, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox LightHQ_18, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	call_if_eq VAR_0x8007, 0, LightHQ_Dog
	playse SE_CLICK
	delay 24
	playse SE_CLICK
	delay 24
	playse SE_NOTE_C
	delay 20
	playse SE_NOTE_G
	delay 20
	special PortalFlash
	setvar VAR_0x8004, 21
	setvar VAR_0x8005, 4
	setvar VAR_0x8006, 8
	special RiftOpen
	playse SE_WARP_IN
	delay 60
	msgbox LightHQ_19, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	mugshot MUGSHOT_PROFESSOR
	msgbox LightHQ_20, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadedefaultbgm
	releaseall
	end
LightHQ_FromLab:
	msgbox LightHQ_5, MSGBOX_DEFAULT
	return
LightHQ_ShowLuminex:
	clearflag FLAG_TEMP_15
	addobject LOCALID_HQ_LUMINEX
	return
LightHQ_Grow:
	clearflag FLAG_TEMP_14
	addobject LOCALID_HQ_NEXSPARK
	delay 40
	playmoncry SPECIES_NEXSPARK, CRY_MODE_NORMAL
	applymovement LOCALID_HQ_NEXSPARK, LightHQ_Hop
	waitmovement 0
	waitmoncry
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_SURPRISED
	msgbox LightHQ_6, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playse SE_M_CHARGE
	fadescreen FADE_TO_WHITE
	setflag FLAG_TEMP_14
	removeobject LOCALID_HQ_NEXSPARK
	clearflag FLAG_TEMP_15
	addobject LOCALID_HQ_LUMINEX
	delay 20
	fadescreen FADE_FROM_WHITE
	playfanfare MUS_EVOLVED
	message LightHQ_6b
	waitmessage
	waitfanfare
	closemessage
	setvar VAR_RESULT, 9
	return
LightHQ_Dog:
	msgbox LightHQ_21, MSGBOX_DEFAULT
	givemon SPECIES_STOUTLAND, 56
	msgbox LightHQ_22, MSGBOX_DEFAULT
	closemessage
	return
LightHQ_Hop:
	jump_in_place_down
	jump_in_place_down
	step_end
LightHQ_Pulled:
	lock_facing_direction
	delay_16
	walk_slow_up
	walk_slow_up
	walk_slow_up
	unlock_facing_direction
	step_end
LightHQ_Run:
	walk_fast_up
	walk_fast_up
	walk_in_place_fast_up
	walk_in_place_fast_up
	step_end
LightHQ_ProfUp:
	walk_right
	face_up
	step_end

LightHQ_Ring:
	msgbox LightHQ_23, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, LightHQ_RingNo
	closemessage
	playse SE_WARP_OUT
	fadescreen FADE_TO_WHITE
	warpsilent MAP_CORRUPTED_WORLD, 14, 61
	waitstate
	releaseall
	end
LightHQ_RingNo:
	closemessage
	applymovement LOCALID_PLAYER, LightHQ_StepDown
	waitmovement 0
	releaseall
	end
LightHQ_StepDown:
	walk_down
	step_end

LightHQ_Professor:
	mugshot MUGSHOT_PROFESSOR
	msgbox LightHQ_20, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	release
	end

LightHQ_Friend:
	call Friend_FaceSet
	msgbox LightHQ_24, MSGBOX_DEFAULT
	hidemugshot
	release
	end

LightHQ_Dad::
	lock
	faceplayer
	goto_if_ge VAR_CROWN_STATE, 16, HomeHQ_Dad
	goto_if_ge VAR_CROWN_STATE, 7, LightHQ_DadKey
	msgbox LightHQ_25, MSGBOX_DEFAULT
	release
	end
LightHQ_DadKey:
	msgbox LightHQ_26, MSGBOX_DEFAULT
	release
	end

LightHQ_0:
	.string "There is our champion! Almost. Come up\n"
	.string "to the ring, everybody is here.$"

LightHQ_1:
	.string "Twenty-two gates, {PLAYER}. Every single\n"
	.string "one is locked. Nobody comes in, and\l"
	.string "nobody goes out.$"

LightHQ_2:
	.string "DAD: I turned the last key myself. If a\n"
	.string "door is on our list, it is shut.$"

LightHQ_3:
	.string "See? He can stand in front of his\n"
	.string "screen and shout. We are safe!$"

LightHQ_4:
	.string "There is only one thing left. That\n"
	.string "little star of yours gets brighter\l"
	.string "every day. I would like to have a look.\p"
	.string "Not to measure it. To know how we can\n"
	.string "look after it. Would you let it out for\l"
	.string "a moment?$"

LightHQ_5:
	.string "Ah, wait. The NEXSPARK from the rift is\n"
	.string "still here with me, of course! It has\l"
	.string "been waiting for you all this time.$"

LightHQ_6:
	.string "Oh! It is trembling. {PLAYER}, step back\n"
	.string "a little. I think… I think it is time!$"

LightHQ_6b:
	.string "NEXSPARK has grown into LUMINEX!$"

LightHQ_7:
	.string "Look at that. LUMINEX. The light that\n"
	.string "knows the way.\p"
	.string "You know, it could live anywhere. In\n"
	.string "any world. And it walks behind you.$"

LightHQ_8:
	.string "NEXUS: GATE OPEN.\n"
	.string "NEXUS: NOT ON ANY LIST.$"

LightHQ_9:
	.string "???: Every gate on your list. Very\n"
	.string "tidy. This one is not on your list.\p"
	.string "???: Do not be afraid, little light. I\n"
	.string "have built you a very big window.$"

LightHQ_10:
	.string "No! LUMINEX! Get away from it!$"

LightHQ_11:
	.string "LUMINEX…$"

LightHQ_12:
	.string "It went past every lock. As if they\n"
	.string "were not there. I… I cannot open it\l"
	.string "again from here.$"

LightHQ_13:
	.string "DAD: Wait. Wait. There is a trail. Very\n"
	.string "thin. It does not go through any gate.\p"
	.string "DAD: It goes through the old corridor.\n"
	.string "The one we gave up. The CORRUPTED\l"
	.string "WORLD.$"

LightHQ_14:
	.string "You said nobody could walk there. You\n"
	.string "said it falls apart when you look at\l"
	.string "it.$"

LightHQ_15:
	.string "DAD: I said it is dangerous. I walked\n"
	.string "there once. It was not so dangerous\l"
	.string "that I am not standing here.$"

LightHQ_16:
	.string "{PLAYER}. I cannot ask this of you. The\n"
	.string "LEAGUE is waiting. You have earned\l"
	.string "every single step up to it.$"

LightHQ_17:
	.string "The LEAGUE can wait. LUMINEX cannot.$"

LightHQ_18:
	.string "I knew you would say that. Go. I stay\n"
	.string "here with DAD, and we hold this door\l"
	.string "open. With our feet, if we have to!$"

LightHQ_19:
	.string "DAD: There. It is not pretty, but it\n"
	.string "holds. Let us see to your team first.$"

LightHQ_20:
	.string "Save before you go in, and take what\n"
	.string "you need. The ring stays open. You can\l"
	.string "come back whenever you like.\p"
	.string "And {PLAYER}? Bring it home.$"

LightHQ_21:
	.string "DAD: You have nobody with you? Then\n"
	.string "take this one. He is a good boy, and he\l"
	.string "hates it when somebody is in trouble.$"

LightHQ_22:
	.string "STOUTLAND joined your team!$"

LightHQ_23:
	.string "The ring roars like a storm behind a\n"
	.string "door. Step into the CORRUPTED WORLD?$"

LightHQ_24:
	.string "We are holding it! My arm fell asleep,\n"
	.string "but we are holding it!$"

LightHQ_25:
	.string "DAD: Follow the light bridges. Blue or\n"
	.string "pink, never both. And do not look down.\l"
	.string "There is no down.$"

LightHQ_26:
	.string "DAD: Did the key fit? It has to. I\n"
	.string "measured it with my heart in my mouth.$"

KeyHQ_Scene:
	lockall
	delay 30
	applymovement LOCALID_HQ_DAD, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox KeyHQ_0, MSGBOX_DEFAULT
	closemessage
	delay 16
	playfanfare MUS_OBTAIN_ITEM
	message KeyHQ_1
	waitmessage
	waitfanfare
	msgbox KeyHQ_2, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR
	msgbox KeyHQ_3, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox KeyHQ_4, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setvar VAR_CROWN_STATE, 8
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	releaseall
	end

KeyHQ_0:
	.string "DAD: There you are! Do not touch it, it\n"
	.string "is still hot.$"

KeyHQ_1:
	.string "{PLAYER} received the FALSE SIGNATURE!$"

KeyHQ_2:
	.string "DAD: He always crossed the last letter\n"
	.string "twice. Vain, that man. The gate will\l"
	.string "think you are him.$"

KeyHQ_3:
	.string "Behind it is a world that is on none of\n"
	.string "our maps. I do not know what you will\l"
	.string "find. Turn back if it gets too much.$"

KeyHQ_4:
	.string "It will not get too much. I know\n"
	.string "{PLAYER}. Go get LUMINEX!$"

HomeHQ_Scene:
	lockall
	delay 40
	msgbox HomeHQ_0, MSGBOX_DEFAULT
	call Friend_FaceHappy
	msgbox HomeHQ_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	playmoncry SPECIES_OMNEXION, CRY_MODE_NORMAL
	waitmoncry
	mugshot MUGSHOT_PROFESSOR
	msgbox HomeHQ_2, MSGBOX_DEFAULT
	hidemugshot
	mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
	msgbox HomeHQ_3, MSGBOX_DEFAULT
	hidemugshot
	call Friend_FaceSet
	msgbox HomeHQ_4, MSGBOX_DEFAULT
	mugshot MUGSHOT_PROFESSOR, MUGSHOT_HAPPY
	msgbox HomeHQ_5, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	setvar VAR_CROWN_STATE, 17
	setflag FLAG_MISSION_HOME_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 34
	releaseall
	end
HomeHQ_Professor:
	mugshot MUGSHOT_PROFESSOR
	msgbox HomeHQ_6, MSGBOX_DEFAULT
	release
	end
HomeHQ_Friend:
	call Friend_FaceHappy
	msgbox HomeHQ_7, MSGBOX_DEFAULT
	release
	end
HomeHQ_Dad:
	msgbox HomeHQ_8, MSGBOX_DEFAULT
	release
	end

HomeHQ_0:
	.string "DAD: Green. Every lamp on this wall is\n"
	.string "green. I have never seen that before.$"

HomeHQ_1:
	.string "{PLAYER}! You are back! And that…\n"
	.string "Is that really your little star?$"

HomeHQ_2:
	.string "OMNEXION. I have only ever read about\n"
	.string "it. In a footnote.\p"
	.string "He thought freedom means that every\n"
	.string "door is open. But it is this: you may\l"
	.string "choose which ones you leave shut.\p"
	.string "It is not a tool, {PLAYER}. It goes\n"
	.string "where it wants to go.$"

HomeHQ_3:
	.string "It wants to go with me. I asked.$"

HomeHQ_4:
	.string "Good. Then ask it if it is ready for\n"
	.string "the LEAGUE! I have eight badges, too.\l"
	.string "Do not think I will go easy on you!$"

HomeHQ_5:
	.string "The LEAGUE can wait one more evening.\n"
	.string "Your MOM has called four times.\p"
	.string "I told her you were “out for a walk”. I\n"
	.string "do not think she believed me. Go home,\l"
	.string "{PLAYER}.$"

HomeHQ_6:
	.string "SEVRIN sits in the archive and draws\n"
	.string "star maps. Two moons. We have eleven\l"
	.string "worlds to try. We knock first.$"

HomeHQ_7:
	.string "I am training for the LEAGUE. Do not\n"
	.string "look! It is a secret plan.$"

HomeHQ_8:
	.string "DAD: I made him a sandwich. SEVRIN. He\n"
	.string "did not say anything. But he ate it.$"

