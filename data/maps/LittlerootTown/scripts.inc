LittlerootTown_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EvermereTown_Transition
	map_script MAP_SCRIPT_ON_LOAD, EvermereTown_Load
	map_script MAP_SCRIPT_ON_FRAME_TABLE, End_TownFrame
	.byte 0

	@ State descriptions for VAR_LITTLEROOT_TOWN_STATE
	@ 1: Met Rival
	@ 2: Saving Birch
	@ 3: Received Pokedex
	@ 4: Received Running Shoes

	@ State descriptions for VAR_LITTLEROOT_INTRO_STATE
	@ 1: In truck male
	@ 2: In truck female
	@ 3: Entered house
	@ 4: Told to go set clock
	@ 5: Entered 2F to set clock
	@ 6: Set clock
	@ 7: Told to go meet rival

	@ State descriptions for VAR_LITTLEROOT_HOUSES_STATE_MAY
	@                    and VAR_LITTLEROOT_HOUSES_STATE_BRENDAN
	@ 1: On Truck (and is corresponding gender)
	@ 2: Met Rival's Mom (and is corresponding gender)
	@ 3: Entered Hall of Fame
	@ 4: Completed Lati TV / SS Ticket event
	@ 5: Exited house after above event

	@ State descriptions for VAR_LITTLEROOT_RIVAL_STATE
	@ 1: Never occurs
	@ 2: Entered Rival's bedroom
	@ 3: Met Rival
	@ 4: Received Pokedex


LittlerootTown_OnTransition:
	setflag FLAG_VISITED_LITTLEROOT_TOWN
	call Common_EventScript_SetupRivalGfxId
	call_if_eq VAR_LITTLEROOT_INTRO_STATE, 2, LittlerootTown_EventScript_MoveMomToMaysDoor
	call_if_unset FLAG_RESCUED_BIRCH, LittlerootTown_EventScript_SetTwinPos
	call_if_eq VAR_LITTLEROOT_TOWN_STATE, 3, LittlerootTown_EventScript_SetMomStandingInFrontOfDoorPos
	call_if_eq VAR_LITTLEROOT_HOUSES_STATE_MAY, 4, LittlerootTown_EventScript_SetExitedHouseAfterLatiSSTicketEvent
	call_if_eq VAR_LITTLEROOT_HOUSES_STATE_BRENDAN, 4, LittlerootTown_EventScript_SetExitedHouseAfterLatiSSTicketEvent
	call_if_eq VAR_OLDALE_RIVAL_STATE, 1, LittlerootTown_EventScript_MoveRivalFromOldale
	call_if_eq VAR_LITTLEROOT_RIVAL_STATE, 3, LittlerootTown_EventScript_SetRivalLeftForRoute103
	call_if_eq VAR_DEX_UPGRADE_JOHTO_STARTER_STATE, 1, LittlerootTown_EventScript_HideMapNamePopup
	call_if_eq VAR_DEX_UPGRADE_JOHTO_STARTER_STATE, 2, LittlerootTown_EventScript_LeftLabAfterDexUpgrade
	end

LittlerootTown_EventScript_LeftLabAfterDexUpgrade::
	setvar VAR_DEX_UPGRADE_JOHTO_STARTER_STATE, 3
	return

LittlerootTown_EventScript_HideMapNamePopup::
	setflag FLAG_HIDE_MAP_NAME_POPUP
	return

LittlerootTown_EventScript_SetRivalLeftForRoute103::
	setflag FLAG_RIVAL_LEFT_FOR_ROUTE103
	return

LittlerootTown_EventScript_MoveRivalFromOldale::
	setvar VAR_OLDALE_RIVAL_STATE, 2
	setflag FLAG_HIDE_OLDALE_TOWN_RIVAL
	return

LittlerootTown_EventScript_SetExitedHouseAfterLatiSSTicketEvent::
	setvar VAR_LITTLEROOT_HOUSES_STATE_MAY, 5
	setvar VAR_LITTLEROOT_HOUSES_STATE_BRENDAN, 5
	return

LittlerootTown_EventScript_MoveMomToMaysDoor::
	setobjectxyperm LOCALID_LITTLEROOT_MOM, 14, 8
	return

LittlerootTown_EventScript_SetTwinPos::
	goto_if_eq VAR_LITTLEROOT_TOWN_STATE, 0, LittlerootTown_EventScript_SetTwinGuardingRoutePos
	setobjectxyperm LOCALID_LITTLEROOT_TWIN, 10, 1
	setobjectmovementtype LOCALID_LITTLEROOT_TWIN, MOVEMENT_TYPE_FACE_UP
	return

LittlerootTown_EventScript_SetTwinGuardingRoutePos::
	setobjectxyperm LOCALID_LITTLEROOT_TWIN, 7, 2
	setobjectmovementtype LOCALID_LITTLEROOT_TWIN, MOVEMENT_TYPE_FACE_DOWN
	return

LittlerootTown_EventScript_SetMomStandingInFrontOfDoorPos::
	clearflag FLAG_HIDE_LITTLEROOT_TOWN_MOM_OUTSIDE
	setobjectmovementtype LOCALID_LITTLEROOT_MOM, MOVEMENT_TYPE_FACE_DOWN
	checkplayergender
	call_if_eq VAR_RESULT, MALE, LittlerootTown_EventScript_SetMomInFrontOfDoorMale
	call_if_eq VAR_RESULT, FEMALE, LittlerootTown_EventScript_SetMomInFrontOfDoorFemale
	return

LittlerootTown_EventScript_SetMomInFrontOfDoorMale::
	setobjectxyperm LOCALID_LITTLEROOT_MOM, 5, 9
	return

LittlerootTown_EventScript_SetMomInFrontOfDoorFemale::
	setobjectxyperm LOCALID_LITTLEROOT_MOM, 14, 9
	return

LittlerootTown_OnFrame:
	map_script_2 VAR_LITTLEROOT_INTRO_STATE, 1, LittlerootTown_EventScript_StepOffTruckMale
	map_script_2 VAR_LITTLEROOT_INTRO_STATE, 2, LittlerootTown_EventScript_StepOffTruckFemale
	map_script_2 VAR_DEX_UPGRADE_JOHTO_STARTER_STATE, 1, LittlerootTown_EventScript_BeginDexUpgradeScene
	.2byte 0

LittlerootTown_EventScript_StepOffTruckMale::
	lockall
	setvar VAR_0x8004, 5
	setvar VAR_0x8005, 8
	call LittlerootTown_EventScript_GoInsideWithMom
	setflag FLAG_HIDE_LITTLEROOT_TOWN_BRENDANS_HOUSE_TRUCK
	warpsilent MAP_LITTLEROOT_TOWN_BRENDANS_HOUSE_1F, 8, 8
	waitstate
	releaseall
	end

LittlerootTown_EventScript_StepOffTruckFemale::
	lockall
	setvar VAR_0x8004, 14
	setvar VAR_0x8005, 8
	call LittlerootTown_EventScript_GoInsideWithMom
	setflag FLAG_HIDE_LITTLEROOT_TOWN_MAYS_HOUSE_TRUCK
	warpsilent MAP_LITTLEROOT_TOWN_MAYS_HOUSE_1F, 2, 8
	waitstate
	releaseall
	end

