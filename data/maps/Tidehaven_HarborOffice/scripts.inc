Tidehaven_HarborOffice_MapScripts::
	.byte 0

TideHarbor_Master::
	lock
	faceplayer
	goto_if_eq VAR_TIDEHAVEN_BEACON, 4, TideHarbor_MasterAfter
	goto_if_eq VAR_TIDEHAVEN_BEACON, 3, TideHarbor_MasterThanks
	goto_if_eq VAR_TIDEHAVEN_BEACON, 2, TideHarbor_MasterFound
	goto_if_eq VAR_TIDEHAVEN_BEACON, 1, TideHarbor_MasterWait
	msgbox TideHarbor_Master_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TideHarbor_MasterNo
	setvar VAR_TIDEHAVEN_BEACON, 1
TideHarbor_MasterWait:
	msgbox TideHarbor_Master_Wait, MSGBOX_DEFAULT
	release
	end
TideHarbor_MasterNo:
	msgbox TideHarbor_Master_No, MSGBOX_DEFAULT
	release
	end
TideHarbor_MasterFound:
	msgbox TideHarbor_Master_Found, MSGBOX_DEFAULT
	release
	end
TideHarbor_MasterThanks:
	msgbox TideHarbor_Master_Thanks, MSGBOX_DEFAULT
	giveitem ITEM_DIVE_BALL, 5
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	addmoney 2000
	playse SE_SHOP
	setvar VAR_TIDEHAVEN_BEACON, 4
TideHarbor_MasterAfter:
	msgbox TideHarbor_Master_After, MSGBOX_DEFAULT
	release
	end

TideHarbor_Master_Ask:
	.string "I run this harbor, and it is stuck.\p"
	.string "The lighthouse went dark. Its new\n"
	.string "LENS fell off the supply boat.\p"
	.string "The tide must have carried it to the\n"
	.string "beach up north. Will you look?$"

TideHarbor_Master_Wait:
	.string "Check the beach on ROUTE 103,\n"
	.string "close to the water.\p"
	.string "Then take the LENS to the keeper\n"
	.string "in the lighthouse.$"

TideHarbor_Master_No:
	.string "I understand. The boats will wait.\n"
	.string "They are good at that now.$"

TideHarbor_Master_Found:
	.string "You found it? In one piece?\n"
	.string "Quick, the keeper needs it!$"

TideHarbor_Master_Thanks:
	.string "The light is on! Every captain in\n"
	.string "the harbor is cheering for you.\p"
	.string "This is from all of us.$"

TideHarbor_Master_After:
	.string "The harbor is awake again,\n"
	.string "thanks to you.$"

TideHarbor_Engineer::
	msgbox TideHarbor_Engineer_Text, MSGBOX_NPC
	end

TideHarbor_Engineer_Text:
	.string "This hull is for speed. That one is\n"
	.string "for storms. I sleep in the third.$"

TideHarbor_Worker::
	msgbox TideHarbor_Worker_Text, MSGBOX_NPC
	end

TideHarbor_Worker_Text:
	.string "Funny thing. The old signal station\n"
	.string "up the coast hums at night.\p"
	.string "Nobody has worked there in years.$"

TideHarbor_Builder::
	msgbox TideHarbor_Builder_Text, MSGBOX_NPC
	end

TideHarbor_Builder_Text:
	.string "Measure twice, cut once.\n"
	.string "Or cut twice and build a raft.$"

