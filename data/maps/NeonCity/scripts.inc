@ The first big city in space. Shops and the gym open with their own maps.
NeonCity_MapScripts::
	.byte 0

NeonCity_Noodles::
	lock
	faceplayer
	msgbox NeonCity_TextNoodles, MSGBOX_DEFAULT
	message gText_HowMayIServeYou
	waitmessage
	pokemart NeonCity_NoodlesItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
NeonCity_NoodlesItems:
	.2byte ITEM_LAVA_COOKIE
	.2byte ITEM_FRESH_WATER
	.2byte ITEM_SODA_POP
	.2byte ITEM_LEMONADE
	pokemartlistend

NeonCity_Stones::
	lock
	faceplayer
	msgbox NeonCity_TextStones, MSGBOX_DEFAULT
	message gText_HowMayIServeYou
	waitmessage
	pokemart NeonCity_StonesItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
NeonCity_StonesItems:
	.2byte ITEM_FIRE_STONE
	.2byte ITEM_WATER_STONE
	.2byte ITEM_THUNDER_STONE
	.2byte ITEM_LEAF_STONE
	.2byte ITEM_ICE_STONE
	.2byte ITEM_LINKING_CORD
	.2byte ITEM_KINGS_ROCK
	.2byte ITEM_OVAL_STONE
	.2byte ITEM_RAZOR_CLAW
	.2byte ITEM_REAPER_CLOTH
	.2byte ITEM_BLACK_AUGURITE
	.2byte ITEM_AUSPICIOUS_ARMOR
	.2byte ITEM_MALICIOUS_ARMOR
	.2byte ITEM_UPGRADE
	.2byte ITEM_DUBIOUS_DISC
	pokemartlistend

NeonCity_Junk::
	msgbox NeonCity_TextJunk, MSGBOX_NPC
	end

NeonCity_Berries::
	lock
	faceplayer
	msgbox NeonCity_TextBerries, MSGBOX_DEFAULT
	message gText_HowMayIServeYou
	waitmessage
	pokemart NeonCity_BerriesItems
	msgbox gText_PleaseComeAgain, MSGBOX_DEFAULT
	release
	end

	.align 2
NeonCity_BerriesItems:
	.2byte ITEM_ORAN_BERRY
	.2byte ITEM_CHERI_BERRY
	.2byte ITEM_PECHA_BERRY
	.2byte ITEM_RAWST_BERRY
	.2byte ITEM_ASPEAR_BERRY
	.2byte ITEM_CHESTO_BERRY
	pokemartlistend

NeonCity_Glow::
	msgbox NeonCity_TextGlow, MSGBOX_NPC
	end

NeonCity_Shopper1::
	msgbox NeonCity_TextShopper1, MSGBOX_NPC
	end

NeonCity_Shopper2::
	msgbox NeonCity_TextShopper2, MSGBOX_NPC
	end

NeonCity_Shopper3::
	msgbox NeonCity_TextShopper3, MSGBOX_NPC
	end

NeonCity_Walker1::
	msgbox NeonCity_TextWalker1, MSGBOX_NPC
	end

NeonCity_Walker2::
	msgbox NeonCity_TextWalker2, MSGBOX_NPC
	end

NeonCity_Walker3::
	msgbox NeonCity_TextWalker3, MSGBOX_NPC
	end

NeonCity_Runner::
	msgbox NeonCity_TextRunner, MSGBOX_NPC
	end

NeonCity_Karaoke::
	goto_if_eq VAR_NEON_DELIVERY, 3, NeonCity_HandOver
	msgbox NeonCity_TextKaraoke, MSGBOX_NPC
	end

NeonCity_Cosmic::
	msgbox NeonCity_TextCosmic, MSGBOX_NPC
	end

NeonCity_Eater::
	goto_if_eq VAR_NEON_DELIVERY, 8, NeonCity_HandOver
	msgbox NeonCity_TextEater, MSGBOX_NPC
	end

NeonCity_Plaza1::
	msgbox NeonCity_TextPlaza1, MSGBOX_NPC
	end

