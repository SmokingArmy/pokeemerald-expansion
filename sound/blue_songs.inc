	.include "sound/MPlayDef.s"
	.align 2
BlueChipVoices: @ two pulses, a wave, noise
	.byte 1, 60, 0, 0
	.4byte 2
	.byte 0, 3, 7, 2
	.byte 2, 60, 0, 0
	.4byte 1
	.byte 0, 2, 5, 2
	.byte 3, 60, 0, 0
	.4byte ProgrammableWaveData_3
	.byte 0, 7, 15, 1
	.byte 4, 60, 0, 0
	.4byte 0
	.byte 0, 1, 0, 0
	.byte 1, 60, 0, 0
	.4byte 2
	.byte 0, 1, 4, 1
	.align 2
BlueTown0:
	.byte KEYSH, 0
	.byte TEMPO, 52
	.byte VOICE, 1, VOL, 90, PAN, c_v-20
BlueTown0Loop:
	.byte N08, 69, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 68, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 77, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 77, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 71, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 66, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 71, 100
	.byte W12
	.byte N08, 68, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 77, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 68, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 77, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 77, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 71, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 66, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 71, 100
	.byte W12
	.byte N08, 68, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 77, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 68, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 66, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 68, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 59, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 68, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 68, 100
	.byte W12
	.byte N08, 71, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 68, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 77, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 77, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 71, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 66, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 71, 100
	.byte W12
	.byte N08, 68, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 77, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 76, 100
	.byte W12
	.byte GOTO
	.4byte BlueTown0Loop
	.byte FINE
	.align 2
BlueTown1:
	.byte KEYSH, 0
	.byte VOICE, 0, VOL, 64, PAN, c_v+20
BlueTown1Loop:
	.byte W96
	.byte W96
	.byte W96
	.byte W96
	.byte N44, 84, 100
	.byte W48
	.byte N44, 83, 100
	.byte W48
	.byte N44, 81, 100
	.byte W48
	.byte N44, 80, 100
	.byte W48
	.byte N68, 81, 100
	.byte W72
	.byte N22, 84, 100
	.byte W24
	.byte N90, 83, 100
	.byte W96
	.byte N44, 76, 100
	.byte W48
	.byte N44, 75, 100
	.byte W48
	.byte N44, 74, 100
	.byte W48
	.byte N22, 75, 100
	.byte W24
	.byte N22, 77, 100
	.byte W24
	.byte N90, 76, 100
	.byte W96
	.byte N44, 74, 100
	.byte W48
	.byte N44, 71, 100
	.byte W48
	.byte W96
	.byte W96
	.byte W96
	.byte W96
	.byte GOTO
	.4byte BlueTown1Loop
	.byte FINE
	.align 2
BlueTown2:
	.byte KEYSH, 0
	.byte VOICE, 2, VOL, 110, PAN, c_v+0
BlueTown2Loop:
	.byte N42, 45, 100
	.byte W48
	.byte N42, 44, 100
	.byte W48
	.byte N42, 41, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 38, 100
	.byte W48
	.byte N42, 39, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 45, 100
	.byte W48
	.byte N42, 44, 100
	.byte W48
	.byte N42, 41, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 38, 100
	.byte W48
	.byte N42, 39, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 45, 100
	.byte W48
	.byte N42, 44, 100
	.byte W48
	.byte N42, 43, 100
	.byte W48
	.byte N42, 42, 100
	.byte W48
	.byte N42, 41, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 45, 100
	.byte W48
	.byte N42, 44, 100
	.byte W48
	.byte N42, 41, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 38, 100
	.byte W48
	.byte N42, 39, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte N42, 40, 100
	.byte W48
	.byte GOTO
	.4byte BlueTown2Loop
	.byte FINE
	.align 2
BlueTown3:
	.byte KEYSH, 0
	.byte VOICE, 3, VOL, 30, PAN, c_v+0
BlueTown3Loop:
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte GOTO
	.4byte BlueTown3Loop
	.byte FINE
	.align 2
mus_blue_town::
	.byte 4, 0, 10, 0
	.4byte BlueChipVoices, BlueTown0, BlueTown1, BlueTown2, BlueTown3
	.align 2

BlueTower0:
	.byte KEYSH, 0
	.byte TEMPO, 42
	.byte VOICE, 1, VOL, 84, PAN, c_v-20
