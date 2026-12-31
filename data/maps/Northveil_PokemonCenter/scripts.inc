Northveil_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, NorthCenter_OnTransition
	.byte 0

NorthCenter_OnTransition:
	setrespawn HEAL_LOCATION_NORTHVEIL
	end

NorthCenter_Nurse::
	setvar VAR_0x800B, LOCALID_NORTHVEIL_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

NorthCenter_Man::
	msgbox NorthCenter_Man_Text, MSGBOX_NPC
	end

NorthCenter_Man_Text:
	.string "Warmest room in town. I have been\n"
	.string "reading the same page since breakfast.$"

NorthCenter_Girl::
	msgbox NorthCenter_Girl_Text, MSGBOX_NPC
	end

NorthCenter_Girl_Text:
	.string "Fire, Fighting, Rock and Steel moves\n"
	.string "melt ICE types. Hot soup does not.$"

