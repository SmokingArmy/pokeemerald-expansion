Meridian_Museum_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, MeriMuseum_OnTransition
	.byte 0

MeriMuseum_OnTransition:
	checkplayergender
	call_if_eq VAR_RESULT, MALE, Friend_SetGirl
	call_if_eq VAR_RESULT, FEMALE, Friend_SetBoy
	end

MeriMuseum_Friend::
	lock
	faceplayer
	goto_if_ge VAR_MERIDIAN_STATE, 5, MeriMuseum_FriendAfter
	call Friend_FaceSet
	msgbox MeriMuseum_1, MSGBOX_DEFAULT
	hidemugshot
	closemessage
	applymovement LOCALID_MUSEUM_FRIEND, Common_Movement_FaceUp
	applymovement LOCALID_PLAYER, Common_Movement_FaceUp
	waitmovement 0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, MeriMuseum_CameraUp
	waitmovement 0
	delay 40
	msgbox MeriMuseum_2, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_MUSEUM_CURATOR, MeriMuseum_CuratorComes
	waitmovement 0
	msgbox MeriMuseum_3, MSGBOX_DEFAULT
	msgbox MeriMuseum_4, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CAMERA, MeriMuseum_CameraDown
	waitmovement 0
	special RemoveCameraObject
	playse SE_PIN
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	delay 30
	msgbox MeriMuseum_5, MSGBOX_DEFAULT
	closemessage
	call Nexus_Ring
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox MeriMuseum_6, MSGBOX_DEFAULT
	msgbox MeriMuseum_7, MSGBOX_DEFAULT
	call Nexus_HangUp
	applymovement LOCALID_MUSEUM_FRIEND, Common_Movement_FacePlayer
	waitmovement 0
	call Friend_FaceSet
	msgbox MeriMuseum_8, MSGBOX_DEFAULT
	hidemugshot
	setvar VAR_MERIDIAN_STATE, 5
	setflag FLAG_MISSION_MUSEUM_DONE
	setflag FLAG_MISSION_SPOT_ACTIVE
	call_if_set FLAG_BADGE06_GET, MeriMuseum_ChartNow
	release
	end
MeriMuseum_ChartNow:
	setvar VAR_MERIDIAN_STATE, 6
	return
MeriMuseum_FriendAfter:
	goto_if_ge VAR_MERIDIAN_STATE, 6, MeriMuseum_FriendChart
	call Friend_FaceSet
	msgbox MeriMuseum_9, MSGBOX_DEFAULT
	hidemugshot
	release
	end

MeriMuseum_FriendChart:
	call Friend_FaceHappy
	msgbox MeriMuseum_10, MSGBOX_DEFAULT
	call Friend_FaceSet
	msgbox MeriMuseum_11, MSGBOX_DEFAULT
	hidemugshot
	setflag FLAG_MISSION_SPOT_DONE
	release
	end

MeriMuseum_CameraUp:
	walk_slow_up
	walk_slow_up
	walk_slow_up
	step_end

MeriMuseum_CameraDown:
	walk_down
	walk_down
	walk_down
	step_end

MeriMuseum_CuratorComes:
	walk_up
	walk_up
	walk_up
	walk_in_place_faster_left
	step_end

MeriMuseum_Curator::
	lock
	faceplayer
	goto_if_ge VAR_MERIDIAN_STATE, 5, MeriMuseum_CuratorAfter
	msgbox MeriMuseum_Curator_Text, MSGBOX_DEFAULT
	release
	end
MeriMuseum_CuratorAfter:
	msgbox MeriMuseum_Curator_After, MSGBOX_DEFAULT
	release
	end

MeriMuseum_Painting::
	lockall
	goto_if_ge VAR_MERIDIAN_STATE, 5, MeriMuseum_PaintingAfter
	msgbox MeriMuseum_Painting_Text, MSGBOX_DEFAULT
	releaseall
	end
MeriMuseum_PaintingAfter:
	msgbox MeriMuseum_Painting_After, MSGBOX_DEFAULT
	releaseall
	end

MeriMuseum_1:
	.string "{PLAYER}! Come here. Quick. Look at\n"
	.string "the big painting.$"

MeriMuseum_2:
	.string "Six doors standing in the night sky.\n"
	.string "A road of light runs through them.\p"
	.string "In the middle there is a star with\n"
	.string "four points. Or is it somebody?$"

MeriMuseum_3:
	.string "CURATOR: Beautiful, is it not? Nobody\n"
	.string "knows who painted it.\p"
	.string "The old tales call it the WALKER. It\n"
	.string "senses the way from one sky to the\l"
	.string "next, and the doors open for it.\p"
	.string "A children's story, of course.$"

MeriMuseum_4:
	.string "CURATOR: There is one word on the\n"
	.string "frame that no book explains.\p"
	.string "It says “OMNEXION”.$"

MeriMuseum_5:
	.string "Your partner looks at the painting\n"
	.string "and does not move at all.$"

MeriMuseum_6:
	.string "PROFESSOR: {PLAYER}, your device sent\n"
	.string "me a picture. That glow, right there,\l"
	.string "around the star…\p"
	.string "I have seen it before. Around your\n"
	.string "own partner, each time a rift opens.$"

MeriMuseum_7:
	.string "PROFESSOR: So somebody saw a rift\n"
	.string "three hundred years ago. And painted\l"
	.string "it as something kind.\p"
	.string "Do not speak of this too loudly. Not\n"
	.string "everybody loves old stories for the\l"
	.string "right reasons.$"

