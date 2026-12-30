Willowmere_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, WillowCenter_OnTransition
	.byte 0

WillowCenter_OnTransition:
	setrespawn HEAL_LOCATION_WILLOWMERE
	end

WillowCenter_Nurse::
	setvar VAR_0x800B, LOCALID_WILLOWMERE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

WillowCenter_Man::
	msgbox WillowCenter_Man_Text, MSGBOX_NPC
	end

WillowCenter_Man_Text:
	.string "My MUDBRAY pulled a cart all day.\n"
	.string "Now it gets the good pillow.$"

WillowCenter_Woman::
	msgbox WillowCenter_Woman_Text, MSGBOX_NPC
	end

WillowCenter_Woman_Text:
	.string "Behind this building is a willow\n"
	.string "grove. Best place for a nap.$"

WillowCenter_Boy::
	msgbox WillowCenter_Boy_Text, MSGBOX_NPC
	end

WillowCenter_Boy_Text:
	.string "I ate a whole pumpkin. The nurse said\n"
	.string "she only helps POKéMON.$"

