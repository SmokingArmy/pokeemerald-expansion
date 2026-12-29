EvermereRiftPocket_MapScripts::
	.byte 0

RiftPocket_Return::
	lockall
	msgbox RiftPocket_TextReturn, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RiftPocket_Release
	closemessage
	warp MAP_EVERMERE_LAKESIDE, 31, 8
	waitstate
	releaseall
	end
RiftPocket_Guard::
	lockall
	faceplayer
	playmoncry SPECIES_MURKLUME, CRY_MODE_ENCOUNTER
	msgbox RiftPocket_TextGuard, MSGBOX_DEFAULT
	waitmoncry
	setwildbattle SPECIES_MURKLUME, 12
	dowildbattle
	specialvar VAR_RESULT, GetBattleOutcome
	goto_if_eq VAR_RESULT, B_OUTCOME_WON, RiftPocket_GuardDone
	goto_if_eq VAR_RESULT, B_OUTCOME_CAUGHT, RiftPocket_GuardDone
	msgbox RiftPocket_TextGuardStill, MSGBOX_DEFAULT
	releaseall
	end
RiftPocket_GuardDone:
	setflag FLAG_RIFT_GUARD_CLEARED
	removeobject 2
	msgbox RiftPocket_TextGuardCalm, MSGBOX_DEFAULT
	releaseall
	end
RiftPocket_Nexspark::
	lock
	faceplayer
	playmoncry SPECIES_NEXSPARK, CRY_MODE_NORMAL
	goto_if_unset FLAG_RIFT_GUARD_CLEARED, RiftPocket_NexsparkScared
	msgbox RiftPocket_TextNexspark, MSGBOX_DEFAULT
	setflag FLAG_RIFT_NEXSPARK_FRIEND
	waitmoncry
	release
	end
RiftPocket_NexsparkScared:
	msgbox RiftPocket_TextScared, MSGBOX_DEFAULT
	waitmoncry
	release
	end

RiftPocket_Stabilizer::
	lockall
	goto_if_unset FLAG_RIFT_GUARD_CLEARED, RiftPocket_NotStable
	goto_if_unset FLAG_RIFT_NEXSPARK_FRIEND, RiftPocket_FindFriend
	msgbox RiftPocket_TextSync, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RiftPocket_Release
	closemessage
	playse SE_WARP_IN
	special PortalFlash
	delay 32
	mugshot MUGSHOT_PROFESSOR_HOLOGRAM
	msgbox RiftPocket_TextProfessor, MSGBOX_DEFAULT
	setvar VAR_EVERMERE_RIFT_STATE, 2
	setflag FLAG_MISSION_SEAL_RIFT_DONE
	setvar VAR_NEXUS_TRACKED_MISSION, 0
	closemessage
	warp MAP_EVERMERE_LAKESIDE, 31, 8
	waitstate
	releaseall
	end
RiftPocket_FindFriend:
	msgbox RiftPocket_TextFindFriend, MSGBOX_DEFAULT
	goto RiftPocket_Release
RiftPocket_NotStable:
	msgbox RiftPocket_TextNotStable, MSGBOX_DEFAULT
RiftPocket_Release:
	releaseall
	end

RiftPocket_TextReturn:
	.string "The gateway leads back to the lake.\n"
	.string "Return home for now?$"
RiftPocket_TextGuard:
	.string "A frightened MURKLUME blocks\n"
	.string "the energy feed!$"
RiftPocket_TextGuardStill:
	.string "The MURKLUME is still agitated.\n"
	.string "I'll have to help it first.$"
RiftPocket_TextGuardCalm:
	.string "The energy settles. The path to\n"
	.string "the stabilizer is safe now.$"
RiftPocket_TextScared:
	.string "A tiny POKéMON trembles.\n"
	.string "The unstable energy scares it.$"
RiftPocket_TextNexspark:
	.string "NEXSPARK: Nyx…\p"
	.string "The little POKéMON glows when it\n"
	.string "looks at the stabilizer.$"
RiftPocket_TextNotStable:
	.string "NEXUS: Energy too unstable.\n"
	.string "Calm the POKéMON near the passage.$"
RiftPocket_TextSync:
	.string "NEXUS: Anchor signal acquired.\n"
	.string "NEXSPARK is resonating with it!\p"
	.string "Activate the stabilizer?$"
RiftPocket_TextProfessor:
	.string "PROFESSOR: That's it! The little\n"
	.string "one helped us align the fracture.\p"
	.string "I'll bring it safely to HQ.\n"
	.string "Head home before the gate shuts!$"
RiftPocket_TextHome:
	.string "The lake is peaceful again.\n"
	.string "The fracture has closed!\p"
	.string "Mission complete: SEAL THE RIFT.\p"
	.string "CHAPTER 1: THE AWAKENING\n"
	.string "Complete!$"

RiftPocket_TextFindFriend:
	.string "A tiny POKéMON is waiting nearby.\n"
	.string "Maybe it can help the stabilizer.$"
