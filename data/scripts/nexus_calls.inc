@ Calls on the Nexus Device. src/nexus_calls.c decides when one comes in.
Nexus_Ring::
	playse SE_POKENAV_CALL
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	message Nexus_Text_Ring
	waitmessage
	delay 30
	playse SE_POKENAV_CALL
	delay 50
	return

Nexus_HangUp::
	hidemugshot
	closemessage
	playse SE_POKENAV_HANG_UP
	delay 20
	return

Nexus_Text_Ring:
	.string "The NEXUS DEVICE is ringing!$"

NexusCall_Harbor::
	lockall
	setflag FLAG_CALL_HARBOR
	call Nexus_Ring
	msgbox NexusCall_Harbor_0, MSGBOX_DEFAULT
	call Nexus_HangUp
	releaseall
	end

NexusCall_Harbor_0:
	.string "HARBOR OFFICE: Hello? Is this thing\n"
	.string "working?\p"
	.string "We have a problem, and you have a\n"
	.string "TIDE BADGE.\p"
	.string "Come to the HARBOR OFFICE in\n"
	.string "TIDEHAVEN and ask for our engineer.$"

NexusCall_MomRoad::
	lockall
	setflag FLAG_CALL_MOM_ROAD
	call Nexus_Ring
	mugshot MUGSHOT_MOM, MUGSHOT_HAPPY
	msgbox NexusCall_MomRoad_0, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
	msgbox NexusCall_MomRoad_1, MSGBOX_DEFAULT
	mugshot MUGSHOT_MOM
	msgbox NexusCall_MomRoad_2, MSGBOX_DEFAULT
	call Nexus_HangUp
	releaseall
	end

NexusCall_MomRoad_0:
	.string "MOM: {PLAYER}! It really is you!\n"
	.string "This gadget is wonderful.\p"
	.string "So you are off to the sea? Pack a\n"
	.string "sweater. It gets windy there.$"

NexusCall_MomRoad_1:
	.string "{PLAYER}: Yes, Mom.$"

NexusCall_MomRoad_2:
	.string "MOM: And stop by for dinner once in\n"
	.string "a while. Your bed is always made.$"

NexusCall_ProfNeon::
	lockall
	setflag FLAG_CALL_PROFESSOR_NEON
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox NexusCall_ProfNeon_0, MSGBOX_DEFAULT
	call Nexus_HangUp
	releaseall
	end

NexusCall_ProfNeon_0:
	.string "PROFESSOR: You landed in NEON CITY?\n"
	.string "Lucky you.\p"
	.string "Do not only look for trouble there.\n"
	.string "Look around. Eat something strange.\p"
	.string "And try the races. I never got past\n"
	.string "the first corner.$"

NexusCall_Cosmic::
	lockall
	setflag FLAG_CALL_COSMIC
	call Nexus_Ring
	msgbox NexusCall_Cosmic_0, MSGBOX_DEFAULT
	call Nexus_HangUp
	releaseall
	end

NexusCall_Cosmic_0:
	.string "HQ LAB: Six kinds of COSMIC FORMS!\n"
	.string "The whole lab is cheering!\p"
	.string "Come by the HQ when you can. We put\n"
	.string "something aside for you.$"

NexusCall_Friend::
	lockall
	setflag FLAG_CALL_FRIEND
	call Nexus_Ring
	call Friend_FaceHappy
	msgbox NexusCall_Friend_0, MSGBOX_DEFAULT
	call Friend_Face
	msgbox NexusCall_Friend_1, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox NexusCall_Friend_2, MSGBOX_DEFAULT
	call Nexus_HangUp
	releaseall
	end

NexusCall_Friend_0:
	.string "{PLAYER}! Guess who is calling!\p"
	.string "The harbor gave me one of these too.\n"
	.string "I pressed every button to find you.$"

NexusCall_Friend_1:
	.string "I am camping by the river. The road\n"
	.string "up is still blocked, but the people\l"
	.string "here know my dad!\p"
	.string "He fixed their well and left without\n"
	.string "a word. Typical.$"

NexusCall_Friend_2:
	.string "Get stronger, okay? I want a real\n"
	.string "battle when we go up there.$"

NexusCall_MomBadge::
	lockall
	setflag FLAG_CALL_MOM_BADGE
	call Nexus_Ring
	mugshot MUGSHOT_MOM, MUGSHOT_SURPRISED
	msgbox NexusCall_MomBadge_0, MSGBOX_DEFAULT
	mugshot MUGSHOT_MOM, MUGSHOT_HAPPY
	msgbox NexusCall_MomBadge_1, MSGBOX_DEFAULT
	call Nexus_HangUp
	releaseall
	end

NexusCall_MomBadge_0:
	.string "MOM: You were on TV!\p"
	.string "A GYM badge in a city in SPACE!\n"
	.string "I called the whole street over.$"

