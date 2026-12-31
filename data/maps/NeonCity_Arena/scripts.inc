NeonCity_Arena_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, NeonArena_OnTransition
	.byte 0

NeonArena_OnTransition:
	setflag FLAG_TEMP_11
	end

NeonArena_Desk::
	lock
	faceplayer
	message NeonArena_TextWelcome
	waitmessage
	goto_if_unset FLAG_BADGE02_GET, NeonArena_ChooseTwo
	dynmultichoice 16, 1, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, NeonArena_OptNovice, NeonArena_OptPro, NeonArena_OptStar, NeonArena_OptNo
	switch VAR_RESULT
	case 0, NeonArena_NOVICE
	case 1, NeonArena_PRO
	case 2, NeonArena_STAR
	goto NeonArena_Later

NeonArena_ChooseTwo:
	dynmultichoice 16, 3, FALSE, 3, 0, DYN_MULTICHOICE_CB_NONE, NeonArena_OptNovice, NeonArena_OptPro, NeonArena_OptNo
	switch VAR_RESULT
	case 0, NeonArena_NOVICE
	case 1, NeonArena_PRO
	goto NeonArena_Later

NeonArena_Later:
	msgbox NeonArena_TextLater, MSGBOX_DEFAULT
	release
	end

NeonArena_WalkIn:
	msgbox NeonArena_TextGo, MSGBOX_DEFAULT
	closemessage
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	hidefollower
	applymovement LOCALID_PLAYER, NeonArena_Move_ToRing
	waitmovement 0
	setflag FLAG_NO_WHITEOUT
	return

NeonArena_RivalIn:
	playse SE_DOOR
	addobject LOCALID_ARENA_RIVAL
	applymovement LOCALID_ARENA_RIVAL, NeonArena_Move_RivalIn
	waitmovement 0
	return

NeonArena_RivalOut:
	playse SE_APPLAUSE
	applymovement LOCALID_ARENA_RIVAL, NeonArena_Move_RivalOut
	waitmovement 0
	removeobject LOCALID_ARENA_RIVAL
	return

NeonArena_Lost:
	clearflag FLAG_NO_WHITEOUT
	special HealPlayerParty
	msgbox NeonArena_TextLost, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, NeonArena_Move_Back
	applymovement LOCALID_ARENA_RIVAL, NeonArena_Move_RivalOut
	waitmovement 0
	removeobject LOCALID_ARENA_RIVAL
	releaseall
	end

NeonArena_NOVICE:
	call NeonArena_WalkIn
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_YOUNGSTER
	call NeonArena_RivalIn
	msgbox NeonArena_TextNOVICE1, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ARENA_NOVICE_1, NeonArena_TextNOVICE1Lose
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, NeonArena_Lost
	cleartrainerflag TRAINER_ARENA_NOVICE_1
	call NeonArena_RivalOut
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_LASS
	call NeonArena_RivalIn
	msgbox NeonArena_TextNOVICE2, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ARENA_NOVICE_2, NeonArena_TextNOVICE2Lose
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, NeonArena_Lost
	cleartrainerflag TRAINER_ARENA_NOVICE_2
	call NeonArena_RivalOut
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_CAMPER
	call NeonArena_RivalIn
	msgbox NeonArena_TextNOVICE3, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ARENA_NOVICE_3, NeonArena_TextNOVICE3Lose
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, NeonArena_Lost
	cleartrainerflag TRAINER_ARENA_NOVICE_3
	call NeonArena_RivalOut
	clearflag FLAG_NO_WHITEOUT
	special HealPlayerParty
	playfanfare MUS_OBTAIN_B_POINTS
	message NeonArena_TextWon
	waitmessage
	waitfanfare
	addmoney 500
	msgbox NeonArena_TextPayNOVICE, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, NeonArena_Move_Back
	waitmovement 0
	goto_if_set FLAG_ARENA_PRIZE_1, NeonArena_Done
	msgbox NeonArena_TextPrize, MSGBOX_DEFAULT
	giveitem ITEM_SILK_SCARF
	goto_if_eq VAR_RESULT, FALSE, NeonArena_Done
	setflag FLAG_ARENA_PRIZE_1
	goto NeonArena_Done