BlueTower0Loop:
	.byte W24
	.byte N10, 76, 100
	.byte W12
	.byte N10, 77, 100
	.byte W12
	.byte N21, 76, 100
	.byte W24
	.byte N21, 71, 100
	.byte W24
	.byte W96
	.byte W24
	.byte N10, 75, 100
	.byte W12
	.byte N10, 76, 100
	.byte W12
	.byte N21, 75, 100
	.byte W24
	.byte N21, 69, 100
	.byte W24
	.byte W96
	.byte W24
	.byte N10, 79, 100
	.byte W12
	.byte N10, 78, 100
	.byte W12
	.byte N21, 77, 100
	.byte W24
	.byte N21, 72, 100
	.byte W24
	.byte W48
	.byte N21, 71, 100
	.byte W24
	.byte N21, 70, 100
	.byte W24
	.byte N42, 69, 100
	.byte W48
	.byte N42, 68, 100
	.byte W48
	.byte W96
	.byte GOTO
	.4byte BlueTower0Loop
	.byte FINE
	.align 2
BlueTower1:
	.byte KEYSH, 0
	.byte VOICE, 4, VOL, 50, PAN, c_v+24
BlueTower1Loop:
	.byte N10, 69, 100
	.byte W12
	.byte W84
	.byte N10, 70, 100
	.byte W12
	.byte W84
	.byte N10, 69, 100
	.byte W12
	.byte W84
	.byte N10, 70, 100
	.byte W12
	.byte W84
	.byte N10, 69, 100
	.byte W12
	.byte W84
	.byte N10, 70, 100
	.byte W12
	.byte W84
	.byte N10, 69, 100
	.byte W12
	.byte W84
	.byte N10, 70, 100
	.byte W12
	.byte W84
	.byte GOTO
	.4byte BlueTower1Loop
	.byte FINE
	.align 2
BlueTower2:
	.byte KEYSH, 0
	.byte VOICE, 2, VOL, 110, PAN, c_v+0
BlueTower2Loop:
	.byte N90, 45, 100
	.byte W96
	.byte N90, 46, 100
	.byte W96
	.byte N90, 45, 100
	.byte W96
	.byte N90, 44, 100
	.byte W96
	.byte N90, 41, 100
	.byte W96
	.byte N90, 42, 100
	.byte W96
	.byte N90, 40, 100
	.byte W96
	.byte N90, 40, 100
	.byte W96
	.byte GOTO
	.4byte BlueTower2Loop
	.byte FINE
	.align 2
mus_blue_tower::
	.byte 3, 0, 10, 0
	.4byte BlueChipVoices, BlueTower0, BlueTower1, BlueTower2
	.align 2

BlueColor0:
	.byte KEYSH, 0
	.byte TEMPO, 66
	.byte VOICE, 1, VOL, 78, PAN, c_v-20
BlueColor0Loop:
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 81, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 78, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 68, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 68, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 81, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 78, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 68, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 68, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 81, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 78, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 68, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 68, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 81, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 78, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 68, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 76, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 68, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte GOTO
	.4byte BlueColor0Loop
	.byte FINE
	.align 2
BlueColor1:
	.byte KEYSH, 0
	.byte VOICE, 0, VOL, 84, PAN, c_v+16
BlueColor1Loop:
	.byte N30, 76, 100
	.byte W36
	.byte N10, 78, 100
	.byte W12
	.byte N20, 81, 100
	.byte W24
	.byte N20, 76, 100
	.byte W24
	.byte N60, 73, 100
	.byte W72
	.byte N20, 76, 100
	.byte W24
	.byte N30, 78, 100
	.byte W36
	.byte N10, 76, 100
	.byte W12
	.byte N20, 74, 100
	.byte W24
	.byte N20, 78, 100
	.byte W24
	.byte N60, 76, 100
	.byte W72
	.byte W24
	.byte N30, 81, 100
	.byte W36
	.byte N10, 80, 100
	.byte W12
	.byte N20, 78, 100
	.byte W24
	.byte N20, 76, 100
	.byte W24
	.byte N40, 73, 100
	.byte W48
	.byte N40, 76, 100
	.byte W48
	.byte N20, 74, 100
	.byte W24
	.byte N20, 73, 100
	.byte W24
	.byte N20, 71, 100
	.byte W24
	.byte N20, 68, 100
	.byte W24
	.byte N60, 69, 100
	.byte W72
	.byte W24
	.byte N30, 76, 100
	.byte W36
	.byte N10, 78, 100
	.byte W12
	.byte N20, 81, 100
	.byte W24
	.byte N20, 76, 100
	.byte W24
	.byte N60, 73, 100
	.byte W72
	.byte N20, 76, 100
	.byte W24
	.byte N30, 78, 100
	.byte W36
	.byte N10, 76, 100
	.byte W12
	.byte N20, 74, 100
	.byte W24
	.byte N20, 78, 100
	.byte W24
	.byte N60, 76, 100
	.byte W72
	.byte W24
	.byte N30, 81, 100
	.byte W36
	.byte N10, 80, 100
	.byte W12
	.byte N20, 78, 100
	.byte W24
	.byte N20, 76, 100
	.byte W24
	.byte N40, 73, 100
	.byte W48
	.byte N40, 76, 100
	.byte W48
	.byte N20, 74, 100
	.byte W24
	.byte N20, 73, 100
	.byte W24
	.byte N20, 71, 100
	.byte W24
	.byte N20, 68, 100
	.byte W24
	.byte N60, 69, 100
	.byte W72
	.byte W24
	.byte GOTO
	.4byte BlueColor1Loop
	.byte FINE
	.align 2
