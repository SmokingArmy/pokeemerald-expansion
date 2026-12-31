# Which building stands where (never use one twice across maps)
Sheet A = Fire Red style sheet, sheet B = big outdoor sheet. Numbers: top left corner in sheet B.
- Evermere (lake village): the two red family houses, straw-tile house (B 547,1541), bush house (B 1154,1565), round hut on the landing (B 1258,1559). Lakeside: blue roof, green roof
- Route 102: thatched cottage; gate house
- Bellin (autumn, own tilesets bellin_harvest): orange round-gable house (B 1920,1394, mirrored), blue gable, brown hip roof, stone tower; Center and Mart from sheet A
- Dresco, Neon City: city blocks of their own
- Tidehaven: green log house (B 861,1246), red wave roof (B 1392,1245), pink gable (B 1760,1393), teal slant roof (B 992,1544), Center (B 929,1112), Mart (B 660,1104); from sheet A: harbor office, lighthouse, blue Gym
- River road: tent (B 463,2118), white stone bridge (B 16,1034)
- Emberline: domed Center (B 572,1808), wooden Mart (B 716,1820), foundry Gym (A 1516,2226), dark brick inn (B 2104,2050), bell tower (B 1556,2004), row house (A 2281,3222), station (B 1138,2040); drawn for this town: chimneys, noodle stand, braziers, iron walkways
- Willowmere: orange brick cabin (B 2083,1388), classic red Center (B 562,1090), dark blue Mart (B 1024,1112), long red-tiled barn (B 861,1390), big orange farmhouse (B 1449,1524); drawn for this town: mill, greenhouse Gym

- Meridian City: row houses in three shapes and five paints (A 2760+, 2630+), Central Station (B 1296,1806), Center (B 1278,1100), Mart (B 1376,1118), sandstone museum (B 1885,2000), white observatory (B 12,2058); drawn for this town: astronomical clock tower, tram, tram stops, cafe tables, bridges, city wall

# Grass: every region has its own
- src/region_grass.c changes the greens while you walk: Evermere as drawn, Route 101 to Bellin autumn, Route 102 deep forest, Route 103 to Tidehaven sea mint. The valley of Willowmere has its own tilesets (docs/build_scripts/river)

# Every home-world map has its own look, one landmark, one thing to do, something that moves
- Evermere: lake, landing and round hut; fishing challenge; swimming Pokemon and birds
- Bellin: autumn, the great orange tree; five Pokemon hiding in leaf piles; falling leaves
- Tidehaven: harbor, lighthouse; the lost lens; birds and dock people
- Route 102: rock face, waterfall, Glimmer Cave behind it; a Pokemon asleep between the crystals; moving water, breathing crystals
- Signal Platform: old radar station on stilts, the turning antenna; three buoys to light from the hoverboard; fog that lifts, singing stone
- River road: white bridge where the grass changes, willow island; the camp where you can rest; river, campfire
- Emberline: a town in a crater, lava lake with the Gym on an island, three lava falls; the Falls Walk and the noodle stand; lava, flames, sparks, fire birds, fire Pokemon in the streets
- Willowmere: ledge with the turning mill, quilt of fields; the apple trail for three hungry Pokemon; mill sails
- Meridian City: old stone city on a river inside its wall, the astronomical clock whose hands turn; ride the tram across town, the museum with the painting of the six doors; trams, river, clock, swans

## Roads in town
Routes keep the sand road. Inside a town the road changes, at least nine cells away from the next map, so the borders still match.

| Town | Road |
|---|---|
| Evermere | stone cobbles |
| Bellin | brick in a herringbone |
| Tidehaven | grey harbor paving; sand by the beach and the lighthouse |
| Willowmere | trodden farm earth |
| Meridian City | pale herringbone stone, grey cobbles with tram rails, stone bridges |
| Emberline Gym | casting hall over lava, conveyor belts, furnaces (drawn for it) |
| Emberline | blue-grey slate, iron walkways over the lava |

Bridges and steps match the road: stone in Evermere, brick steps in Bellin, brown wood in Willowmere.

`docs/build_scripts/paths/paths.py` cuts the surfaces from the tile sheet and swaps them into the finished maps.

