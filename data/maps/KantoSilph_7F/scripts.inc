KantoSilph_7F_MapScripts::
	.byte 0

KS7_Red::
	lock
	faceplayer
	msgbox KS7_Red_1, MSGBOX_DEFAULT
	closemessage
	delay 20
	msgbox KS7_Red_2, MSGBOX_DEFAULT
	closemessage
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox KS7_Red_3, MSGBOX_DEFAULT
	release
	end

KS7_Red_1:
	.string "…$"

KS7_Red_2:
	.string "……\p"
	.string "The boy in the red cap looks at your\n"
	.string "POKéMON. He opens his bag.$"

KS7_Red_3:
	.string "Your POKéMON are full of energy again!\p"
	.string "He nods at the other warp pad.\n"
	.string "…$"

KS7_Lapras::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KS7_Lapras_Later
	msgbox KS7_Lapras_1, MSGBOX_DEFAULT
	release
	end
KS7_Lapras_Later:
	msgbox KS7_Lapras_2, MSGBOX_DEFAULT
	release
	end

KS7_Lapras_1:
	.string "The boy came in just before you. I\n"
	.string "gave him my LAPRAS. Not one word!\p"
	.string "But he smiled. I think. The cap makes\n"
	.string "it hard to see.$"

KS7_Lapras_2:
	.string "He went after you, up to the office.\n"
	.string "He was too late for the first time in\l"
	.string "his life. You should have seen him!$"

KS7_StopA::
	msgbox KS7_StopA_Text, MSGBOX_NPC
	end

KS7_StopA_Text:
	.string "These stairs are closed. BOSS's orders.$"

KS7_StopB::
	msgbox KS7_StopB_Text, MSGBOX_NPC
	end

KS7_StopB_Text:
	.string "What he said. The BOSS takes his\n"
	.string "private pad. So can you. No, wait. You\l"
	.string "can NOT!$"

KS7_GruntA::
	trainerbattle_single TRAINER_KANTO_SEVEN_A, KS7_GruntA_In, KS7_GruntA_Out
	msgbox KS7_GruntA_After, MSGBOX_AUTOCLOSE
	end

KS7_GruntA_In:
	.string "Up here? How did you get past the\n"
	.string "others?$"

KS7_GruntA_Out:
	.string "Oh. That is how.$"

KS7_GruntA_After:
	.string "A man came to see the BOSS last week.\n"
	.string "No name. I never saw his face.\p"
	.string "He told him about doors between worlds.\n"
	.string "We all laughed. The BOSS did not.$"

KS7_GruntB::
	trainerbattle_single TRAINER_KANTO_SEVEN_B, KS7_GruntB_In, KS7_GruntB_Out
	msgbox KS7_GruntB_After, MSGBOX_AUTOCLOSE
	end

KS7_GruntB_In:
	.string "You are too young to work here. And\n"
	.string "too colorful!$"

KS7_GruntB_Out:
	.string "Too strong as well!$"

KS7_GruntB_After:
	.string "We were told to look for purple light.\n"
	.string "What for? Nobody tells me anything!$"

KS7_WorkerF::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KS7_WorkerF_Later
	msgbox KS7_WorkerF_1, MSGBOX_DEFAULT
	release
	end
KS7_WorkerF_Later:
	msgbox KS7_WorkerF_2, MSGBOX_DEFAULT
	release
	end

KS7_WorkerF_1:
	.string "We are the ones who invent things. They\n"
	.string "want us to invent for THEM.$"

KS7_WorkerF_2:
	.string "Coffee for everybody! You too!$"

KS7_Worker::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KS7_Worker_Later
	msgbox KS7_Worker_1, MSGBOX_DEFAULT
	release
	end
KS7_Worker_Later:
	msgbox KS7_Worker_2, MSGBOX_DEFAULT
	release
	end

KS7_Worker_1:
	.string "I am working very slowly. That is how\n"
	.string "I fight.$"

KS7_Worker_2:
	.string "Now I can work fast again. What a pity.$"

KS7_Sci::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KS7_Sci_Later
	msgbox KS7_Sci_1, MSGBOX_DEFAULT
	release
	end
KS7_Sci_Later:
	msgbox KS7_Sci_2, MSGBOX_DEFAULT
	release
	end

KS7_Sci_1:
	.string "One of them put a hole in time and\n"
	.string "space on our order list.\p"
	.string "Next to the paper clips.$"

KS7_Sci_2:
	.string "I crossed it off. We still need the\n"
	.string "paper clips.$"

KS7_Item1::
	finditem ITEM_RARE_CANDY
	end

KS7_Sign::
	msgbox KS7_Sign_Text, MSGBOX_SIGN
	end

KS7_Sign_Text:
	.string "SILPH CO. HEAD OFFICE\n"
	.string "7F$"

KS7_Computer::
	msgbox KS7_Computer_Text, MSGBOX_SIGN
	end

KS7_Computer_Text:
	.string "Mail to all: “Whoever eats my lunch:\n"
	.string "I know it is you, DAVE.”$"