BlueColor2:
	.byte KEYSH, 0
	.byte VOICE, 2, VOL, 110, PAN, c_v+0
BlueColor2Loop:
	.byte N16, 45, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 42, 100
	.byte W24
	.byte N16, 49, 100
	.byte W24
	.byte N16, 42, 100
	.byte W24
	.byte N16, 49, 100
	.byte W24
	.byte N16, 50, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 50, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 40, 100
	.byte W24
	.byte N16, 47, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 44, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 42, 100
	.byte W24
	.byte N16, 49, 100
	.byte W24
	.byte N16, 42, 100
	.byte W24
	.byte N16, 49, 100
	.byte W24
	.byte N16, 50, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 50, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 40, 100
	.byte W24
	.byte N16, 47, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 44, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 42, 100
	.byte W24
	.byte N16, 49, 100
	.byte W24
	.byte N16, 42, 100
	.byte W24
	.byte N16, 49, 100
	.byte W24
	.byte N16, 50, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 50, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 40, 100
	.byte W24
	.byte N16, 47, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 44, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 42, 100
	.byte W24
	.byte N16, 49, 100
	.byte W24
	.byte N16, 42, 100
	.byte W24
	.byte N16, 49, 100
	.byte W24
	.byte N16, 50, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 50, 100
	.byte W24
	.byte N16, 45, 100
	.byte W24
	.byte N16, 40, 100
	.byte W24
	.byte N16, 47, 100
	.byte W24
	.byte N16, 52, 100
	.byte W24
	.byte N16, 44, 100
	.byte W24
	.byte GOTO
	.4byte BlueColor2Loop
	.byte FINE
	.align 2
BlueColor3:
	.byte KEYSH, 0
	.byte VOICE, 3, VOL, 44, PAN, c_v+0
BlueColor3Loop:
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte GOTO
	.4byte BlueColor3Loop
	.byte FINE
	.align 2
mus_blue_color::
	.byte 4, 0, 10, 0
	.4byte BlueChipVoices, BlueColor0, BlueColor1, BlueColor2, BlueColor3
	.align 2

@ The lake village: in the rain, and after it
SilverRain0:
	.byte KEYSH, 0
	.byte TEMPO, 46
	.byte VOICE, 1, VOL, 82, PAN, c_v-22
SilverRain0Loop:
	.byte N08, 62, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 62, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 60, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 63, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 60, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 63, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 58, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 62, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 58, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 62, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 57, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 63, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 57, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 63, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 62, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 62, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 75, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 60, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 63, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 60, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 72, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 63, 100
	.byte W12
	.byte N08, 67, 100
	.byte W12
	.byte N08, 58, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 62, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 58, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 74, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 62, 100
	.byte W12
	.byte N08, 65, 100
	.byte W12
	.byte N08, 57, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 63, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 57, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 70, 100
	.byte W12
	.byte N08, 69, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte N08, 63, 100
	.byte W12
	.byte N08, 64, 100
	.byte W12
	.byte GOTO
	.4byte SilverRain0Loop
	.byte FINE
	.align 2
SilverRain1:
	.byte KEYSH, 0
	.byte VOICE, 0, VOL, 72, PAN, c_v+18
