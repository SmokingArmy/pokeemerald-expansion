Thalassa_Hall_MapScripts::
	.byte 0

ThalHall_Post::
	lockall
	goto_if_ge VAR_THALASSA_STATE, 4, ThalHall_PostAgain
	msgbox ThalHall_1, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, ThalHall_End
	closemessage
	fadeoutbgm 1
	playse SE_CLICK
	delay 30
	playse SE_PIN
	delay 50
	msgbox ThalHall_2, MSGBOX_DEFAULT
	msgbox ThalHall_3, MSGBOX_DEFAULT
	msgbox ThalHall_4, MSGBOX_DEFAULT
	closemessage
	playse SE_M_HYPER_BEAM2
	delay 40
	msgbox ThalHall_5, MSGBOX_DEFAULT
	closemessage
	delay 50
	setvar VAR_THALASSA_STATE, 4
	call Nexus_Ring
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	call Friend_FaceSet
	msgbox ThalHall_6, MSGBOX_DEFAULT
	hidemugshot
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox ThalHall_7, MSGBOX_DEFAULT
	hidemugshot
	call Friend_FaceHappy
	msgbox ThalHall_8, MSGBOX_DEFAULT
	call Nexus_HangUp
	setflag FLAG_MISSION_BELOW_DONE
	fadeinbgm 1
ThalHall_End:
	closemessage
	releaseall
	end
ThalHall_PostAgain:
	msgbox ThalHall_9, MSGBOX_DEFAULT
	releaseall
	end

ThalHall_1:
	.string "A machine, built into an old altar.\n"
	.string "A light is blinking: NEW MESSAGE.\p"
	.string "Listen to it?$"

ThalHall_2:
	.string "VOICE: …is this on? Good. Hello to\n"
	.string "whoever swam all the way down here.\p"
	.string "I am a surveyor. I went out to look\n"
	.string "after a station that had gone quiet.$"

ThalHall_3:
	.string "VOICE: I found it. I also found out\n"
	.string "that the way back is gone. It closed\l"
	.string "behind me like a door.\p"
	.string "I am fine. I have air, soup and a very\n"
	.string "bad book.$"

ThalHall_4:
	.string "VOICE: If you can hear this, here is\n"
	.string "where I am. Write it down.\p"
	.string "Seven, seven, zero, dash, three…$"

ThalHall_5:
	.string "Kssshhht… The message ends there.$"

ThalHall_6:
	.string "{PLAYER}? The PROFESSOR put me on the\n"
	.string "line. We heard all of it.\p"
	.string "That's his voice. I know it is.\p"
	.string "For the first time since he left, I\n"
	.string "know he's still out there.$"

ThalHall_7:
	.string "PROFESSOR: Seven, seven, zero, dash,\n"
	.string "three. That is half an address.\p"
	.string "Half is a lot more than nothing.\n"
	.string "I will search every chart I have.\p"
	.string "Come home safely, {PLAYER}. And thank\n"
	.string "you.$"

ThalHall_8:
	.string "He is alive AND he complains about a\n"
	.string "book. That is so him.\p"
	.string "We are going to get him. You and me.$"

ThalHall_9:
	.string "“Seven, seven, zero, dash, three…”\p"
	.string "You know the message by heart now.$"

ThalHall_M1::
	msgbox ThalHall_M1_Text, MSGBOX_SIGN
	end

ThalHall_M1_Text:
	.string "A white city in the sun. Children fly\n"
	.string "kites from the roofs.$"

ThalHall_M2::
	msgbox ThalHall_M2_Text, MSGBOX_SIGN
	end

ThalHall_M2_Text:
	.string "The water rises, step by step. The\n"
	.string "people carry lamps, not swords.$"

ThalHall_M3::
	msgbox ThalHall_M3_Text, MSGBOX_SIGN
	end

ThalHall_M3_Text:
	.string "Great domes of glass. Everybody helps\n"
	.string "to blow the first bubble.$"

ThalHall_M4::
	msgbox ThalHall_M4_Text, MSGBOX_SIGN
	end

ThalHall_M4_Text:
	.string "A door stands open on the sea floor.\n"
	.string "Somebody steps out of the light.\p"
	.string "The paint of this one is still fresh.$"

ThalHall_Pool::
	msgbox ThalHall_Pool_Text, MSGBOX_SIGN
	end

ThalHall_Pool_Text:
	.string "The water glows. Little fish write\n"
	.string "slow circles into it.$"

