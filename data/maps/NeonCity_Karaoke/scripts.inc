NeonCity_Karaoke_MapScripts::
	.byte 0

@ The KARAOKE BAR: the first POKéMON of the team sings, the box plays what you like
Karaoke_Mic::
	lockall
	msgbox Karaoke_TextMic, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Karaoke_End
	setvar VAR_0x8004, 0
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	copyvar VAR_0x8006, VAR_RESULT
	goto_if_eq VAR_0x8006, SPECIES_EGG, Karaoke_Egg
	bufferleadmonspeciesname STR_VAR_1
	msgbox Karaoke_TextUp, MSGBOX_DEFAULT
	closemessage
	fadeoutbgm 0
	delay 20
	playbgm MUS_CONTEST_LOBBY, FALSE
	delay 60
	playmoncry VAR_0x8006, CRY_MODE_NORMAL
	waitmoncry
	applymovement LOCALID_KARAOKE_FAN1, Karaoke_Dance
	applymovement LOCALID_KARAOKE_FAN2, Karaoke_Dance2
	delay 50
	playmoncry VAR_0x8006, CRY_MODE_ENCOUNTER
	waitmoncry
	applymovement LOCALID_KARAOKE_FAN3, Karaoke_Dance
	applymovement LOCALID_KARAOKE_HOST, Karaoke_Cheer
	delay 50
	playmoncry VAR_0x8006, CRY_MODE_ROAR_1
	waitmoncry
	waitmovement 0
	playse SE_APPLAUSE
	waitse
	call Karaoke_Points
	fadedefaultbgm
	goto_if_ge VAR_0x8007, 85, Karaoke_Great
	goto_if_ge VAR_0x8007, 72, Karaoke_Good
	msgbox Karaoke_TextFair, MSGBOX_DEFAULT
	goto Karaoke_End
Karaoke_Good:
	msgbox Karaoke_TextGood, MSGBOX_DEFAULT
	goto Karaoke_End
Karaoke_Great:
	msgbox Karaoke_TextGreat, MSGBOX_DEFAULT
	goto_if_set FLAG_KARAOKE_PRIZE, Karaoke_End
	msgbox Karaoke_TextPrize, MSGBOX_DEFAULT
	giveitem ITEM_THROAT_SPRAY
	goto_if_eq VAR_RESULT, FALSE, Karaoke_Full
	setflag FLAG_KARAOKE_PRIZE
	goto Karaoke_End
Karaoke_Full:
	msgbox Karaoke_TextFull, MSGBOX_DEFAULT
	goto Karaoke_End
Karaoke_Egg:
	msgbox Karaoke_TextEgg, MSGBOX_DEFAULT
Karaoke_End:
	releaseall
	end

@ 60 to 99: the better it knows you, the better it sings
Karaoke_Points:
	specialvar VAR_RESULT, GetLeadMonFriendshipScore
	setvar VAR_0x8007, 60
	addvar VAR_0x8007, VAR_RESULT
	addvar VAR_0x8007, VAR_RESULT
	addvar VAR_0x8007, VAR_RESULT
	addvar VAR_0x8007, VAR_RESULT
	addvar VAR_0x8007, VAR_RESULT
	random 10
	addvar VAR_0x8007, VAR_RESULT
	buffernumberstring STR_VAR_2, VAR_0x8007
	msgbox Karaoke_TextPoints, MSGBOX_DEFAULT
	return

Karaoke_Dance:
	face_left
	delay_8
	face_right
	delay_8
	face_down
	delay_8
	jump_in_place_up
	jump_in_place_up
	step_end
Karaoke_Dance2:
	jump_in_place_up
	face_right
	delay_8
	face_down
	delay_8
	face_left
	delay_8
	jump_in_place_up
	step_end
Karaoke_Cheer:
	emote_heart
	jump_in_place_left
	jump_in_place_down
	step_end