NeonCity_Plaza2::
	msgbox NeonCity_TextPlaza2, MSGBOX_NPC
	end

NeonCity_Hologram::
	goto_if_eq VAR_NEON_DELIVERY, 7, NeonCity_HandOver
	msgbox NeonCity_TextHologram, MSGBOX_NPC
	end

NeonCity_Arcade::
	msgbox NeonCity_TextArcade, MSGBOX_NPC
	end

NeonCity_Arcade2::
	msgbox NeonCity_TextArcade2, MSGBOX_NPC
	end

NeonCity_Racer::
	msgbox NeonCity_TextRacer, MSGBOX_NPC
	end

NeonCity_Racer2::
	msgbox NeonCity_TextRacer2, MSGBOX_NPC
	end

NeonCity_Arena::
	msgbox NeonCity_TextArena, MSGBOX_NPC
	end

NeonCity_Arena2::
	msgbox NeonCity_TextArena2, MSGBOX_NPC
	end

NeonCity_Courier::
	lock
	faceplayer
	goto_if_ge VAR_NEON_DELIVERY, 100, NeonCity_CourierPay
	goto_if_eq VAR_NEON_DELIVERY, 99, NeonCity_CourierLate
	goto_if_ne VAR_NEON_DELIVERY, 0, NeonCity_CourierBusy
NeonCity_CourierAsk:
	msgbox NeonCity_TextCourier, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, NeonCity_CourierNo
	special NeonDelivery_Start
	msgbox NeonCity_TextCourierGo, MSGBOX_DEFAULT
	release
	end

NeonCity_CourierNo:
	msgbox NeonCity_TextCourierNo, MSGBOX_DEFAULT
	release
	end

NeonCity_CourierBusy:
	msgbox NeonCity_TextCourierBusy, MSGBOX_DEFAULT
	release
	end

NeonCity_CourierLate:
	setvar VAR_NEON_DELIVERY, 0
	msgbox NeonCity_TextCourierLate, MSGBOX_DEFAULT
	goto NeonCity_CourierAsk

NeonCity_CourierPay:
	special NeonDelivery_Pay
	playse SE_SHOP
	msgbox NeonCity_TextCourierPay, MSGBOX_DEFAULT
	goto_if_set FLAG_DELIVERY_FIRST_PAY, NeonCity_CourierAsk
	msgbox NeonCity_TextCourierGift, MSGBOX_DEFAULT
	giveitem ITEM_QUICK_BALL, 5
	goto_if_eq VAR_RESULT, FALSE, NeonCity_CourierEnd
	setflag FLAG_DELIVERY_FIRST_PAY
NeonCity_CourierEnd:
	release
	end

NeonCity_HandOver::
	lock
	faceplayer
	special NeonDelivery_HandOver
	playse SE_SUCCESS
	goto_if_eq VAR_RESULT, 0, NeonCity_HandOverLast
	msgbox NeonCity_TextHandOver, MSGBOX_DEFAULT
	release
	end

NeonCity_HandOverLast:
	msgbox NeonCity_TextHandOverLast, MSGBOX_DEFAULT
	release
	end

NeonDelivery_EventScript_Late::
	lockall
	msgbox NeonCity_TextTimeUp, MSGBOX_DEFAULT
	releaseall
	end

NeonCity_Tech::
	goto_if_eq VAR_NEON_DELIVERY, 5, NeonCity_HandOver
	msgbox NeonCity_TextTech, MSGBOX_NPC
	end

NeonCity_Music::
	goto_if_eq VAR_NEON_DELIVERY, 4, NeonCity_HandOver
	msgbox NeonCity_TextMusic, MSGBOX_NPC
	end

NeonCity_Gym::
	msgbox NeonCity_TextGym, MSGBOX_NPC
	end

NeonCity_GymFan::
	goto_if_eq VAR_NEON_DELIVERY, 6, NeonCity_HandOver
	msgbox NeonCity_TextGymFan, MSGBOX_NPC
	end

