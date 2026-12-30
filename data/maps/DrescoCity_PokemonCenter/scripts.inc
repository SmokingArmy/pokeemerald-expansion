DrescoCity_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, DrescoCenter_OnTransition
	.byte 0

DrescoCenter_OnTransition:
	setrespawn HEAL_LOCATION_DRESCO_CITY
	end

DrescoCenter_Nurse::
	setvar VAR_0x800B, LOCALID_DRESCO_CITY_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

DrescoCenter_Woman::
	msgbox DrescoCenter_Woman_Text, MSGBOX_NPC
	end

DrescoCenter_Woman_Text:
	.string "The only quiet room in the city.\n"
	.string "I come here for lunch.$"

DrescoCenter_Man::
	msgbox DrescoCenter_Man_Text, MSGBOX_NPC
	end

DrescoCenter_Man_Text:
	.string "The GYM LEADER likes STEEL. My bugs\n"
	.string "bounced right off.$"

DrescoCenter_Boy::
	msgbox DrescoCenter_Boy_Text, MSGBOX_NPC
	end

DrescoCenter_Boy_Text:
	.string "I took the wrong train and ended up\n"
	.string "here. Best mistake ever!$"

