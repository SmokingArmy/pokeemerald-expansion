Emberline_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Emberline_OnTransition
	.byte 0

Emberline_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	setflag FLAG_VISITED_LAVARIDGE_TOWN
	setflag FLAG_TEMP_12
	call_if_le VAR_MOUNTAIN_STATE, 2, Emberline_FriendHere
	call_if_ge VAR_MOUNTAIN_STATE, 3, Emberline_GateOpen
	end

Emberline_GateOpen:
	setobjectxyperm LOCALID_EMBER_CUTTER, 56, 9
	setobjectmovementtype LOCALID_EMBER_CUTTER, MOVEMENT_TYPE_FACE_LEFT
	return

Emberline_FriendHere:
	clearflag FLAG_TEMP_12
	return

Emberline_Friend::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 2, Emberline_FriendAfter
	call Friend_FaceHappy
	msgbox Emberline_Friend_1, MSGBOX_DEFAULT
	hidemugshot
	msgbox Emberline_Friend_2, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	call Friend_FaceSet
	msgbox Emberline_Friend_3, MSGBOX_DEFAULT
	hidemugshot
	setvar VAR_MOUNTAIN_STATE, 2
	release
	end
Emberline_FriendAfter:
	call Friend_Face
	msgbox Emberline_Friend_3, MSGBOX_DEFAULT
	hidemugshot
	release
	end

Emberline_Cook::
	lock
	faceplayer
	goto_if_set FLAG_MISSION_NOODLE_DONE, Emberline_CookOrder
	goto_if_set FLAG_MISSION_NOODLE_ACTIVE, Emberline_CookAgain
	goto Emberline_CookQuest
Emberline_CookOrder:
	msgbox Emberline_Cook_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Emberline_CookNo
	checkmoney 300
	goto_if_eq VAR_RESULT, FALSE, Emberline_CookPoor
	removemoney 300
	playse SE_SHOP
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox Emberline_Cook_Done, MSGBOX_DEFAULT
	release
	end
Emberline_CookNo:
	msgbox Emberline_Cook_No, MSGBOX_DEFAULT
	release
	end
Emberline_CookPoor:
	msgbox Emberline_Cook_Poor, MSGBOX_DEFAULT
	release
	end

Emberline_SLUGMA::
	lock
	faceplayer
	playmoncry SPECIES_SLUGMA, CRY_MODE_NORMAL
	msgbox Emberline_SLUGMA_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_SLUGMA_Text:
	.string "SLUGMA leaves a warm little trail.$"

Emberline_MAGBY::
	lock
	faceplayer
	playmoncry SPECIES_MAGBY, CRY_MODE_NORMAL
	msgbox Emberline_MAGBY_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_MAGBY_Text:
	.string "MAGBY puffs a smoke ring and claps.$"

Emberline_GROWLITHE::
	lock
	faceplayer
	playmoncry SPECIES_GROWLITHE, CRY_MODE_NORMAL
	msgbox Emberline_GROWLITHE_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_GROWLITHE_Text:
	.string "GROWLITHE wags so hard it nearly\nfalls over.$"

Emberline_TORKOAL::
	lock
	faceplayer
	playmoncry SPECIES_TORKOAL, CRY_MODE_NORMAL
	msgbox Emberline_TORKOAL_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_TORKOAL_Text:
	.string "TORKOAL is asleep. Steam comes out\nof its shell with every breath.$"

Emberline_MAGCARGO::
	lock
	faceplayer
	playmoncry SPECIES_MAGCARGO, CRY_MODE_NORMAL
	msgbox Emberline_MAGCARGO_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_MAGCARGO_Text:
	.string "MAGCARGO is having a bath.\nIn lava.$"

Emberline_NUMEL::
	lock
	faceplayer
	playmoncry SPECIES_NUMEL, CRY_MODE_NORMAL
	msgbox Emberline_NUMEL_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_NUMEL_Text:
	.string "NUMEL stepped on your foot and has\nnot noticed yet.$"

