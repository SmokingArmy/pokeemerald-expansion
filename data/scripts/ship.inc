@ The Nexus ship: every pad asks here where to go. Leaves VAR_RESULT = YES and the world in VAR_0x8005 (see SHIP_AT_).
Ship_EventScript_ChooseWorld::
	message Ship_Text_WhereTo
	waitmessage
	call_if_ne VAR_SHIP_LOCATION, 3, Ship_EventScript_ListDresco
	call_if_ne VAR_SHIP_LOCATION, 0, Ship_EventScript_ListNebulane
	call_if_ne VAR_SHIP_LOCATION, 1, Ship_EventScript_ListVerdant
	call_if_ne VAR_SHIP_LOCATION, 2, Ship_EventScript_ListNeonCity
	call_if_ne VAR_SHIP_LOCATION, 4, Ship_EventScript_ListThalassa
	dynmultipush Ship_Text_Stay, 9
	dynmultistack 14, 1, FALSE, 5, FALSE, 99, DYN_MULTICHOICE_CB_NONE
	closemessage
	copyvar VAR_0x8005, VAR_RESULT
	goto_if_gt VAR_RESULT, 4, Ship_EventScript_Stay
	setvar VAR_RESULT, YES
	return

Ship_EventScript_Stay:
	setvar VAR_RESULT, NO
	return

Ship_EventScript_ListDresco:
	dynmultipush Ship_Text_Dresco, 3
	return
Ship_EventScript_ListNebulane:
	dynmultipush Ship_Text_Nebulane, 0
	return
Ship_EventScript_ListVerdant:
	dynmultipush Ship_Text_Verdant, 1
	return
Ship_EventScript_ListThalassa:
	goto_if_eq VAR_THALASSA_STATE, 0, Ship_EventScript_NotYet
	dynmultipush Ship_Text_Thalassa, 4
Ship_EventScript_NotYet:
	return
Ship_EventScript_ListNeonCity:
	dynmultipush Ship_Text_NeonCity, 2
	return

Ship_Text_WhereTo:
	.string "The ship's ramp is down.\n"
	.string "Where to?$"
Ship_Text_Dresco:
	.string "DRESCO CITY$"
Ship_Text_Nebulane:
	.string "NEBULANE BASE$"
Ship_Text_Verdant:
	.string "VERDANT EXPANSE$"
Ship_Text_NeonCity:
	.string "NEON CITY$"
Ship_Text_Thalassa:
	.string "THALASSA$"
Ship_Text_Stay:
	.string "STAY HERE$"
Ship_Text_Call::
	.string "Your ship is parked on another world.\p"
	.string "Call it here by remote?$"
