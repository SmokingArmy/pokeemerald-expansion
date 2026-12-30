NeonCity_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, NeonGym_OnLoad
	.byte 0

NeonGym_OnLoad:
	call_if_defeated TRAINER_NEON_AXEL, NeonGym_OpenGate1
	call_if_defeated TRAINER_NEON_NILO, NeonGym_OpenGate2
	end

NeonGym_OpenGate1:
	setmetatile 8, 11, 109, FALSE
	setmetatile 8, 12, 144, FALSE
	return

NeonGym_OpenGate2:
	setmetatile 11, 7, 104, FALSE
	setmetatile 12, 7, 86, FALSE
	setmetatile 13, 7, 106, FALSE
	setmetatile 11, 8, 104, FALSE
	setmetatile 12, 8, 61, FALSE
	setmetatile 13, 8, 106, FALSE
	setmetatile 11, 9, 104, FALSE
	setmetatile 12, 9, 105, FALSE
	setmetatile 13, 9, 106, FALSE
	return

NeonGym_Trainer1::
	trainerbattle_single TRAINER_NEON_AXEL, NeonGym_TextAxel, NeonGym_TextAxelLose, NeonGym_Won1
	msgbox NeonGym_TextAxelAfter, MSGBOX_AUTOCLOSE
	end

NeonGym_Won1:
	playse SE_PIN
	call NeonGym_OpenGate1
	special DrawWholeMapView
	msgbox NeonGym_TextAxelAfter, MSGBOX_AUTOCLOSE
	end

NeonGym_Trainer2::
	trainerbattle_single TRAINER_NEON_NILO, NeonGym_TextNilo, NeonGym_TextNiloLose, NeonGym_Won2
	msgbox NeonGym_TextNiloAfter, MSGBOX_AUTOCLOSE
	end

NeonGym_Won2:
	playse SE_PIN
	call NeonGym_OpenGate2
	special DrawWholeMapView
	msgbox NeonGym_TextNiloAfter, MSGBOX_AUTOCLOSE
	end

NeonGym_Trainer3::
	trainerbattle_single TRAINER_NEON_CORAL, NeonGym_TextCoral, NeonGym_TextCoralLose
	msgbox NeonGym_TextCoralAfter, MSGBOX_AUTOCLOSE
	end

NeonGym_Leader::
	lock
	faceplayer
	goto_if_set FLAG_BADGE02_GET, NeonGym_Reward
	goto_if_not_defeated TRAINER_NEON_CORAL, NeonGym_NotReady
	trainerbattle_single TRAINER_NEON_LEADER, NeonGym_TextLeader, NeonGym_TextLeaderLose, NeonGym_Badge
	goto NeonGym_Badge

NeonGym_NotReady:
	msgbox NeonGym_TextNotReady, MSGBOX_DEFAULT
	release
	end

NeonGym_Badge:
	goto_if_set FLAG_BADGE02_GET, NeonGym_Reward
	setflag FLAG_BADGE02_GET
	message NeonGym_TextBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox NeonGym_TextGift, MSGBOX_DEFAULT
NeonGym_Reward:
	goto_if_set FLAG_NEON_TM_RECEIVED, NeonGym_LeaderAfter
	giveitem ITEM_TM_SHOCK_WAVE
	goto_if_eq VAR_RESULT, FALSE, NeonGym_LeaderAfter
	setflag FLAG_NEON_TM_RECEIVED
NeonGym_LeaderAfter:
	msgbox NeonGym_TextLeaderAfter, MSGBOX_DEFAULT
	release
	end

NeonGym_Guide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE02_GET, NeonGym_GuideWon
	msgbox NeonGym_TextGuide, MSGBOX_DEFAULT
	release
	end

NeonGym_GuideWon:
	msgbox NeonGym_TextGuideWon, MSGBOX_DEFAULT
	release
	end

NeonGym_Screen::
	msgbox NeonGym_TextScreen, MSGBOX_SIGN
	end

NeonGym_Gate1::
	goto_if_defeated TRAINER_NEON_AXEL, NeonGym_GateOff
	msgbox NeonGym_TextGate, MSGBOX_SIGN
	end

NeonGym_Gate2::
	goto_if_defeated TRAINER_NEON_NILO, NeonGym_GateOff
	msgbox NeonGym_TextGate, MSGBOX_SIGN
	end

NeonGym_GateOff:
	end

NeonGym_TextAxel:
	.string "You want through the blue light?\n"
	.string "It listens to me!$"

NeonGym_TextAxelLose:
	.string "Whoa! You blew my fuse!$"

NeonGym_TextAxelAfter:
	.string "The blue light is off. Go on, the\n"
	.string "next one is tougher than me.$"

NeonGym_TextNilo:
	.string "I already felt you coming.\p"
	.string "Did you feel the static?$"

NeonGym_TextNiloLose:
	.string "I didn't see that one…$"

NeonGym_TextNiloAfter:
	.string "The yellow light is down. The stage\n"
	.string "is waiting for you.$"

NeonGym_TextCoral:
	.string "Nobody walks onto ZIVA's stage\n"
	.string "without an opening act!$"

NeonGym_TextCoralLose:
	.string "What a show!$"

NeonGym_TextCoralAfter:
	.string "You warmed up the stage nicely.\n"
	.string "ZIVA is all yours.$"

NeonGym_TextLeader:
	.string "Hear that hum? That's the whole city,\n"
	.string "running through this floor.\p"
	.string "I'm ZIVA. I keep NEON CITY bright.\n"
	.string "Show me something brighter!$"

NeonGym_TextLeaderLose:
	.string "Ha! Lights out for me!$"

NeonGym_TextBadge:
	.string "{PLAYER} received the NEON BADGE!$"

NeonGym_TextGift:
	.string "ZIVA: You lit up the whole dome!\p"
	.string "Take this too. SHOCK WAVE never\n"
	.string "misses.$"

NeonGym_TextLeaderAfter:
	.string "ZIVA: From orbit you can see this\n"
	.string "roof. Tonight it shines for you.$"

NeonGym_TextNotReady:
	.string "ZIVA: Not yet! Give CORAL her\n"
	.string "opening act first.$"

NeonGym_TextGuide:
	.string "Welcome to the NEON CITY GYM!\p"
	.string "Beat a trainer and the light gate\n"
	.string "they guard goes dark.\p"
	.string "GROUND moves stop ELECTRIC types\n"
	.string "cold. And don't look down!$"

NeonGym_TextGuideWon:
	.string "The NEON BADGE! I could see the\n"
	.string "sparks from here!$"

NeonGym_TextScreen:
	.string "The bars jump along with the music.$"

NeonGym_TextGate:
	.string "A gate of solid light. It's warm.\p"
	.string "Whoever guards it can turn it off.$"
