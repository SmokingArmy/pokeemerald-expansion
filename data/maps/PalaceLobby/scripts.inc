PalaceLobby_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, PalLobby_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, PalLobby_OnLoad
	.byte 0

PalLobby_OnTransition:
	setrespawn HEAL_LOCATION_LEAGUE
	setvar VAR_LEAGUE_RUN, 0
	end
PalLobby_OnLoad:
	call PalLobby_Open
	end
PalLobby_Open:
	setmetatile 9, 1, 0xF, TRUE
	setmetatile 10, 1, 0x54, TRUE
	setmetatile 11, 1, 0x11, TRUE
	setmetatile 9, 2, 0x5B, TRUE
	setmetatile 10, 2, 0x5C, TRUE
	setmetatile 11, 2, 0x5D, TRUE
	setmetatile 9, 3, 0x5E, TRUE
	setmetatile 10, 3, 0x5F, FALSE
	setmetatile 11, 3, 0x60, TRUE
	return

Lobby_Nurse::
	setvar VAR_0x800B, LOCALID_PALACE_NURSE
	call Common_EventScript_PkmnCenterNurse
	waitmessage
	waitbuttonpress
	release
	end

Lobby_Mart::
	lock
	faceplayer
	message gText_HowMayIServeYou
	waitmessage
	pokemart Lobby_Goods
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end
	.align 2
Lobby_Goods:
	.2byte ITEM_ULTRA_BALL
	.2byte ITEM_MAX_POTION
	.2byte ITEM_FULL_RESTORE
	.2byte ITEM_REVIVE
	.2byte ITEM_MAX_REVIVE
	.2byte ITEM_FULL_HEAL
	.2byte ITEM_ELIXIR
	.2byte ITEM_MAX_ELIXIR
	pokemartlistend

Lobby_Usher::
	msgbox Lobby_Usher_0, MSGBOX_NPC
	end

Lobby_Usher_0:
	.string "Four rooms, four masters: stone, fist,\n"
	.string "book and stage. Then the garden.\p"
	.string "Once you have gone through this door\n"
	.string "you only come out as a CHAMPION, or on\l"
	.string "a stretcher. Ha! A little joke.$"

Lobby_Fan::
	msgbox Lobby_Fan_0, MSGBOX_NPC
	end

Lobby_Fan_0:
	.string "LUZIA is my favourite! She once bowed\n"
	.string "so deeply that her crown fell off, and\l"
	.string "she did not even stop!$"

Lobby_Minccino::
	lock
	faceplayer
	playmoncry SPECIES_MINCCINO, CRY_MODE_NORMAL
	msgbox Lobby_Minccino_0, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Lobby_Minccino_0:
	.string "MINCCINO polishes the marble with its\n"
	.string "tail. You can see your face in it.$"

Lobby_Picture0::
	lockall
	msgbox Lobby_Picture0_0, MSGBOX_DEFAULT
	releaseall
	end

Lobby_Picture0_0:
	.string "HALVARD, the miller. He did not want to\n"
	.string "be painted. You can tell.$"

Lobby_Picture1::
	lockall
	msgbox Lobby_Picture1_0, MSGBOX_DEFAULT
	releaseall
	end

Lobby_Picture1_0:
	.string "OSWIN. Nineteen years. Under his chair\n"
	.string "you can see a very old GROWLITHE.$"

Lobby_Picture2::
	lockall
	msgbox Lobby_Picture2_0, MSGBOX_DEFAULT
	releaseall
	end

Lobby_Picture2_0:
	.string "LIV, who never spoke. The painter wrote\n"
	.string "under it: “She laughed ONCE.”$"

Lobby_Picture3::
	lockall
	msgbox Lobby_Picture3_0, MSGBOX_DEFAULT
	releaseall
	end

Lobby_Picture3_0:
	.string "A new frame. It is still empty.$"

