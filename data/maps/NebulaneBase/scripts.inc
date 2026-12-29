NebulaneBase_MapScripts::
	.byte 0

NebulaneBase_ToRoute::
	lockall
	warpteleport MAP_GALAXY_ROUTE, 56, 12
	waitstate
	releaseall
	end

NebulaneBase_Center::
	lockall
	msgbox NebulaneBase_TextCenter, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NebulaneBase_End
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	fadescreen FADE_FROM_BLACK
	msgbox NebulaneBase_TextHealed, MSGBOX_DEFAULT
NebulaneBase_End:
	releaseall
	end

NebulaneBase_Mart::
	lockall
	message gText_HowMayIServeYou
	waitmessage
	pokemart NebulaneBase_MartList
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	releaseall
	end
	.align 2
NebulaneBase_MartList:
	.2byte ITEM_POKE_BALL
	.2byte ITEM_GREAT_BALL
	.2byte ITEM_POTION
	.2byte ITEM_SUPER_POTION
	.2byte ITEM_ANTIDOTE
	.2byte ITEM_PARALYZE_HEAL
	.2byte ITEM_AWAKENING
	.2byte ITEM_REPEL
	.2byte ITEM_ESCAPE_ROPE
	.2byte ITEM_NONE

NebulaneBase_Locked::
	msgbox NebulaneBase_TextLocked, MSGBOX_SIGN
	end

NebulaneBase_Tech::
	msgbox NebulaneBase_TextTech, MSGBOX_NPC
	end

NebulaneBase_Woman::
	msgbox NebulaneBase_TextWoman, MSGBOX_NPC
	end

NebulaneBase_Boy::
	msgbox NebulaneBase_TextBoy, MSGBOX_NPC
	end

NebulaneBase_TextCenter:
	.string "Rest your POKéMON here?$"
NebulaneBase_TextHealed:
	.string "Your POKéMON are fully healed!$"
NebulaneBase_TextLocked:
	.string "It's locked.$"
NebulaneBase_TextTech:
	.string "The PROFESSOR works in the big\n"
	.string "building. Only the pads reach it.$"
NebulaneBase_TextWoman:
	.string "I still look down by accident.\n"
	.string "There is a lot of down out here.$"
NebulaneBase_TextBoy:
	.string "My ball rolled off the edge once.\n"
	.string "It came back a week later!$"

NebulaneBase_LaunchPadSign::
	msgbox NebulaneBase_TextLaunchPad, MSGBOX_SIGN
	end

NebulaneBase_TextLaunchPad:
	.string "NEBULANE LAUNCH PAD\n"
	.string "Next stop: the stars!$"
