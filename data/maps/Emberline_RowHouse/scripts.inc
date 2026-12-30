Emberline_RowHouse_MapScripts::
	.byte 0

EmberRow_Petra::
	lock
	faceplayer
	goto_if_set FLAG_EMBER_AMBER_DONE, EmberRow_PetraAfter
	checkitem ITEM_OLD_AMBER
	goto_if_eq VAR_RESULT, FALSE, EmberRow_PetraNone
	msgbox EmberRow_Petra_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EmberRow_PetraNo
	msgbox EmberRow_Petra_Work, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_M_FLAME_WHEEL
	delay 50
	playse SE_M_FLAME_WHEEL
	delay 50
	playse SE_BREAKABLE_DOOR
	delay 40
	playmoncry SPECIES_AERODACTYL, CRY_MODE_ENCOUNTER
	waitmoncry
	fadescreen FADE_FROM_BLACK
	msgbox EmberRow_Petra_Alive, MSGBOX_DEFAULT
	givemon SPECIES_AERODACTYL, 24
	goto_if_eq VAR_RESULT, MON_CANT_GIVE, EmberRow_PetraNoRoom
	copyvar VAR_TEMP_1, VAR_RESULT
	removeitem ITEM_OLD_AMBER
	setflag FLAG_EMBER_AMBER_DONE
	bufferspeciesname STR_VAR_1, SPECIES_AERODACTYL
	playfanfare MUS_OBTAIN_ITEM
	message EmberRow_Petra_Got
	waitfanfare
	waitmessage
	goto_if_ne VAR_TEMP_1, MON_GIVEN_TO_PARTY, EmberRow_PetraPC
	msgbox gText_NicknameThisPokemon, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, EmberRow_PetraAfter
	call Common_EventScript_GetGiftMonPartySlot
	call Common_EventScript_NameReceivedPartyMon
	goto EmberRow_PetraAfter
	end
EmberRow_PetraPC:
	msgbox EmberRow_Petra_Box, MSGBOX_DEFAULT
EmberRow_PetraAfter:
	msgbox EmberRow_Petra_After, MSGBOX_DEFAULT
	release
	end
EmberRow_PetraNone:
	msgbox EmberRow_Petra_None, MSGBOX_DEFAULT
	release
	end
EmberRow_PetraNo:
	msgbox EmberRow_Petra_No, MSGBOX_DEFAULT
	release
	end
EmberRow_PetraNoRoom:
	msgbox EmberRow_Petra_NoRoom, MSGBOX_DEFAULT
	release
	end

EmberRow_Vulpix::
	lock
	faceplayer
	playmoncry SPECIES_VULPIX, CRY_MODE_NORMAL
	msgbox EmberRow_Vulpix_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

EmberRow_Petra_None:
	.string "I am PETRA. I wake up stones.\p"
	.string "Not with machines. With the heat\n"
	.string "under this town and a lot of time.\p"
	.string "AMBER is my favorite. If you ever\n"
	.string "find a piece, bring it here first.$"

EmberRow_Petra_Ask:
	.string "Wait. Is that OLD AMBER? With\n"
	.string "something still inside?\p"
	.string "My kiln runs on the mountain itself.\n"
	.string "It could sleep out of that stone.\p"
	.string "Shall we try?$"

EmberRow_Petra_No:
	.string "It has waited a very long time. It\n"
	.string "can wait a bit more.$"

EmberRow_Petra_Work:
	.string "Stand back a little. A little more.\n"
	.string "And no sneezing.$"

EmberRow_Petra_Alive:
	.string "Look at those teeth! Look at those\n"
	.string "WINGS! Hello, you beautiful old\l"
	.string "thing!\p"
	.string "It keeps looking at you. I think it\n"
	.string "has already decided.$"

EmberRow_Petra_Got:
	.string "{PLAYER} received an AERODACTYL!$"

EmberRow_Petra_Box:
	.string "Your team is full, so it went to your\n"
	.string "PC BOX.$"

EmberRow_Petra_After:
	.string "Let it fly somewhere high and quiet.\n"
	.string "It has a lot of sky to catch up on.$"

EmberRow_Petra_NoRoom:
	.string "You have no room at all, not even in\n"
	.string "a BOX. Come back when you do.$"

EmberRow_Mom::
	msgbox EmberRow_Mom_Text, MSGBOX_NPC
	end

EmberRow_Mom_Text:
	.string "Do not mind the smell from next door.\n"
	.string "PETRA is baking rocks again.$"

EmberRow_Girl::
	msgbox EmberRow_Girl_Text, MSGBOX_NPC
	end

EmberRow_Girl_Text:
	.string "I can hold my breath for as long as\n"
	.string "the MART door takes to open!\p"
	.string "…It is a very fast door.$"

EmberRow_Vulpix_Text:
	.string "VULPIX has the warmest spot in the\n"
	.string "house and knows it.$"

