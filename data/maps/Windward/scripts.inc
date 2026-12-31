Windward_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Wind_OnTransition
	.byte 0

Wind_OnTransition:
	clearflag FLAG_TEMP_2
	goto_if_ge VAR_WIND_STATE, 2, Wind_BridgeOpen
	end
Wind_BridgeOpen:
	setflag FLAG_TEMP_2
	end

Wind_ToMeridian::
	lockall
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_MERIDIAN, 84, 30
	waitstate
	releaseall
	end
Wind_ToAerie::
	lockall
	playse SE_EXIT
	fadescreen FADE_TO_BLACK
	warpsilent MAP_AERIE, 8, 24
	waitstate
	releaseall
	end

@ A gust pushes (src/multiverse_ambient.c)
Windward_EventScript_Shove::
	applymovement LOCALID_PLAYER, Wind_Shoved
	waitmovement LOCALID_PLAYER
	end
Wind_Shoved:
	lock_facing_direction
	walk_fast_right
	unlock_facing_direction
	step_end

Wind_Turbine1::
	lockall
	goto_if_set FLAG_TURBINE_1, Wind_TurbineRuns
	msgbox Wind_Turbine_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Wind_TurbineEnd
	callnative ScriptIsGusting
	goto_if_eq VAR_RESULT, FALSE, Wind_TurbineCalm
	closemessage
	playse SE_CLICK
	setflag FLAG_TURBINE_1
	goto Wind_TurbineStarts

Wind_Turbine2::
	lockall
	goto_if_set FLAG_TURBINE_2, Wind_TurbineRuns
	msgbox Wind_Turbine_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Wind_TurbineEnd
	callnative ScriptIsGusting
	goto_if_eq VAR_RESULT, FALSE, Wind_TurbineCalm
	closemessage
	playse SE_CLICK
	setflag FLAG_TURBINE_2
	goto Wind_TurbineStarts

Wind_Turbine3::
	lockall
	goto_if_set FLAG_TURBINE_3, Wind_TurbineRuns
	msgbox Wind_Turbine_0, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Wind_TurbineEnd
	callnative ScriptIsGusting
	goto_if_eq VAR_RESULT, FALSE, Wind_TurbineCalm
	closemessage
	playse SE_CLICK
	setflag FLAG_TURBINE_3
	goto Wind_TurbineStarts

Wind_TurbineCalm:
	playse SE_CLICK
	msgbox Wind_Turbine_1, MSGBOX_DEFAULT
	goto Wind_TurbineEnd
Wind_TurbineStarts:
	setvar VAR_0x8004, 0
	setvar VAR_0x8005, 1
	setvar VAR_0x8006, 8
	setvar VAR_0x8007, 3
	special ShakeCamera
	waitstate
	playse SE_M_GUST2
	delay 60
	call_if_set FLAG_TURBINE_1, Wind_CountOne
	call_if_set FLAG_TURBINE_2, Wind_CountOne
	call_if_set FLAG_TURBINE_3, Wind_CountOne
	goto_if_eq VAR_0x8004, 3, Wind_AllTurn
	msgbox Wind_Turbine_2, MSGBOX_DEFAULT
Wind_TurbineEnd:
	releaseall
	end
Wind_CountOne:
	addvar VAR_0x8004, 1
	return
Wind_AllTurn:
	msgbox Wind_Turbine_3, MSGBOX_DEFAULT
	closemessage
	playfanfare MUS_LEVEL_UP
	waitfanfare
	setvar VAR_WIND_STATE, 2
	setflag FLAG_TEMP_2
	removeobject LOCALID_WIND_KEEPER
	removeobject LOCALID_WIND_MACHOKE
	msgbox Wind_Turbine_4, MSGBOX_DEFAULT
	releaseall
	end
Wind_TurbineRuns:
	msgbox Wind_Turbine_5, MSGBOX_DEFAULT
	releaseall
	end
Wind_TurbineFine::
	msgbox Wind_Turbine_5, MSGBOX_SIGN
	end

Wind_Turbine_0:
	.string "The turbine stands still. Somebody has\n"
	.string "pulled the storm brake.\p"
	.string "Release it?$"

Wind_Turbine_1:
	.string "Clunk. The blades move as far as your\n"
	.string "hand is wide, and stop.\p"
	.string "They need a push. Try it when the wind\n"
	.string "blows!$"

Wind_Turbine_2:
	.string "Whoosh… whoosh… whoosh! The blades are\n"
	.string "turning!\p"
	.string "There are more turbines that stand\n"
	.string "still.$"

Wind_Turbine_3:
	.string "Whoosh… whoosh… whoosh! That was the\n"
	.string "last one! They all turn!$"

Wind_Turbine_4:
	.string "Far away in the north-east, a bell\n"
	.string "rings. The rope bridge has power\l"
	.string "again!$"

Wind_Turbine_5:
	.string "The blades go round and round. It hums\n"
	.string "like a very large, happy cat.$"

Wind_Engineer::
	lock
	faceplayer
	goto_if_ge VAR_WIND_STATE, 2, Wind_EngineerDone
	msgbox Wind_Engineer_0, MSGBOX_DEFAULT
	msgbox Wind_Engineer_1, MSGBOX_DEFAULT
	release
	end
Wind_EngineerDone:
	msgbox Wind_Engineer_2, MSGBOX_DEFAULT
	release
	end

Wind_Gatekeeper::
	msgbox Wind_Gatekeeper_0, MSGBOX_NPC
	end