SilverRain1Loop:
	.byte N44, 74, 100
	.byte W48
	.byte N22, 72, 100
	.byte W24
	.byte N22, 69, 100
	.byte W24
	.byte N22, 67, 100
	.byte W24
	.byte N68, 69, 100
	.byte W72
	.byte N44, 72, 100
	.byte W48
	.byte N22, 74, 100
	.byte W24
	.byte N22, 75, 100
	.byte W24
	.byte N90, 74, 100
	.byte W96
	.byte N32, 77, 100
	.byte W36
	.byte N11, 75, 100
	.byte W12
	.byte N22, 74, 100
	.byte W24
	.byte N22, 72, 100
	.byte W24
	.byte N44, 70, 100
	.byte W48
	.byte N44, 74, 100
	.byte W48
	.byte N68, 69, 100
	.byte W72
	.byte N11, 70, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N22, 67, 100
	.byte W24
	.byte N68, 69, 100
	.byte W72
	.byte N44, 79, 100
	.byte W48
	.byte N22, 77, 100
	.byte W24
	.byte N22, 74, 100
	.byte W24
	.byte N22, 72, 100
	.byte W24
	.byte N68, 74, 100
	.byte W72
	.byte N22, 75, 100
	.byte W24
	.byte N22, 74, 100
	.byte W24
	.byte N22, 72, 100
	.byte W24
	.byte N22, 69, 100
	.byte W24
	.byte N90, 67, 100
	.byte W96
	.byte N22, 70, 100
	.byte W24
	.byte N22, 72, 100
	.byte W24
	.byte N22, 74, 100
	.byte W24
	.byte N22, 77, 100
	.byte W24
	.byte N44, 75, 100
	.byte W48
	.byte N44, 74, 100
	.byte W48
	.byte N96, 69, 100
	.byte W96
	.byte W48
	.byte W48
	.byte GOTO
	.4byte SilverRain1Loop
	.byte FINE
	.align 2
SilverRain2:
	.byte KEYSH, 0
	.byte VOICE, 2, VOL, 108, PAN, c_v+0
SilverRain2Loop:
	.byte N66, 38, 100
	.byte W72
	.byte N22, 38, 100
	.byte W24
	.byte N66, 38, 100
	.byte W72
	.byte N22, 45, 100
	.byte W24
	.byte N66, 36, 100
	.byte W72
	.byte N22, 36, 100
	.byte W24
	.byte N66, 36, 100
	.byte W72
	.byte N22, 43, 100
	.byte W24
	.byte N66, 34, 100
	.byte W72
	.byte N22, 34, 100
	.byte W24
	.byte N66, 34, 100
	.byte W72
	.byte N22, 41, 100
	.byte W24
	.byte N66, 33, 100
	.byte W72
	.byte N22, 33, 100
	.byte W24
	.byte N44, 33, 100
	.byte W48
	.byte N44, 36, 100
	.byte W48
	.byte N66, 38, 100
	.byte W72
	.byte N22, 38, 100
	.byte W24
	.byte N66, 38, 100
	.byte W72
	.byte N22, 45, 100
	.byte W24
	.byte N66, 36, 100
	.byte W72
	.byte N22, 36, 100
	.byte W24
	.byte N66, 36, 100
	.byte W72
	.byte N22, 43, 100
	.byte W24
	.byte N66, 34, 100
	.byte W72
	.byte N22, 34, 100
	.byte W24
	.byte N66, 34, 100
	.byte W72
	.byte N22, 41, 100
	.byte W24
	.byte N66, 33, 100
	.byte W72
	.byte N22, 33, 100
	.byte W24
	.byte N44, 33, 100
	.byte W48
	.byte N44, 36, 100
	.byte W48
	.byte GOTO
	.4byte SilverRain2Loop
	.byte FINE
	.align 2
SilverRain3:
	.byte KEYSH, 0
	.byte VOICE, 3, VOL, 24, PAN, c_v+0
SilverRain3Loop:
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte GOTO
	.4byte SilverRain3Loop
	.byte FINE
	.align 2
mus_silver_rain::
	.byte 4, 0, 10, 0
	.4byte BlueChipVoices, SilverRain0, SilverRain1, SilverRain2, SilverRain3
	.align 2

SilverSun0:
	.byte KEYSH, 0
	.byte TEMPO, 63
	.byte VOICE, 1, VOL, 70, PAN, c_v-22
SilverSun0Loop:
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 55, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 57, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 55, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 57, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 55, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 57, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 55, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 71, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 67, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 57, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 73, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 64, 100
	.byte W12
	.byte N07, 62, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 74, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte N07, 69, 100
	.byte W12
	.byte N07, 66, 100
	.byte W12
	.byte GOTO
	.4byte SilverSun0Loop
	.byte FINE
	.align 2
