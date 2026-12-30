#include "constants/global.h"
	.section .rodata

gMultiBootProgram_PokemonColosseum_Start::
.if IS_FRLG
	.incbin "data/mb_colosseum.gba"
.endif
gMultiBootProgram_PokemonColosseum_End::