LittlerootTown_EventScript_GoInsideWithMom::
	delay 15
	playse SE_LEDGE
	applymovement LOCALID_PLAYER, LittlerootTown_Movement_PlayerStepOffTruck
	waitmovement 0
	opendoor VAR_0x8004, VAR_0x8005
	waitdooranim
	addobject LOCALID_LITTLEROOT_MOM
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomExitHouse
	waitmovement 0
	closedoor VAR_0x8004, VAR_0x8005
	waitdooranim
	delay 10
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayerAtTruck
	waitmovement 0
	msgbox LittlerootTown_Text_OurNewHomeLetsGoInside, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachDoor
	applymovement LOCALID_PLAYER, LittlerootTown_Movement_PlayerApproachDoor
	waitmovement 0
	opendoor VAR_0x8004, VAR_0x8005
	waitdooranim
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomEnterHouse
	applymovement LOCALID_PLAYER, LittlerootTown_Movement_PlayerEnterHouse
	waitmovement 0
	setflag FLAG_HIDE_LITTLEROOT_TOWN_MOM_OUTSIDE
	setvar VAR_LITTLEROOT_INTRO_STATE, 3
	hideplayer
	closedoor VAR_0x8004, VAR_0x8005
	waitdooranim
	clearflag FLAG_HIDE_LITTLEROOT_TOWN_FAT_MAN
	clearflag FLAG_HIDE_MAP_NAME_POPUP
	return

LittlerootTown_Movement_MomExitHouse:
	walk_down
	step_end

LittlerootTown_Movement_MomApproachPlayerAtTruck:
	walk_down
	walk_in_place_faster_left
	step_end

LittlerootTown_Movement_MomApproachDoor:
	delay_16
	delay_8
	walk_up
	step_end

LittlerootTown_Movement_MomEnterHouse:
	walk_up
	set_invisible
	step_end

LittlerootTown_Movement_PlayerApproachDoor:
	delay_16
	delay_8
	walk_right
	walk_in_place_faster_up
	step_end

LittlerootTown_Movement_PlayerEnterHouse:
	walk_up
	walk_up
	step_end

LittlerootTown_Movement_PlayerStepOffTruck:
	jump_right
	delay_16
	delay_16
	delay_16
	step_end

LittlerootTown_EventScript_BeginDexUpgradeScene::
	lockall
	playse SE_PIN
	applymovement LOCALID_LITTLEROOT_BIRCH, Common_Movement_ExclamationMark
	waitmovement 0
	delay 80
	msgbox LittlerootTown_Text_BirchSomethingToShowYouAtLab, MSGBOX_DEFAULT
	closemessage
	clearflag FLAG_HIDE_LITTLEROOT_TOWN_RIVAL
	clearflag FLAG_HIDE_LITTLEROOT_TOWN_BIRCH
	delay 20
	clearflag FLAG_HIDE_MAP_NAME_POPUP
	warp MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB, 6, 5
	waitstate
	releaseall
	end

LittlerootTown_OnWarp:
	map_script_2 VAR_DEX_UPGRADE_JOHTO_STARTER_STATE, 1, LittlerootTown_EventScript_SetRivalBirchPosForDexUpgrade
	.2byte 0

LittlerootTown_EventScript_SetRivalBirchPosForDexUpgrade::
	addobject LOCALID_LITTLEROOT_BIRCH
	addobject LOCALID_LITTLEROOT_RIVAL
	checkplayergender
	goto_if_eq VAR_RESULT, MALE, LittlerootTown_EventScript_SetRivalBirchPosForDexUpgradeMale
	goto LittlerootTown_EventScript_SetRivalBirchPosForDexUpgradeFemale
	end

LittlerootTown_EventScript_SetRivalBirchPosForDexUpgradeMale::
	setobjectxy LOCALID_LITTLEROOT_RIVAL, 6, 10
	setobjectxy LOCALID_LITTLEROOT_BIRCH, 5, 10
	end

LittlerootTown_EventScript_SetRivalBirchPosForDexUpgradeFemale::
	setobjectxy LOCALID_LITTLEROOT_RIVAL, 13, 10
	setobjectxy LOCALID_LITTLEROOT_BIRCH, 14, 10
	end

LittlerootTown_EventScript_FatMan::
	msgbox LittlerootTown_Text_CanUsePCToStoreItems, MSGBOX_NPC
	end

LittlerootTown_EventScript_Boy::
	lock
	faceplayer
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 1, EvermereTown_BoyRift
	goto_if_eq VAR_EVERMERE_RIFT_STATE, 2, EvermereTown_BoySafe
	goto_if_set FLAG_MISSION_EVERMERE_ACTIVE, EvermereTown_BoyLight
	msgbox EvermereTown_TextBoy, MSGBOX_DEFAULT
	release
	end
EvermereTown_BoyLight:
	msgbox EvermereTown_TextBoyLight, MSGBOX_DEFAULT
	release
	end
EvermereTown_BoyRift:
	msgbox EvermereTown_TextBoyRift, MSGBOX_DEFAULT
	release
	end
EvermereTown_BoySafe:
	msgbox EvermereTown_TextBoySafe, MSGBOX_DEFAULT
	release
	end
EvermereTown_TextBoy:
	.string "There's a lake across this bridge.\n"
	.string "I love watching the water.$"
EvermereTown_TextBoyLight:
	.string "Did you see it? There was a purple\n"
	.string "light over the lake last night!\p"
	.string "It's just across this bridge.$"
EvermereTown_TextBoyRift:
	.string "The sky over the lake went dark.\n"
	.string "Is it going to reach the town?$"
EvermereTown_TextBoySafe:
	.string "The sky over the lake is clear.\n"
	.string "I heard that was you. Thanks!$"

LittlerootTown_EventScript_Twin::
	lock
	faceplayer
	goto_if_set FLAG_SYS_POKEMON_GET, LittlerootTown_EventScript_GoodLuck
	goto_if_eq VAR_EVERMERE_CHAPTER1, 3, EvermereTown_TwinForest
	msgbox EvermereTown_TextTwin, MSGBOX_DEFAULT
	release
	end

EvermereTown_TwinForest:
	msgbox EvermereTown_TextTwinForest, MSGBOX_DEFAULT
	release
	end
EvermereTown_TextTwin:
	.string "The road north leads to BELLIN TOWN.$"
EvermereTown_TextTwinForest:
	.string "Did you hear something in the woods?$"

LittlerootTown_EventScript_GoSaveBirch::
	special GetPlayerBigGuyGirlString
	msgbox LittlerootTown_Text_CanYouGoSeeWhatsHappening, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LITTLEROOT_TWIN, Common_Movement_FaceOriginalDirection
	waitmovement 0
	setvar VAR_LITTLEROOT_TOWN_STATE, 2
	release
	end

LittlerootTown_EventScript_YouSavedBirch::
	special GetPlayerBigGuyGirlString
	msgbox LittlerootTown_Text_YouSavedBirch, MSGBOX_DEFAULT
	release
	end

LittlerootTown_EventScript_GoodLuck::
	msgbox LittlerootTown_Text_GoodLuckCatchingPokemon, MSGBOX_DEFAULT
	release
	end

LittlerootTown_EventScript_NeedPokemonTriggerLeft::
	lockall
	applymovement LOCALID_LITTLEROOT_TWIN, LittlerootTown_Movement_TwinApproachPlayerLeft
	waitmovement 0
	call LittlerootTown_EventScript_DangerousWithoutPokemon
	applymovement LOCALID_LITTLEROOT_TWIN, LittlerootTown_Movement_TwinReturnLeft
	waitmovement 0
	releaseall
	end