NeonArena_PRO:
	call NeonArena_WalkIn
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_BLACK_BELT
	call NeonArena_RivalIn
	msgbox NeonArena_TextPRO1, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ARENA_PRO_1, NeonArena_TextPRO1Lose
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, NeonArena_Lost
	cleartrainerflag TRAINER_ARENA_PRO_1
	call NeonArena_RivalOut
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_BEAUTY
	call NeonArena_RivalIn
	msgbox NeonArena_TextPRO2, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ARENA_PRO_2, NeonArena_TextPRO2Lose
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, NeonArena_Lost
	cleartrainerflag TRAINER_ARENA_PRO_2
	call NeonArena_RivalOut
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_EXPERT_M
	call NeonArena_RivalIn
	msgbox NeonArena_TextPRO3, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ARENA_PRO_3, NeonArena_TextPRO3Lose
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, NeonArena_Lost
	cleartrainerflag TRAINER_ARENA_PRO_3
	call NeonArena_RivalOut
	clearflag FLAG_NO_WHITEOUT
	special HealPlayerParty
	playfanfare MUS_OBTAIN_B_POINTS
	message NeonArena_TextWon
	waitmessage
	waitfanfare
	addmoney 1500
	msgbox NeonArena_TextPayPRO, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, NeonArena_Move_Back
	waitmovement 0
	goto_if_set FLAG_ARENA_PRIZE_2, NeonArena_Done
	msgbox NeonArena_TextPrize, MSGBOX_DEFAULT
	giveitem ITEM_SCOPE_LENS
	goto_if_eq VAR_RESULT, FALSE, NeonArena_Done
	setflag FLAG_ARENA_PRIZE_2
	goto NeonArena_Done

NeonArena_STAR:
	call NeonArena_WalkIn
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_GENTLEMAN
	call NeonArena_RivalIn
	msgbox NeonArena_TextSTAR1, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ARENA_STAR_1, NeonArena_TextSTAR1Lose
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, NeonArena_Lost
	cleartrainerflag TRAINER_ARENA_STAR_1
	call NeonArena_RivalOut
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_HEX_MANIAC
	call NeonArena_RivalIn
	msgbox NeonArena_TextSTAR2, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ARENA_STAR_2, NeonArena_TextSTAR2Lose
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, NeonArena_Lost
	cleartrainerflag TRAINER_ARENA_STAR_2
	call NeonArena_RivalOut
	setvar VAR_OBJ_GFX_ID_0, OBJ_EVENT_GFX_ARENA_STAR
	call NeonArena_RivalIn
	msgbox NeonArena_TextSTAR3, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_ARENA_STAR_3, NeonArena_TextSTAR3Lose
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_ne VAR_RESULT, B_OUTCOME_WON, NeonArena_Lost
	cleartrainerflag TRAINER_ARENA_STAR_3
	call NeonArena_RivalOut
	clearflag FLAG_NO_WHITEOUT
	special HealPlayerParty
	playfanfare MUS_OBTAIN_B_POINTS
	message NeonArena_TextWon
	waitmessage
	waitfanfare
	addmoney 4000
	msgbox NeonArena_TextPaySTAR, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, NeonArena_Move_Back
	waitmovement 0
	goto_if_set FLAG_ARENA_PRIZE_3, NeonArena_Done
	msgbox NeonArena_TextPrize, MSGBOX_DEFAULT
	giveitem ITEM_LIFE_ORB
	goto_if_eq VAR_RESULT, FALSE, NeonArena_Done
	setflag FLAG_ARENA_PRIZE_3
	goto NeonArena_Done

NeonArena_Done:
	closemessage
	releaseall
	end

NeonArena_Move_ToRing:
	walk_right
	walk_right
	walk_up
	walk_up
	walk_up
	step_end

NeonArena_Move_Back:
	walk_down
	walk_down
	walk_down
	step_end

NeonArena_Move_RivalIn:
	walk_down
	walk_down
	walk_down
	step_end

NeonArena_Move_RivalOut:
	walk_up
	walk_up
	walk_up
	step_end