Emberline_ROLYCOLY::
	lock
	faceplayer
	playmoncry SPECIES_ROLYCOLY, CRY_MODE_NORMAL
	msgbox Emberline_ROLYCOLY_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_ROLYCOLY_Text:
	.string "ROLYCOLY thinks it is a train.$"

Emberline_VULPIX::
	lock
	faceplayer
	playmoncry SPECIES_VULPIX, CRY_MODE_NORMAL
	msgbox Emberline_VULPIX_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_VULPIX_Text:
	.string "VULPIX is staring at the noodles.$"

Emberline_PONYTA::
	lock
	faceplayer
	playmoncry SPECIES_PONYTA, CRY_MODE_NORMAL
	msgbox Emberline_PONYTA_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_PONYTA_Text:
	.string "PONYTA races up and down the street.\nNobody is racing it.$"

Emberline_CAMERUPT::
	lock
	faceplayer
	playmoncry SPECIES_CAMERUPT, CRY_MODE_NORMAL
	msgbox Emberline_CAMERUPT_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_CAMERUPT_Text:
	.string "CAMERUPT keeps the chimneys company.$"

Emberline_CHARMANDER::
	lock
	faceplayer
	playmoncry SPECIES_CHARMANDER, CRY_MODE_NORMAL
	msgbox Emberline_CHARMANDER_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_CHARMANDER_Text:
	.string "CHARMANDER compares its tail with\nthe street lamp. The tail wins.$"

Emberline_LITWICK::
	lock
	faceplayer
	playmoncry SPECIES_LITWICK, CRY_MODE_NORMAL
	msgbox Emberline_LITWICK_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_LITWICK_Text:
	.string "LITWICK pretends to be a lamp.$"

Emberline_HOUNDOUR::
	lock
	faceplayer
	playmoncry SPECIES_HOUNDOUR, CRY_MODE_NORMAL
	msgbox Emberline_HOUNDOUR_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_HOUNDOUR_Text:
	.string "HOUNDOUR guards the rails.$"

Emberline_FLETCHINDER::
	lock
	faceplayer
	playmoncry SPECIES_FLETCHINDER, CRY_MODE_NORMAL
	msgbox Emberline_FLETCHINDER_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Emberline_FLETCHINDER_Text:
	.string "FLETCHINDER warms its wings by the\nlava.$"

Emberline_Friend_1:
	.string "HA! I win! I have been here for two\n"
	.string "whole bowls already!\p"
	.string "You are paying, {PLAYER}. A bet is\n"
	.string "a bet.$"

Emberline_Friend_2:
	.string "You and your friend eat a bowl of\n"
	.string "fire noodles. Then you eat the ice.$"

Emberline_Friend_3:
	.string "I asked the crew about that night.\p"
	.string "The relay was not broken. Somebody\n"
	.string "took it out. Clean, with tools.\p"
	.string "And Dad's map has a mark right under\n"
	.string "this town. I am going to find out\l"
	.string "where it leads.$"

Emberline_Cook_Ask:
	.string "FIRE NOODLES! One bowl is ¥300 and\n"
	.string "puts anybody back on their feet.\p"
	.string "A bowl for you and your POKéMON?$"

Emberline_Cook_Done:
	.string "Red ears? Good. That means it\n"
	.string "worked!$"

Emberline_Cook_No:
	.string "Not brave enough yet? The noodles\n"
	.string "can wait.$"

Emberline_Cook_Poor:
	.string "No money, no noodles. The lava is\n"
	.string "free to look at, though.$"

Emberline_Welcome::
	lock
	faceplayer
	goto_if_ne VAR_TEMP_E, 0, Emberline_WelcomeNoodles
	msgbox Emberline_Welcome_Text, MSGBOX_DEFAULT
	release
	end

Emberline_Welcome_Text:
	.string "Welcome to EMBERLINE, where winter\n"
	.string "never gets past the gate!\p"
	.string "We cook on it, we wash with it, we\n"
	.string "melt iron in it. Just do not fall in.$"