LittlerootTown_EventScript_DangerousWithoutPokemon::
	msgbox LittlerootTown_Text_IfYouGoInGrassPokemonWillJumpOut, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LITTLEROOT_TWIN, LittlerootTown_Movement_TwinPushPlayerFromRoute
	applymovement LOCALID_PLAYER, LittlerootTown_Movement_PushPlayerBackFromRoute
	waitmovement 0
	msgbox LittlerootTown_Text_DangerousIfYouDontHavePokemon, MSGBOX_DEFAULT
	closemessage
	return

LittlerootTown_Movement_TwinApproachPlayerLeft:
	face_right
	delay_8
	disable_jump_landing_ground_effect
	jump_in_place_right
	delay_8
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	walk_fast_left
	face_down
	step_end

LittlerootTown_Movement_TwinPushPlayerFromRoute:
	walk_down
	step_end

LittlerootTown_Movement_TwinReturnLeft:
	walk_right
	walk_down
	walk_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_up
	walk_in_place_faster_down
	step_end

LittlerootTown_Movement_PushPlayerBackFromRoute:
	lock_facing_direction
	walk_down
	unlock_facing_direction
	step_end

LittlerootTown_EventScript_NeedPokemonTriggerRight::
	lockall
	applymovement LOCALID_LITTLEROOT_TWIN, LittlerootTown_Movement_TwinApproachPlayerRight
	waitmovement 0
	call LittlerootTown_EventScript_DangerousWithoutPokemon
	applymovement LOCALID_LITTLEROOT_TWIN, LittlerootTown_Movement_TwinReturnRight
	waitmovement 0
	releaseall
	end

LittlerootTown_Movement_TwinApproachPlayerRight:
	face_right
	delay_8
	disable_jump_landing_ground_effect
	jump_in_place_right
	delay_8
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_up
	walk_fast_right
	face_down
	step_end

LittlerootTown_Movement_TwinReturnRight:
	walk_left
	walk_down
	walk_left
	walk_left
	walk_left
	walk_in_place_faster_down
	step_end

LittlerootTown_EventScript_GoSaveBirchTrigger::
	lockall
	applymovement LOCALID_LITTLEROOT_TWIN, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	special GetPlayerBigGuyGirlString
	msgbox LittlerootTown_Text_CanYouGoSeeWhatsHappening, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_LITTLEROOT_TWIN, Common_Movement_FaceOriginalDirection
	waitmovement 0
	setvar VAR_LITTLEROOT_TOWN_STATE, 2
	releaseall
	end

LittlerootTown_EventScript_TownSign::
	msgbox LittlerootTown_Text_TownSign, MSGBOX_SIGN
	end

LittlerootTown_EventScript_BirchsLabSign::
	msgbox EvermereTown_TextEmptyHouse, MSGBOX_SIGN
	end

LittlerootTown_EventScript_BrendansHouseSign::
	msgbox LittlerootTown_Text_PlayersHouse, MSGBOX_SIGN
	end
EvermereTown_TextEmptyHouse:
	.string "This house is empty for now.$"

LittlerootTown_EventScript_PlayersHouseSignMale::
	msgbox LittlerootTown_Text_PlayersHouse, MSGBOX_DEFAULT
	return

LittlerootTown_EventScript_BirchsHouseSignFemale::
	msgbox LittlerootTown_Text_ProfBirchsHouse, MSGBOX_DEFAULT
	return

LittlerootTown_EventScript_MaysHouseSign::
	msgbox LittlerootTown_Text_ProfBirchsHouse, MSGBOX_SIGN
	end

LittlerootTown_EventScript_BirchsHouseSignMale::
	msgbox LittlerootTown_Text_ProfBirchsHouse, MSGBOX_DEFAULT
	return

LittlerootTown_EventScript_PlayersHouseSignFemale::
	msgbox LittlerootTown_Text_PlayersHouse, MSGBOX_DEFAULT
	return

LittlerootTown_EventScript_GiveRunningShoesTrigger0::
	lockall
	setvar VAR_0x8008, 0
	setobjectxy LOCALID_LITTLEROOT_MOM, 10, 9
	goto LittlerootTown_EventScript_GiveRunningShoesTrigger
	end

LittlerootTown_EventScript_GiveRunningShoesTrigger1::
	lockall
	setvar VAR_0x8008, 1
	setobjectxy LOCALID_LITTLEROOT_MOM, 11, 9
	goto LittlerootTown_EventScript_GiveRunningShoesTrigger
	end

LittlerootTown_EventScript_GiveRunningShoesTrigger2::
	lockall
	setvar VAR_0x8008, 2
	goto LittlerootTown_EventScript_GiveRunningShoesTrigger
	end

LittlerootTown_EventScript_GiveRunningShoesTrigger3::
	lockall
	setvar VAR_0x8008, 3
	goto LittlerootTown_EventScript_GiveRunningShoesTrigger
	end

LittlerootTown_EventScript_GiveRunningShoesTrigger4::
	lockall
	setvar VAR_0x8008, 4
	goto LittlerootTown_EventScript_GiveRunningShoesTrigger
	end

LittlerootTown_EventScript_GiveRunningShoesTrigger5::
	lockall
	setvar VAR_0x8008, 5
	goto LittlerootTown_EventScript_GiveRunningShoesTrigger
	end

LittlerootTown_EventScript_GiveRunningShoesTrigger::
	checkplayergender
	call_if_eq VAR_RESULT, MALE, LittlerootTown_EventScript_MomNoticePlayerMale
	call_if_eq VAR_RESULT, FEMALE, LittlerootTown_EventScript_MomNoticePlayerFemale
	checkplayergender
	call_if_eq VAR_RESULT, MALE, LittlerootTown_EventScript_SetHomeDoorCoordsMale
	call_if_eq VAR_RESULT, FEMALE, LittlerootTown_EventScript_SetHomeDoorCoordsFemale
	msgbox LittlerootTown_Text_WaitPlayer, MSGBOX_DEFAULT
	closemessage
	checkplayergender
	call_if_eq VAR_RESULT, MALE, LittlerootTown_EventScript_MomApproachPlayerMale
	call_if_eq VAR_RESULT, FEMALE, LittlerootTown_EventScript_MomApproachPlayerFemale
	call LittlerootTown_EventScript_GiveRunningShoes
	checkplayergender
	call_if_eq VAR_RESULT, MALE, LittlerootTown_EventScript_MomReturnHomeMale
	call_if_eq VAR_RESULT, FEMALE, LittlerootTown_EventScript_MomReturnHomeFemale
	goto LittlerootTown_EventScript_SetReceivedRunningShoes
	end

LittlerootTown_EventScript_SetHomeDoorCoordsMale::
	setvar VAR_0x8009, 5
	setvar VAR_0x800A, 8
	return

LittlerootTown_EventScript_SetHomeDoorCoordsFemale::
	setvar VAR_0x8009, 14
	setvar VAR_0x800A, 8
	return

LittlerootTown_EventScript_MomNoticePlayerMale::
	applymovement LOCALID_LITTLEROOT_MOM, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	return

LittlerootTown_EventScript_MomNoticePlayerFemale::
	applymovement LOCALID_LITTLEROOT_MOM, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	return