NexusCall_MomBadge_1:
	.string "MOM: They all say you look just like\n"
	.string "me. I say so too.$"

NexusCall_Thalassa::
	lockall
	setflag FLAG_CALL_THALASSA
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox NexusCall_Thalassa_0, MSGBOX_DEFAULT
	msgbox NexusCall_Thalassa_1, MSGBOX_DEFAULT
	setvar VAR_THALASSA_STATE, 1
	setflag FLAG_MISSION_BELOW_ACTIVE
	playse SE_PIN
	call Nexus_HangUp
	releaseall
	end

NexusCall_Thalassa_0:
	.string "PROFESSOR: {PLAYER}! That star chart\n"
	.string "kept me up all night.\p"
	.string "The line on it is a course. It ends\n"
	.string "at a planet with no land at all.\l"
	.string "Only sea, from pole to pole.\p"
	.string "The old maps call it THALASSA.$"

NexusCall_Thalassa_1:
	.string "PROFESSOR: I sent the course to your\n"
	.string "ship. It is ready at any landing pad.\p"
	.string "And I taught your NEXUS DEVICE a new\n"
	.string "trick. It can hold air around you.\p"
	.string "You will see why. Bring a towel.$"

NexusCall_Kanto::
	lockall
	setflag FLAG_CALL_KANTO
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox NexusCall_Kanto_0, MSGBOX_DEFAULT
	msgbox NexusCall_Kanto_1, MSGBOX_DEFAULT
	setvar VAR_KANTO_STATE, 1
	setflag FLAG_MISSION_KANTO_ACTIVE
	playse SE_PIN
	call Nexus_HangUp
	releaseall
	end

NexusCall_Kanto_0:
	.string "PROFESSOR: {PLAYER}! I have looked\n"
	.string "at that half address from every side.\p"
	.string "No chart knows it. So I thought: why\n"
	.string "not simply knock and see who opens?$"

NexusCall_Kanto_1:
	.string "PROFESSOR: The old ring gate in my\n"
	.string "control room still listens. I would\l"
	.string "like to dial the half we have.\p"
	.string "Come over when you can. It is quite\n"
	.string "safe. I put a chair in front of it.$"

NexusCall_Blue::
	lockall
	setflag FLAG_CALL_BLUE
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox NexusCall_Blue_0, MSGBOX_DEFAULT
	msgbox NexusCall_Blue_1, MSGBOX_DEFAULT
	setvar VAR_BLUE_STATE, 1
	setflag FLAG_MISSION_BLUE_ACTIVE
	playse SE_PIN
	call Nexus_HangUp
	releaseall
	end

NexusCall_Blue_0:
	.string "PROFESSOR: {PLAYER}! I have found a\n"
	.string "way to open the ring and hold on to\l"
	.string "you at the same time. It is a rope.\p"
	.string "A very GOOD rope.$"

NexusCall_Blue_1:
	.string "PROFESSOR: The second door has begun\n"
	.string "to beep. Four notes, over and over.\p"
	.string "It sounds old, and it sounds sad.\n"
	.string "Come to the control room, will you?$"

NexusCall_Sky::
	lockall
	setflag FLAG_CALL_SKY
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox NexusCall_Sky_0, MSGBOX_DEFAULT
	msgbox NexusCall_Sky_1, MSGBOX_DEFAULT
	setvar VAR_SKY_STATE, 1
	setflag FLAG_MISSION_SKY_ACTIVE
	playse SE_PIN
	call Nexus_HangUp
	releaseall
	end

NexusCall_Sky_0:
	.string "PROFESSOR: {PLAYER}! News from the\n"
	.string "VERDANT EXPANSE. The team has cleared\l"
	.string "the trail to the south.\p"
	.string "They walked for a day, and then the\n"
	.string "ground stopped. There is only sky.$"

NexusCall_Sky_1:
	.string "PROFESSOR: Islands float out there.\n"
	.string "And on the largest one they saw a\l"
	.string "camp. An old one, with one tent peg.\p"
	.string "Your friend's father always lost the\n"
	.string "other three. Please go and look.$"

NexusCall_Silver::
	lockall
	setflag FLAG_CALL_SILVER
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox NexusCall_Silver_0, MSGBOX_DEFAULT
	msgbox NexusCall_Silver_1, MSGBOX_DEFAULT
	setvar VAR_SILVER_STATE, 1
	setflag FLAG_MISSION_SILVER_ACTIVE
	playse SE_PIN
	call Nexus_HangUp
	releaseall
	end

NexusCall_Silver_0:
	.string "PROFESSOR: {PLAYER}! The logbook said:\n"
	.string "the right door sounds like rain.\p"
	.string "I am sitting in front of the last door\n"
	.string "with an umbrella. Inside the house!$"

