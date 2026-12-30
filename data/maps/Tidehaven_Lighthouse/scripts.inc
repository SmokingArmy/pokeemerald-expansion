Tidehaven_Lighthouse_MapScripts::
	.byte 0

TideLight_Keeper::
	lock
	faceplayer
	goto_if_ge VAR_TIDEHAVEN_BEACON, 3, TideLight_KeeperAfter
	goto_if_eq VAR_TIDEHAVEN_BEACON, 2, TideLight_KeeperFix
	msgbox TideLight_Keeper_Dark, MSGBOX_DEFAULT
	release
	end
TideLight_KeeperFix:
	msgbox TideLight_Keeper_Give, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_TRUCK_DOOR
	delay 40
	playse SE_PIN
	delay 40
	fadescreen FADE_FROM_BLACK
	setvar VAR_TIDEHAVEN_BEACON, 3
	msgbox TideLight_Keeper_Lit, MSGBOX_DEFAULT
	giveitem ITEM_MYSTIC_WATER
TideLight_KeeperAfter:
	msgbox TideLight_Keeper_After, MSGBOX_DEFAULT
	release
	end

TideLight_Bird::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_WINGULL, CRY_MODE_NORMAL
	msgbox Tidehaven_Wingull_Text, MSGBOX_DEFAULT
	waitmoncry
	release
	end

TideLight_Keeper_Dark:
	.string "Forty years, never one dark night.\n"
	.string "Then the old LENS cracked.\p"
	.string "The new one is lost at sea. The\n"
	.string "HARBOR OFFICE is asking around.$"

TideLight_Keeper_Give:
	.string "Is that… my LENS?! Hand it here!\n"
	.string "Mind the stairs. Wait right there!$"

TideLight_Keeper_Lit:
	.string "She shines! Look at her shine!\p"
	.string "Take this. It washed up the same\n"
	.string "night the LENS broke.$"

TideLight_Keeper_After:
	.string "Tell the HARBOR OFFICE they can\n"
	.string "sail tonight. Go on!$"