LittlerootTown_EventScript_MomApproachPlayerMale::
	call_if_eq VAR_0x8008, 0, LittlerootTown_EventScript_MomApproachPlayer0
	call_if_eq VAR_0x8008, 1, LittlerootTown_EventScript_MomApproachPlayer1
	call_if_eq VAR_0x8008, 2, LittlerootTown_EventScript_MomApproachPlayerMale2
	call_if_eq VAR_0x8008, 3, LittlerootTown_EventScript_MomApproachPlayerMale3
	call_if_eq VAR_0x8008, 4, LittlerootTown_EventScript_MomApproachPlayerMale4
	call_if_eq VAR_0x8008, 5, LittlerootTown_EventScript_MomApproachPlayerMale5
	return

LittlerootTown_EventScript_MomApproachPlayerFemale::
	call_if_eq VAR_0x8008, 0, LittlerootTown_EventScript_MomApproachPlayer0
	call_if_eq VAR_0x8008, 1, LittlerootTown_EventScript_MomApproachPlayer1
	call_if_eq VAR_0x8008, 2, LittlerootTown_EventScript_MomApproachPlayerFemale2
	call_if_eq VAR_0x8008, 3, LittlerootTown_EventScript_MomApproachPlayerFemale3
	call_if_eq VAR_0x8008, 4, LittlerootTown_EventScript_MomApproachPlayerFemale4
	call_if_eq VAR_0x8008, 5, LittlerootTown_EventScript_MomApproachPlayerFemale5
	return

LittlerootTown_EventScript_MomApproachPlayer0::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayer0
	waitmovement 0
	return

LittlerootTown_EventScript_MomApproachPlayer1::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayer1
	waitmovement 0
	return

LittlerootTown_EventScript_MomApproachPlayerMale2::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayerMale2
	waitmovement 0
	return

LittlerootTown_EventScript_MomApproachPlayerMale3::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayerMale3
	waitmovement 0
	return

LittlerootTown_EventScript_MomApproachPlayerMale4::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayerMale4
	waitmovement 0
	return

LittlerootTown_EventScript_MomApproachPlayerMale5::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayerMale5
	waitmovement 0
	return

LittlerootTown_EventScript_MomApproachPlayerFemale2::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayerFemale2
	waitmovement 0
	return

LittlerootTown_EventScript_MomApproachPlayerFemale3::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayerFemale3
	waitmovement 0
	return

LittlerootTown_EventScript_MomApproachPlayerFemale4::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayerFemale4
	waitmovement 0
	return

LittlerootTown_EventScript_MomApproachPlayerFemale5::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomApproachPlayerFemale5
	waitmovement 0
	return

LittlerootTown_EventScript_MomReturnHomeMale::
	call_if_eq VAR_0x8008, 0, LittlerootTown_EventScript_MomReturnHome0
	call_if_eq VAR_0x8008, 1, LittlerootTown_EventScript_MomReturnHome1
	call_if_eq VAR_0x8008, 2, LittlerootTown_EventScript_MomReturnHomeMale2
	call_if_eq VAR_0x8008, 3, LittlerootTown_EventScript_MomReturnHomeMale3
	call_if_eq VAR_0x8008, 4, LittlerootTown_EventScript_MomReturnHomeMale4
	call_if_eq VAR_0x8008, 5, LittlerootTown_EventScript_MomReturnHomeMale5
	return

LittlerootTown_EventScript_MomReturnHomeFemale::
	call_if_eq VAR_0x8008, 0, LittlerootTown_EventScript_MomReturnHome0
	call_if_eq VAR_0x8008, 1, LittlerootTown_EventScript_MomReturnHome1
	call_if_eq VAR_0x8008, 2, LittlerootTown_EventScript_MomReturnHomeFemale2
	call_if_eq VAR_0x8008, 3, LittlerootTown_EventScript_MomReturnHomeFemale3
	call_if_eq VAR_0x8008, 4, LittlerootTown_EventScript_MomReturnHomeFemale4
	call_if_eq VAR_0x8008, 5, LittlerootTown_EventScript_MomReturnHomeFemale5
	return

LittlerootTown_EventScript_MomReturnHome0::
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomReturnHome0
	waitmovement 0
	return

LittlerootTown_EventScript_MomReturnHome1::
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomReturnHome1
	waitmovement 0
	return

LittlerootTown_EventScript_MomReturnHomeMale2::
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomReturnHomeMale2
	waitmovement 0
	opendoor VAR_0x8009, VAR_0x800A
	waitdooranim
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomExitThroughDoor
	waitmovement 0
	hideobjectat LOCALID_LITTLEROOT_MOM, MAP_LITTLEROOT_TOWN
	closedoor VAR_0x8009, VAR_0x800A
	waitdooranim
	return

LittlerootTown_EventScript_MomReturnHomeMale3::
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomReturnHomeMale3
	waitmovement 0
	opendoor VAR_0x8009, VAR_0x800A
	waitdooranim
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomExitThroughDoor
	waitmovement 0
	hideobjectat LOCALID_LITTLEROOT_MOM, MAP_LITTLEROOT_TOWN
	closedoor VAR_0x8009, VAR_0x800A
	waitdooranim
	return

LittlerootTown_EventScript_MomReturnHomeMale4::
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomReturnHomeMale4
	waitmovement 0
	opendoor VAR_0x8009, VAR_0x800A
	waitdooranim
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomExitThroughDoor
	waitmovement 0
	hideobjectat LOCALID_LITTLEROOT_MOM, MAP_LITTLEROOT_TOWN
	closedoor VAR_0x8009, VAR_0x800A
	waitdooranim
	return

LittlerootTown_EventScript_MomReturnHomeMale5::
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomReturnHomeMale5
	waitmovement 0
	opendoor VAR_0x8009, VAR_0x800A
	waitdooranim
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomExitThroughDoor
	waitmovement 0
	hideobjectat LOCALID_LITTLEROOT_MOM, MAP_LITTLEROOT_TOWN
	closedoor VAR_0x8009, VAR_0x800A
	waitdooranim
	return

LittlerootTown_EventScript_MomReturnHomeFemale2::
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomReturnHomeFemale2
	waitmovement 0
	opendoor VAR_0x8009, VAR_0x800A
	waitdooranim
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomExitThroughDoor
	waitmovement 0
	hideobjectat LOCALID_LITTLEROOT_MOM, MAP_LITTLEROOT_TOWN
	closedoor VAR_0x8009, VAR_0x800A
	waitdooranim
	return

LittlerootTown_EventScript_MomReturnHomeFemale3::
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomReturnHomeFemale3
	waitmovement 0
	opendoor VAR_0x8009, VAR_0x800A
	waitdooranim
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomExitThroughDoor
	waitmovement 0
	hideobjectat LOCALID_LITTLEROOT_MOM, MAP_LITTLEROOT_TOWN
	closedoor VAR_0x8009, VAR_0x800A
	waitdooranim
	return

LittlerootTown_EventScript_MomReturnHomeFemale4::
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomReturnHomeFemale4
	waitmovement 0
	opendoor VAR_0x8009, VAR_0x800A
	waitdooranim
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomExitThroughDoor
	waitmovement 0
	hideobjectat LOCALID_LITTLEROOT_MOM, MAP_LITTLEROOT_TOWN
	closedoor VAR_0x8009, VAR_0x800A
	waitdooranim
	return

LittlerootTown_EventScript_MomReturnHomeFemale5::
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomReturnHomeFemale5
	waitmovement 0
	opendoor VAR_0x8009, VAR_0x800A
	waitdooranim
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomExitThroughDoor
	waitmovement 0
	hideobjectat LOCALID_LITTLEROOT_MOM, MAP_LITTLEROOT_TOWN
	closedoor VAR_0x8009, VAR_0x800A
	waitdooranim
	return