Emberline_Smith::
	goto_if_eq VAR_RING_STATE, 1, Emberline_SmithRing
	goto_if_eq VAR_RING_STATE, 2, Emberline_SmithBack
	goto_if_ge VAR_RING_STATE, 3, Emberline_SmithAfter
	msgbox Emberline_Smith_Text, MSGBOX_NPC
	end

Emberline_Smith_Text:
	.string "The falls have run since before the\n"
	.string "town. We built the foundry around\l"
	.string "them, not the other way.$"

Emberline_Kid::
	msgbox Emberline_Kid_Text, MSGBOX_NPC
	end

Emberline_Kid_Text:
	.string "MAGCARGO swims in the pool every\n"
	.string "evening! I asked if I can too.\p"
	.string "Mom said no. Very loudly.$"

Emberline_Bell::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 6, Emberline_BellAfter
	msgbox Emberline_Bell_Text, MSGBOX_DEFAULT
	release
	end

Emberline_Chief::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 6, Emberline_ChiefAfter
	goto_if_eq VAR_MOUNTAIN_STATE, 5, Emberline_ChiefRelay
	goto_if_ge VAR_MOUNTAIN_STATE, 3, Emberline_ChiefWaits
	goto_if_set FLAG_BADGE05_GET, Emberline_ChiefSends
	msgbox Emberline_Chief_Text, MSGBOX_DEFAULT
	release
	end

Emberline_Bird::
	msgbox Emberline_Bird_Text, MSGBOX_NPC
	end

Emberline_Bird_Text:
	.string "Look up! TALONFLAME ride the hot air\n"
	.string "over the chimneys all day long.$"

Emberline_Gran::
	msgbox Emberline_Gran_Text, MSGBOX_NPC
	end

Emberline_Gran_Text:
	.string "My windows never freeze, my tea is\n"
	.string "always hot, and my cat is a VULPIX.\p"
	.string "I would not live anywhere else.$"

Emberline_View::
	msgbox Emberline_View_Text, MSGBOX_NPC
	end

Emberline_View_Text:
	.string "They call this the FALLS WALK. Feel\n"
	.string "that? Better than a hair dryer.$"

Emberline_Lava::
	msgbox Emberline_Lava_Text, MSGBOX_NPC
	end

Emberline_Lava_Text:
	.string "Three falls, one lake, and we built\n"
	.string "a Gym right in the middle of it.\p"
	.string "Some call it crazy. We call it\n"
	.string "central heating.$"

Emberline_SignTown::
	msgbox Emberline_SignTown_Text, MSGBOX_SIGN
	end

Emberline_SignTown_Text:
	.string "EMBERLINE\n"
	.string "The town that never goes out.$"

Emberline_SignGym::
	msgbox Emberline_SignGym_Text, MSGBOX_SIGN
	end

Emberline_SignGym_Text:
	.string "EMBERLINE POKéMON GYM\n"
	.string "LEADER: ASHER\p"
	.string "“If it bends, it was not hot\n"
	.string "enough.”$"

Emberline_Cutter::
	lock
	faceplayer
	goto_if_ge VAR_MOUNTAIN_STATE, 3, Emberline_CutterOpen
	msgbox Emberline_Cutter_Text, MSGBOX_DEFAULT
	release
	end
Emberline_CutterOpen:
	msgbox Emberline_Cutter_Open, MSGBOX_DEFAULT
	release
	end

Emberline_Cutter_Text:
	.string "Careful, sparks! This gate jammed\n"
	.string "when the power went out.\p"
	.string "ILSE says nobody goes down there\n"
	.string "without a badge from this town.$"

Emberline_Cutter_Open:
	.string "All open! It is black as coal down\n"
	.string "there. Watch the cables on the floor.$"

Emberline_ChiefSends:
	msgbox Emberline_Chief_Send, MSGBOX_DEFAULT
	closemessage
	setvar VAR_MOUNTAIN_STATE, 3
	setobjectxyperm LOCALID_EMBER_CUTTER, 56, 9
	setobjectmovementtype LOCALID_EMBER_CUTTER, MOVEMENT_TYPE_FACE_LEFT
	setobjectxy LOCALID_EMBER_CUTTER, 56, 9
	setflag FLAG_TEMP_12
	playse SE_BANG
	delay 40
	msgbox Emberline_Chief_Send2, MSGBOX_DEFAULT
	release
	end