NexusCall_Silver_1:
	.string "PROFESSOR: It is the right one. I am\n"
	.string "almost sure. Rather sure.\p"
	.string "Come to the control room, and bring\n"
	.string "something for wet hair.$"

NexusCall_Ring::
	lockall
	setflag FLAG_CALL_RING
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox NexusCall_Ring_0, MSGBOX_DEFAULT
	msgbox NexusCall_Ring_1, MSGBOX_DEFAULT
	msgbox NexusCall_Ring_2, MSGBOX_DEFAULT
	setvar VAR_RING_STATE, 1
	setflag FLAG_MISSION_RING_ACTIVE
	playse SE_PIN
	call Nexus_HangUp
	releaseall
	end

NexusCall_Ring_0:
	.string "PROFESSOR: {PLAYER}! I have looked\n"
	.string "inside the ring. The band is gone.\p"
	.string "Three jumps, and there is nothing left\n"
	.string "but a black stain and a smell.$"

NexusCall_Ring_1:
	.string "PROFESSOR: Nobody makes these any\n"
	.string "more. I wrote to nine factories. Eight\l"
	.string "laughed. One sent me a door handle.$"

NexusCall_Ring_2:
	.string "PROFESSOR: But a ring that has to hum\n"
	.string "the right note… is that not a BELL?\p"
	.string "You know a town with a very big bell.\n"
	.string "Please ask the smith in EMBERLINE.$"

NexusCall_Wind::
	lockall
	setflag FLAG_CALL_WIND
	call Nexus_Ring
	call Friend_FaceHappy
	msgbox NexusCall_Wind_0, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox NexusCall_Wind_1, MSGBOX_DEFAULT
	msgbox NexusCall_Wind_2, MSGBOX_DEFAULT
	setvar VAR_WIND_STATE, 1
	setflag FLAG_MISSION_WIND_ACTIVE
	playse SE_PIN
	call Nexus_HangUp
	releaseall
	end

NexusCall_Wind_0:
	.string "{PLAYER}! Do you hear that? That is the\n"
	.string "WIND! I am holding on to a fence!$"

NexusCall_Wind_1:
	.string "I am in the highlands, east of MERIDIAN\n"
	.string "CITY. The storm is over and the road is\l"
	.string "open again.\p"
	.string "There is a town up here, on top of the\n"
	.string "rocks! And a GYM with wings!$"

NexusCall_Wind_2:
	.string "Last one there buys the noodles. I have\n"
	.string "a head start, and I am not sorry!$"

NexusCall_Frost::
	lockall
	setflag FLAG_CALL_FROST
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox NexusCall_Frost_0, MSGBOX_DEFAULT
	msgbox NexusCall_Frost_1, MSGBOX_DEFAULT
	msgbox NexusCall_Frost_2, MSGBOX_DEFAULT
	setvar VAR_FROST_STATE, 1
	setflag FLAG_MISSION_FROST_ACTIVE
	playse SE_PIN
	call Nexus_HangUp
	releaseall
	end

NexusCall_Frost_0:
	.string "{PLAYER}! Seven badges, I hear! I would\n"
	.string "clap, but I am holding a cup of tea and\l"
	.string "an antenna.$"

NexusCall_Frost_1:
	.string "Something is calling from the north. A\n"
	.string "signal, very weak, very old. It comes\l"
	.string "from under a lake.\p"
	.string "It is not one of my stations. I have\n"
	.string "counted them. Twice. In my socks.$"

NexusCall_Frost_2:
	.string "The long bridge north of AERIE TOWN\n"
	.string "leads to FROSTLINE PASS. Behind it lies\l"
	.string "a town: NORTHVEIL.\p"
	.string "Have a look for me, will you? And put\n"
	.string "on a scarf. That is not science. That\l"
	.string "is just good advice.$"

NexusCall_Crown::
	lockall
	setflag FLAG_CALL_CROWN
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox NexusCall_Crown_0, MSGBOX_DEFAULT
	msgbox NexusCall_Crown_1, MSGBOX_DEFAULT
	setvar VAR_CROWN_STATE, 3
	setflag FLAG_MISSION_LIGHT_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 32
	playse SE_PIN
	call Nexus_HangUp
	releaseall
	end

NexusCall_Crown_0:
	.string "EIGHT badges, {PLAYER}! I told everybody\n"
	.string "in the canteen. Twice. They clapped the\l"
	.string "second time, too.$"

NexusCall_Crown_1:
	.string "Come and see me at HQ when you have a\n"
	.string "minute. The last gate is locked, and I\l"
	.string "want to make sure of one more thing.\p"
	.string "And bring your little star along.$"


@ MAP page of the Nexus, START on a town the player knows (src/nexus_travel.c)
EventScript_NexusTravel::
	lockall
	hidefollower
	delay 8
	callnative NexusTravel_Go
	waitstate
	releaseall
	end