LittlerootTown_Movement_MomApproachPlayer0:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

LittlerootTown_Movement_MomApproachPlayer1:
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

LittlerootTown_Movement_MomApproachPlayerMale2:
	walk_right
	walk_right
	walk_right
	walk_right
	step_end

LittlerootTown_Movement_MomApproachPlayerMale3:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	step_end

LittlerootTown_Movement_MomApproachPlayerMale4:
	walk_right
	walk_right
	step_end

LittlerootTown_Movement_MomApproachPlayerMale5:
	walk_right
	walk_right
	walk_right
	step_end

LittlerootTown_Movement_MomApproachPlayerFemale2:
	walk_left
	walk_left
	walk_left
	step_end

LittlerootTown_Movement_MomApproachPlayerFemale3:
	walk_left
	walk_left
	step_end

LittlerootTown_Movement_MomApproachPlayerFemale4:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

LittlerootTown_Movement_MomApproachPlayerFemale5:
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

LittlerootTown_Movement_MomReturnHome0:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

LittlerootTown_Movement_MomReturnHome1:
	walk_down
	walk_down
	walk_down
	walk_down
	walk_down
	step_end

LittlerootTown_Movement_MomReturnHomeMale2:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_in_place_faster_up
	step_end

LittlerootTown_Movement_MomReturnHomeMale3:
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_in_place_faster_up
	step_end

LittlerootTown_Movement_MomReturnHomeMale4:
	walk_left
	walk_left
	walk_in_place_faster_up
	step_end

LittlerootTown_Movement_MomReturnHomeMale5:
	walk_left
	walk_left
	walk_left
	walk_in_place_faster_up
	step_end

LittlerootTown_Movement_MomReturnHomeFemale2:
	walk_right
	walk_right
	walk_right
	walk_in_place_faster_up
	step_end

LittlerootTown_Movement_MomReturnHomeFemale3:
	walk_right
	walk_right
	walk_in_place_faster_up
	step_end

LittlerootTown_Movement_MomReturnHomeFemale4:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_in_place_faster_up
	step_end

LittlerootTown_Movement_MomReturnHomeFemale5:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_in_place_faster_up
	step_end

LittlerootTown_Movement_MomExitThroughDoor:
	walk_up
	step_end

LittlerootTown_EventScript_Mom::
	lock
	faceplayer
	checkplayergender
	call_if_eq VAR_RESULT, MALE, LittlerootTown_EventScript_SetHomeDoorCoordsMale
	call_if_eq VAR_RESULT, FEMALE, LittlerootTown_EventScript_SetHomeDoorCoordsFemale
	call LittlerootTown_EventScript_GiveRunningShoes
	applymovement LOCALID_LITTLEROOT_MOM, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	opendoor VAR_0x8009, VAR_0x800A
	waitdooranim
	applymovement LOCALID_LITTLEROOT_MOM, LittlerootTown_Movement_MomExitThroughDoor
	waitmovement 0
	hideobjectat LOCALID_LITTLEROOT_MOM, MAP_LITTLEROOT_TOWN
	closedoor VAR_0x8009, VAR_0x800A
	waitdooranim
	goto LittlerootTown_EventScript_SetReceivedRunningShoes
	end

LittlerootTown_EventScript_SetReceivedRunningShoes::
	removeobject LOCALID_LITTLEROOT_MOM
	setflag FLAG_SYS_B_DASH
	setvar VAR_LITTLEROOT_TOWN_STATE, 4
	release
	end

LittlerootTown_EventScript_GiveRunningShoes::
	msgbox LittlerootTown_Text_WearTheseRunningShoes, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message LittlerootTown_Text_SwitchShoesWithRunningShoes
	waitfanfare
	setflag FLAG_RECEIVED_RUNNING_SHOES
	msgbox LittlerootTown_Text_ExplainRunningShoes, MSGBOX_DEFAULT
	msgbox LittlerootTown_Text_ComeHomeIfAnythingHappens, MSGBOX_DEFAULT
	closemessage
	delay 30
	return

LittlerootTown_Text_OurNewHomeLetsGoInside:
	.string "MOM: {PLAYER}, we're here, honey!\p"
	.string "It must be tiring riding with our things\n"
	.string "in the moving truck.\p"
	.string "Well, this is EVERMERE TOWN.\p"
	.string "How do you like it?\n"
	.string "This is our new home!\p"
	.string "It has a quaint feel, but it seems to be\n"
	.string "an easy place to live, don't you think?\p"
	.string "And, you get your own room, {PLAYER}!\n"
	.string "Let's go inside.$"

LittlerootTown_Text_WaitPlayer:
	.string "MOM: Wait, {PLAYER}!$"

LittlerootTown_Text_WearTheseRunningShoes:
	.string "MOM: {PLAYER}! {PLAYER}! Did you\n"
	.string "introduce yourself to PROF. BIRCH?\p"
	.string "Oh! What an adorable POKéMON!\n"
	.string "You got it from PROF. BIRCH. How nice!\p"
	.string "You're your father's child, all right.\n"
	.string "You look good together with POKéMON!\p"
	.string "Here, honey! If you're going out on an\n"
	.string "adventure, wear these RUNNING SHOES.\p"
	.string "They'll put a zip in your step!$"

LittlerootTown_Text_SwitchShoesWithRunningShoes:
	.string "{PLAYER} switched shoes with the\n"
	.string "RUNNING SHOES.$"

LittlerootTown_Text_ExplainRunningShoes:
	.string "MOM: {PLAYER}, those shoes came with\n"
	.string "instructions.\p"
	.string "“Press the B Button while wearing these\n"
	.string "RUNNING SHOES to run extra-fast!\p"
	.string "“Slip on these RUNNING SHOES and race\n"
	.string "in the great outdoors!”$"

LittlerootTown_Text_ComeHomeIfAnythingHappens:
	.string "… … … … … … … …\n"
	.string "… … … … … … … …\p"
	.string "To think that you have your very own\n"
	.string "POKéMON now…\l"
	.string "Your father will be overjoyed.\p"
	.string "…But please be careful.\n"
	.string "If anything happens, you can come home.\p"
	.string "Go on, go get them, honey!$"

LittlerootTown_Text_CanUsePCToStoreItems:
	.string "If you use a PC, you can store items\n"
	.string "and POKéMON.\p"
	.string "The power of science is staggering!$"

LittlerootTown_Text_BirchSpendsDaysInLab:
	.string "PROF. BIRCH spends days in his LAB\n"
	.string "studying, then he'll suddenly go out in\l"
	.string "the wild to do more research…\p"
	.string "When does PROF. BIRCH spend time\n"
	.string "at home?$"

LittlerootTown_Text_IfYouGoInGrassPokemonWillJumpOut:
	.string "Um, um, um!\p"
	.string "If you go outside and go in the grass,\n"
	.string "wild POKéMON will jump out!$"

LittlerootTown_Text_DangerousIfYouDontHavePokemon:
	.string "It's dangerous if you don't have\n"
	.string "your own POKéMON.$"

LittlerootTown_Text_CanYouGoSeeWhatsHappening:
	.string "Um, hi!\p"
	.string "There are scary POKéMON outside!\n"
	.string "I can hear their cries!\p"
	.string "I want to go see what's going on,\n"
	.string "but I don't have any POKéMON…\p"
	.string "Can you go see what's happening\n"
	.string "for me?$"

LittlerootTown_Text_YouSavedBirch:
	.string "You saved PROF. BIRCH!\n"
	.string "I'm so glad!$"

