DrescoCity_Gym_MapScripts::
	.byte 0

DrescoGym_Exit::
	warp MAP_DRESCO_CITY, 14, 36
	waitstate
	end

DrescoGym_Guide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE01_GET, DrescoGym_GuideWon
	msgbox DrescoGym_TextGuide, MSGBOX_DEFAULT
	release
	end
DrescoGym_GuideWon:
	msgbox DrescoGym_TextGuideWon, MSGBOX_DEFAULT
	release
	end
DrescoGym_Machine::
	msgbox DrescoGym_TextMachine, MSGBOX_SIGN
	end

DrescoGym_Trainee1::
	trainerbattle_single TRAINER_DRESCO_JETT, DrescoGym_TextJett, DrescoGym_TextJettLose
	msgbox DrescoGym_TextJettAfter, MSGBOX_AUTOCLOSE
	end
DrescoGym_Trainee2::
	trainerbattle_single TRAINER_DRESCO_RHEA, DrescoGym_TextRhea, DrescoGym_TextRheaLose
	msgbox DrescoGym_TextRheaAfter, MSGBOX_AUTOCLOSE
	end

DrescoGym_Leader::
	lock
	faceplayer
	goto_if_set FLAG_BADGE01_GET, DrescoGym_Reward
	goto_if_not_defeated TRAINER_DRESCO_JETT, DrescoGym_NotReady
	goto_if_not_defeated TRAINER_DRESCO_RHEA, DrescoGym_NotReady
	trainerbattle_single TRAINER_DRESCO_STEEL_LEADER, DrescoGym_TextLeader, DrescoGym_TextLeaderLose, DrescoGym_Badge
	goto DrescoGym_Badge
DrescoGym_NotReady:
	msgbox DrescoGym_TextNotReady, MSGBOX_DEFAULT
	release
	end

DrescoGym_Badge::
	goto_if_set FLAG_BADGE01_GET, DrescoGym_Reward
	setflag FLAG_BADGE01_GET
	message DrescoGym_TextBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox DrescoGym_TextAnchorInfo, MSGBOX_DEFAULT
DrescoGym_Reward:
	goto_if_set FLAG_DRESCO_TM_RECEIVED, DrescoGym_LeaderAfter
	giveitem ITEM_TM_STEEL_WING
	goto_if_eq VAR_RESULT, FALSE, DrescoGym_LeaderAfter
	setflag FLAG_DRESCO_TM_RECEIVED
DrescoGym_LeaderAfter:
	msgbox DrescoGym_TextLeaderAfter, MSGBOX_DEFAULT
	release
	end

DrescoGym_Anchor::
	lock
	goto_if_unset FLAG_BADGE01_GET, DrescoGym_AnchorLocked
	goto_if_set FLAG_MISSION_ANCHOR_DONE, DrescoGym_AnchorDone
	msgbox DrescoGym_TextAnchorRead, MSGBOX_DEFAULT
	closemessage
	playse SE_PC_LOGIN
	delay 24
	setflag FLAG_MISSION_ANCHOR_DONE
	setflag FLAG_MISSION_SEAL_RIFT_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 4
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox DrescoGym_TextAnchorCall, MSGBOX_DEFAULT
	release
	end
DrescoGym_AnchorLocked:
	msgbox DrescoGym_TextAnchorLocked, MSGBOX_DEFAULT
	release
	end
DrescoGym_AnchorDone:
	msgbox DrescoGym_TextAnchorDone, MSGBOX_DEFAULT
	release
	end

DrescoGym_TextGuide:
	.string "Welcome to the DRESCO GYM!\p"
	.string "Two training bays stand between\n"
	.string "you and our leader.\p"
	.string "Steel types are sturdy, but FIRE,\n"
	.string "FIGHTING and GROUND can help.$"
DrescoGym_TextGuideWon:
	.string "A new ALLOY BADGE! Well earned.\p"
	.string "The anchor is at the north wall.$"
DrescoGym_TextMachine:
	.string "A pressure-testing rig. The GYM\n"
	.string "trains POKéMON to control force.$"
DrescoGym_TextJett:
	.string "A solid foundation comes first!\n"
	.string "Let's test yours.$"
DrescoGym_TextJettLose:
	.string "Built to last! Nice work.$"
DrescoGym_TextJettAfter:
	.string "Try the other training bay.\n"
	.string "You have different strengths.$"
DrescoGym_TextRhea:
	.string "Steel doesn't mean standing still.\n"
	.string "Show me your timing!$"
DrescoGym_TextRheaLose:
	.string "That was clever!$"
DrescoGym_TextRheaAfter:
	.string "The leader will be waiting.$"
DrescoGym_TextLeader:
	.string "I'm KELLAN, DRESCO's GYM LEADER.\n"
	.string "My city was built by steady hands.\p"
	.string "Let's see the strength of your\n"
	.string "bond with your partners!$"
DrescoGym_TextLeaderLose:
	.string "Your team's resolve is real!$"
DrescoGym_TextBadge:
	.string "{PLAYER} received the ALLOY BADGE!$"
DrescoGym_TextAnchorInfo:
	.string "KELLAN: You've earned that badge.\p"
	.string "You may also use our old League\n"
	.string "calibration terminal. It's north.$"
DrescoGym_TextLeaderAfter:
	.string "KELLAN: A badge is only a start.\n"
	.string "Keep training your partners.$"
DrescoGym_TextNotReady:
	.string "Complete both training bays first.\n"
	.string "Then I'll battle you.$"
DrescoGym_TextAnchorLocked:
	.string "League access terminal.\n"
	.string "A DRESCO GYM badge is required.$"
DrescoGym_TextAnchorRead:
	.string "NEXUS: Anchor data detected.\n"
	.string "Transmitting sample to NEBULANE…$"
DrescoGym_TextAnchorCall:
	.string "PROFESSOR: Excellent! I have the\n"
	.string "coordinates. Come see me at HQ.\p"
	.string "We'll prepare to seal that rift.$"
DrescoGym_TextAnchorDone:
	.string "Anchor synchronization complete.$"