SilverSun1:
	.byte KEYSH, 0
	.byte VOICE, 0, VOL, 84, PAN, c_v+16
SilverSun1Loop:
	.byte N21, 81, 100
	.byte W24
	.byte N21, 78, 100
	.byte W24
	.byte N21, 74, 100
	.byte W24
	.byte N21, 76, 100
	.byte W24
	.byte N60, 78, 100
	.byte W72
	.byte N21, 74, 100
	.byte W24
	.byte N21, 71, 100
	.byte W24
	.byte N21, 74, 100
	.byte W24
	.byte N30, 79, 100
	.byte W36
	.byte N10, 78, 100
	.byte W12
	.byte N84, 76, 100
	.byte W96
	.byte N21, 73, 100
	.byte W24
	.byte N21, 76, 100
	.byte W24
	.byte N21, 81, 100
	.byte W24
	.byte N21, 79, 100
	.byte W24
	.byte N42, 78, 100
	.byte W48
	.byte N21, 76, 100
	.byte W24
	.byte N21, 74, 100
	.byte W24
	.byte N21, 71, 100
	.byte W24
	.byte N21, 74, 100
	.byte W24
	.byte N21, 76, 100
	.byte W24
	.byte N21, 73, 100
	.byte W24
	.byte N60, 74, 100
	.byte W72
	.byte W24
	.byte N21, 81, 100
	.byte W24
	.byte N21, 78, 100
	.byte W24
	.byte N21, 74, 100
	.byte W24
	.byte N21, 76, 100
	.byte W24
	.byte N60, 78, 100
	.byte W72
	.byte N21, 74, 100
	.byte W24
	.byte N21, 71, 100
	.byte W24
	.byte N21, 74, 100
	.byte W24
	.byte N30, 79, 100
	.byte W36
	.byte N10, 78, 100
	.byte W12
	.byte N84, 76, 100
	.byte W96
	.byte N21, 73, 100
	.byte W24
	.byte N21, 76, 100
	.byte W24
	.byte N21, 81, 100
	.byte W24
	.byte N21, 79, 100
	.byte W24
	.byte N42, 78, 100
	.byte W48
	.byte N21, 76, 100
	.byte W24
	.byte N21, 74, 100
	.byte W24
	.byte N21, 71, 100
	.byte W24
	.byte N21, 74, 100
	.byte W24
	.byte N21, 76, 100
	.byte W24
	.byte N21, 73, 100
	.byte W24
	.byte N60, 74, 100
	.byte W72
	.byte W24
	.byte GOTO
	.4byte SilverSun1Loop
	.byte FINE
	.align 2
SilverSun2:
	.byte KEYSH, 0
	.byte VOICE, 2, VOL, 108, PAN, c_v+0
SilverSun2Loop:
	.byte N18, 38, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 43, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 47, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 52, 100
	.byte W24
	.byte N18, 49, 100
	.byte W24
	.byte N18, 52, 100
	.byte W24
	.byte N18, 38, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 42, 100
	.byte W24
	.byte N18, 38, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 43, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 47, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 52, 100
	.byte W24
	.byte N18, 49, 100
	.byte W24
	.byte N18, 52, 100
	.byte W24
	.byte N18, 38, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 42, 100
	.byte W24
	.byte N18, 38, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 43, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 47, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 52, 100
	.byte W24
	.byte N18, 49, 100
	.byte W24
	.byte N18, 52, 100
	.byte W24
	.byte N18, 38, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 42, 100
	.byte W24
	.byte N18, 38, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 43, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 47, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 52, 100
	.byte W24
	.byte N18, 49, 100
	.byte W24
	.byte N18, 52, 100
	.byte W24
	.byte N18, 38, 100
	.byte W24
	.byte N18, 45, 100
	.byte W24
	.byte N18, 50, 100
	.byte W24
	.byte N18, 42, 100
	.byte W24
	.byte GOTO
	.4byte SilverSun2Loop
	.byte FINE
	.align 2
SilverSun3:
	.byte KEYSH, 0
	.byte VOICE, 3, VOL, 36, PAN, c_v+0
SilverSun3Loop:
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte N09, 72, 100
	.byte W12
	.byte W12
	.byte GOTO
	.4byte SilverSun3Loop
	.byte FINE
	.align 2
