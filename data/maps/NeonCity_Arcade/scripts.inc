NeonCity_Arcade_MapScripts::
	.byte 0

@ The big cabinet: a real game (src/ship_flight.c). The best score stays on the save.
NeonArcade_StarPilot::
	lockall
	buffernumberstring STR_VAR_1, VAR_ARCADE_BEST
	msgbox NeonArcade_TextStarPilot, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NeonArcade_Walk
NeonArcade_Play:
	closemessage
	callnative Script_StarPilot
	waitstate
	copyvar VAR_0x8006, VAR_RESULT
	buffernumberstring STR_VAR_1, VAR_0x8006
	msgbox NeonArcade_TextScore, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, NeonArcade_Play
	call NeonArcade_CheckPrizes
	goto_if_eq VAR_RESULT, FALSE, NeonArcade_Walk
	msgbox NeonArcade_TextPrizeReady, MSGBOX_DEFAULT
NeonArcade_Walk:
	closemessage
	releaseall
	end

@ VAR_RESULT = TRUE when a prize is waiting
NeonArcade_CheckPrizes:
	goto_if_lt VAR_ARCADE_BEST, 500, NeonArcade_NoPrize
	goto_if_unset FLAG_ARCADE_PRIZE_1, NeonArcade_Prize
	goto_if_lt VAR_ARCADE_BEST, 1500, NeonArcade_NoPrize
	goto_if_unset FLAG_ARCADE_PRIZE_2, NeonArcade_Prize
	goto_if_lt VAR_ARCADE_BEST, 3000, NeonArcade_NoPrize
	goto_if_unset FLAG_ARCADE_PRIZE_3, NeonArcade_Prize
NeonArcade_NoPrize:
	setvar VAR_RESULT, FALSE
	return
NeonArcade_Prize:
	setvar VAR_RESULT, TRUE
	return

NeonArcade_Prizes::
	lock
	faceplayer
	call NeonArcade_CheckPrizes
	goto_if_eq VAR_RESULT, TRUE, NeonArcade_Give
	goto_if_set FLAG_ARCADE_PRIZE_3, NeonArcade_AllDone
	msgbox NeonArcade_TextPrizes, MSGBOX_DEFAULT
	release
	end
NeonArcade_AllDone:
	msgbox NeonArcade_TextAllDone, MSGBOX_DEFAULT
	release
	end
NeonArcade_Give:
	msgbox NeonArcade_TextGive, MSGBOX_DEFAULT
	goto_if_unset FLAG_ARCADE_PRIZE_1, NeonArcade_Give1
	goto_if_unset FLAG_ARCADE_PRIZE_2, NeonArcade_Give2
	giveitem ITEM_LUCKY_EGG
	goto_if_eq VAR_RESULT, FALSE, NeonArcade_Full
	setflag FLAG_ARCADE_PRIZE_3
	msgbox NeonArcade_TextAllDone, MSGBOX_DEFAULT
	release
	end
NeonArcade_Give1:
	giveitem ITEM_GREAT_BALL, 5
	goto_if_eq VAR_RESULT, FALSE, NeonArcade_Full
	setflag FLAG_ARCADE_PRIZE_1
	msgbox NeonArcade_TextPrizes, MSGBOX_DEFAULT
	release
	end
NeonArcade_Give2:
	giveitem ITEM_WIDE_LENS
	goto_if_eq VAR_RESULT, FALSE, NeonArcade_Full
	setflag FLAG_ARCADE_PRIZE_2
	msgbox NeonArcade_TextPrizes, MSGBOX_DEFAULT
	release
	end
NeonArcade_Full:
	msgbox NeonArcade_TextFull, MSGBOX_DEFAULT
	release
	end

NeonArcade_Cabinet::
	msgbox NeonArcade_TextCabinet, MSGBOX_SIGN
	end

NeonArcade_Big::
	msgbox NeonArcade_TextBig, MSGBOX_SIGN
	end

NeonArcade_Kid::
	msgbox NeonArcade_TextKid, MSGBOX_NPC
	end

NeonArcade_Man::
	msgbox NeonArcade_TextMan, MSGBOX_NPC
	end

NeonArcade_Lass::
	msgbox NeonArcade_TextLass, MSGBOX_NPC
	end

NeonArcade_OldMan::
	msgbox NeonArcade_TextOldMan, MSGBOX_NPC
	end

NeonArcade_Fan::
	msgbox NeonArcade_TextFan, MSGBOX_NPC
	end

NeonArcade_TextStarPilot:
	.string "STAR PILOT\n"
	.string "Best score: {STR_VAR_1}\p"
	.string "Blast the rocks, grab the orbs.\n"
	.string "Every 2000 mends a shield. Play?$"

NeonArcade_TextScore:
	.string "You scored {STR_VAR_1}!\n"
	.string "One more go?$"

NeonArcade_TextPrizeReady:
	.string "The machine flashes!\n"
	.string "“PRIZE WAITING AT THE COUNTER”$"

NeonArcade_TextPrizes:
	.string "Prizes for STAR PILOT:\n"
	.string "500, 1500 and 3000 points.\p"
	.string "Your best score counts. Come see me\n"
	.string "when you've made it!$"

NeonArcade_TextGive:
	.string "Hold on, I know that score!\n"
	.string "This one's yours, pilot.$"

NeonArcade_TextAllDone:
	.string "You've cleaned out my prizes!\n"
	.string "Now it's all about the record.$"

NeonArcade_TextFull:
	.string "Your BAG is full! I'll keep it here\n"
	.string "for you.$"

NeonArcade_TextCabinet:
	.string "Bright lights and loud music.\n"
	.string "Someone is still playing this one.$"

NeonArcade_TextBig:
	.string "A dance game. Six pads light up, and\n"
	.string "six more. Way too fast!$"

NeonArcade_TextKid:
	.string "Just one more level! …I said that\n"
	.string "an hour ago.$"

NeonArcade_TextMan:
	.string "I was the best in the city until some\n"
	.string "kid with a ship showed up.$"

NeonArcade_TextLass:
	.string "The prize counter is over in the\n"
	.string "corner. I want that egg!$"

NeonArcade_TextOldMan:
	.string "In my day we flew real ships.\n"
	.string "…This is more fun, though.$"

NeonArcade_TextFan:
	.string "Hold A to keep firing! And B makes\n"
	.string "you faster, if you dare.$"
