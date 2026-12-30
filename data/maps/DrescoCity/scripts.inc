DrescoCity_MapScripts::
	.byte 0

DrescoCity_RoadClosed::
	lockall
	msgbox DrescoCity_Text_RoadClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, DrescoCity_Movement_StepBack
	waitmovement 0
	releaseall
	end
DrescoCity_Movement_StepBack:
	walk_left
	step_end
DrescoCity_Text_RoadClosed:
	.string "The road is closed for repairs.\n"
	.string "ROUTE 102 is through the GATE.$"
DrescoCity_Npc0::
	msgbox DrescoCity_TextNpc0, MSGBOX_NPC
	end
DrescoCity_TextNpc0:
	.string "You lost? Everybody gets lost their\n"
	.string "first day in DRESCO.$"
DrescoCity_Npc1::
	msgbox DrescoCity_TextNpc1, MSGBOX_NPC
	end
DrescoCity_TextNpc1:
	.string "They say this city never sleeps.\n"
	.string "My upstairs neighbor sure does not!$"
DrescoCity_Npc2::
	trainerbattle_single TRAINER_DRESCO_ACE, DrescoCity_Npc2_Hi, DrescoCity_Npc2_Lose
	msgbox DrescoCity_Npc2_After, MSGBOX_AUTOCLOSE
	end

DrescoCity_Npc2_Hi:
	.string "Next bucket wins! You want in?\n"
	.string "Then beat my team first!$"

DrescoCity_Npc2_Lose:
	.string "Air ball…$"

DrescoCity_Npc2_After:
	.string "Okay, you can play. But you are on\n"
	.string "his side.$"

DrescoCity_Npc3::
	trainerbattle_single TRAINER_DRESCO_TREY, DrescoCity_Npc3_Hi, DrescoCity_Npc3_Lose
	msgbox DrescoCity_Npc3_After, MSGBOX_AUTOCLOSE
	end

DrescoCity_Npc3_Hi:
	.string "He says “next bucket wins” every\n"
	.string "single time. I just want to run!$"

DrescoCity_Npc3_Lose:
	.string "Out of breath!$"

DrescoCity_Npc3_After:
	.string "Best court in DRESCO, and it is free.\n"
	.string "You cannot beat that.$"

DrescoCity_Npc4::
	lock
	faceplayer
	goto_if_unset FLAG_MISSION_LUNCH_ACTIVE, DrescoCity_Npc4Plain
	goto_if_set FLAG_LUNCH_1, DrescoCity_Npc4Plain
	msgbox DrescoCity_Npc4_Lunch, MSGBOX_DEFAULT
	setflag FLAG_LUNCH_1
	addvar VAR_LUNCH_COUNT, 1
	playse SE_PIN
	msgbox DrescoCity_Npc4_Thanks, MSGBOX_DEFAULT
	goto_if_ge VAR_LUNCH_COUNT, 3, DrescoCity_LunchAll
	release
	end
DrescoCity_Npc4Plain:
	msgbox DrescoCity_TextNpc4, MSGBOX_DEFAULT
	release
	end
DrescoCity_Npc4_Lunch:
	.string "Is that my egg and cheese? Finally!$"

DrescoCity_Npc4_Thanks:
	.string "Extra pickles! He never forgets.$"

DrescoCity_TextNpc4:
	.string "Nobody has opened that red door in\n"
	.string "years. So why is a light on upstairs?$"

DrescoCity_Npc5::
	msgbox DrescoCity_TextNpc5, MSGBOX_NPC
	end
DrescoCity_TextNpc5:
	.string "The GYM is always packed on\n"
	.string "weekends.$"
DrescoCity_Npc6::
	lock
	faceplayer
	goto_if_set FLAG_MISSION_LUNCH_DONE, DrescoCity_LunchShop
	goto_if_ge VAR_LUNCH_COUNT, 3, DrescoCity_LunchReward
	goto_if_set FLAG_MISSION_LUNCH_ACTIVE, DrescoCity_LunchWait
	msgbox DrescoCity_Lunch_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, DrescoCity_LunchNo
	setflag FLAG_MISSION_LUNCH_ACTIVE
	msgbox DrescoCity_Lunch_Yes, MSGBOX_DEFAULT
	release
	end
DrescoCity_LunchNo:
	msgbox DrescoCity_Lunch_No, MSGBOX_DEFAULT
	release
	end