Emberline_ChiefWaits:
	msgbox Emberline_Chief_Send2, MSGBOX_DEFAULT
	release
	end
Emberline_ChiefRelay:
	msgbox Emberline_Chief_Relay1, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_CLICK
	delay 30
	playse SE_SWITCH
	delay 40
	playse SE_M_HEAL_BELL
	delay 70
	playse SE_M_HEAL_BELL
	delay 70
	playse SE_RG_SS_ANNE_HORN
	delay 90
	setvar VAR_MOUNTAIN_STATE, 6
	setflag FLAG_MISSION_RAIL_DONE
	fadescreen FADE_FROM_BLACK
	msgbox Emberline_Chief_Bell, MSGBOX_DEFAULT
	msgbox Emberline_Chief_Relay2, MSGBOX_DEFAULT
	goto Emberline_ChiefGift
Emberline_ChiefAfter:
	goto_if_unset FLAG_RAIL_GIFT, Emberline_ChiefGift
	msgbox Emberline_Chief_After, MSGBOX_DEFAULT
	release
	end
Emberline_ChiefGift:
	giveitem ITEM_METAL_COAT
	goto_if_eq VAR_RESULT, FALSE, Emberline_ChiefFull
	setflag FLAG_RAIL_GIFT
	msgbox Emberline_Chief_After, MSGBOX_DEFAULT
	release
	end
Emberline_ChiefFull:
	msgbox Emberline_Chief_Full, MSGBOX_DEFAULT
	release
	end

Emberline_Chief_Text:
	.string "ILSE, chief of the line. No relay,\n"
	.string "no trains.\p"
	.string "The spare ones are down in the\n"
	.string "service tunnel. We are cutting the\l"
	.string "gate open right now.\p"
	.string "But I only send people down who beat\n"
	.string "ASHER in our GYM. House rule.$"

Emberline_Chief_Send:
	.string "ILSE: An EMBER BADGE! ASHER does not\n"
	.string "hand those out for nice eyes.\p"
	.string "Perfect timing. They just got through\n"
	.string "the gate.$"

Emberline_Chief_Send2:
	.string "ILSE: The way down is behind the\n"
	.string "station, on the left side.\p"
	.string "The power is out down there. Get the\n"
	.string "lights back, then look for a RELAY.\p"
	.string "A gold box, as big as your hand.$"

Emberline_Chief_Relay1:
	.string "ILSE: Is that… That is not one of\n"
	.string "ours. This one is twenty years old!\p"
	.string "And it still fits. Hold my coffee.$"

Emberline_Chief_Bell:
	.string "High above the roofs, the big bell\n"
	.string "is ringing!$"

Emberline_Chief_Relay2:
	.string "ILSE: Hear that? The line is alive!\p"
	.string "You ride for free from today. Ask at\n"
	.string "the counter inside. And take this,\l"
	.string "fresh from our workshop.$"

Emberline_Chief_After:
	.string "ILSE: Trains run to ROUTE 105 again.\n"
	.string "And the long line goes all the way to\l"
	.string "MERIDIAN CITY. Every bridge checked!$"

Emberline_Chief_Full:
	.string "ILSE: Your BAG is full! Come back when\n"
	.string "you have room.$"

Emberline_BellAfter:
	msgbox Emberline_Bell_After, MSGBOX_DEFAULT
	release
	end

Emberline_Bell_Text:
	.string "When the bell rings, the trains go.\p"
	.string "It has been quiet for three days.\n"
	.string "I miss it.$"

Emberline_Bell_After:
	.string "DID YOU HEAR HER? What a voice!\p"
	.string "Sorry. My ears are still ringing.$"

@ Side quest: hot noodles
Emberline_CookQuest:
	msgbox Emberline_Noodle_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Emberline_CookOrder
	setflag FLAG_MISSION_NOODLE_ACTIVE
Emberline_NoodleGo:
	setvar VAR_TEMP_E, 105
	playse SE_SELECT
	msgbox Emberline_Noodle_Go, MSGBOX_DEFAULT
	release
	end