- Service tunnel and old laboratory under Emberline: drawn for them (docs/build_scripts/tunnel)
- Meridian Museum: drawn for it (docs/build_scripts/museum)
- Map numbers are signed bytes: gMapGroup_TownsAndRoutes is nearly full, new maps of the eastern home world go into gMapGroup_HomeEast
- Observatory Gym in Meridian: drawn for it (docs/build_scripts/ogym); starlight, mirrors and crystals, code in src/star_gym.c
- Thalassa, the planet under water (docs/build_scripts/thal): landing deck on the sea, sunken city; drawn for it: shell temple, glass domes, lift, clams, kelp, corals, currents; from the sheets: red Center (B 930,1112) and round hut (B 1340,1558) inside domes, broken columns (B 863,893) turned to marble; the statue is Lugia in stone. Ride the currents, catch pearls from clams while they are open; air bubbles, light rays, the giant overhead
- docs/build_scripts/trim.py cuts empty rows off tile pictures; run it after installing maps, the ROM is nearly full
- The mirror world (docs/build_scripts/mirror): endless ankle-deep water that shows a sunset sky; the sky stays still while you walk, a ringed planet and falling stars in it, reflections of everybody; salt crusts with tracks to follow. Station: white relay hall (A 867,1209 on the sheet), ring gate, lamp mast, garden in soup tins drawn for it
- Windward Highlands and Aerie Town (docs/build_scripts/wind): chalk cliffs over a deep valley that slides past slower than the ground; turning wind turbines, kites, gusts and the wind harp are drawn for it. From the sheets: classic Center with a coral roof, Mart with a green roof (recoloured; the white Centers, Marts and houses on the sheet are SNOW versions: only for snow places), blue slant-roof house, navy gambrel-roof kite shop
- Mirror world station now has a solar-roof house of its own (the relay hall was Meridian's Central Station)
- Flying Gym of Aerie Town (docs/build_scripts/flygym): golden winged house (B 634,293 x 1.4933) on its own pillar; inside: marble decks with golden wings over a sea of clouds, wind dials, kites. src/sky_gym.c
- Frostline Pass and Northveil (docs/build_scripts/frost): snow versions from sheet B: red Center (1105,1108 px) and Mart (1200,1108), cottage with chimney (548,1388) as the hut, green barn roof house (1312,1383), long green house (1040,1396), white flat house (1472,1376) as the weather station, each with its snow roof laid on top; pines with snow; the black ship (1793,912) frozen into the lake. Rolling snowballs, a light and a ring under the ice are drawn for it
- Summit Road (Route 108) and Crownreach (docs/build_scripts/crown): from sheet B: black five-storey pagoda (322,1962) as the Gym, blue pagoda (544,2036), dark red temple houses (206,2108), red-cross Center (979,1806), stone gate (1488,465), dragon statues (152,1982), broken columns (864,894), the round tree (881,802) in cherry blossom. Drawn for it: flights of stairs with niches, town wall, bell and frame, rolling stones, petals
- Dragon Gym of Crownreach (docs/build_scripts/dragym): drawn for it: red lacquered decks with golden rims, tower pillars, four drums, the old dragon (2x2 pieces, walks over it), paper lanterns. src/dragon_gym.c
- Stillworld (docs/build_scripts/still): from sheet B, aged and with dark windows: brown flat house with a boarded door (264,1809), office block (2105,2046), barrel-roof hall (1296,1809), the orange locomotive (1648,844) and rails, dead trees (1028,146 and 1080,146), broken lamps (592,960), crystals (1072,609). Drawn for it: ash and basalt, the sea that stands still, steel walls, searchlights, the great ring, the black house with the round door
- The black house (docs/build_scripts/house): steel hall with four pieces cut out of Northveil, Neon City, Evermere and Tidehaven (drawn from those maps themselves), the room of the field, and the room from the prologue's dream picture
- Victory Road (docs/build_scripts/league): old sandstone halls in the dark; columns and torches from sheet B (864,894) and (1008,1006)
- The square of the LEAGUE: golden autumn; marble palace from sheet B (17,2064) in ivory, maples (1456,0) and (1504,0), striped stalls (494,958), winged statues; drawn for it: great bronze bowl, banners

## The palace
- Lobby: white tile hall, red carpet, nurse and shop counters. Five rooms, each its own look: canyon with a fossil, dojo with tatami, library with a moon floor, theatre with spotlights, glass garden with a pond. Each has its own battle background.