Wind_Engineer_0:
	.string "ENGINEER: In a storm we put the brakes\n"
	.string "on. Now the storm is over, and three of\l"
	.string "them do not want to start again.$"

Wind_Engineer_1:
	.string "ENGINEER: You have to release the brake\n"
	.string "WHILE a gust blows. Watch the white\l"
	.string "lines in the air!\p"
	.string "I tried. I always sneeze at the wrong\n"
	.string "moment.$"

Wind_Engineer_2:
	.string "ENGINEER: Listen to them! Five out of\n"
	.string "five! I could cry. I probably will.$"

Wind_Gatekeeper_0:
	.string "KEEPER: The bridge is winched up. It\n"
	.string "runs on wind power, and there is no\l"
	.string "power.\p"
	.string "Three turbines stand still down there.\n"
	.string "Get them going, and we let you over.$"

Wind_Machoke::
	lock
	faceplayer
	playmoncry SPECIES_MACHOKE, CRY_MODE_NORMAL
	msgbox Wind_Machoke_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Wind_Machoke_0:
	.string "MACHOKE holds the bridge with one hand\n"
	.string "and a sandwich with the other.$"

Wind_Wooloo::
	lock
	faceplayer
	playmoncry SPECIES_WOOLOO, CRY_MODE_NORMAL
	msgbox Wind_Wooloo_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Wind_Wooloo_0:
	.string "WOOLOO rolls a little to the east. Then\n"
	.string "it walks back, and rolls again.$"

Wind_Dubwool::
	lock
	faceplayer
	playmoncry SPECIES_DUBWOOL, CRY_MODE_NORMAL
	msgbox Wind_Dubwool_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Wind_Dubwool_0:
	.string "DUBWOOL does not move in the wind. It\n"
	.string "is the only thing that does not.$"

Wind_Shepherd::
	msgbox Wind_Shepherd_0, MSGBOX_NPC
	end

Wind_Shepherd_0:
	.string "I count them every hour. One, two,\n"
	.string "three… and then one rolls away and I\l"
	.string "have to start again!$"

Wind_Swablu::
	lock
	faceplayer
	playmoncry SPECIES_SWABLU, CRY_MODE_NORMAL
	msgbox Wind_Swablu_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Wind_Swablu_0:
	.string "SWABLU practices standing still in the\n"
	.string "air.$"

Wind_Sign::
	msgbox Wind_Sign_0, MSGBOX_SIGN
	end

Wind_Sign_0:
	.string "WINDWARD HIGHLANDS\p"
	.string "West: MERIDIAN CITY\n"
	.string "East: AERIE TOWN. Hold on to children\l"
	.string "and hats.$"

Wind_Finch::
	trainerbattle_single TRAINER_WIND_FINCH, Wind_Finch_In, Wind_Finch_Out
	msgbox Wind_Finch_After, MSGBOX_AUTOCLOSE
	end

Wind_Finch_In:
	.string "My POKéMON do not even flap up here!\n"
	.string "They just open their wings!$"

Wind_Finch_Out:
	.string "Shot out of the sky!$"

Wind_Finch_After:
	.string "Never walk against the wind. Wait until\n"
	.string "it needs to breathe.$"

Wind_Merle::
	trainerbattle_single TRAINER_WIND_MERLE, Wind_Merle_In, Wind_Merle_Out
	msgbox Wind_Merle_After, MSGBOX_AUTOCLOSE
	end

Wind_Merle_In:
	.string "I walked here from the sea, backwards!\n"
	.string "The wind was in my face otherwise!$"

Wind_Merle_Out:
	.string "Bowled over!$"

Wind_Merle_After:
	.string "Behind a rock you can stand as still as\n"
	.string "you like. That is what rocks are for.$"

Wind_Gale::
	trainerbattle_single TRAINER_WIND_GALE, Wind_Gale_In, Wind_Gale_Out
	msgbox Wind_Gale_After, MSGBOX_AUTOCLOSE
	end

Wind_Gale_In:
	.string "My picnic just flew past you, did it\n"
	.string "not? Then I have time to battle!$"

Wind_Gale_Out:
	.string "And now my blanket, too!$"

Wind_Gale_After:
	.string "If you find a cheese sandwich down in\n"
	.string "the valley: that was me.$"

Wind_Bran::
	trainerbattle_single TRAINER_WIND_BRAN, Wind_Bran_In, Wind_Bran_Out
	msgbox Wind_Bran_After, MSGBOX_AUTOCLOSE
	end

Wind_Bran_In:
	.string "I train by hitting the wind! It never\n"
	.string "hits back! Do you?$"

Wind_Bran_Out:
	.string "You hit back!$"

Wind_Bran_After:
	.string "The wind has been training me. I see\n"
	.string "that now.$"

Wind_Skye::
	trainerbattle_single TRAINER_WIND_SKYE, Wind_Skye_In, Wind_Skye_Out
	msgbox Wind_Skye_After, MSGBOX_AUTOCLOSE
	end

Wind_Skye_In:
	.string "I look after the nests on this ridge.\n"
	.string "Show me that you are careful!$"

Wind_Skye_Out:
	.string "Careful, and strong. Good.$"

Wind_Skye_After:
	.string "From up here you can see the river,\n"
	.string "MERIDIAN, and on clear days the sea.$"

Wind_Item1::
	finditem ITEM_SHARP_BEAK
	end

Wind_Item2::
	finditem ITEM_MAX_POTION
	end

Wind_Item3::
	finditem ITEM_RARE_CANDY
	end