mus_silver_sun::
	.byte 4, 0, 10, 0
	.4byte BlueChipVoices, SilverSun0, SilverSun1, SilverSun2, SilverSun3
	.align 2

@ The mirror world, and a table in Evermere
Mirror0:
	.byte KEYSH, 0
	.byte TEMPO, 38
	.byte VOICE, 46, VOL, 58, PAN, c_v-18
Mirror0Loop:
	.byte N11, 60, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 79, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 66, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 78, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 66, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 79, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 66, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 78, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 66, 100
	.byte W12
	.byte N11, 57, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 59, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 53, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 55, 100
	.byte W12
	.byte N11, 62, 100
	.byte W12
	.byte N11, 65, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 65, 100
	.byte W12
	.byte N11, 62, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 79, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 66, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 78, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 66, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 79, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 66, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 78, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 66, 100
	.byte W12
	.byte N11, 57, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 59, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 76, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 53, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 64, 100
	.byte W12
	.byte N11, 60, 100
	.byte W12
	.byte N11, 55, 100
	.byte W12
	.byte N11, 62, 100
	.byte W12
	.byte N11, 65, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 65, 100
	.byte W12
	.byte N11, 62, 100
	.byte W12
	.byte GOTO
	.4byte Mirror0Loop
	.byte FINE
	.align 2
Mirror1:
	.byte KEYSH, 0
	.byte VOICE, 73, VOL, 74, PAN, c_v+10
Mirror1Loop:
	.byte N23, 72, 100
	.byte W24
	.byte N23, 79, 100
	.byte W24
	.byte N23, 76, 100
	.byte W24
	.byte N23, 84, 100
	.byte W24
	.byte N44, 83, 100
	.byte W48
	.byte N23, 81, 100
	.byte W24
	.byte N23, 78, 100
	.byte W24
	.byte N68, 79, 100
	.byte W72
	.byte W24
	.byte N23, 81, 100
	.byte W24
	.byte N23, 78, 100
	.byte W24
	.byte N44, 74, 100
	.byte W48
	.byte N23, 76, 100
	.byte W24
	.byte N23, 81, 100
	.byte W24
	.byte N23, 79, 100
	.byte W24
	.byte N23, 76, 100
	.byte W24
	.byte N44, 83, 100
	.byte W48
	.byte N44, 79, 100
	.byte W48
	.byte N23, 81, 100
	.byte W24
	.byte N23, 84, 100
	.byte W24
	.byte N23, 76, 100
	.byte W24
	.byte N23, 81, 100
	.byte W24
	.byte N68, 79, 100
	.byte W72
	.byte N23, 74, 100
	.byte W24
	.byte N23, 72, 100
	.byte W24
	.byte N23, 79, 100
	.byte W24
	.byte N23, 76, 100
	.byte W24
	.byte N23, 84, 100
	.byte W24
	.byte N44, 86, 100
	.byte W48
	.byte N23, 84, 100
	.byte W24
	.byte N23, 81, 100
	.byte W24
	.byte N68, 83, 100
	.byte W72
	.byte N23, 79, 100
	.byte W24
	.byte N32, 81, 100
	.byte W36
	.byte N11, 79, 100
	.byte W12
	.byte N44, 78, 100
	.byte W48
	.byte N23, 76, 100
	.byte W24
	.byte N23, 84, 100
	.byte W24
	.byte N23, 83, 100
	.byte W24
	.byte N23, 81, 100
	.byte W24
	.byte N44, 79, 100
	.byte W48
	.byte N44, 76, 100
	.byte W48
	.byte N23, 77, 100
	.byte W24
	.byte N23, 81, 100
	.byte W24
	.byte N23, 76, 100
	.byte W24
	.byte N23, 72, 100
	.byte W24
	.byte N68, 74, 100
	.byte W72
	.byte W24
	.byte GOTO
	.4byte Mirror1Loop
	.byte FINE
	.align 2
Mirror2:
	.byte KEYSH, 0
	.byte VOICE, 48, VOL, 40, PAN, c_v+24
Mirror2Loop:
	.byte N96, 64, 100
	.byte W96
	.byte N96, 66, 100
	.byte W96
	.byte N96, 64, 100
	.byte W96
	.byte N96, 66, 100
	.byte W96
	.byte N96, 64, 100
	.byte W96
	.byte N96, 67, 100
	.byte W96
	.byte N96, 69, 100
	.byte W96
	.byte N96, 71, 100
	.byte W96
	.byte N96, 64, 100
	.byte W96
	.byte N96, 66, 100
	.byte W96
	.byte N96, 64, 100
	.byte W96
	.byte N96, 66, 100
	.byte W96
	.byte N96, 64, 100
	.byte W96
	.byte N96, 67, 100
	.byte W96
	.byte N96, 69, 100
	.byte W96
	.byte N96, 71, 100
	.byte W96
	.byte GOTO
	.4byte Mirror2Loop
	.byte FINE
	.align 2