DrescoCity_LunchWait:
	msgbox DrescoCity_Lunch_Wait, MSGBOX_DEFAULT
	release
	end
DrescoCity_LunchReward:
	msgbox DrescoCity_Lunch_Thanks, MSGBOX_DEFAULT
	giveitem ITEM_QUICK_CLAW
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	addmoney 1500
	playse SE_SHOP
	setflag FLAG_MISSION_LUNCH_DONE
	msgbox DrescoCity_Lunch_After, MSGBOX_DEFAULT
	release
	end
DrescoCity_LunchShop:
	message DrescoCity_Lunch_Shop
	waitmessage
	pokemart DrescoCity_LunchItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end
	.align 2
DrescoCity_LunchItems:
	.2byte ITEM_FRESH_WATER
	.2byte ITEM_LEMONADE
	.2byte ITEM_ORAN_BERRY
	.2byte ITEM_PECHA_BERRY
	.2byte ITEM_CHERI_BERRY
	pokemartlistend

DrescoCity_LunchAll:
	playfanfare MUS_OBTAIN_ITEM
	message DrescoCity_Lunch_All
	waitfanfare
	waitbuttonpress
	release
	end

DrescoCity_Lunch_Ask:
	.string "Best sandwich on the block! And the\n"
	.string "slowest delivery. My bike is broken.\p"
	.string "Three lunches are getting cold. You\n"
	.string "have fast legs. Help me out?$"

DrescoCity_Lunch_Yes:
	.string "You are a lifesaver!\p"
	.string "One for the lady by the red door.\n"
	.string "One for the kid behind the court.\p"
	.string "And one for the fisherman down by\n"
	.string "the water. Go, go!$"

DrescoCity_Lunch_No:
	.string "Then I hope they like it cold.$"

DrescoCity_Lunch_Wait:
	.string "The red door, the court, and the\n"
	.string "waterfront. Do not eat them!$"

DrescoCity_Lunch_Thanks:
	.string "All three? Still warm?!\n"
	.string "You are faster than my bike ever was.\p"
	.string "Here, my cousin swears by this.$"

DrescoCity_Lunch_After:
	.string "Come by any time. For you I open the\n"
	.string "good fridge.$"

DrescoCity_Lunch_Shop:
	.string "My favorite courier! Hungry?$"

DrescoCity_Lunch_All:
	.string "All three lunches delivered!\n"
	.string "Go back to the sandwich man.$"

DrescoCity_Npc7::
	lock
	faceplayer
	goto_if_unset FLAG_MISSION_LUNCH_ACTIVE, DrescoCity_Npc7Plain
	goto_if_set FLAG_LUNCH_3, DrescoCity_Npc7Plain
	msgbox DrescoCity_Npc7_Lunch, MSGBOX_DEFAULT
	setflag FLAG_LUNCH_3
	addvar VAR_LUNCH_COUNT, 1
	playse SE_PIN
	msgbox DrescoCity_Npc7_Thanks, MSGBOX_DEFAULT
	goto_if_ge VAR_LUNCH_COUNT, 3, DrescoCity_LunchAll
	release
	end
DrescoCity_Npc7Plain:
	msgbox DrescoCity_TextNpc7, MSGBOX_DEFAULT
	release
	end
DrescoCity_Npc7_Lunch:
	.string "Tuna? You brought a fisherman…tuna?$"

DrescoCity_Npc7_Thanks:
	.string "Ha! Perfect. Best catch of the day.$"

DrescoCity_TextNpc7:
	.string "You can catch more than old boots\n"
	.string "out here. Sometimes.$"

DrescoCity_Npc8::
	msgbox DrescoCity_TextNpc8, MSGBOX_NPC
	end
DrescoCity_TextNpc8:
	.string "I walk to the water every evening.\n"
	.string "It clears my head.$"
DrescoCity_Npc9::
	lock
	faceplayer
	goto_if_unset FLAG_MISSION_LUNCH_ACTIVE, DrescoCity_Npc9Plain
	goto_if_set FLAG_LUNCH_2, DrescoCity_Npc9Plain
	msgbox DrescoCity_Npc9_Lunch, MSGBOX_DEFAULT
	setflag FLAG_LUNCH_2
	addvar VAR_LUNCH_COUNT, 1
	playse SE_PIN
	msgbox DrescoCity_Npc9_Thanks, MSGBOX_DEFAULT
	goto_if_ge VAR_LUNCH_COUNT, 3, DrescoCity_LunchAll
	release
	end
