KantoSaffron_PokemonCenter_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, KCen_OnTransition
	.byte 0

KCen_OnTransition:
	setrespawn HEAL_LOCATION_KANTO_SAFFRON
	end

KCen_Nurse::
	setvar VAR_0x800B, LOCALID_KANTO_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

KCen_Man::
	lock
	faceplayer
	goto_if_ge VAR_KANTO_STATE, 4, KCen_Man_Later
	msgbox KCen_Man_1, MSGBOX_DEFAULT
	release
	end
KCen_Man_Later:
	msgbox KCen_Man_2, MSGBOX_DEFAULT
	release
	end

KCen_Man_1:
	.string "The nurse asked three TEAM ROCKET\n"
	.string "people to wipe their boots. They did.\p"
	.string "Nobody argues with a nurse.$"

KCen_Man_2:
	.string "It is over? Then I can go home and\n"
	.string "feed my MEOWTH!$"

KCen_Lass::
	msgbox KCen_Lass_Text, MSGBOX_NPC
	end

KCen_Lass_Text:
	.string "You are not from here, are you? Your\n"
	.string "shadow points the wrong way.\p"
	.string "…I am joking. But you looked!$"

KCen_Stairs::
	msgbox KCen_Stairs_Text, MSGBOX_SIGN
	end

KCen_Stairs_Text:
	.string "The stairs are roped off.$"

