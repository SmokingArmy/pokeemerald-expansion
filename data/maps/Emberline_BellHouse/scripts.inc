Emberline_BellHouse_MapScripts::
	.byte 0

EmberBell_Girl::
	lock
	faceplayer
	goto_if_set FLAG_EMBER_SOOTHE_BELL, EmberBell_GirlAfter
	msgbox EmberBell_Girl_Hello, MSGBOX_DEFAULT
	closemessage
	playse SE_BIKE_BELL
	delay 24
	playse SE_BIKE_BELL
	delay 40
	msgbox EmberBell_Girl_Give, MSGBOX_DEFAULT
	giveitem ITEM_SOOTHE_BELL
	goto_if_eq VAR_RESULT, FALSE, EmberBell_GirlFull
	setflag FLAG_EMBER_SOOTHE_BELL
EmberBell_GirlAfter:
	goto_if_ge VAR_MOUNTAIN_STATE, 6, EmberBell_GirlRang
	msgbox EmberBell_Girl_After, MSGBOX_DEFAULT
	release
	end
EmberBell_GirlRang:
	msgbox EmberBell_Girl_Rang, MSGBOX_DEFAULT
	release
	end
EmberBell_GirlFull:
	msgbox EmberBell_Girl_Full, MSGBOX_DEFAULT
	release
	end

EmberBell_Torchic::
	lock
	faceplayer
	playmoncry SPECIES_TORCHIC, CRY_MODE_NORMAL
	msgbox EmberBell_Torchic_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

EmberBell_Girl_Hello:
	.string "Grandpa rings the BIG bell when a\n"
	.string "train leaves. I ring the little one.\p"
	.string "Want to hear it? Listen!$"

EmberBell_Girl_Give:
	.string "See? TORCHIC fell asleep right away.\p"
	.string "I have three of them. This one is\n"
	.string "for you, so your POKéMON like you\l"
	.string "even more.$"

EmberBell_Girl_After:
	.string "When the trains go again, I get to\n"
	.string "ring the BIG one. Grandpa promised!$"

EmberBell_Girl_Full:
	.string "Your BAG is full! Bells need room or\n"
	.string "they do not ring.$"

EmberBell_Torchic_Text:
	.string "TORCHIC is asleep with one eye open.$"

EmberBell_Girl_Rang:
	.string "I RANG THE BIG ONE! Did you hear?\n"
	.string "TORCHIC woke up and fell off the bed!$"