NeonCity_Hotel::
	goto_if_eq VAR_NEON_DELIVERY, 1, NeonCity_HandOver
	msgbox NeonCity_TextHotel, MSGBOX_NPC
	end

NeonCity_Garden::
	goto_if_eq VAR_NEON_DELIVERY, 2, NeonCity_HandOver
	msgbox NeonCity_TextGarden, MSGBOX_NPC
	end

NeonCity_Welcome::
	msgbox NeonCity_TextWelcome, MSGBOX_NPC
	end

NeonCity_HotelDoor::
	msgbox NeonCity_TextHotelDoor, MSGBOX_SIGN
	end

NeonCity_KaraokeDoor::
	msgbox NeonCity_TextKaraokeDoor, MSGBOX_SIGN
	end

NeonCity_CosmicDoor::
	msgbox NeonCity_TextCosmicDoor, MSGBOX_SIGN
	end

NeonCity_Apartment::
	msgbox NeonCity_TextApartment, MSGBOX_SIGN
	end

NeonCity_NoodleDoor::
	msgbox NeonCity_TextNoodleDoor, MSGBOX_SIGN
	end

NeonCity_ClubDoor::
	msgbox NeonCity_TextClubDoor, MSGBOX_SIGN
	end

NeonCity_ArcadeDoor::
	msgbox NeonCity_TextArcadeDoor, MSGBOX_SIGN
	end

NeonCity_RaceDoor::
	msgbox NeonCity_TextRaceDoor, MSGBOX_SIGN
	end

NeonCity_DeliveryDoor::
	msgbox NeonCity_TextDeliveryDoor, MSGBOX_SIGN
	end

NeonCity_TechDoor::
	msgbox NeonCity_TextTechDoor, MSGBOX_SIGN
	end

NeonCity_MusicDoor::
	msgbox NeonCity_TextMusicDoor, MSGBOX_SIGN
	end

NeonCity_CenterDoor::
	msgbox NeonCity_TextCenterDoor, MSGBOX_SIGN
	end

NeonCity_MartDoor::
	msgbox NeonCity_TextMartDoor, MSGBOX_SIGN
	end

NeonCity_LabDoor::
	msgbox NeonCity_TextLabDoor, MSGBOX_SIGN
	end

NeonCity_Vending::
	msgbox NeonCity_TextVending, MSGBOX_SIGN
	end

NeonCity_Sign::
	msgbox NeonCity_TextSign, MSGBOX_SIGN
	end

NeonCity_Planet::
	msgbox NeonCity_TextPlanet, MSGBOX_SIGN
	end

NeonCity_TextNoodles:
	.string "Star noodles! Hot enough to melt a\n"
	.string "space helmet!$"

NeonCity_TextStones:
	.string "Star stones, moon stones, maybe a\n"
	.string "rock from my garden…\p"
	.string "No refunds!$"

NeonCity_TextJunk:
	.string "Genuine satellite parts! Slightly\n"
	.string "stolen from the sky!$"

NeonCity_TextBerries:
	.string "Berries grown in zero gravity.\p"
	.string "They're perfectly round. All of them.$"

NeonCity_TextGlow:
	.string "Glow sticks! Glow hats! Glow socks!\p"
	.string "If it doesn't glow, this isn't the\n"
	.string "city for you.$"

NeonCity_TextShopper1:
	.string "I've been in this line for an hour.\n"
	.string "Worth it.$"

NeonCity_TextShopper2:
	.string "So many stalls, so little money…$"

NeonCity_TextShopper3:
	.string "The whole market smells like noodles.\n"
	.string "I love it here.$"

NeonCity_TextWalker1:
	.string "Watch the traffic! Those hover cars\n"
	.string "never slow down.$"

NeonCity_TextWalker2:
	.string "Every light in this city runs on\n"
	.string "star energy.$"

NeonCity_TextWalker3:
	.string "First time in NEON CITY?\n"
	.string "Don't look down.$"

NeonCity_TextRunner:
	.string "I can cross the whole city in one\n"
	.string "minute! Wanna see?$"

NeonCity_TextKaraoke:
	.string "My friends have been singing in there\n"
	.string "since yesterday.$"

