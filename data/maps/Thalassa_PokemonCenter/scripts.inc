Thalassa_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ThalCenter_OnTransition
	.byte 0

ThalCenter_OnTransition:
	setrespawn HEAL_LOCATION_THALASSA
	end

ThalCenter_Nurse::
	setvar VAR_0x800B, LOCALID_THALASSA_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

ThalCenter_Shop::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart ThalCenter_Items
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
ThalCenter_Items:
	.2byte ITEM_DIVE_BALL
	.2byte ITEM_NET_BALL
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_HYPER_POTION
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REPEL
	.2byte ITEM_HEART_SCALE
	pokemartlistend

ThalCenter_Swimmer::
	msgbox ThalCenter_Swimmer_Text, MSGBOX_NPC
	end

ThalCenter_Swimmer_Text:
	.string "In here it is all air. I always forget\n"
	.string "how heavy my legs are.$"