Emberline_CookAgain:
	goto_if_ne VAR_TEMP_E, 0, Emberline_NoodleRun
	msgbox Emberline_Noodle_Again, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, Emberline_NoodleGo
	goto Emberline_CookOrder
Emberline_NoodleRun:
	msgbox Emberline_Noodle_Run, MSGBOX_DEFAULT
	release
	end

Emberline_NoodleCold::
	lockall
	playse SE_FAILURE
	msgbox Emberline_Noodle_Cold, MSGBOX_DEFAULT
	releaseall
	end
Emberline_NoodleHalf::
	lockall
	msgbox Emberline_Noodle_Half, MSGBOX_DEFAULT
	releaseall
	end

Emberline_WelcomeNoodles:
	setvar VAR_TEMP_E, 0
	msgbox Emberline_Noodle_Thanks, MSGBOX_DEFAULT
	giveitem ITEM_CHARCOAL
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	giveitem ITEM_LAVA_COOKIE, 3
	setflag FLAG_MISSION_NOODLE_DONE
	msgbox Emberline_Noodle_After, MSGBOX_DEFAULT
	release
	end

Emberline_Noodle_Ask:
	.string "COOK: You there, you look quick! The\n"
	.string "man at the tunnel in the west has\l"
	.string "ordered soup, and my legs are tired.\p"
	.string "It must be HOT when it gets there. Will\n"
	.string "you run?$"

Emberline_Noodle_Go:
	.string "{PLAYER} got a bowl of hot noodles!\p"
	.string "COOK: Past the bridge and up to the\n"
	.string "tunnel! If you dawdle, it gets cold!$"

Emberline_Noodle_Again:
	.string "COOK: Cold? No problem. I have more\n"
	.string "soup than the mountain has lava.\p"
	.string "Another try?$"

Emberline_Noodle_Run:
	.string "COOK: Why are you still HERE? Go, go,\n"
	.string "go!$"

Emberline_Noodle_Cold:
	.string "The noodles have gone cold…\p"
	.string "The COOK surely has another bowl.$"

Emberline_Noodle_Half:
	.string "The bowl still steams, but only a\n"
	.string "little. Hurry!$"

Emberline_Noodle_Thanks:
	.string "For me? Still HOT? Nobody has ever\n"
	.string "managed that!\p"
	.string "Take this. I dig it out of the tunnel\n"
	.string "all day long.$"

Emberline_Noodle_After:
	.string "Slurp. Best soup in the crater.$"

JetLedge_Charcadet::
	lock
	faceplayer
	playmoncry SPECIES_CHARCADET, CRY_MODE_ENCOUNTER
	msgbox JetLedge_Charcadet_0, MSGBOX_YESNO
	waitmoncry
	goto_if_eq VAR_RESULT, NO, JetLedge_CharcadetNo
	closemessage
	setwildbattle SPECIES_CHARCADET, 42
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_RAN, JetLedge_CharcadetNo
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, JetLedge_CharcadetNo
	goto_if_eq VAR_RESULT, B_OUTCOME_PLAYER_TELEPORTED, JetLedge_CharcadetNo
	removeobject LOCALID_LEDGE_CHARCADET
	setflag FLAG_JET_CHARCADET
	release
	end
JetLedge_CharcadetNo:
	msgbox JetLedge_Charcadet_1, MSGBOX_DEFAULT
	release
	end
JetLedge_Item2::
	finditem ITEM_FIRE_STONE
	end

JetLedge_Charcadet_0:
	.string "Between the lava falls stands a small\n"
	.string "CHARCADET. It guards nothing at all,\l"
	.string "but it does so very seriously.\p"
	.string "Challenge it?$"

JetLedge_Charcadet_1:
	.string "CHARCADET goes back to its post.$"

@ ---- a band for the ring gate
Emberline_SmithRing:
	lock
	faceplayer
	msgbox Emberline_Ring_0, MSGBOX_DEFAULT
	msgbox Emberline_Ring_1, MSGBOX_DEFAULT
	msgbox Emberline_Ring_2, MSGBOX_DEFAULT
	msgbox Emberline_Ring_3, MSGBOX_DEFAULT
	setvar VAR_RING_STATE, 2
	release
	end
