Route102_OldMansHouse_MapScripts::
	.byte 0

OldMansHouse_OldMan::
	lock
	faceplayer
	goto_if_set FLAG_RECEIVED_OLD_MAN_GIFT, OldMansHouse_After
	getpartysize
	goto_if_eq VAR_RESULT, 0, OldMansHouse_NoPartner
	mugshot MUGSHOT_OLD_MAN
	msgbox OldMansHouse_TextOffer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldMansHouse_Declined
	givemon SPECIES_BELDUM, 5
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, OldMansHouse_Party
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, OldMansHouse_PC
	goto Common_EventScript_NoMoreRoomForPokemon

OldMansHouse_Party:
	call OldMansHouse_Fanfare
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OldMansHouse_Done
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto OldMansHouse_Done

OldMansHouse_PC:
	setvar VAR_TEMP_TRANSFERRED_SPECIES, SPECIES_BELDUM
	call OldMansHouse_Fanfare
	call Common_EventScript_TransferredToPC
OldMansHouse_Done:
	setflag FLAG_RECEIVED_OLD_MAN_GIFT
OldMansHouse_After:
	mugshot MUGSHOT_OLD_MAN
	msgbox OldMansHouse_TextAfter, MSGBOX_DEFAULT
	release
	end

OldMansHouse_Declined:
	mugshot MUGSHOT_OLD_MAN
	msgbox OldMansHouse_TextDeclined, MSGBOX_DEFAULT
	release
	end

OldMansHouse_NoPartner:
	mugshot MUGSHOT_OLD_MAN
	msgbox OldMansHouse_TextNoPartner, MSGBOX_DEFAULT
	release
	end

OldMansHouse_Fanfare:
	hidemugshot
	playfanfare MUS_OBTAIN_ITEM
	message OldMansHouse_TextReceived
	waitmessage
	waitfanfare
	bufferspeciesname STR_VAR_1, SPECIES_BELDUM
	return

OldMansHouse_TextOffer:
	.string "A visitor? All the way up here?\p"
	.string "Some nights ago the sky tore open.\n"
	.string "Just for a blink.\p"
	.string "This little one dropped out of it\n"
	.string "and flattened my flowers.\p"
	.string "I'm too old to raise a POKéMON.\n"
	.string "Would you take BELDUM with you?$"
OldMansHouse_TextReceived:
	.string "{PLAYER} received BELDUM!$"
OldMansHouse_TextAfter:
	.string "It hums whenever the sky flickers.\n"
	.string "Keep an eye on that.$"
OldMansHouse_TextDeclined:
	.string "Hm. It'll wait here with me, then.\n"
	.string "Mind the flowers.$"
OldMansHouse_TextNoPartner:
	.string "Out here with no POKéMON at all?\n"
	.string "Go home before the grass gets you.$"
