BlueTower3F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BT3_OnTransition
	.byte 0

BT3_OnTransition:
	call BlueWorld_Flags
	end

BT3_Sibyl::
	trainerbattle_single TRAINER_BLUE_SIBYL, BT3_Sibyl_In, BT3_Sibyl_Out
	msgbox BT3_Sibyl_After, MSGBOX_AUTOCLOSE
	end

BT3_Sibyl_In:
	.string "She says: go away. She always says: go\n"
	.string "away!$"

BT3_Sibyl_Out:
	.string "Then go and see for yourself!$"

BT3_Sibyl_After:
	.string "We never asked her what she WANTS. We\n"
	.string "only asked her to leave.$"

BT3_Item::
	finditem ITEM_DUSK_STONE
	end

BT3_Ghost::
	lockall
	playmoncry SPECIES_GASTLY, CRY_MODE_ENCOUNTER
	msgbox BT3_0, MSGBOX_DEFAULT
	goto_if_unset FLAG_BLUE_FLOWER_1, BT3_NotYet
	goto_if_unset FLAG_BLUE_FLOWER_2, BT3_NotYet
	goto_if_unset FLAG_BLUE_FLOWER_3, BT3_NotYet
	msgbox BT3_1, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, BT3_End
	msgbox BT3_2, MSGBOX_DEFAULT
	closemessage
	playse SE_M_MORNING_SUN
	delay 40
	msgbox BT3_3, MSGBOX_DEFAULT
	closemessage
	setvar VAR_LAST_TALKED, LOCALID_BT3_GHOST
	trainerbattle_no_intro TRAINER_BLUE_GHOST, BT3_4
	msgbox BT3_5, MSGBOX_DEFAULT
	closemessage
	setvar VAR_BLUE_STATE, 5
	fadescreen FADE_TO_WHITE
	setflag FLAG_HIDE_BLUE_GHOST
	removeobject LOCALID_BT3_GHOST
	delay 30
	fadescreen FADE_FROM_WHITE
	msgbox BT3_6, MSGBOX_DEFAULT
	releaseall
	end
BT3_NotYet:
	closemessage
	playse SE_M_NIGHTMARE
	applymovement LOCALID_PLAYER, BT3_Push
	waitmovement LOCALID_PLAYER
	msgbox BT3_7, MSGBOX_DEFAULT
BT3_End:
	releaseall
	end
BT3_Push:
	lock_facing_direction
	jump_down
	unlock_facing_direction
	step_end

BT3_0:
	.string "GHOST: Get out… get out… leave this\n"
	.string "place…$"

BT3_1:
	.string "Hold out the three colored flowers?$"

BT3_2:
	.string "You lay the flowers down in front of\n"
	.string "the GHOST. One, two, three.\p"
	.string "She stops. She bends down. She looks\n"
	.string "for a very long time.$"

BT3_3:
	.string "GHOST: …For me?\p"
	.string "But who are YOU? Bad ones came once,\n"
	.string "with gifts in their hands.\p"
	.string "Show me that you are strong enough to\n"
	.string "keep a little one safe!$"

BT3_4:
	.string "GHOST: …Yes. That is strong enough.$"

BT3_5:
	.string "The shape of the GHOST grows clear. It\n"
	.string "was a MAROWAK all along.\p"
	.string "MAROWAK: Then I can stop guarding.\n"
	.string "Is she up there? I must say goodbye.$"

BT3_6:
	.string "The stairs are free. The flowers are\n"
	.string "gone. Only the light is still there.$"

BT3_7:
	.string "Something cold pushes you back. She\n"
	.string "does not look at you at all.$"

