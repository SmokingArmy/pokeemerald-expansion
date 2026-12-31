Aerie_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, AerieCenter_OnTransition
	.byte 0

AerieCenter_OnTransition:
	setrespawn HEAL_LOCATION_AERIE
	end

AerieCenter_Nurse::
	setvar VAR_0x800B, LOCALID_AERIE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

AerieCenter_Man::
	msgbox AerieCenter_Man_Text, MSGBOX_NPC
	end

AerieCenter_Man_Text:
	.string "We hold on to the beds in the winter.\n"
	.string "The nurse ties them down, just in case.$"

AerieCenter_Girl::
	msgbox AerieCenter_Girl_Text, MSGBOX_NPC
	end

AerieCenter_Girl_Text:
	.string "FLYING POKéMON up here, all of them.\n"
	.string "Electric, Ice and Rock moves keep them\l"
	.string "on the ground.$"

