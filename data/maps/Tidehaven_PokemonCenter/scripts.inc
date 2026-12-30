Tidehaven_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, TideCenter_OnTransition
	.byte 0

TideCenter_OnTransition:
	setrespawn HEAL_LOCATION_TIDEHAVEN
	end

TideCenter_Nurse::
	setvar VAR_0x800B, LOCALID_TIDEHAVEN_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

TideCenter_Sailor::
	msgbox TideCenter_Sailor_Text, MSGBOX_NPC
	end

TideCenter_Sailor_Text:
	.string "I get seasick. My POKéMON do not.\n"
	.string "I am here for me.$"

TideCenter_Woman::
	msgbox TideCenter_Woman_Text, MSGBOX_NPC
	end

TideCenter_Woman_Text:
	.string "Did you walk through the woods?\n"
	.string "The beach side has the best shells.$"

TideCenter_Boy::
	msgbox TideCenter_Boy_Text, MSGBOX_NPC
	end

TideCenter_Boy_Text:
	.string "My SHELLOS is pink. My sister's\n"
	.string "is blue. Mine is better.$"

