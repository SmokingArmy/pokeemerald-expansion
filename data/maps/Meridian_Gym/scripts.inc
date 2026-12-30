Meridian_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, StarGym_OnLoad
	.byte 0

StarGym_OnLoad:
	special StarGym_Draw
	end

StarGym_Mirror::
	lockall
	goto_if_set FLAG_BADGE06_GET, StarGym_MirrorStill
	playse SE_CLICK
	special StarGym_Turn
	special DrawWholeMapView
	delay 8
	goto_if_eq VAR_RESULT, 0, StarGym_MirrorEnd
	playse SE_M_MORNING_SUN
	delay 40
	playse SE_UNLOCK
	delay 30
	msgbox StarGym_Crystal_Text, MSGBOX_DEFAULT
StarGym_MirrorEnd:
	releaseall
	end
StarGym_MirrorStill:
	msgbox StarGym_Still_Text, MSGBOX_DEFAULT
	releaseall
	end

StarGym_Crystal_Text:
	.string "The crystal drinks the light.\n"
	.string "The gate of stars is open!$"

StarGym_Still_Text:
	.string "The mirrors rest. The light has found\n"
	.string "its way.$"

StarGym_Otis::
	trainerbattle_single TRAINER_STAR_OTIS, StarGym_Otis_Hi, StarGym_Otis_Lose
	msgbox StarGym_Otis_After, MSGBOX_AUTOCLOSE
	end

StarGym_Otis_Hi:
	.string "I saw you coming! In a dream!\n"
	.string "You were a bit taller, though.$"

StarGym_Otis_Lose:
	.string "I did not see THAT coming.$"

StarGym_Otis_After:
	.string "Give a mirror a push and it turns by\n"
	.string "a quarter. Two pushes and it is back.$"

StarGym_Luna::
	trainerbattle_single TRAINER_STAR_LUNA, StarGym_Luna_Hi, StarGym_Luna_Lose
	msgbox StarGym_Luna_After, MSGBOX_AUTOCLOSE
	end

StarGym_Luna_Hi:
	.string "Shhh. The stars do not like it when\n"
	.string "people stomp.$"

StarGym_Luna_Lose:
	.string "They like you anyway.$"

StarGym_Luna_After:
	.string "Not every mirror is part of the way.\n"
	.string "VESPER says people are like that too.$"

StarGym_Caspar::
	trainerbattle_single TRAINER_STAR_CASPAR, StarGym_Caspar_Hi, StarGym_Caspar_Lose
	msgbox StarGym_Caspar_After, MSGBOX_AUTOCLOSE
	end

StarGym_Caspar_Hi:
	.string "I have watched the sky for forty\n"
	.string "years. You will not surprise me.$"

StarGym_Caspar_Lose:
	.string "Well! There is a first time for\n"
	.string "everything.$"

StarGym_Caspar_After:
	.string "Start at the crystal and think your\n"
	.string "way back. That is how we find comets.$"

StarGym_Leader::
	lock
	faceplayer
	goto_if_set FLAG_BADGE06_GET, StarGym_Reward
	trainerbattle_single TRAINER_STAR_LEADER, StarGym_Leader_Hi, StarGym_Leader_Lose, StarGym_Badge
	goto StarGym_Badge

StarGym_Badge:
	goto_if_set FLAG_BADGE06_GET, StarGym_Reward
	setflag FLAG_BADGE06_GET
	message StarGym_Badge_Text
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	msgbox StarGym_Gift_Text, MSGBOX_DEFAULT
StarGym_Reward:
	goto_if_set FLAG_STAR_TM_RECEIVED, StarGym_Story
	giveitem ITEM_TM_PSYCHIC
	goto_if_eq VAR_RESULT, FALSE, StarGym_Story
	setflag FLAG_STAR_TM_RECEIVED
