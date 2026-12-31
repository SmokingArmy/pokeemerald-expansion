Crownreach_Pagoda_MapScripts::
	.byte 0

CrownPagoda_Monk::
	lock
	faceplayer
	goto_if_set FLAG_CROWN_MONK, CrownPagoda_Again
	msgbox CrownPagoda_0, MSGBOX_DEFAULT
	giveitem ITEM_DRACO_PLATE
	goto_if_eq VAR_RESULT, FALSE, CrownPagoda_End
	setflag FLAG_CROWN_MONK
CrownPagoda_Again:
	msgbox CrownPagoda_1, MSGBOX_DEFAULT
CrownPagoda_End:
	release
	end

CrownPagoda_0:
	.string "A visitor! With such clear eyes. The\n"
	.string "star beside you walks quietly. But I\l"
	.string "hear it.\p"
	.string "Take this. It lay under the bell for\n"
	.string "as long as anyone can remember.$"

CrownPagoda_1:
	.string "The old song goes like this: “When the\n"
	.string "star has grown, it opens its eyes. And\l"
	.string "every door in the world opens with it.”\p"
	.string "I always thought it was a nice song.\n"
	.string "Lately I am not sure.$"

