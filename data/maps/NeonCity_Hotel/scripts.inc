NeonCity_Hotel_MapScripts::
	.byte 0

@ HOTEL ORBIT: beds in the wall, and a window in the floor
OrbitHotel_Clerk::
	lock
	faceplayer
	msgbox OrbitHotel_TextAsk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, OrbitHotel_ClerkNo
	checkmoney 500
	goto_if_eq VAR_RESULT, FALSE, OrbitHotel_ClerkPoor
	removemoney 500
	playse SE_SHOP
	waitse
	msgbox OrbitHotel_TextKey, MSGBOX_DEFAULT
	closemessage
	fadescreen FADE_TO_BLACK
	playfanfare MUS_HEAL
	waitfanfare
	special HealPlayerParty
	delay 30
	fadescreen FADE_FROM_BLACK
	msgbox OrbitHotel_TextMorning, MSGBOX_DEFAULT
	release
	end
OrbitHotel_ClerkNo:
	msgbox OrbitHotel_TextNo, MSGBOX_DEFAULT
	release
	end
OrbitHotel_ClerkPoor:
	msgbox OrbitHotel_TextPoor, MSGBOX_DEFAULT
	release
	end

OrbitHotel_Kid::
	msgbox OrbitHotel_TextKid, MSGBOX_NPC
	end
OrbitHotel_OldMan::
	msgbox OrbitHotel_TextOldMan, MSGBOX_NPC
	end
OrbitHotel_Guest::
	msgbox OrbitHotel_TextGuest, MSGBOX_NPC
	end
OrbitHotel_Shut::
	msgbox OrbitHotel_TextShut, MSGBOX_SIGN
	end
OrbitHotel_Sleeper::
	msgbox OrbitHotel_TextSleeper, MSGBOX_SIGN
	end
OrbitHotel_Sleeper2::
	msgbox OrbitHotel_TextSleeper2, MSGBOX_SIGN
	end
OrbitHotel_Open::
	msgbox OrbitHotel_TextOpen, MSGBOX_SIGN
	end
OrbitHotel_Drinks::
	msgbox OrbitHotel_TextDrinks, MSGBOX_SIGN
	end

OrbitHotel_TextAsk:
	.string "Welcome to HOTEL ORBIT!\p"
	.string "One capsule, clean sheets and the\n"
	.string "quietest night in the sky.\p"
	.string "That is ¥500 for you and your team.\n"
	.string "Would you like to stay?$"
OrbitHotel_TextKey:
	.string "Capsule 3 is yours. Watch your head\n"
	.string "when you wake up!$"
OrbitHotel_TextMorning:
	.string "Good morning! Did you see the sun\n"
	.string "come up? It does that quite often\l"
	.string "out here.$"
OrbitHotel_TextNo:
	.string "Do have a look through our floor\n"
	.string "before you go. That one is free!$"
OrbitHotel_TextPoor:
	.string "Oh! That isn't quite ¥500. The sofas\n"
	.string "cost nothing, though.$"
OrbitHotel_TextKid:
	.string "I can see my house from here! It's\n"
	.string "the green bit. No, the other one!$"
OrbitHotel_TextOldMan:
	.string "I booked one night. That was three\n"
	.string "weeks ago.\p"
	.string "I can't stop looking at it.$"
OrbitHotel_TextGuest:
	.string "I won't step on that glass. You can\n"
	.string "laugh, but I'm staying right here.$"
OrbitHotel_TextShut:
	.string "The blind is down. Someone in there\n"
	.string "is humming.$"
OrbitHotel_TextSleeper:
	.string "Zzz… Just five more light-years…$"
OrbitHotel_TextSleeper2:
	.string "Zzz… No, YOU land the ship… Zzz…$"
OrbitHotel_TextOpen:
	.string "An empty capsule. The pillow has a\n"
	.string "little planet stitched on it.$"
OrbitHotel_TextDrinks:
	.string "COMET COLA. “Shake it and see a\n"
	.string "real launch!”$"