Emberline_SmithBack:
	lock
	faceplayer
	goto_if_unset FLAG_RING_FEATHER, Emberline_SmithNoFeather
	goto_if_unset FLAG_RING_NOTE, Emberline_SmithNoNote
	msgbox Emberline_Ring_4, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_M_FLAME_WHEEL
	delay 50
	playse SE_M_ROCK_THROW
	delay 28
	playse SE_M_ROCK_THROW
	delay 28
	playse SE_M_ROCK_THROW
	delay 40
	playse SE_M_BUBBLE3
	delay 60
	fadescreen FADE_FROM_BLACK
	msgbox Emberline_Ring_5, MSGBOX_DEFAULT
	closemessage
	playse SE_M_HEAL_BELL
	delay 70
	playse SE_M_HEAL_BELL
	delay 60
	playfanfare MUS_OBTAIN_ITEM
	msgbox Emberline_Ring_6, MSGBOX_DEFAULT
	waitfanfare
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox Emberline_Ring_7, MSGBOX_DEFAULT
	hidemugshot
	msgbox Emberline_Ring_8, MSGBOX_DEFAULT
	setvar VAR_RING_STATE, 3
	release
	end
Emberline_SmithNoFeather:
	msgbox Emberline_Ring_9, MSGBOX_DEFAULT
	release
	end
Emberline_SmithNoNote:
	msgbox Emberline_Ring_10, MSGBOX_DEFAULT
	release
	end
Emberline_SmithAfter:
	msgbox Emberline_Ring_11, MSGBOX_NPC
	end

Emberline_Ring_0:
	.string "SMITH: A band for a ring between the\n"
	.string "worlds? Ha! Finally an order that is\l"
	.string "not a garden gate!$"

Emberline_Ring_1:
	.string "SMITH: Two things I need. The first is\n"
	.string "iron as light as a feather. Heavy iron\l"
	.string "cracks when it sings.\p"
	.string "A CORVIKNIGHT crossed the mountains\n"
	.string "last week. It lost one up on the rocks\l"
	.string "west of here. You would have to fly.$"

Emberline_Ring_2:
	.string "SMITH: The second thing is the NOTE. A\n"
	.string "ring that hums wrong opens nothing.\p"
	.string "Sailors talk about a stone that sings,\n"
	.string "out at the old SIGNAL PLATFORM off\l"
	.string "TIDEHAVEN.$"

Emberline_Ring_3:
	.string "SMITH: Hold that gadget of yours to it\n"
	.string "and bring me the tune. I will keep the\l"
	.string "fire hot.$"

Emberline_Ring_4:
	.string "SMITH: The feather! And the tune! Play\n"
	.string "it again… Hm. Hmmm. That is a very old\l"
	.string "song, friend.\p"
	.string "Stand back. Further. That was not a\n"
	.string "joke.$"

Emberline_Ring_5:
	.string "SMITH: Phew. My eyebrows will grow\n"
	.string "back. Now listen.$"

Emberline_Ring_6:
	.string "{PLAYER} received two BELL BANDS!$"

Emberline_Ring_7:
	.string "…Two?$"

Emberline_Ring_8:
	.string "SMITH: My grandmother taught me that.\n"
	.string "Always cast two.\p"
	.string "One to use, and one to lose. You will\n"
	.string "see. Or you will not. Both is fine.$"

Emberline_Ring_9:
	.string "SMITH: Still no feather? The mountain\n"
	.string "road, up on the rocks. Look for a\l"
	.string "landing ring and take off.$"

Emberline_Ring_10:
	.string "SMITH: The feather is perfect. Now the\n"
	.string "tune! The stone stands at the SIGNAL\l"
	.string "PLATFORM, off TIDEHAVEN.$"

Emberline_Ring_11:
	.string "SMITH: One to use, and one to lose. My\n"
	.string "grandmother lost eleven.$"