MeriMuseum_8:
	.string "Kind. I like that.\p"
	.string "Look what I found! The guest book by\n"
	.string "the door. That is Dad's writing!\p"
	.string "“If the same spot in the sky stays\n"
	.string "empty every night, ask the lady under\l"
	.string "the dome.”\p"
	.string "The dome… The OBSERVATORY! The LEADER\n"
	.string "there must have known him!$"

MeriMuseum_10:
	.string "A star chart? From the LEADER? Show\n"
	.string "me, show me, show me!$"

MeriMuseum_11:
	.string "That is Dad's hand again. He drew the\n"
	.string "empty spot, and a line that goes\l"
	.string "right through it.\p"
	.string "A line to somewhere. I will send a\n"
	.string "picture to the PROFESSOR. If anybody\l"
	.string "can read this, he can.$"

MeriMuseum_9:
	.string "I am copying every word Dad wrote in\n"
	.string "that book.\p"
	.string "You try the OBSERVATORY. The LEADER\n"
	.string "talks to strong trainers first.$"

MeriMuseum_Curator_Text:
	.string "CURATOR: Please, go and look! Your\n"
	.string "friend has been standing there since\l"
	.string "I opened the door.$"

MeriMuseum_Curator_After:
	.string "CURATOR: Two hundred guests on the\n"
	.string "first day! Most of them came for the\l"
	.string "crown. But they stay for the stars.$"

MeriMuseum_Painting_Text:
	.string "“TALES FROM THE STARS”\n"
	.string "Six doors, one road, one star.$"

MeriMuseum_Painting_After:
	.string "“TALES FROM THE STARS”\p"
	.string "In the corner somebody painted four\n"
	.string "people waving at the sky. They do not\l"
	.string "look afraid.$"

MeriMuseum_Girl::
	msgbox MeriMuseum_Girl_Text, MSGBOX_NPC
	end

MeriMuseum_Girl_Text:
	.string "That stone fell from the sky! If you\n"
	.string "look at it long enough it looks back.$"

MeriMuseum_Man::
	msgbox MeriMuseum_Man_Text, MSGBOX_NPC
	end

MeriMuseum_Man_Text:
	.string "My great-grandfather drove that tram.\n"
	.string "He was late once. In forty years.$"

MeriMuseum_Kid::
	msgbox MeriMuseum_Kid_Text, MSGBOX_NPC
	end

MeriMuseum_Kid_Text:
	.string "I spun the star globe and the lady\n"
	.string "said “hands off”.\p"
	.string "I did not even touch it! It spins by\n"
	.string "itself!$"

MeriMuseum_Crown::
	msgbox MeriMuseum_Crown_Text, MSGBOX_SIGN
	end

MeriMuseum_Crown_Text:
	.string "THE CROWN OF THE RIVER KING\p"
	.string "“He ruled for one summer. He was\n"
	.string "mostly a fisherman.”$"

MeriMuseum_Skull::
	msgbox MeriMuseum_Skull_Text, MSGBOX_SIGN
	end

MeriMuseum_Skull_Text:
	.string "A very old skull. The label says:\n"
	.string "“Friendly, we think.”$"

MeriMuseum_Tram::
	msgbox MeriMuseum_Tram_Text, MSGBOX_SIGN
	end

MeriMuseum_Tram_Text:
	.string "LINE 5, the first tram of MERIDIAN.\n"
	.string "“Small model. The real one had a\l"
	.string "stove inside.”$"

MeriMuseum_Spoons::
	msgbox MeriMuseum_Spoons_Text, MSGBOX_SIGN
	end

MeriMuseum_Spoons_Text:
	.string "Three silver spoons, bent by the very\n"
	.string "first LEADER of the city.\p"
	.string "“Without using hands.”$"

MeriMuseum_Globe::
	msgbox MeriMuseum_Globe_Text, MSGBOX_SIGN
	end

MeriMuseum_Globe_Text:
	.string "THE STAR GLOBE\p"
	.string "It turns with the sky. One small\n"
	.string "patch has no stars at all. The paint\l"
	.string "there is perfectly fine.$"

MeriMuseum_Stone::
	msgbox MeriMuseum_Stone_Text, MSGBOX_SIGN
	end

MeriMuseum_Stone_Text:
	.string "THE STAR STONE\p"
	.string "Purple light runs through the cracks,\n"
	.string "slow like breathing.$"

MeriMuseum_Book::
	msgbox MeriMuseum_Book_Text, MSGBOX_SIGN
	end

MeriMuseum_Book_Text:
	.string "The guest book. The last page says:\n"
	.string "“BEST MUSEUM. NEEDS MORE SNACKS.”$"

MeriMuseum_Art::
	msgbox MeriMuseum_Art_Text, MSGBOX_SIGN
	end

MeriMuseum_Art_Text:
	.string "An old painting in a gold frame. The\n"
	.string "eyes of the people follow you home.$"

MeriMuseum_View::
	msgbox MeriMuseum_View_Text, MSGBOX_SIGN
	end

MeriMuseum_View_Text:
	.string "A landscape from the old days. The\n"
	.string "mountain still looks just the same.$"

MeriMuseum_Desk::
	msgbox MeriMuseum_Desk_Text, MSGBOX_NPC
	end

MeriMuseum_Desk_Text:
	.string "Welcome to the MERIDIAN MUSEUM! The\n"
	.string "person who brings the last crate pays\l"
	.string "nothing. Ever.$"