NeonCity_TextCosmic:
	.string "The MART by the south market has a\n"
	.string "COSMIC COUNTER!\p"
	.string "Everything there fell from the sky.$"

NeonCity_TextEater:
	.string "Noodles after midnight just taste\n"
	.string "better.$"

NeonCity_TextPlaza1:
	.string "Meet you at the hologram, he said.\n"
	.string "That was an hour ago.$"

NeonCity_TextPlaza2:
	.string "Best view of the stars in the whole\n"
	.string "city, right here.$"

NeonCity_TextHologram:
	.string "The hologram shows a world nobody has\n"
	.string "landed on yet.\p"
	.string "It changed its shape last week.\n"
	.string "I'm trying to find out why.$"

NeonCity_TextArcade:
	.string "New high score! …Almost.$"

NeonCity_TextArcade2:
	.string "STAR PILOT lets you fly your own\n"
	.string "ship! Go in and try it!$"


NeonCity_TextRacer:
	.string "My board is faster.$"

NeonCity_TextRacer2:
	.string "In your dreams!$"

NeonCity_TextArena:
	.string "Only the strongest trainers get to\n"
	.string "fight in the arena.$"

NeonCity_TextArena2:
	.string "I heard the crowd from three\n"
	.string "platforms away!$"

NeonCity_TextCourier:
	.string "Three parcels, one clock! Want to\n"
	.string "fly a round for SKY DELIVERY?$"

NeonCity_TextCourierGo:
	.string "Follow the arrow! First stop:\n"
	.string "{STR_VAR_1}.$"

NeonCity_TextCourierNo:
	.string "The parcels aren't going anywhere.\n"
	.string "That's sort of the problem.$"

NeonCity_TextCourierBusy:
	.string "The clock's running! Go, go, go!$"

NeonCity_TextCourierLate:
	.string "The clock beat you, huh? Happens to\n"
	.string "all of us. No harm done.$"

NeonCity_TextCourierPay:
	.string "All three delivered! That's ¥{STR_VAR_1}\n"
	.string "with the bonus for speed.$"

NeonCity_TextCourierGift:
	.string "Your first round, too! Take these.\n"
	.string "Fast hands need fast BALLS.$"

NeonCity_TextHandOver:
	.string "My parcel! Thank you!\p"
	.string "The next one is for\n"
	.string "{STR_VAR_1}.$"

NeonCity_TextHandOverLast:
	.string "My parcel! Thank you!\p"
	.string "That was the last one. The courier\n"
	.string "has your pay.$"

NeonCity_TextTimeUp:
	.string "Time's up! The parcels go back to\n"
	.string "the courier.$"

NeonCity_TextTech:
	.string "If a sign is blinking, that's\n"
	.string "on purpose. Mostly.$"

NeonCity_TextMusic:
	.string "Shh. Best song in the whole galaxy\n"
	.string "is on.$"

NeonCity_TextGym:
	.string "ZIVA is back, and the GYM is open!\p"
	.string "Mind the gates of light inside.$"

NeonCity_TextGymFan:
	.string "Look at that pink roof! You can see\n"
	.string "it from orbit!$"

NeonCity_TextHotel:
	.string "Our hotel room has a window in the\n"
	.string "floor. I didn't sleep at all.$"

NeonCity_TextGarden:
	.string "They brought these trees up from the\n"
	.string "ground, one by one.$"

NeonCity_TextWelcome:
	.string "Welcome to NEON CITY, the biggest\n"
	.string "city among the stars!$"

NeonCity_TextHotelDoor:
	.string "HOTEL ORBIT\p"
	.string "Fully booked tonight.$"

NeonCity_TextKaraokeDoor:
	.string "KARAOKE BAR\p"
	.string "Someone is singing very loudly. The\n"
	.string "door is locked.$"

NeonCity_TextCosmicDoor:
	.string "COSMIC POKéMON SHOP\p"
	.string "“Opening soon!”$"

NeonCity_TextApartment:
	.string "The door is locked.$"