Karaoke_Jukebox::
	lockall
	message Karaoke_TextBox
	waitmessage
	dynmultichoice 0, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, Karaoke_Song0, Karaoke_Song1, Karaoke_Song2, Karaoke_Song3, Karaoke_Song4, Karaoke_Song5
	closemessage
	switch VAR_RESULT
	case 0, Karaoke_Play0
	case 1, Karaoke_Play1
	case 2, Karaoke_Play2
	case 3, Karaoke_Play3
	case 4, Karaoke_Play4
	case 5, Karaoke_Play5
	releaseall
	end
Karaoke_Play0:
	fadenewbgm MUS_GAME_CORNER
	goto Karaoke_End
Karaoke_Play1:
	fadenewbgm MUS_LILYCOVE
	goto Karaoke_End
Karaoke_Play2:
	fadenewbgm MUS_CYCLING
	goto Karaoke_End
Karaoke_Play3:
	fadenewbgm MUS_SURF
	goto Karaoke_End
Karaoke_Play4:
	fadenewbgm MUS_MIRROR
	goto Karaoke_End
Karaoke_Play5:
	fadenewbgm MUS_B_ARENA
	goto Karaoke_End

Karaoke_Host::
	msgbox Karaoke_TextHost, MSGBOX_NPC
	end
Karaoke_Bar::
	msgbox Karaoke_TextBar, MSGBOX_NPC
	end
Karaoke_Fan1::
	msgbox Karaoke_TextFan1, MSGBOX_NPC
	end
Karaoke_Fan2::
	msgbox Karaoke_TextFan2, MSGBOX_NPC
	end
Karaoke_Fan3::
	msgbox Karaoke_TextFan3, MSGBOX_NPC
	end

Karaoke_TextMic:
	.string "The microphone is on.\n"
	.string "Let the first POKéMON of your team\l"
	.string "sing?$"
Karaoke_TextUp:
	.string "{STR_VAR_1} steps up to the\n"
	.string "microphone!$"
Karaoke_TextPoints:
	.string "The machine gives {STR_VAR_2} points!$"
Karaoke_TextFair:
	.string "Not every note was a real one, but\n"
	.string "the room had fun.\p"
	.string "They say a POKéMON sings better the\n"
	.string "more it likes you.$"
Karaoke_TextGood:
	.string "People are clapping along! There is\n"
	.string "still a little more in there.$"
Karaoke_TextGreat:
	.string "The whole bar is on its feet!$"
Karaoke_TextPrize:
	.string "HOST: What a voice! Please take this.\n"
	.string "A star has to look after itself.$"
Karaoke_TextFull:
	.string "HOST: Your BAG is full? Come back and\n"
	.string "sing again, it will still be here.$"
Karaoke_TextEgg:
	.string "The EGG wobbles in tune.\n"
	.string "Better wait until it hatches.$"
Karaoke_TextBox:
	.string "What should it play?$"
Karaoke_Song0:
	.string "HOUSE BAND$"
Karaoke_Song1:
	.string "NEON CITY$"
Karaoke_Song2:
	.string "FULL SPEED$"
Karaoke_Song3:
	.string "ON THE WATER$"
Karaoke_Song4:
	.string "SUNSET SKY$"
Karaoke_Song5:
	.string "FIGHT NIGHT$"
Karaoke_TextHost:
	.string "The stage is open all night!\n"
	.string "POKéMON are welcome at the mic.\p"
	.string "Honestly? They are better at it than\n"
	.string "most of us.$"
Karaoke_TextBar:
	.string "One BERRY FIZZ? On the house, if\n"
	.string "your POKéMON sings something.$"
Karaoke_TextFan1:
	.string "We've been here since yesterday! We\n"
	.string "only know three songs!$"
Karaoke_TextFan2:
	.string "The floor lights up when you stand\n"
	.string "still. No, wait. When I'm tired.$"
Karaoke_TextFan3:
	.string "I lost my voice at midnight. Now I\n"
	.string "just clap.$"