LittlerootTown_Text_GoodLuckCatchingPokemon:
	.string "Are you going to catch POKéMON?\n"
	.string "Good luck!$"

LittlerootTown_Text_TownSign:
	.string "EVERMERE TOWN\n"
	.string "“A town that can't be shaded any hue.”$"

LittlerootTown_Text_ProfBirchsLab:
	.string "PROF. BIRCH'S POKéMON LAB$"

LittlerootTown_Text_PlayersHouse:
	.string "{PLAYER}'s HOUSE$"

LittlerootTown_Text_ProfBirchsHouse:
	.string "YOUR NEIGHBOR'S HOUSE$"

LittlerootTown_Text_BirchSomethingToShowYouAtLab:
	.string "PROF. BIRCH: Well, well, {PLAYER}{KUN}!\n"
	.string "That was good work out there!\p"
	.string "I knew there was something special\n"
	.string "about you when I first saw you,\l"
	.string "but I never expected this.\p"
	.string "Oh, yes. Do you still have the POKéDEX\n"
	.string "I gave you?\p"
	.string "I have something to show you.\n"
	.string "Let's go to my LAB.$"


@ For a short while Sky Delivery wrote over this variable. Whoever already has a partner gets the right step back.
EvermereTown_RepairIntro:
    goto_if_ge VAR_EVERMERE_CHAPTER1, 4, EvermereTown_NoMist
    setvar VAR_EVERMERE_CHAPTER1, 4
    goto_if_unset FLAG_NEXUS_DEVICE, EvermereTown_NoMist
    setvar VAR_EVERMERE_CHAPTER1, 5
    return
EvermereTown_Transition:
    call_if_set FLAG_SYS_POKEMON_GET, EvermereTown_RepairIntro
    call_if_eq VAR_EVERMERE_CHAPTER1, 3, EvermereTown_CheckMist
    setflag FLAG_VISITED_LITTLEROOT_TOWN
    call Common_EventScript_SetupRivalGfxId
    end
EvermereTown_Load:
    @ Stage 2 permits the Mart errand; stage 3 permits the southbound return.
    goto_if_lt VAR_EVERMERE_CHAPTER1, 1, EvermereTown_BlockBridgeTiles
    setmetatile 28, 4, 16, FALSE
    setmetatile 29, 4, 17, FALSE
    setmetatile 30, 4, 18, FALSE
    @ After the Mart errand, the player must investigate the grove before reaching home.
    goto_if_eq VAR_EVERMERE_CHAPTER1, 3, EvermereTown_BlockHomeBridge
    end
EvermereTown_BlockHomeBridge:
    @ The portal opens as the player walks up; once seen, it stays open.
    call_if_ge VAR_EVERMERE_BRIDGE_WARNED, 2, EvermereTown_PortalAlreadyOpen
    setmetatile 28, 13, 612, TRUE
    setmetatile 29, 13, 605, TRUE
    setmetatile 30, 13, 614, TRUE
    end
EvermereTown_CheckMist:
    @ Mist hangs over the town for as long as the portal is open.
    goto_if_lt VAR_EVERMERE_BRIDGE_WARNED, 2, EvermereTown_NoMist
    setvar VAR_TEMP_8, 16
    savebgm MUS_SEALED_CHAMBER
EvermereTown_NoMist:
    return
EvermereTown_PortalAlreadyOpen:
    setvar VAR_TEMP_5, 5
    setvar VAR_TEMP_6, 1
EvermereTown_ShowPortal:
    setmetatile 8, 4, 708, TRUE
    setmetatile 9, 4, 709, TRUE
    setmetatile 10, 4, 710, TRUE
    setmetatile 8, 5, 711, TRUE
    setmetatile 9, 5, 714, FALSE
    setmetatile 10, 5, 715, TRUE
    return
EvermereTown_PortalAppears::
    goto_if_ne VAR_EVERMERE_CHAPTER1, 3, EvermereTown_BridgeEnd
    lockall
    setvar VAR_TEMP_6, 1
    setvar VAR_EVERMERE_BRIDGE_WARNED, 2
    setvar VAR_TEMP_5, 0
    @ The music dies and the ground rumbles.
    fadeoutbgm 2
    setvar VAR_0x8004, 1
    setvar VAR_0x8005, 1
    setvar VAR_0x8006, 10
    setvar VAR_0x8007, 4
    special ShakeCamera
    waitstate
    delay 20
    @ The sky darkens and clouds roll in.
    special StartPortalStorm
    delay 8
    doweather
    delay 40
    setvar VAR_0x8004, 1
    setvar VAR_0x8005, 1
    setvar VAR_0x8006, 16
    setvar VAR_0x8007, 3
    special ShakeCamera
    waitstate
    delay 24
    @ A flash, and the portal tears open.
    playse SE_M_THUNDERBOLT2
    special PortalFlash
    call EvermereTown_ShowPortal
    special DrawWholeMapView
    setvar VAR_0x8004, 3
    setvar VAR_0x8005, 3
    setvar VAR_0x8006, 24
    setvar VAR_0x8007, 3
    special ShakeCamera
    playse SE_WARP_IN
    call EvermereStarterGrove_OpenPortal
    waitstate
    playbgm MUS_SEALED_CHAMBER, TRUE
    delay 40
    playse SE_PIN
    applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
    waitmovement 0
    applymovement LOCALID_PLAYER, Common_Movement_Delay48
    waitmovement 0
    mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
    msgbox EvermereTown_TextPortal, MSGBOX_DEFAULT
    releaseall
    end
EvermereTown_PortalEnter::
    goto_if_ne VAR_EVERMERE_CHAPTER1, 3, EvermereTown_BridgeEnd
    lockall
    warpteleport MAP_EVERMERE_STARTER_GROVE, 20, 27
    waitstate
    releaseall
    end
EvermereTown_TextPortal:
    .string "Whoa... What is this?$"
EvermereTown_BlockBridgeTiles:
    setmetatile 28, 4, 16, TRUE
    setmetatile 29, 4, 17, TRUE
    setmetatile 30, 4, 18, TRUE
    end
EvermereTown_BridgePrompt::
    goto_if_ge VAR_EVERMERE_CHAPTER1, 5, EvermereTown_BridgeEnd
    goto_if_eq VAR_EVERMERE_CHAPTER1, 1, EvermereTown_BridgeEnd
    goto_if_eq VAR_EVERMERE_CHAPTER1, 2, EvermereTown_BridgeEnd
    @ Southbound players returning from Bellin must never be pushed north or trapped.
    specialvar VAR_RESULT, GetPlayerFacingDirection
    goto_if_eq VAR_RESULT, DIR_SOUTH, EvermereTown_BridgeEnd
    lockall
    goto_if_lt VAR_EVERMERE_CHAPTER1, 3, EvermereTown_BridgeEarly
    goto_if_eq VAR_EVERMERE_CHAPTER1, 4, EvermereTown_BridgeMom
    goto_if_ge VAR_EVERMERE_BRIDGE_WARNED, 1, EvermereTown_BridgeRepeat
    playse SE_PIN
    mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
    msgbox EvermereTown_TextBridge, MSGBOX_DEFAULT
    mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
    msgbox EvermereTown_TextBridge2, MSGBOX_DEFAULT
    setvar VAR_EVERMERE_BRIDGE_WARNED, 1
    goto EvermereTown_BridgeStepBack
