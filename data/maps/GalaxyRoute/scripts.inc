GalaxyRoute_MapScripts::
	.byte 0

GalaxyRoute_ToLab::
	lockall
	goto_if_set FLAG_NEXUS_DEVICE, GalaxyRoute_PortalClosed
	warpteleport MAP_DRESCO_CITY_RED_DOOR_LAB, 7, 5
	waitstate
	releaseall
	end

GalaxyRoute_PortalClosed:
	msgbox GalaxyRoute_TextPortalClosed, MSGBOX_DEFAULT
	releaseall
	end

GalaxyRoute_TextPortalClosed:
	.string "The other side is closed. It won't\n"
	.string "open in DRESCO anymore.$"

GalaxyRoute_Gate::
	lockall
	warpteleport MAP_NEBULANE_BASE, 10, 56
	waitstate
	releaseall
	end

GalaxyRoute_SignA::
	msgbox GalaxyRoute_TextSignA, MSGBOX_SIGN
	end

GalaxyRoute_SignE::
	msgbox GalaxyRoute_TextSignE, MSGBOX_SIGN
	end

GalaxyRoute_Nova::
	trainerbattle_single TRAINER_NOVA, GalaxyRoute_NovaIntro, GalaxyRoute_NovaLose
	msgbox GalaxyRoute_NovaAfter, MSGBOX_AUTOCLOSE
	end

GalaxyRoute_Orion::
	trainerbattle_single TRAINER_ORION, GalaxyRoute_OrionIntro, GalaxyRoute_OrionLose
	msgbox GalaxyRoute_OrionAfter, MSGBOX_AUTOCLOSE
	end

GalaxyRoute_Lyra::
	trainerbattle_single TRAINER_LYRA, GalaxyRoute_LyraIntro, GalaxyRoute_LyraLose
	msgbox GalaxyRoute_LyraAfter, MSGBOX_AUTOCLOSE
	end

GalaxyRoute_TextGate:
	.string "The gate hums with distant voices…$"
GalaxyRoute_TextSignA:
	.string "GALAXY ROUTE\n"
	.string "Step onto a pad to cross the void.$"
GalaxyRoute_TextSignE:
	.string "NEBULANE BASE\n"
	.string "Through the gate.$"
GalaxyRoute_NovaIntro:
	.string "You came through the old portal?\n"
	.string "Then you can keep up with me!$"
GalaxyRoute_NovaLose:
	.string "Out of my orbit!$"
GalaxyRoute_NovaAfter:
	.string "The pads always come in pairs. If you\n"
	.string "feel lost, step back on.$"
GalaxyRoute_OrionIntro:
	.string "Careful! That grass is glowing with\n"
	.string "readings I can't explain!$"
GalaxyRoute_OrionLose:
	.string "Remarkable data!$"
GalaxyRoute_OrionAfter:
	.string "I counted one more pad on this island\n"
	.string "than my map shows. How odd…$"
GalaxyRoute_LyraIntro:
	.string "Shh… The stars are listening.\n"
	.string "Battle quietly.$"
GalaxyRoute_LyraLose:
	.string "They're laughing at me…$"
GalaxyRoute_LyraAfter:
	.string "Something purple passed by here last\n"
	.string "night. The stars went dark.$"