NeonCity_TextNoodleDoor:
	.string "NOODLE HOUSE\p"
	.string "Every seat is taken.$"

NeonCity_TextClubDoor:
	.string "Members only.$"

NeonCity_TextArcadeDoor:
	.string "STAR ARCADE\p"
	.string "“New machines on the way!”$"

NeonCity_TextRaceDoor:
	.string "HOVERBOARD CLUB\p"
	.string "“Sign-ups open soon!”$"

NeonCity_TextArenaDoor:
	.string "BATTLE ARENA\p"
	.string "“Next tournament: to be announced.”$"

NeonCity_TextDeliveryDoor:
	.string "SKY DELIVERY\p"
	.string "“Now hiring! Ask the courier.”$"

NeonCity_TextTechDoor:
	.string "BOLT ELECTRONICS\p"
	.string "Closed for restocking.$"

NeonCity_TextMusicDoor:
	.string "RECORD STORE\p"
	.string "The door is locked.$"

NeonCity_TextCenterDoor:
	.string "POKéMON CENTER\p"
	.string "“We are still setting up!”$"

NeonCity_TextMartDoor:
	.string "POKé MART\p"
	.string "“We are still setting up!”$"

NeonCity_TextLabDoor:
	.string "The door is locked.$"

NeonCity_TextVending:
	.string "A vending machine. It hums a little\n"
	.string "tune.$"

NeonCity_TextSign:
	.string "NEON CITY\p"
	.string "North: Gym   South: Spaceport\n"
	.string "West: Night Market   East: Arcade$"

NeonCity_TextPlanet:
	.string "A hologram of a ringed planet turns\n"
	.string "slowly in the light.$"

NeonCity_RaceMarshal::
	lock
	faceplayer
	call_if_unset FLAG_RACE_TUTORIAL, NeonRace_Welcome
NeonRace_Ask:
	message NeonRace_TextAsk
	waitmessage
	dynmultipush NeonRace_TextRookie, 0
	call_if_set FLAG_RACE_WON_ROOKIE, NeonRace_ListStreet
	call_if_set FLAG_RACE_WON_STREET, NeonRace_ListNeon
	dynmultipush NeonRace_TextRules, 8
	dynmultipush NeonRace_TextNo, 9
	dynmultistack 16, 1, FALSE, 5, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 8, NeonRace_Rules
	goto_if_gt VAR_RESULT, 2, NeonRace_Bye
	copyvar VAR_0x8004, VAR_RESULT
	msgbox NeonRace_TextGo, MSGBOX_DEFAULT
	closemessage
	callnative Script_HoverRace
	waitstate
	goto_if_eq VAR_RESULT, 0, NeonRace_GaveUp
	goto_if_eq VAR_RESULT, 1, NeonRace_Won
	msgbox NeonRace_TextLost, MSGBOX_DEFAULT
	release
	end
NeonRace_Welcome:
	msgbox NeonRace_TextWelcome, MSGBOX_DEFAULT
	msgbox NeonRace_TextRulesLong, MSGBOX_DEFAULT
	setflag FLAG_RACE_TUTORIAL
	return
NeonRace_Rules:
	msgbox NeonRace_TextRulesLong, MSGBOX_DEFAULT
	goto NeonRace_Ask
NeonRace_ListStreet:
	dynmultipush NeonRace_TextStreet, 1
	return
NeonRace_ListNeon:
	dynmultipush NeonRace_TextNeon, 2
	return
NeonRace_Bye:
	msgbox NeonRace_TextBye, MSGBOX_DEFAULT
	release
	end
NeonRace_GaveUp:
	msgbox NeonRace_TextGaveUp, MSGBOX_DEFAULT
	release
	end
@ Each class pays its prize once. After that it is all about the time.
NeonRace_Won:
	msgbox NeonRace_TextWon, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8004, 0, NeonRace_WonRookie
	goto_if_eq VAR_0x8004, 1, NeonRace_WonStreet
	goto_if_set FLAG_RACE_WON_NEON, NeonRace_WonAgain
	giveitem ITEM_RARE_CANDY, 3
	goto_if_eq VAR_RESULT, FALSE, NeonRace_NoRoom
	setflag FLAG_RACE_WON_NEON
	msgbox NeonRace_TextChampion, MSGBOX_DEFAULT
	release
	end
