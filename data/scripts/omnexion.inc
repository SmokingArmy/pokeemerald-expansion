@ Call from the endgame map event; not automatically attached to any map.
EventScript_OmnexionEncounter::
	lockall
	seteventmon SPECIES_OMNEXION, 100
	special BattleSetup_StartLegendaryBattle
	releaseall
	end

@ Call from a reward NPC after the intended story requirement.
EventScript_OmnexionBallReward::
	giveitem ITEM_MULTIVERSE_BALL
	return

@ Luminex does not evolve by level. Call this from the story scene where the villain tries to
@ capture it: Luminex cries out and becomes Omnexion, and the player can't cancel it.
@ VAR_RESULT is FALSE if there is no Luminex in the party.
EventScript_OmnexionAwakening::
	callnative Script_PickLuminexForAwakening
	goto_if_eq VAR_RESULT, FALSE, EventScript_OmnexionAwakeningEnd
	playmoncry SPECIES_LUMINEX, CRY_MODE_ENCOUNTER
	waitmoncry
	callnative Script_TriggerUniqueEvolution
	setvar VAR_RESULT, TRUE
EventScript_OmnexionAwakeningEnd::
	return

@ The same moment on its own, ready to put on a map trigger.
EventScript_OmnexionAwakeningTrigger::
	lockall
	call EventScript_OmnexionAwakening
	releaseall
	end

