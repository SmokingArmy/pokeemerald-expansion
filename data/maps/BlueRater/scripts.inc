BlueRater_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, BRat_OnTransition
	.byte 0

BRat_OnTransition:
	call BlueWorld_Flags
	goto_if_ge VAR_BLUE_STATE, 6, BRat_InColor
	end
BRat_InColor:
	setmaplayoutindex LAYOUT_BLUE_RATER_COLOR
	savebgm MUS_BLUE_COLOR
	end

BRat_Man::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 6, BRat_Man_Later
	msgbox BRat_Man_1, MSGBOX_DEFAULT
	release
	end
BRat_Man_Later:
	msgbox BRat_Man_2, MSGBOX_DEFAULT
	release
	end

BRat_Man_1:
	.string "I am the NAME JUDGE. Names are my life!\p"
	.string "Yours is {PLAYER}? It fits in seven\n"
	.string "letters. Very good. Very sensible.$"

BRat_Man_2:
	.string "{PLAYER}, I have judged the names of\n"
	.string "the colors. PURPLE is excellent. BEIGE\l"
	.string "must go.$"

BRat_Kid::
	lock
	faceplayer
	goto_if_ge VAR_BLUE_STATE, 6, BRat_Kid_Later
	msgbox BRat_Kid_1, MSGBOX_DEFAULT
	release
	end
BRat_Kid_Later:
	msgbox BRat_Kid_2, MSGBOX_DEFAULT
	release
	end

BRat_Kid_1:
	.string "Up, up, down, down. I wait for\n"
	.string "something to happen.$"

BRat_Kid_2:
	.string "It happened! I pressed B at the right\n"
	.string "moment! It was ME!$"

BRat_TV::
	msgbox BRat_TV_Text, MSGBOX_SIGN
	end

BRat_TV_Text:
	.string "Four boys are walking along some train\n"
	.string "A film in four shades. The hero wears a\n"
	.string "light hat. The villain wears a dark\l"
	.string "one. That is the whole story.$"

BRat_Pad::
	msgbox BRat_Pad_Text, MSGBOX_SIGN
	end

BRat_Pad_Text:
	.string "A list of names, all of them judged.\p"
	.string "“MISSINGNO.: refuses to say how it is\n"
	.string "spelled.”$"