NeonRace_WonRookie:
	goto_if_set FLAG_RACE_WON_ROOKIE, NeonRace_WonAgain
	goto_if_set FLAG_HOVERBOARD, NeonRace_HasBoard
	msgbox NeonRace_TextBoard, MSGBOX_DEFAULT
	giveitem ITEM_HOVERBOARD, 1
	goto_if_eq VAR_RESULT, FALSE, NeonRace_NoRoom
	setflag FLAG_HOVERBOARD
	setflag FLAG_RACE_WON_ROOKIE
	msgbox NeonRace_TextNextStreet, MSGBOX_DEFAULT
	release
	end
NeonRace_HasBoard:
	giveitem ITEM_SUPER_POTION, 5
	goto_if_eq VAR_RESULT, FALSE, NeonRace_NoRoom
	setflag FLAG_RACE_WON_ROOKIE
	msgbox NeonRace_TextNextStreet, MSGBOX_DEFAULT
	release
	end
NeonRace_WonStreet:
	goto_if_set FLAG_RACE_WON_STREET, NeonRace_WonAgain
	giveitem ITEM_QUICK_CLAW, 1
	goto_if_eq VAR_RESULT, FALSE, NeonRace_NoRoom
	setflag FLAG_RACE_WON_STREET
	msgbox NeonRace_TextNextNeon, MSGBOX_DEFAULT
	release
	end
NeonRace_NoRoom:
	msgbox NeonRace_TextNoRoom, MSGBOX_DEFAULT
	release
	end
NeonRace_WonAgain:
	msgbox NeonRace_TextAgain, MSGBOX_DEFAULT
	release
	end

NeonRace_TextWelcome:
	.string "This is the NEON CIRCUIT! Two laps\n"
	.string "over the city, four riders.\p"
	.string "No board? No problem. I'll lend\n"
	.string "you one!$"

NeonRace_TextRulesLong:
	.string "Hold A to go and steer with LEFT\n"
	.string "and RIGHT. Bends pull you out!\p"
	.string "Yellow pads give you a boost.\n"
	.string "Tuck in behind a rider to catch\l"
	.string "their slipstream!\p"
	.string "Green cells store one. Press B to\n"
	.string "use it. You can carry three.\p"
	.string "No tricks, no walls. The fastest\n"
	.string "rider wins. START stops the race.$"

NeonRace_TextAsk:
	.string "Which race are you riding?$"

NeonRace_TextGo:
	.string "To the starting line!$"

NeonRace_TextBye:
	.string "The track's here all night!$"

NeonRace_TextLost:
	.string "Good ride! The pads and cells\n"
	.string "make all the difference.$"

NeonRace_TextGaveUp:
	.string "Need a breather? Come back\n"
	.string "any time.$"

NeonRace_TextWon:
	.string "First place! What a ride!$"

NeonRace_TextBoard:
	.string "You ride like you were born on it.\n"
	.string "Keep the board. It's yours!$"

NeonRace_TextNextStreet:
	.string "You're ready for the STREET class.\n"
	.string "Those riders are quicker!$"

NeonRace_TextNextNeon:
	.string "Only the NEON class is left.\n"
	.string "The fastest riders in the city!$"

NeonRace_TextChampion:
	.string "You beat them all! You're the\n"
	.string "champion of the NEON CIRCUIT!$"

NeonRace_TextNoRoom:
	.string "Your BAG is full! Make some room\n"
	.string "and win it again.$"

NeonRace_TextAgain:
	.string "Still got it! Now try to beat\n"
	.string "your best time.$"

NeonRace_TextRookie:
	.string "ROOKIE$"

NeonRace_TextStreet:
	.string "STREET$"

NeonRace_TextNeon:
	.string "NEON$"

NeonRace_TextRules:
	.string "RULES$"

NeonRace_TextNo:
	.string "NOT NOW$"

