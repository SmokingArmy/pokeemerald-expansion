NeonCity_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, NeonCenter_OnTransition
	.byte 0

NeonCenter_OnTransition:
	setrespawn HEAL_LOCATION_NEON_CITY
	end

NeonCenter_Nurse::
	setvar VAR_0x800B, LOCALID_NEON_CITY_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

NeonCenter_Woman::
	msgbox NeonCenter_TextWoman, MSGBOX_NPC
	end

NeonCenter_Man::
	msgbox NeonCenter_TextMan, MSGBOX_NPC
	end

NeonCenter_Racer::
	msgbox NeonCenter_TextRacer, MSGBOX_NPC
	end

NeonCenter_TextWoman:
	.string "Even out here among the stars, the\n"
	.string "nurse knows every POKéMON by name.$"

NeonCenter_TextMan:
	.string "My POKéMON gets spaceship sickness.\p"
	.string "One night in here and it's as good\n"
	.string "as new.$"

NeonCenter_TextRacer:
	.string "I took the last bend way too fast.\p"
	.string "Here's a tip: ride right behind\n"
	.string "someone, then swing out and pass!$"