Mirror3:
	.byte KEYSH, 0
	.byte VOICE, 48, VOL, 36, PAN, c_v-28
Mirror3Loop:
	.byte N96, 55, 100
	.byte W96
	.byte N96, 57, 100
	.byte W96
	.byte N96, 55, 100
	.byte W96
	.byte N96, 57, 100
	.byte W96
	.byte N96, 60, 100
	.byte W96
	.byte N96, 59, 100
	.byte W96
	.byte N96, 60, 100
	.byte W96
	.byte N96, 62, 100
	.byte W96
	.byte N96, 55, 100
	.byte W96
	.byte N96, 57, 100
	.byte W96
	.byte N96, 55, 100
	.byte W96
	.byte N96, 57, 100
	.byte W96
	.byte N96, 60, 100
	.byte W96
	.byte N96, 59, 100
	.byte W96
	.byte N96, 60, 100
	.byte W96
	.byte N96, 62, 100
	.byte W96
	.byte GOTO
	.4byte Mirror3Loop
	.byte FINE
	.align 2
Mirror4:
	.byte KEYSH, 0
	.byte VOICE, 35, VOL, 70, PAN, c_v+0
Mirror4Loop:
	.byte N90, 36, 100
	.byte W96
	.byte N90, 36, 100
	.byte W96
	.byte N90, 36, 100
	.byte W96
	.byte N90, 36, 100
	.byte W96
	.byte N90, 33, 100
	.byte W96
	.byte N90, 40, 100
	.byte W96
	.byte N90, 29, 100
	.byte W96
	.byte N90, 31, 100
	.byte W96
	.byte N90, 36, 100
	.byte W96
	.byte N90, 36, 100
	.byte W96
	.byte N90, 36, 100
	.byte W96
	.byte N90, 36, 100
	.byte W96
	.byte N90, 33, 100
	.byte W96
	.byte N90, 40, 100
	.byte W96
	.byte N90, 29, 100
	.byte W96
	.byte N90, 31, 100
	.byte W96
	.byte GOTO
	.4byte Mirror4Loop
	.byte FINE
	.align 2
Mirror5:
	.byte KEYSH, 0
	.byte VOICE, 9, VOL, 44, PAN, c_v+30
Mirror5Loop:
	.byte W96
	.byte W96
	.byte W96
	.byte N10, 84, 100
	.byte W12
	.byte N10, 91, 100
	.byte W12
	.byte N10, 88, 100
	.byte W12
	.byte N54, 96, 100
	.byte W60
	.byte W96
	.byte W96
	.byte W96
	.byte W48
	.byte N21, 79, 100
	.byte W24
	.byte N21, 83, 100
	.byte W24
	.byte W96
	.byte W96
	.byte W96
	.byte N10, 84, 100
	.byte W12
	.byte N10, 91, 100
	.byte W12
	.byte N10, 88, 100
	.byte W12
	.byte N54, 96, 100
	.byte W60
	.byte W96
	.byte W96
	.byte W96
	.byte W96
	.byte GOTO
	.4byte Mirror5Loop
	.byte FINE
	.align 2
mus_mirror::
	.byte 6, 0, 10, 158
	.4byte voicegroup_sootopolis, Mirror0, Mirror1, Mirror2, Mirror3, Mirror4, Mirror5
	.align 2

MirrorHome0:
	.byte KEYSH, 0
	.byte TEMPO, 52
	.byte VOICE, 1, VOL, 84, PAN, c_v+6
