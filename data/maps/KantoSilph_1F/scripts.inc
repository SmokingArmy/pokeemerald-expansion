KantoSilph_1F_MapScripts::
	.byte 0

KS1_Desk::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KS1_Desk_Later
	msgbox KS1_Desk_1, MSGBOX_DEFAULT
	release
	end
KS1_Desk_Later:
	msgbox KS1_Desk_2, MSGBOX_DEFAULT
	release
	end

KS1_Desk_1:
	.string "W-welcome to SILPH CO. Do you have an\n"
	.string "appointment?\p"
	.string "No? Then run up the stairs while the\n"
	.string "lady in black is not looking!\p"
	.string "The elevator is switched off. The BOSS\n"
	.string "is with our PRESIDENT on the eleventh\l"
	.string "floor.$"

KS1_Desk_2:
	.string "The whole office is cheering. I will\n"
	.string "put you down as “visitor, sky”.$"

KS1_Grunt::
	trainerbattle_single TRAINER_KANTO_LOBBY, KS1_Grunt_In, KS1_Grunt_Out
	msgbox KS1_Grunt_After, MSGBOX_AUTOCLOSE
	end

KS1_Grunt_In:
	.string "The stairs are for TEAM ROCKET only.\n"
	.string "Do I need to draw you a picture?$"

KS1_Grunt_Out:
	.string "I should have drawn a picture!$"

KS1_Grunt_After:
	.string "The PRESIDENT's door needs a CARD KEY.\n"
	.string "The fifth floor lost ours.\l"
	.string "Forget I said that.$"

KS1_Worker::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KS1_Worker_Later
	msgbox KS1_Worker_1, MSGBOX_DEFAULT
	release
	end
KS1_Worker_Later:
	msgbox KS1_Worker_2, MSGBOX_DEFAULT
	release
	end

KS1_Worker_1:
	.string "I hid behind this plant for an hour.\n"
	.string "Then I noticed there is no plant.$"

KS1_Worker_2:
	.string "Back to work! Well. Tomorrow.$"

KS1_Sit::
	msgbox KS1_Sit_Text, MSGBOX_NPC
	end

KS1_Sit_Text:
	.string "I am on my break. I did not see you.\n"
	.string "You did not see me.$"

KS1_Sci::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KS1_Sci_Later
	msgbox KS1_Sci_1, MSGBOX_DEFAULT
	release
	end
KS1_Sci_Later:
	msgbox KS1_Sci_2, MSGBOX_DEFAULT
	release
	end

KS1_Sci_1:
	.string "Your watch! It bends the light around\n"
	.string "it. We cannot build anything like that!\p"
	.string "Which floor made it? The twelfth? We\n"
	.string "do not HAVE a twelfth!$"

KS1_Sci_2:
	.string "A twelfth floor. I will suggest it.$"

KS_Lift::
	msgbox KS_Lift_Text, MSGBOX_SIGN
	end

KS_Lift_Text:
	.string "The elevator is switched off.$"

KS1_Sign::
	msgbox KS1_Sign_Text, MSGBOX_SIGN
	end

KS1_Sign_Text:
	.string "SILPH CO. HEAD OFFICE\n"
	.string "1F$"

KS1_Art::
	msgbox KS1_Art_Text, MSGBOX_SIGN
	end

KS1_Art_Text:
	.string "A painting of the founder. Someone\n"
	.string "drew a moustache on it, with an R.$"