NeonArena_Veteran::
	msgbox NeonArena_TextVeteran, MSGBOX_NPC
	end

NeonArena_Kid::
	msgbox NeonArena_TextKid, MSGBOX_NPC
	end

NeonArena_Drinks::
	msgbox NeonArena_TextDrinks, MSGBOX_SIGN
	end

NeonArena_OptNovice:
	.string "NOVICE CLASS$"

NeonArena_OptPro:
	.string "PRO CLASS$"

NeonArena_OptStar:
	.string "STAR CLASS$"

NeonArena_OptNo:
	.string "NOT NOW$"

NeonArena_TextWelcome:
	.string "Welcome to the BATTLE ARENA!\p"
	.string "Three battles in a row, and no rest\n"
	.string "in between. Which class?$"

NeonArena_TextLater:
	.string "The crowd will be here. So will we.$"

NeonArena_TextGo:
	.string "We'll get your team in top shape.\p"
	.string "Into the ring! Listen to that crowd!$"

NeonArena_TextLost:
	.string "Three in a row is no small thing.\p"
	.string "We patched up your team. Come back\n"
	.string "and try again!$"

NeonArena_TextWon:
	.string "Three wins in a row!\n"
	.string "{PLAYER} takes the ARENA!$"

NeonArena_TextPayNOVICE:
	.string "The prize is ¥500!$"

NeonArena_TextPayPRO:
	.string "The prize is ¥1500!$"

NeonArena_TextPaySTAR:
	.string "The prize is ¥4000!$"

NeonArena_TextPrize:
	.string "And for your first win in this class,\n"
	.string "something special.$"

NeonArena_TextVeteran:
	.string "I watch every match from right here.\p"
	.string "Folks who win keep one strong move\n"
	.string "for the last round.$"

NeonArena_TextKid:
	.string "Nobody will tell me which green\n"
	.string "stick is the lucky one!$"

NeonArena_TextDrinks:
	.string "Ice-cold drinks. The crowd emptied\n"
	.string "both machines.$"

NeonArena_TextNOVICE1:
	.string "I practiced all week for this!$"

NeonArena_TextNOVICE1Lose:
	.string "Aw, man!$"

NeonArena_TextNOVICE2:
	.string "The crowd is so loud! I love it!$"

NeonArena_TextNOVICE2Lose:
	.string "You got me!$"

NeonArena_TextNOVICE3:
	.string "Last round! Make it count!$"

NeonArena_TextNOVICE3Lose:
	.string "What a match!$"

NeonArena_TextPRO1:
	.string "Bow first. Then we fight.$"

NeonArena_TextPRO1Lose:
	.string "Solid as rock…$"

NeonArena_TextPRO2:
	.string "Smile! They're all watching.$"

NeonArena_TextPRO2Lose:
	.string "Oh, my hair!$"

NeonArena_TextPRO3:
	.string "I've stood here for forty years.\n"
	.string "Show me something new.$"

NeonArena_TextPRO3Lose:
	.string "Something new, indeed!$"

NeonArena_TextSTAR1:
	.string "A polite warning: I don't lose.$"

NeonArena_TextSTAR1Lose:
	.string "How impolite!$"

NeonArena_TextSTAR2:
	.string "Your shadow is shaking…$"

NeonArena_TextSTAR2Lose:
	.string "The spirits like you…$"

NeonArena_TextSTAR3:
	.string "They came to see me win.\n"
	.string "Sorry in advance!$"

NeonArena_TextSTAR3Lose:
	.string "They're cheering for you!$"

@ ---- LIVE ARENA: battles in real time (src/live_arena.c) ----
NeonArena_Live::
	lock
	faceplayer
	goto_if_eq VAR_LIVE_ARENA_BEST, 0, NeonArena_LiveFirst
	buffernumberstring STR_VAR_1, VAR_LIVE_ARENA_BEST
	msgbox NeonArena_TextLiveAgain, MSGBOX_DEFAULT
	goto NeonArena_LiveChoose
NeonArena_LiveFirst:
	msgbox NeonArena_TextLive, MSGBOX_DEFAULT