MirrorHome0Loop:
	.byte N22, 72, 100
	.byte W24
	.byte N22, 79, 100
	.byte W24
	.byte N22, 76, 100
	.byte W24
	.byte N68, 84, 100
	.byte W72
	.byte N22, 83, 100
	.byte W24
	.byte N22, 81, 100
	.byte W24
	.byte N22, 79, 100
	.byte W24
	.byte N68, 76, 100
	.byte W72
	.byte N22, 77, 100
	.byte W24
	.byte N22, 81, 100
	.byte W24
	.byte N22, 79, 100
	.byte W24
	.byte N44, 76, 100
	.byte W48
	.byte N22, 74, 100
	.byte W24
	.byte N22, 72, 100
	.byte W24
	.byte N22, 74, 100
	.byte W24
	.byte N22, 76, 100
	.byte W24
	.byte N68, 74, 100
	.byte W72
	.byte N22, 72, 100
	.byte W24
	.byte N22, 79, 100
	.byte W24
	.byte N22, 76, 100
	.byte W24
	.byte N68, 84, 100
	.byte W72
	.byte N22, 83, 100
	.byte W24
	.byte N22, 86, 100
	.byte W24
	.byte N22, 83, 100
	.byte W24
	.byte N44, 84, 100
	.byte W48
	.byte N22, 81, 100
	.byte W24
	.byte N22, 77, 100
	.byte W24
	.byte N22, 81, 100
	.byte W24
	.byte N22, 84, 100
	.byte W24
	.byte N22, 83, 100
	.byte W24
	.byte N22, 81, 100
	.byte W24
	.byte N22, 79, 100
	.byte W24
	.byte N68, 84, 100
	.byte W72
	.byte W72
	.byte GOTO
	.4byte MirrorHome0Loop
	.byte FINE
	.align 2
MirrorHome1:
	.byte KEYSH, 0
	.byte VOICE, 46, VOL, 50, PAN, c_v-20
MirrorHome1Loop:
	.byte W24
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte W24
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte W24
	.byte N11, 62, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte W24
	.byte N11, 64, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte W24
	.byte N11, 65, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte W24
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte W24
	.byte N11, 65, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 74, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte W24
	.byte N11, 62, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte W24
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte W24
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte W24
	.byte N11, 62, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte W24
	.byte N11, 64, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte W24
	.byte N11, 65, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 69, 100
	.byte W12
	.byte W24
	.byte N11, 62, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 71, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte W24
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte W24
	.byte N11, 64, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte N11, 72, 100
	.byte W12
	.byte N11, 67, 100
	.byte W12
	.byte GOTO
	.4byte MirrorHome1Loop
	.byte FINE
	.align 2
MirrorHome2:
	.byte KEYSH, 0
	.byte VOICE, 35, VOL, 72, PAN, c_v+0
MirrorHome2Loop:
	.byte N56, 48, 100
	.byte W72
	.byte N56, 48, 100
	.byte W72
	.byte N56, 43, 100
	.byte W72
	.byte N56, 45, 100
	.byte W72
	.byte N56, 41, 100
	.byte W72
	.byte N56, 48, 100
	.byte W72
	.byte N56, 50, 100
	.byte W72
	.byte N56, 43, 100
	.byte W72
	.byte N56, 48, 100
	.byte W72
	.byte N56, 48, 100
	.byte W72
	.byte N56, 43, 100
	.byte W72
	.byte N56, 45, 100
	.byte W72
	.byte N56, 41, 100
	.byte W72
	.byte N56, 43, 100
	.byte W72
	.byte N56, 48, 100
	.byte W72
	.byte N56, 48, 100
	.byte W72
	.byte GOTO
	.4byte MirrorHome2Loop
	.byte FINE
	.align 2
MirrorHome3:
	.byte KEYSH, 0
	.byte VOICE, 48, VOL, 34, PAN, c_v+24
MirrorHome3Loop:
	.byte N72, 67, 100
	.byte W72
	.byte N72, 67, 100
	.byte W72
	.byte N72, 71, 100
	.byte W72
	.byte N72, 72, 100
	.byte W72
	.byte N72, 69, 100
	.byte W72
	.byte N72, 67, 100
	.byte W72
	.byte N72, 69, 100
	.byte W72
	.byte N72, 71, 100
	.byte W72
	.byte N72, 67, 100
	.byte W72
	.byte N72, 67, 100
	.byte W72
	.byte N72, 71, 100
	.byte W72
	.byte N72, 72, 100
	.byte W72
	.byte N72, 69, 100
	.byte W72
	.byte N72, 71, 100
	.byte W72
	.byte N72, 67, 100
	.byte W72
	.byte N72, 67, 100
	.byte W72
	.byte GOTO
	.4byte MirrorHome3Loop
	.byte FINE
	.align 2
mus_mirror_home::
	.byte 4, 0, 10, 158
	.4byte voicegroup_sootopolis, MirrorHome0, MirrorHome1, MirrorHome2, MirrorHome3
	.align 2

