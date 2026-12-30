Meridian_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MeriCenter_OnTransition
	.byte 0

MeriCenter_OnTransition:
	setrespawn HEAL_LOCATION_MERIDIAN
	end

MeriCenter_Nurse::
	setvar VAR_0x800B, LOCALID_MERIDIAN_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

MeriCenter_Man::
	msgbox MeriCenter_Man_Text, MSGBOX_NPC
	end

MeriCenter_Man_Text:
	.string "This CENTER was a theater once. Look\n"
	.string "up, the ceiling still has the lamps.$"

MeriCenter_Girl::
	msgbox MeriCenter_Girl_Text, MSGBOX_NPC
	end

MeriCenter_Girl_Text:
	.string "PSYCHIC POKéMON everywhere in this\n"
	.string "town! My spoons are all bent.\p"
	.string "Bug and Ghost and Dark moves, that is\n"
	.string "what scares them.$"