EvermereTown_BridgeEarly:
    mugshot MUGSHOT_PLAYER, MUGSHOT_NEUTRAL
    msgbox EvermereTown_TextBridgeEarly, MSGBOX_DEFAULT
    goto EvermereTown_BridgeStepBack
EvermereTown_BridgeMom:
    mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
    msgbox EvermereTown_TextBridgeMom, MSGBOX_DEFAULT
    goto EvermereTown_BridgeStepBack
EvermereTown_BridgeRepeat:
    mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
    msgbox EvermereTown_TextBridgeRepeat, MSGBOX_DEFAULT
EvermereTown_BridgeStepBack:
    closemessage
    applymovement LOCALID_PLAYER, EvermereTown_Movement_NorthBridgeStepBack
    waitmovement LOCALID_PLAYER
    releaseall
    end
EvermereTown_HomeBridgePrompt::
    goto_if_ne VAR_EVERMERE_CHAPTER1, 3, EvermereTown_BridgeEnd
    lockall
    goto_if_ge VAR_EVERMERE_BRIDGE_WARNED, 1, EvermereTown_HomeBridgeRepeat
    playse SE_PIN
    mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
    msgbox EvermereTown_TextBridge, MSGBOX_DEFAULT
    mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
    msgbox EvermereTown_TextBridge2, MSGBOX_DEFAULT
    setvar VAR_EVERMERE_BRIDGE_WARNED, 1
    goto EvermereTown_HomeBridgeStepBack
EvermereTown_HomeBridgeRepeat:
    mugshot MUGSHOT_PLAYER, MUGSHOT_DETERMINED
    msgbox EvermereTown_TextBridgeRepeat, MSGBOX_DEFAULT
EvermereTown_HomeBridgeStepBack:
    closemessage
    applymovement LOCALID_PLAYER, EvermereTown_Movement_BridgeStepBack
    waitmovement LOCALID_PLAYER
    releaseall
    end
EvermereTown_BridgeEnd:
    end
EvermereTown_Movement_NorthBridgeStepBack:
    walk_down
    step_end
EvermereTown_Movement_BridgeStepBack:
    walk_up
    step_end
EvermereTown_TextBridgeEarly:
    .string "I should finish what I need to do\n"
	.string "here first.$"
EvermereTown_TextBridgeMom:
    .string "MOM is waiting for her things. And\n"
    .string "she has to meet my new partner!$"
EvermereTown_TextBridge:
    .string "Huh? What was that?$"
EvermereTown_TextBridge2:
    .string "It came from the trees out west.\n"
    .string "I need to go check it out!$"
EvermereTown_TextBridgeRepeat:
    .string "Not yet. I need to check out that\n"
    .string "sound in the woods first.$"

@ The adjacent route uses a different primary tileset. A full warp reloads both banks.
EvermereTown_ToRoute101::
    lockall
    warp MAP_ROUTE101, 10, 18
    waitstate
    releaseall
    end

EvermereTown_SouthClosed::
    @ The professor sends the player to look around home: from then on the lake is open.
    goto_if_set FLAG_MISSION_EVERMERE_ACTIVE, EvermereTown_BridgeEnd
    lockall
    mugshot MUGSHOT_PLAYER, MUGSHOT_NEUTRAL
    msgbox EvermereTown_TextSouthClosed, MSGBOX_DEFAULT
    closemessage
    applymovement LOCALID_PLAYER, EvermereTown_Movement_BridgeStepBack
    waitmovement LOCALID_PLAYER
    releaseall
    end
EvermereTown_TextSouthClosed:
    .string "I shouldn't go that way yet.$"

@ ---- life on the lake
Lake_Keeper::
	msgbox Lake_Keeper_Text, MSGBOX_NPC
	end

Lake_Keeper_Text:
	.string "I live on the water, dear.\n"
	.string "No stairs, no neighbors, no rent!\p"
	.string "The DUCKLETT visit every morning.$"

Lake_Kid::
	msgbox Lake_Kid_Text, MSGBOX_NPC
	end

Lake_Kid_Text:
	.string "One day I'll row all the way\n"
	.string "to the sea!\p"
	.string "…After lunch.$"

Lake_Duck::
	end

Lake_Fisher::
	lock
	faceplayer
	goto_if_unset FLAG_SYS_POKEMON_GET, Lake_FisherEarly
	call_if_unset FLAG_RECEIVED_OLD_ROD, Lake_FisherRod
	switch VAR_LAKE_DERBY
	case 0, Lake_Ask1
	case 1, Lake_Ask2
	case 2, Lake_Ask3
	msgbox Lake_Fisher_Done, MSGBOX_DEFAULT
	release
	end
Lake_FisherEarly:
	msgbox Lake_Fisher_Early, MSGBOX_DEFAULT
	release
	end
Lake_FisherRod:
	msgbox Lake_Fisher_Rod, MSGBOX_DEFAULT
	giveitem ITEM_OLD_ROD
	setflag FLAG_RECEIVED_OLD_ROD
	return

Lake_Ask1:
	checkspecies SPECIES_MAGIKARP
	goto_if_eq VAR_RESULT, TRUE, Lake_Show1
	msgbox Lake_Ask1_Text, MSGBOX_DEFAULT
	release
	end
Lake_Show1:
	msgbox Lake_Show1_Text, MSGBOX_DEFAULT
	giveitem ITEM_POKE_BALL, 5
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setvar VAR_LAKE_DERBY, 1
	release
	end

Lake_Ask1_Text:
	.string "Catch a MAGIKARP right here and\nbring it to me in your party!$"

Lake_Show1_Text:
	.string "Ho! That's a fine MAGIKARP!\n"
	.string "You earned this.$"

Lake_Ask2:
	checkspecies SPECIES_GOLDEEN
	goto_if_eq VAR_RESULT, TRUE, Lake_Show2
	msgbox Lake_Ask2_Text, MSGBOX_DEFAULT
	release
	end
Lake_Show2:
	msgbox Lake_Show2_Text, MSGBOX_DEFAULT
	giveitem ITEM_NET_BALL, 5
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setvar VAR_LAKE_DERBY, 2
	release
	end

Lake_Ask2_Text:
	.string "Next, a GOLDEEN. Prettiest fish\nin the whole lake!$"

Lake_Show2_Text:
	.string "Ho! That's a fine GOLDEEN!\n"
	.string "You earned this.$"

Lake_Ask3:
	checkspecies SPECIES_DRIFTRAY
	goto_if_eq VAR_RESULT, TRUE, Lake_Show3
	msgbox Lake_Ask3_Text, MSGBOX_DEFAULT
	release
	end
Lake_Show3:
	msgbox Lake_Show3_Text, MSGBOX_DEFAULT
	giveitem ITEM_WATER_STONE, 1
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_ShowBagIsFull
	setvar VAR_LAKE_DERBY, 3
	release
	end

Lake_Ask3_Text:
	.string "Last one: DRIFTRAY. It swims here\nfrom who knows where.\pYou may need a better ROD for it.$"

Lake_Show3_Text:
	.string "Ho! That's a fine DRIFTRAY!\n"
	.string "You earned this.$"

Lake_Fisher_Early:
	.string "Morning! The lake is quiet today.\n"
	.string "Come back when you have a POKéMON.$"

Lake_Fisher_Rod:
	.string "You have the look of a fisher!\n"
	.string "Here, my first ROD. Still works!$"

Lake_Fisher_Done:
	.string "You've caught everything I dream of.\n"
	.string "You are the LAKE CHAMPION!$"

