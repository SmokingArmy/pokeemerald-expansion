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
