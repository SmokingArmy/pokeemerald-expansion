// One row per mission. Ids are stable: never reuse one.
// Title at most 24 letters, the other lines at most 33.
// The story scripts own acceptance, completion and rewards through the two flags.
#define NX_MISSION_TRACK_VAR VAR_NEXUS_TRACKED_MISSION
static const struct NexusMission sNexusMissions[] = {
    {
        .id = 1, .category = NX_MISSION_STORY,
        .acceptedFlag = FLAG_MISSION_EVERMERE_ACTIVE, .completedFlag = FLAG_MISSION_EVERMERE_DONE,
        .title = COMPOUND_STRING("TROUBLE AT HOME"),
        .description = COMPOUND_STRING("A light over the lake at home."),
        .objective = COMPOUND_STRING("Search the lake south of EVERMERE."),
        .reward = COMPOUND_STRING("The PROFESSOR's trust"),
    },
    {
        .id = 2, .category = NX_MISSION_STORY,
        .acceptedFlag = FLAG_MISSION_ANCHOR_ACTIVE, .completedFlag = FLAG_MISSION_ANCHOR_DONE,
        .title = COMPOUND_STRING("THE FIRST ANCHOR"),
        .description = COMPOUND_STRING("The LEAGUE guards old machines."),
        .objective = COMPOUND_STRING("Win the DRESCO GYM badge."),
        .reward = COMPOUND_STRING("GYM badge and anchor data"),
    },
    {
        .id = 3, .category = NX_MISSION_STORY,
        .acceptedFlag = FLAG_MISSION_RED_DOOR_ACTIVE, .completedFlag = FLAG_MISSION_RED_DOOR_DONE,
        .title = COMPOUND_STRING("THE RED DOOR"),
        .description = COMPOUND_STRING("A voice spoke of a red door."),
        .objective = COMPOUND_STRING("Find it in DRESCO CITY."),
        .reward = COMPOUND_STRING("Answers"),
    },
    {
        .id = 4, .category = NX_MISSION_STORY,
        .acceptedFlag = FLAG_MISSION_SEAL_RIFT_ACTIVE, .completedFlag = FLAG_MISSION_SEAL_RIFT_DONE,
        .title = COMPOUND_STRING("SEAL THE RIFT"),
        .description = COMPOUND_STRING("Calibrate the fracture at HQ."),
        .objective = COMPOUND_STRING("Visit HQ, then Evermere Lake."),
        .reward = COMPOUND_STRING("Evermere restored"),
    },
    {
        .id = 5, .category = NX_MISSION_SIDE,
        .acceptedFlag = FLAG_MISSION_COSMIC_ACTIVE, .completedFlag = FLAG_MISSION_COSMIC_DONE,
        .progressVar = VAR_COSMIC_RESEARCH, .target = 6,
        .title = COMPOUND_STRING("COSMIC RESEARCH"),
        .description = COMPOUND_STRING("Rift energy changes wild POKéMON."),
        .objective = COMPOUND_STRING("Catch 6 kinds of COSMIC FORMS."),
        .reward = COMPOUND_STRING("Rare items from HQ"),
    },
    {
        .id = 6, .category = NX_MISSION_STORY,
        .acceptedFlag = FLAG_MISSION_PLATFORM_ACTIVE, .completedFlag = FLAG_MISSION_PLATFORM_DONE,
        .title = COMPOUND_STRING("THE SILENT PLATFORM"),
        .description = COMPOUND_STRING("A crew is stuck south of TIDEHAVEN."),
        .objective = COMPOUND_STRING("Light 3 buoys. Save the crew."),
        .reward = COMPOUND_STRING("The harbor's thanks"),
    },
    {
        .id = 7, .category = NX_MISSION_STORY,
        .acceptedFlag = FLAG_MISSION_RECORDING_ACTIVE, .completedFlag = FLAG_MISSION_RECORDING_DONE,
        .title = COMPOUND_STRING("A VOICE ON THE LINE"),
        .description = COMPOUND_STRING("A father left a message."),
        .objective = COMPOUND_STRING("Take it to the PROFESSOR at HQ."),
        .reward = COMPOUND_STRING("A direction"),
    },
    {
        .id = 8, .category = NX_MISSION_SIDE,
        .acceptedFlag = FLAG_MISSION_LUNCH_ACTIVE, .completedFlag = FLAG_MISSION_LUNCH_DONE,
        .progressVar = VAR_LUNCH_COUNT, .target = 3,
        .title = COMPOUND_STRING("LUNCH RUN"),
        .description = COMPOUND_STRING("Three sandwiches, one city."),
        .objective = COMPOUND_STRING("Deliver them all in DRESCO CITY."),
        .reward = COMPOUND_STRING("Something from a cousin"),
    },
};