End_DeskFrame::
	map_script_2 VAR_LEAGUE_STATE, 10, End_Desk
	map_script_2 VAR_DIFFICULTY_ASKED, 0, Difficulty_Ask
	.2byte 0
End_TownFrame:
	map_script_2 VAR_LEAGUE_STATE, 11, End_Outside
	.2byte 0

@ The same desk, the same evening light, and nobody has to save anything
End_Desk::
	lockall
	hidefollower
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	delay 90
	msgbox End_0, MSGBOX_DEFAULT
	closemessage
	delay 20
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox End_1, MSGBOX_DEFAULT
	call Nexus_HangUp
	closemessage
	delay 40
	msgbox End_StarWalker, MSGBOX_DEFAULT
	bufferstring STR_VAR_1, End_StarWalkerName
	call Outfit_Received
	closemessage
	delay 40
	playse SE_PIN
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox End_2, MSGBOX_DEFAULT
	closemessage
	setvar VAR_LEAGUE_STATE, 11
	fadescreen FADE_TO_BLACK
	playse SE_EXIT
	warpsilent MAP_LITTLEROOT_TOWN, 19, 33 @ the staircase house belongs to the player, boy or girl
	waitstate
	end

End_Outside::
	lockall
	checkplayergender
	call_if_eq VAR_RESULT, MALE, End_FriendByBoy
	call_if_eq VAR_RESULT, FEMALE, End_FriendByGirl
	clearflag FLAG_HIDE_LITTLEROOT_TOWN_RIVAL
	addobject LOCALID_LITTLEROOT_RIVAL
	delay 50
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	applymovement LOCALID_LITTLEROOT_RIVAL, Common_Movement_FaceLeft
	waitmovement 0
	call Friend_FaceHappy
	msgbox End_3, MSGBOX_DEFAULT
	mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
	msgbox End_4, MSGBOX_DEFAULT
	call Friend_Face
	msgbox End_5, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	delay 30
	fadeoutbgm 1
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	applymovement LOCALID_LITTLEROOT_RIVAL, Common_Movement_FaceUp
	waitmovement 0
	playbgm MUS_MIRROR_HOME, FALSE
	delay 60
	msgbox End_6, MSGBOX_DEFAULT
	closemessage
	delay 60
	applymovement LOCALID_PLAYER, Common_Movement_FaceRight
	applymovement LOCALID_LITTLEROOT_RIVAL, Common_Movement_FaceLeft
	waitmovement 0
	mugshot MUGSHOT_PLAYER, MUGSHOT_HAPPY
	msgbox End_7, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	delay 40
	fadescreenspeed FADE_TO_BLACK, 8
	setflag FLAG_HIDE_LITTLEROOT_TOWN_RIVAL
	setvar VAR_LEAGUE_STATE, 12
	special EnableNationalPokedex @ champions see the pages of every POKéMON
	special GameClear
	waitstate
	releaseall
	end
End_FriendByBoy:
	call Friend_SetGirl
	setobjectxyperm LOCALID_LITTLEROOT_RIVAL, 21, 33
	return
End_FriendByGirl:
	call Friend_SetBoy
	setobjectxyperm LOCALID_LITTLEROOT_RIVAL, 21, 33
	return

End_0:
	.string "Your desk. The chair where it all\n"
	.string "began, with a dream about a man in a\l"
	.string "hat.\p"
	.string "You sit down for a moment. Outside the\n"
	.string "window somebody is laughing.$"

End_1:
	.string "Congratulations, CHAMPION. The gates\n"
	.string "are stable. And SEVRIN has found a map\l"
	.string "with two moons on it.\p"
	.string "Whatever comes next, remember: there\n"
	.string "will always be more to discover. Good\l"
	.string "night, {PLAYER}.$"

End_2:
	.string "Something small hits the window. A\n"
	.string "pebble. There is only one person who\l"
	.string "does that.$"

End_StarWalker:
	.string "Next to the mirror hangs a coat you\n"
	.string "have never seen. Black, with gold\l"
	.string "seams, and a small card.\p"
	.string "“For the CHAMPION. Love, MOM.”$"

End_StarWalkerName:
	.string "STAR WALKER$"

End_3:
	.string "CHAMPION! Did you think you could just\n"
	.string "go to BED?$"

End_4:
	.string "I was sitting on a chair. That is NOT\n"
	.string "the same thing.$"

End_5:
	.string "Your MOM told the whole town. Twice.\n"
	.string "There is cake. It has your name on it.\l"
	.string "Spelled wrong.\p"
	.string "…Hey. Look up.$"

End_6:
	.string "High above the lake a small light\n"
	.string "crosses the sky.\p"
	.string "No storm. No voice. Nobody who needs to\n"
	.string "be saved. It is only a light, and it is\l"
	.string "on its way somewhere.$"

End_7:
	.string "Ready for another adventure?$"


@ Once, in the room where a new game begins. Later: Nexus, System, DIFFICULTY
Difficulty_Ask::
	lockall
	delay 20
	message Difficulty_Text_Ask
	waitmessage
	dynmultichoice 21, 5, TRUE, 3, 1, DYN_MULTICHOICE_CB_NONE, Difficulty_Text_Easy, Difficulty_Text_Normal, Difficulty_Text_Hard
	setvar VAR_DIFFICULTY_ASKED, 1
	callnative Script_SetPlayDifficulty
	call_if_eq VAR_RESULT, 0, Difficulty_SayEasy
	call_if_eq VAR_RESULT, 1, Difficulty_SayNormal
	call_if_eq VAR_RESULT, 2, Difficulty_SayHard
	msgbox Difficulty_Text_Later, MSGBOX_DEFAULT
	closemessage
	goto_if_set FLAG_SYS_POKEMON_GET, Difficulty_End
	goto_if_set FLAG_CHANGED_CLOTHES, Difficulty_End
	delay 30
	mugshot MUGSHOT_PLAYER, MUGSHOT_SURPRISED
	msgbox Morning_TextSuit, MSGBOX_DEFAULT
	hidemugshot
	closemessage
Difficulty_End:
	releaseall
	end

Morning_TextSuit:
	.string "{PLAYER}: …Huh? I fell asleep at the\n"
	.string "desk. Still in my training suit!\p"
	.string "Good thing there is a mirror and a box\n"
	.string "full of clean clothes.$"

Difficulty_SayEasy:
	msgbox Difficulty_Text_AboutEasy, MSGBOX_DEFAULT
	return

Difficulty_SayNormal:
	msgbox Difficulty_Text_AboutNormal, MSGBOX_DEFAULT
	return

Difficulty_SayHard:
	msgbox Difficulty_Text_AboutHard, MSGBOX_DEFAULT
	return

Difficulty_Text_Ask:
	.string "How hard should the battles be?$"

Difficulty_Text_Easy:
	.string "EASY$"

Difficulty_Text_Normal:
	.string "NORMAL$"

Difficulty_Text_Hard:
	.string "HARD$"

Difficulty_Text_AboutEasy:
	.string "EASY: other TRAINERS are weaker, and\n"
	.string "your team grows faster.$"

Difficulty_Text_AboutNormal:
	.string "NORMAL: the way the game is\n"
	.string "meant to be played.$"

Difficulty_Text_AboutHard:
	.string "HARD: other TRAINERS are stronger,\n"
	.string "and they think before they act.$"

Difficulty_Text_Later:
	.string "You can change this later in the\n"
	.string "NEXUS menu, under SYSTEM.$"
