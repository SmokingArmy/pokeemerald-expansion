BlueTower2F_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BT2_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, BT2_OnLoad
	.byte 0

BT2_OnTransition:
	call BlueWorld_Flags
	end

BT2_OnLoad:
	goto_if_ge VAR_BLUE_STATE, 6, BT2_LoadEnd
	call_if_set FLAG_BLUE_FLOWER_3, BT2_AllRings
BT2_LoadEnd:
	end

BT2_AllRings:
	call BT2_Ring0
	call BT2_Ring1
	call BT2_Ring2
	return

BT2_Flower::
	lockall
	goto_if_lt VAR_BLUE_STATE, 4, BT2_FlowerPlain
	msgbox BT2_FlowerTouch, MSGBOX_DEFAULT
	closemessage
	setflag FLAG_BLUE_FLOWER_3
	clearflag FLAG_BLUE_BLOOM_3
	playse SE_M_MORNING_SUN
	removeobject LOCALID_BT2_FLOWER
	addobject LOCALID_BT2_BLOOM
	call BT2_Ring0
	special DrawWholeMapView
	playse SE_SELECT
	delay 16
	call BT2_Ring1
	special DrawWholeMapView
	playse SE_SELECT
	delay 16
	call BT2_Ring2
	special DrawWholeMapView
	playse SE_SELECT
	delay 16
	delay 20
	playfanfare MUS_OBTAIN_ITEM
	msgbox BlueWorld_GotFlower, MSGBOX_DEFAULT
	waitfanfare
	call BlueWorld_CountFlowers
	releaseall
	end
BT2_FlowerPlain:
	msgbox BT2_FlowerSee, MSGBOX_DEFAULT
	releaseall
	end
BT2_Bloom::
	msgbox BlueWorld_BloomText, MSGBOX_SIGN
	end
BT2_Ring0:
	setmetatile 6, 5, 17, TRUE
	setmetatile 5, 6, 14, FALSE
	setmetatile 6, 6, 15, FALSE
	setmetatile 7, 6, 17, TRUE
	setmetatile 6, 7, 14, FALSE
	return
BT2_Ring1:
	setmetatile 5, 4, 14, FALSE
	setmetatile 6, 4, 15, FALSE
	setmetatile 7, 4, 14, FALSE
	setmetatile 4, 5, 17, TRUE
	setmetatile 5, 5, 18, TRUE
	setmetatile 7, 5, 18, TRUE
	setmetatile 8, 5, 14, FALSE
	setmetatile 4, 6, 18, TRUE
	setmetatile 8, 6, 15, FALSE
	setmetatile 4, 7, 17, TRUE
	setmetatile 5, 7, 15, FALSE
	setmetatile 7, 7, 18, TRUE
	setmetatile 8, 7, 14, FALSE
	setmetatile 5, 8, 14, FALSE
	setmetatile 6, 8, 18, TRUE
	setmetatile 7, 8, 17, TRUE
	return
BT2_Ring2:
	setmetatile 4, 4, 15, FALSE
	setmetatile 8, 4, 15, FALSE
	setmetatile 4, 8, 18, TRUE
	setmetatile 8, 8, 18, TRUE
	return

BT2_FlowerSee:
	.string "Somebody left a flower here, in a\n"
	.string "corner that nobody finds.$"

BT2_FlowerTouch:
	.string "You touch it with your colorful hand…$"

BT2_Mara::
	trainerbattle_single TRAINER_BLUE_MARA, BT2_Mara_In, BT2_Mara_Out
	msgbox BT2_Mara_After, MSGBOX_AUTOCLOSE
	end

BT2_Mara_In:
	.string "Kekeke… a spirit in a coat of many\n"
	.string "lights! I shall drive you out!$"

BT2_Mara_Out:
	.string "The spirit… is only a kid.$"

BT2_Mara_After:
	.string "Sorry. They get into my head, and then\n"
	.string "I say “kekeke”. It is so embarrassing.$"

BT2_Olwen::
	trainerbattle_single TRAINER_BLUE_OLWEN, BT2_Olwen_In, BT2_Olwen_Out
	msgbox BT2_Olwen_After, MSGBOX_AUTOCLOSE
	end

BT2_Olwen_In:
	.string "Give… me… your… batteries…$"

BT2_Olwen_Out:
	.string "Huh? What did I just say?$"

BT2_Olwen_After:
	.string "The flower? A little one put it in the\n"
	.string "corner, where the GHOST cannot see it.$"

BT2_Item::
	finditem ITEM_SPELL_TAG
	end