DrescoCity_Npc9Plain:
	msgbox DrescoCity_TextNpc9, MSGBOX_DEFAULT
	release
	end
DrescoCity_Npc9_Lunch:
	.string "Lunch! I was about to eat my\n"
	.string "basketball.$"

DrescoCity_Npc9_Thanks:
	.string "Thank you! Mmf. Fank you.$"

DrescoCity_TextNpc9:
	.string "Watch the cars! They never stop for\n"
	.string "anybody.$"

DrescoCity_GymClosed::
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 0, DrescoCity_GymStillClosed
	lockall
	warp MAP_DRESCO_CITY_GYM, 8, 15
	waitstate
	releaseall
	end
DrescoCity_GymStillClosed:
	msgbox DrescoCity_TextGymClosed, MSGBOX_SIGN
	end
DrescoCity_TextGymClosed:
	.string "DRESCO CITY GYM\n"
	.string "Closed until further notice.$"

DrescoCity_Reporter::
	msgbox DrescoCity_Reporter_Text, MSGBOX_NPC
	end

DrescoCity_Reporter_Text:
	.string "We are live in front of the DRESCO\n"
	.string "GYM! And behind me…nothing happens.\p"
	.string "Yet! Stay with us!$"

DrescoCity_Camera::
	msgbox DrescoCity_Camera_Text, MSGBOX_NPC
	end

DrescoCity_Camera_Text:
	.string "Do not look into the lens.\p"
	.string "You looked.$"

DrescoCity_Runner::
	msgbox DrescoCity_Runner_Text, MSGBOX_NPC
	end

DrescoCity_Runner_Text:
	.string "One end of the water to the other!\n"
	.string "Forty times! Thirty-one to go!$"

DrescoCity_Kid::
	msgbox DrescoCity_Kid_Text, MSGBOX_NPC
	end

DrescoCity_Kid_Text:
	.string "We are playing copycat. I whistle,\n"
	.string "it whistles. It is winning.$"

DrescoCity_Bird::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_SKITWREN, CRY_MODE_NORMAL
	msgbox DrescoCity_Bird_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

DrescoCity_Bird_Text:
	.string "SKITWREN: Tweet-tweeeet!$"

DrescoCity_Gecurl::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_GECURL, CRY_MODE_NORMAL
	msgbox DrescoCity_Gecurl_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

DrescoCity_Gecurl_Text:
	.string "GECURL: Prrrl.$"

DrescoCity_CatLady::
	msgbox DrescoCity_CatLady_Text, MSGBOX_NPC
	end

DrescoCity_CatLady_Text:
	.string "She picks the way, I pay for the\n"
	.string "snacks. A fair deal.$"

DrescoCity_Artist::
	msgbox DrescoCity_Artist_Text, MSGBOX_NPC
	end

DrescoCity_Artist_Text:
	.string "Every window has its own light.\n"
	.string "I have painted two hundred so far.\p"
	.string "There are only nine thousand left.$"

DrescoCity_RoadWorker::
	msgbox DrescoCity_RoadWorker_Text, MSGBOX_NPC
	end

DrescoCity_RoadWorker_Text:
	.string "New pipes under the whole street.\n"
	.string "It will take a week.\p"
	.string "I said that last month, too.$"

DrescoCity_Office::
	msgbox DrescoCity_Office_Text, MSGBOX_NPC
	end

DrescoCity_Office_Text:
	.string "Coffee, meeting, coffee, meeting.\n"
	.string "I dream of tall grass.$"

DrescoCity_Courier::
	msgbox DrescoCity_Courier_Text, MSGBOX_NPC
	end

DrescoCity_Courier_Text:
	.string "Letters for ROUTE 102, letters for\n"
	.string "TIDEHAVEN… I do it all on foot.\p"
	.string "The GATE down the street is the\n"
	.string "fastest way out of town.$"

DrescoCity_BenchMan::
	msgbox DrescoCity_BenchMan_Text, MSGBOX_NPC
	end

DrescoCity_BenchMan_Text:
	.string "Sit down for a minute, kid.\p"
	.string "You hear that? Waves on one side,\n"
	.string "horns on the other. That is home.$"