NeonArena_LiveChoose:
	goto_if_ge VAR_LIVE_ARENA_BEST, 3000, NeonArena_LiveChooseAll
	dynmultichoice 13, 1, FALSE, 4, 0, DYN_MULTICHOICE_CB_NONE, NeonArena_OptSurvival, NeonArena_OptTraining, NeonArena_OptRules, NeonArena_OptNo
	switch VAR_RESULT
	case 0, NeonArena_LiveSurvival
	case 1, NeonArena_LiveTraining
	case 2, NeonArena_LiveRules
	goto NeonArena_LiveNo
NeonArena_LiveChooseAll:
	dynmultichoice 13, 0, FALSE, 6, 0, DYN_MULTICHOICE_CB_NONE, NeonArena_OptSurvival, NeonArena_OptTime, NeonArena_OptBosses, NeonArena_OptTraining, NeonArena_OptRules, NeonArena_OptNo
	switch VAR_RESULT
	case 0, NeonArena_LiveSurvival
	case 1, NeonArena_LiveTime
	case 2, NeonArena_LiveBosses
	case 3, NeonArena_LiveTraining
	case 4, NeonArena_LiveRules
	goto NeonArena_LiveNo

NeonArena_LiveSurvival:
	setvar VAR_0x8007, 0
	goto NeonArena_LiveEnter
NeonArena_LiveTime:
	setvar VAR_0x8007, 1
	goto NeonArena_LiveEnter
NeonArena_LiveBosses:
	setvar VAR_0x8007, 2
	goto NeonArena_LiveEnter
NeonArena_LiveTraining:
	setvar VAR_0x8007, 3
	goto NeonArena_LiveEnter

NeonArena_LiveRules:
	msgbox NeonArena_TextLiveRules, MSGBOX_DEFAULT
	goto NeonArena_LiveChoose

NeonArena_LiveNo:
	msgbox NeonArena_TextLiveNo, MSGBOX_DEFAULT
	release
	end

NeonArena_LiveEnter:
	msgbox NeonArena_TextLiveWho, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	special ChoosePartyMon
	waitstate
	goto_if_ge VAR_0x8004, PARTY_SIZE, NeonArena_LiveNo
	specialvar VAR_RESULT, ScriptGetPartyMonSpecies
	goto_if_eq VAR_RESULT, SPECIES_EGG, NeonArena_LiveEgg
	copyvar VAR_0x8005, VAR_0x8007
	callnative Script_LiveArena
	waitstate
	copyvar VAR_0x8006, VAR_RESULT
	goto_if_eq VAR_0x8007, 3, NeonArena_LiveTrained
	buffernumberstring STR_VAR_1, VAR_0x8006
	msgbox NeonArena_TextLiveScore, MSGBOX_DEFAULT
	goto_if_eq VAR_LIVE_ARENA_PRIZES, 0, NeonArena_LivePrize1
	goto_if_eq VAR_LIVE_ARENA_PRIZES, 1, NeonArena_LivePrize2
	goto_if_eq VAR_LIVE_ARENA_PRIZES, 2, NeonArena_LivePrize3
	release
	end
NeonArena_LiveTrained:
	msgbox NeonArena_TextLiveTrained, MSGBOX_DEFAULT
	release
	end
NeonArena_LiveEgg:
	msgbox NeonArena_TextLiveEgg, MSGBOX_DEFAULT
	release
	end

NeonArena_LivePrize1:
	goto_if_lt VAR_LIVE_ARENA_BEST, 1000, NeonArena_LiveNext1
	msgbox NeonArena_TextLivePrize, MSGBOX_DEFAULT
	giveitem ITEM_RARE_CANDY, 3
	goto_if_eq VAR_RESULT, FALSE, NeonArena_LiveFull
	setvar VAR_LIVE_ARENA_PRIZES, 1
NeonArena_LivePrize2:
	goto_if_lt VAR_LIVE_ARENA_BEST, 4000, NeonArena_LiveNext2
	msgbox NeonArena_TextLivePrize, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_CAPSULE
	goto_if_eq VAR_RESULT, FALSE, NeonArena_LiveFull
	setvar VAR_LIVE_ARENA_PRIZES, 2
