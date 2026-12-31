Crownreach_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, CrownCenter_OnTransition
	.byte 0

CrownCenter_OnTransition:
	setrespawn HEAL_LOCATION_CROWNREACH
	end

CrownCenter_Nurse::
	setvar VAR_0x800B, LOCALID_CROWNREACH_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

CrownCenter_Man::
	msgbox CrownCenter_Man_Text, MSGBOX_NPC
	end

CrownCenter_Man_Text:
	.string "I got up here at the ninth try. Those\n"
	.string "GOLEMs know my name by now.$"

CrownCenter_Girl::
	msgbox CrownCenter_Girl_Text, MSGBOX_NPC
	end

CrownCenter_Girl_Text:
	.string "ICE and FAIRY moves hurt a dragon. So\n"
	.string "do other dragons.$"