StarGym_Story:
	goto_if_ge VAR_MERIDIAN_STATE, 6, StarGym_LeaderAfter
	goto_if_lt VAR_MERIDIAN_STATE, 5, StarGym_LeaderEarly
	msgbox StarGym_Chart_1, MSGBOX_DEFAULT
	msgbox StarGym_Chart_2, MSGBOX_DEFAULT
	playfanfare MUS_OBTAIN_ITEM
	message StarGym_Chart_Got
	waitmessage
	waitfanfare
	setvar VAR_MERIDIAN_STATE, 6
StarGym_LeaderAfter:
	msgbox StarGym_Chart_3, MSGBOX_DEFAULT
	release
	end
StarGym_LeaderEarly:
	msgbox StarGym_Early_Text, MSGBOX_DEFAULT
	release
	end

StarGym_Guide::
	lock
	faceplayer
	goto_if_set FLAG_BADGE06_GET, StarGym_GuideWon
	msgbox StarGym_Guide_Text, MSGBOX_DEFAULT
	release
	end
StarGym_GuideWon:
	msgbox StarGym_GuideWon_Text, MSGBOX_DEFAULT
	release
	end

StarGym_Leader_Hi:
	.string "Come closer. Mind the star map, it is\n"
	.string "older than the city.\p"
	.string "I am VESPER. By day I look at people,\n"
	.string "by night I look at the sky.\p"
	.string "Both are easier to read when they\n"
	.string "think nobody is watching.\p"
	.string "You brought the light all the way up\n"
	.string "here. Now show me your own.$"

StarGym_Leader_Lose:
	.string "Bright. Very bright.$"

StarGym_Badge_Text:
	.string "{PLAYER} received the POLARIS BADGE!$"

StarGym_Gift_Text:
	.string "VESPER: The POLARIS BADGE. Sailors\n"
	.string "followed that star home. So can you.\p"
	.string "And this. PSYCHIC is not about\n"
	.string "bending spoons. It is about focus.$"

StarGym_Chart_1:
	.string "VESPER: The empty spot in the sky…\n"
	.string "So you read the guest book.\p"
	.string "A man sat here every night for a\n"
	.string "month. He never slept. He laughed at\l"
	.string "his own jokes.\p"
	.string "He had a child your age. He talked\n"
	.string "about nothing else.$"

StarGym_Chart_2:
	.string "VESPER: He told me: that spot is not\n"
	.string "empty. Something stands in front of\l"
	.string "the stars. A door, and it is closed.\p"
	.string "One morning he was gone. He left this\n"
	.string "chart. The note said: “Whoever asks.”$"

StarGym_Chart_Got:
	.string "{PLAYER} received the STAR CHART!$"

StarGym_Chart_3:
	.string "VESPER: Show the chart to his child.\n"
	.string "I am sure it was meant for two.$"

StarGym_Early_Text:
	.string "VESPER: Have you seen the painting in\n"
	.string "the MUSEUM? You should. Then come and\l"
	.string "talk to me again.$"

StarGym_Guide_Text:
	.string "Welcome to the OBSERVATORY! Pretty,\n"
	.string "is it not? And a little spooky.\p"
	.string "Lead the starlight to the crystal and\n"
	.string "the gate opens. Push a mirror to\l"
	.string "turn it.\p"
	.string "BUG, GHOST and DARK moves are what\n"
	.string "PSYCHIC types are scared of!$"

StarGym_GuideWon_Text:
	.string "You shine brighter than the lamp back\n"
	.string "there!$"

StarGym_Lamp::
	msgbox StarGym_Lamp_Text, MSGBOX_SIGN
	end

StarGym_Lamp_Text:
	.string "A brass lamp. It catches the light of\n"
	.string "one single star and never lets go.$"

StarGym_Planets::
	msgbox StarGym_Planets_Text, MSGBOX_SIGN
	end

StarGym_Planets_Text:
	.string "Tiny planets run around a brass sun.\n"
	.string "One of them has a door in it.$"

StarGym_Scope::
	msgbox StarGym_Scope_Text, MSGBOX_SIGN
	end

StarGym_Scope_Text:
	.string "The great telescope. It points at an\n"
	.string "empty spot between the stars.$"