NeonArena_LivePrize3:
	goto_if_lt VAR_LIVE_ARENA_BEST, 10000, NeonArena_LiveNext3
	msgbox NeonArena_TextLivePrize, MSGBOX_DEFAULT
	giveitem ITEM_ABILITY_PATCH
	goto_if_eq VAR_RESULT, FALSE, NeonArena_LiveFull
	setvar VAR_LIVE_ARENA_PRIZES, 3
	msgbox NeonArena_TextAgent, MSGBOX_DEFAULT
	bufferstring STR_VAR_1, NeonArena_TextAgentName
	call Outfit_Received
	msgbox NeonArena_TextLiveAll, MSGBOX_DEFAULT
	release
	end
NeonArena_LiveNext1:
	msgbox NeonArena_TextLiveNext1, MSGBOX_DEFAULT
	release
	end
NeonArena_LiveNext2:
	msgbox NeonArena_TextLiveNext2, MSGBOX_DEFAULT
	release
	end
NeonArena_LiveNext3:
	msgbox NeonArena_TextLiveNext3, MSGBOX_DEFAULT
	release
	end
NeonArena_LiveFull:
	msgbox NeonArena_TextLiveFull, MSGBOX_DEFAULT
	release
	end

NeonArena_OptSurvival:
	.string "Survival$"
NeonArena_OptTime:
	.string "Time Attack$"
NeonArena_OptBosses:
	.string "Boss Rush$"
NeonArena_OptTraining:
	.string "Training$"
NeonArena_TextLiveTrained:
	.string "That is how you learn! Come back when\n"
	.string "you want it for real.$"
NeonArena_OptRules:
	.string "Rules$"
NeonArena_TextLive:
	.string "Tired of waiting for your turn?\n"
	.string "Welcome to the LIVE ARENA!\p"
	.string "One POKéMON, no turns, no breaks.\n"
	.string "And you steer it yourself!\p"
	.string "It is all NEXUS light: the ring makes\n"
	.string "the foes, and nobody really gets hurt.\p"
	.string "Try TRAINING first if you like. Score\n"
	.string "3000 and I open two more games!$"
NeonArena_TextLiveAgain:
	.string "Back for more LIVE ARENA?\n"
	.string "Your best score is {STR_VAR_1}.$"
NeonArena_TextLiveRules:
	.string "Walk with the D-pad. Your four moves\n"
	.string "are on A, B, L and R.\p"
	.string "Physical moves are lunges, special\n"
	.string "moves are shots, and status moves\l"
	.string "heal, strengthen, weaken or shield.\p"
	.string "Tap the D-pad twice, or press SELECT,\n"
	.string "to dodge. Every type has its own way:\p"
	.string "Electric zips, Rock charges, Psychic\n"
	.string "teleports, Ice slides…\l"
	.string "Their attacks differ as well!\p"
	.string "See a red mark over a foe? Get out of\n"
	.string "the way! Every fifth wave is a big one.$"
NeonArena_TextLiveNo:
	.string "The ring is always open!$"
NeonArena_TextLiveWho:
	.string "Who goes in?$"
NeonArena_TextLiveEgg:
	.string "Ha! Let that one hatch first.$"
NeonArena_TextLiveScore:
	.string "What a show! {STR_VAR_1} points!$"
NeonArena_TextLivePrize:
	.string "That score wins you a prize!$"
NeonArena_TextLiveNext1:
	.string "There is a prize at 1000 points.$"
NeonArena_TextLiveNext2:
	.string "The next prize waits at 4000 points.$"
NeonArena_TextLiveNext3:
	.string "The big prize waits at 10000 points!$"
NeonArena_TextAgent:
	.string "One more thing. Somebody left this\n"
	.string "behind after a night fight: a black\l"
	.string "coat and a mask. Nobody came back\l"
	.string "for them. They suit a winner.$"
NeonArena_TextAgentName:
	.string "DARK AGENT$"
NeonArena_TextLiveAll:
	.string "You have won everything we have.\n"
	.string "The crowd still wants more, though!$"
NeonArena_TextLiveFull:
	.string "Your BAG is full! I will keep it\n"
	.string "for you.$"
