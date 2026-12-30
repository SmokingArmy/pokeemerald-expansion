CrystalCavern_MapScripts::
	.byte 0

@ The cart stands on the lower rail; whoever rides it stands behind the box, on the upper one
CrystalCavern_Cart::
	lockall
	msgbox CrystalCavern_Cart_Ask, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, CrystalCavern_CartNo
	closemessage
	hidefollower
	call_if_eq VAR_FACING, DIR_EAST, CrystalCavern_FromLeft
	call_if_eq VAR_FACING, DIR_WEST, CrystalCavern_FromRight
	call_if_eq VAR_FACING, DIR_NORTH, CrystalCavern_FromBelow
	getobjectxy LOCALID_CAVERN_CART, CURRENT_POSITION, VAR_0x8007, VAR_0x8008
	goto_if_le VAR_0x8007, 20, CrystalCavern_East
	goto CrystalCavern_West
CrystalCavern_CartNo:
	releaseall
	end

CrystalCavern_FromLeft:
	applymovement LOCALID_PLAYER, CrystalCavern_FromLeft_Move
	waitmovement 0
	return
CrystalCavern_FromRight:
	applymovement LOCALID_PLAYER, CrystalCavern_FromRight_Move
	waitmovement 0
	return
CrystalCavern_FromBelow:
	applymovement LOCALID_PLAYER, CrystalCavern_FromBelow_Move
	waitmovement 0
	return
CrystalCavern_FromLeft_Move:
	walk_up
	walk_right
	step_end
CrystalCavern_FromRight_Move:
	walk_up
	walk_left
	step_end
CrystalCavern_FromBelow_Move:
	walk_left
	walk_up
	walk_up
	walk_right
	step_end
CrystalCavern_StepOut:
	face_down
	step_end

CrystalCavern_East:
	playse SE_BIKE_BELL
	delay 30
	playse SE_TRUCK_MOVE
	applymovement LOCALID_CAVERN_CART, CrystalCavern_East_Move
	applymovement LOCALID_PLAYER, CrystalCavern_East_Move
	waitmovement LOCALID_PLAYER
	waitmovement LOCALID_CAVERN_CART
	playse SE_TRUCK_STOP
	setvar VAR_TEMP_1, 1
	setobjectxyperm LOCALID_CAVERN_CART, 38, 11
	delay 20
	applymovement LOCALID_PLAYER, CrystalCavern_StepOut
	waitmovement 0
	msgbox CrystalCavern_East_Text, MSGBOX_DEFAULT
	releaseall
	end

CrystalCavern_East_Move:
	face_right
	walk_slow_right
	walk_right
	walk_fast_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	slide_right
	walk_fast_right
	walk_right
	walk_slow_right
	step_end

CrystalCavern_West:
	playse SE_BIKE_BELL
	delay 30
	playse SE_TRUCK_MOVE
	applymovement LOCALID_CAVERN_CART, CrystalCavern_West_Move
	applymovement LOCALID_PLAYER, CrystalCavern_West_Move
	waitmovement LOCALID_PLAYER
	waitmovement LOCALID_CAVERN_CART
	playse SE_TRUCK_STOP
	setvar VAR_TEMP_1, 0
	setobjectxyperm LOCALID_CAVERN_CART, 10, 11
	delay 20
	applymovement LOCALID_PLAYER, CrystalCavern_StepOut
	waitmovement 0
	msgbox CrystalCavern_West_Text, MSGBOX_DEFAULT
	releaseall
	end

CrystalCavern_West_Move:
	face_left
	walk_slow_left
	walk_left
	walk_fast_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	slide_left
	walk_fast_left
	walk_left
	walk_slow_left
	step_end

CrystalCavern_Cart_Ask:
	.string "An old mine cart. The rails run\n"
	.string "straight across the lake.\p"
	.string "Hop in?$"

CrystalCavern_East_Text:
	.string "Whoa! That was fast!$"

CrystalCavern_West_Text:
	.string "Back where you started, with a lot\n"
	.string "of wind in your hair.$"

CrystalCavern_Research::
	msgbox CrystalCavern_Research_Text, MSGBOX_NPC
	end

CrystalCavern_Research_Text:
	.string "Look at the big one in the lake. It\n"
	.string "hums. Very softly.\p"
	.string "Three nights ago it hummed so loud\n"
	.string "that the lamps went out.$"

CrystalCavern_Exit::
	msgbox CrystalCavern_Exit_Text, MSGBOX_NPC
	end

CrystalCavern_Exit_Text:
	.string "The way to EMBERLINE is just up\n"
	.string "here, but some rocks came down.\p"
	.string "Your friend squeezed past before I\n"
	.string "could say a word!\p"
	.string "Give us a little time. It is only\n"
	.string "rocks.$"

CrystalCavern_Slate::
	trainerbattle_single TRAINER_CAVERN_SLATE, CrystalCavern_Slate_Hi, CrystalCavern_Slate_Lose
	msgbox CrystalCavern_Slate_After, MSGBOX_AUTOCLOSE
	end

CrystalCavern_Slate_Hi:
	.string "My lamp went out and I walked right\n"
	.string "into you. Let us battle!$"

CrystalCavern_Slate_Lose:
	.string "Lights out for me.$"

CrystalCavern_Slate_After:
	.string "Violet is cold, amber is warm, pink\n"
	.string "just looks nice. Trust me.$"

CrystalCavern_Opal::
	trainerbattle_single TRAINER_CAVERN_OPAL, CrystalCavern_Opal_Hi, CrystalCavern_Opal_Lose
	msgbox CrystalCavern_Opal_After, MSGBOX_AUTOCLOSE
	end

CrystalCavern_Opal_Hi:
	.string "The crystals told me you would come…\n"
	.string "They did. They really did.$"

CrystalCavern_Opal_Lose:
	.string "They did not tell me THAT.$"

CrystalCavern_Opal_After:
	.string "Hush. They are laughing at me now.$"

CrystalCavern_Rivet::
	trainerbattle_single TRAINER_CAVERN_RIVET, CrystalCavern_Rivet_Hi, CrystalCavern_Rivet_Lose
	msgbox CrystalCavern_Rivet_After, MSGBOX_AUTOCLOSE
	end

CrystalCavern_Rivet_Hi:
	.string "Eight hours of shovelling. I need a\n"
	.string "break. A battle counts!$"

CrystalCavern_Rivet_Lose:
	.string "Now I need a break from my break.$"

CrystalCavern_Rivet_After:
	.string "The old survey crew left marks all\n"
	.string "over this cave. Arrows, numbers…\p"
	.string "Nobody here knows what for.$"

