Emberline_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, EmberCenter_OnTransition
	.byte 0

EmberCenter_OnTransition:
	setrespawn HEAL_LOCATION_EMBERLINE
	end

EmberCenter_Nurse::
	setvar VAR_0x800B, LOCALID_EMBERLINE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

EmberCenter_Man::
	msgbox EmberCenter_Man_Text, MSGBOX_NPC
	end

EmberCenter_Man_Text:
	.string "Burn ointment is free in this town.\n"
	.string "Take two.$"

EmberCenter_Woman::
	msgbox EmberCenter_Woman_Text, MSGBOX_NPC
	end

EmberCenter_Woman_Text:
	.string "The train crew sleeps here until the\n"
	.string "line is fixed. They snore in rhythm.$"

EmberCenter_Boy::
	msgbox EmberCenter_Boy_Text, MSGBOX_NPC
	end

EmberCenter_Boy_Text:
	.string "I counted eleven TALONFLAME today.\n"
	.string "Or one TALONFLAME, eleven times.$"

