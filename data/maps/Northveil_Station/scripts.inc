Northveil_Station_MapScripts::
	.byte 0

NorthStation_Man::
	lock
	faceplayer
	goto_if_ge VAR_FROST_STATE, 5, NorthStation_After
	msgbox NorthStation_0, MSGBOX_DEFAULT
	release
	end
NorthStation_After:
	msgbox NorthStation_1, MSGBOX_DEFAULT
	release
	end

NorthStation_0:
	.string "WEATHER STATION NORTHVEIL. Forecast for\n"
	.string "tomorrow: snow. For next week: snow.\p"
	.string "The cold does not come from the sky. It\n"
	.string "comes from the lake. Something down\l"
	.string "there drinks the heat.\p"
	.string "The light goes to the swept spots on\n"
	.string "the ice. If you want to see it, go\l"
	.string "where it goes.$"

NorthStation_1:
	.string "My needles jumped when that thing began\n"
	.string "to hum! And then, look at this: half a\l"
	.string "degree warmer. First time this year!$"

