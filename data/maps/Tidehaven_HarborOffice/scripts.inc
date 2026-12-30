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

@ The engineer sends the player out to the Signal Platform once the Tide Badge is won
@ The engineer sends the player out to the Signal Platform once the Tide Badge is won
@ The engineer sends the player out to the Signal Platform once the Tide Badge is won
@ The engineer sends the player out to the Signal Platform once the Tide Badge is won
TideHarbor_Engineer::
	lock
	faceplayer
	goto_if_ge VAR_SIGNAL_STATE, 5, TideHarbor_EngineerDone
	goto_if_eq VAR_SIGNAL_STATE, 4, TideHarbor_EngineerThanks
	goto_if_ge VAR_SIGNAL_STATE, 1, TideHarbor_EngineerWait
	goto_if_set FLAG_BADGE03_GET, TideHarbor_EngineerAsk
	msgbox TideHarbor_Engineer_Text, MSGBOX_DEFAULT
	release
	end
TideHarbor_EngineerAsk:
	msgbox TideHarbor_Engineer_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TideHarbor_EngineerNo
	goto_if_set FLAG_HOVERBOARD, TideHarbor_EngineerHasBoard
	msgbox TideHarbor_Engineer_Board, MSGBOX_DEFAULT
	giveitem ITEM_HOVERBOARD
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setflag FLAG_HOVERBOARD
	msgbox TideHarbor_Engineer_HowTo, MSGBOX_DEFAULT
	goto TideHarbor_EngineerGo
TideHarbor_EngineerHasBoard:
	msgbox TideHarbor_Engineer_HasBoard, MSGBOX_DEFAULT
TideHarbor_EngineerGo:
	setvar VAR_SIGNAL_STATE, 1
	setvar VAR_FRIEND_STATE, 5
	setflag FLAG_CALL_HARBOR
	setflag FLAG_MISSION_PLATFORM_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 6
	playfanfare MUS_OBTAIN_ITEM
	message TideHarbor_Engineer_Mission
	waitfanfare
	waitbuttonpress
TideHarbor_EngineerWait:
	msgbox TideHarbor_Engineer_Wait, MSGBOX_DEFAULT
	release
	end
TideHarbor_EngineerNo:
	msgbox TideHarbor_Engineer_No, MSGBOX_DEFAULT
	release
	end
TideHarbor_EngineerThanks:
	msgbox TideHarbor_Engineer_Thanks, MSGBOX_DEFAULT
	giveitem ITEM_MAGNET
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	addmoney 4000
	playse SE_SHOP
	setvar VAR_SIGNAL_STATE, 5
	setflag FLAG_MISSION_PLATFORM_DONE
	setflag FLAG_MISSION_RECORDING_ACTIVE
	setvar VAR_NEXUS_TRACKED_MISSION, 7
TideHarbor_EngineerDone:
	msgbox TideHarbor_Engineer_Done, MSGBOX_DEFAULT
	release
	end

TideHarbor_Engineer_Text:
	.string "This hull is for speed. That one is\n"
	.string "for storms. I sleep in the third.$"

TideHarbor_Engineer_Ask:
	.string "You are the one with the TIDE BADGE!\n"
	.string "I need a trainer.\p"
	.string "I sent a crew to the old SIGNAL\n"
	.string "PLATFORM. Then the fog came in, and\l"
	.string "its lights went out.\p"
	.string "No boat gets past the rocks without\n"
	.string "them. Will you go and look?$"

TideHarbor_Engineer_No:
	.string "I see. Come back if you change your\n"
	.string "mind. They have food for a few days.$"

TideHarbor_Engineer_Board:
	.string "You need something that floats over\n"
	.string "the rocks. Wait here.\p"
	.string "We built this HOVERBOARD for our own\n"
	.string "people. Bring them back, and it is\l"
	.string "yours.$"

TideHarbor_Engineer_HowTo:
	.string "Stand at the water and press A.\n"
	.string "It holds you up. Usually.$"

TideHarbor_Engineer_HasBoard:
	.string "And you have a HOVERBOARD already?\n"
	.string "You were made for this job.$"

TideHarbor_Engineer_Mission:
	.string "New mission: THE SILENT PLATFORM$"

TideHarbor_Engineer_Wait:
	.string "Ride straight south from the piers,\n"
	.string "out past the last rocks.\p"
	.string "Three buoys feed the platform. Get\n"
	.string "them burning again.$"

TideHarbor_Engineer_Thanks:
	.string "The boat just came in. Everyone is\n"
	.string "safe, and laughing about it!\p"
	.string "Take this. It came off the old\n"
	.string "antenna. You have earned it.$"

TideHarbor_Engineer_Done:
	.string "We can see your three blue lights\n"
	.string "from the pier every night now.$"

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

