	.include "sound/MPlayDef.s"
	.align 2
OmnexionWave_arrival:
	.2byte 0, 0
	.4byte 13700096, 0, 73585
	.incbin "sound/direct_sound_samples/omnexion_fx/arrival.raw"
	.align 2
OmnexionTone_arrival:
	.byte 0, 60, 0, 0
	.4byte OmnexionWave_arrival
	.byte 255, 0, 255, 0
OmnexionTrack_arrival:
	.byte KEYSH, 0, TEMPO, 60, VOICE, 0, VOL, 108, TIE, Cn3, v112
	.byte W96, W96, W24, W24, W24, W12
	.byte EOT, Cn3, FINE
	.align 2
se_omnexion_arrival::
	.byte 1, 0, 8, 0
	.4byte OmnexionTone_arrival, OmnexionTrack_arrival

	.align 2
OmnexionWave_rift_pulse:
	.2byte 0, 0
	.4byte 13700096, 0, 32110
	.incbin "sound/direct_sound_samples/omnexion_fx/rift_pulse.raw"
	.align 2
OmnexionTone_rift_pulse:
	.byte 0, 60, 0, 0
	.4byte OmnexionWave_rift_pulse
	.byte 255, 0, 255, 0
OmnexionTrack_rift_pulse:
	.byte KEYSH, 0, TEMPO, 60, VOICE, 0, VOL, 108, TIE, Cn3, v112
	.byte W96, W24, W06
	.byte EOT, Cn3, FINE
	.align 2
se_omnexion_rift_pulse::
	.byte 1, 0, 8, 0
	.4byte OmnexionTone_rift_pulse, OmnexionTrack_rift_pulse

	.align 2
OmnexionWave_eclipse_nova:
	.2byte 0, 0
	.4byte 13700096, 0, 50841
	.incbin "sound/direct_sound_samples/omnexion_fx/eclipse_nova.raw"
	.align 2
OmnexionTone_eclipse_nova:
	.byte 0, 60, 0, 0
	.4byte OmnexionWave_eclipse_nova
	.byte 255, 0, 255, 0
OmnexionTrack_eclipse_nova:
	.byte KEYSH, 0, TEMPO, 60, VOICE, 0, VOL, 108, TIE, Cn3, v112
	.byte W96, W24, W24, W24, W24
	.byte EOT, Cn3, FINE
	.align 2
se_omnexion_eclipse_nova::
	.byte 1, 0, 8, 0
	.4byte OmnexionTone_eclipse_nova, OmnexionTrack_eclipse_nova

	.align 2
OmnexionWave_cosmic_veil:
	.2byte 0, 0
	.4byte 13700096, 0, 46827
	.incbin "sound/direct_sound_samples/omnexion_fx/cosmic_veil.raw"
	.align 2
OmnexionTone_cosmic_veil:
	.byte 0, 60, 0, 0
	.4byte OmnexionWave_cosmic_veil
	.byte 255, 0, 255, 0
OmnexionTrack_cosmic_veil:
	.byte KEYSH, 0, TEMPO, 60, VOICE, 0, VOL, 108, TIE, Cn3, v112
	.byte W96, W24, W24, W24, W12
	.byte EOT, Cn3, FINE
	.align 2
se_omnexion_cosmic_veil::
	.byte 1, 0, 8, 0
	.4byte OmnexionTone_cosmic_veil, OmnexionTrack_cosmic_veil

	.align 2
OmnexionWave_worldline_break:
	.2byte 0, 0
	.4byte 13700096, 0, 68233
	.incbin "sound/direct_sound_samples/omnexion_fx/worldline_break.raw"
	.align 2
OmnexionTone_worldline_break:
	.byte 0, 60, 0, 0
	.4byte OmnexionWave_worldline_break
	.byte 255, 0, 255, 0
OmnexionTrack_worldline_break:
	.byte KEYSH, 0, TEMPO, 60, VOICE, 0, VOL, 108, TIE, Cn3, v112
	.byte W96, W96, W24, W24, W12
	.byte EOT, Cn3, FINE
	.align 2
se_omnexion_worldline_break::
	.byte 1, 0, 8, 0
	.4byte OmnexionTone_worldline_break, OmnexionTrack_worldline_break

	.align 2
OmnexionWave_ball_seal:
	.2byte 0, 0
	.4byte 13700096, 0, 35455
	.incbin "sound/direct_sound_samples/omnexion_fx/ball_seal.raw"
	.align 2
OmnexionTone_ball_seal:
	.byte 0, 60, 0, 0
	.4byte OmnexionWave_ball_seal
	.byte 255, 0, 255, 0
OmnexionTrack_ball_seal:
	.byte KEYSH, 0, TEMPO, 60, VOICE, 0, VOL, 108, TIE, Cn3, v112
	.byte W96, W24, W18
	.byte EOT, Cn3, FINE
	.align 2
se_omnexion_ball_seal::
	.byte 1, 0, 8, 0
	.4byte OmnexionTone_ball_seal, OmnexionTrack_ball_seal

OmnexionBgmTrack0:
	.byte KEYSH, 0, TEMPO, 74, VOICE, 56, VOL, 80, PAN, 64
OmnexionBgmLoop0:
	.byte N11, 62, 104, W12
	.byte N11, 65, 86, W12
	.byte N11, 69, 86, W12
	.byte N11, 68, 86, W12
	.byte N11, 65, 104, W12
	.byte N11, 62, 86, W12
	.byte N11, 60, 86, W12
	.byte N11, 61, 86, W12
	.byte N11, 62, 104, W12
	.byte N11, 65, 86, W12
	.byte N11, 69, 86, W12
	.byte N11, 74, 86, W12
	.byte N11, 73, 104, W12
	.byte N11, 69, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 64, 86, W12
	.byte N11, 65, 104, W12
	.byte N11, 68, 86, W12
	.byte N11, 72, 86, W12
	.byte N11, 71, 86, W12
	.byte N11, 68, 104, W12
	.byte N11, 65, 86, W12
	.byte N11, 63, 86, W12
	.byte N11, 64, 86, W12
	.byte N11, 62, 104, W12
	.byte N11, 65, 86, W12
	.byte N11, 69, 86, W12
	.byte N11, 73, 86, W12
	.byte N11, 74, 104, W12
	.byte N11, 69, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 61, 86, W12
	.byte N11, 62, 104, W12
	.byte N11, 62, 86, W12
	.byte N11, 69, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 74, 104, W12
	.byte N11, 73, 86, W12
	.byte N11, 69, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 58, 104, W12
	.byte N11, 58, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 62, 86, W12
	.byte N11, 70, 104, W12
	.byte N11, 69, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 62, 86, W12
	.byte N11, 60, 104, W12
	.byte N11, 60, 86, W12
	.byte N11, 67, 86, W12
	.byte N11, 63, 86, W12
	.byte N11, 72, 104, W12
	.byte N11, 71, 86, W12
	.byte N11, 67, 86, W12
	.byte N11, 63, 86, W12
	.byte N11, 57, 104, W12
	.byte N11, 57, 86, W12
	.byte N11, 64, 86, W12
	.byte N11, 61, 86, W12
	.byte N11, 69, 104, W12
	.byte N11, 68, 86, W12
	.byte N11, 64, 86, W12
	.byte N11, 61, 86, W12
	.byte N11, 74, 104, W12
	.byte N11, 73, 86, W12
	.byte N11, 69, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 62, 104, W12
	.byte N11, 65, 86, W12
	.byte N11, 69, 86, W12
	.byte N11, 73, 86, W12
	.byte N11, 70, 104, W12
	.byte N11, 69, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 62, 86, W12
	.byte N11, 58, 104, W12
	.byte N11, 62, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 69, 86, W12
	.byte N11, 72, 104, W12
	.byte N11, 71, 86, W12
	.byte N11, 67, 86, W12
	.byte N11, 63, 86, W12
	.byte N11, 60, 104, W12
	.byte N11, 63, 86, W12
	.byte N11, 67, 86, W12
	.byte N11, 71, 86, W12
	.byte N11, 69, 104, W12
	.byte N11, 68, 86, W12
	.byte N11, 64, 86, W12
	.byte N11, 61, 86, W12
	.byte N11, 57, 104, W12
	.byte N11, 61, 86, W12
	.byte N11, 64, 86, W12
	.byte N11, 68, 86, W12
	.byte N11, 74, 104, W12
	.byte N11, 69, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 62, 86, W12
	.byte N11, 73, 104, W12
	.byte N11, 69, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 61, 86, W12
	.byte N11, 77, 104, W12
	.byte N11, 74, 86, W12
	.byte N11, 69, 86, W12
	.byte N11, 65, 86, W12
	.byte N11, 76, 104, W12
	.byte N11, 73, 86, W12
	.byte N11, 69, 86, W12
	.byte N11, 64, 86, W12
	.byte N11, 75, 104, W12
	.byte N11, 72, 86, W12
	.byte N11, 67, 86, W12
	.byte N11, 63, 86, W12
	.byte N11, 74, 104, W12
	.byte N11, 71, 86, W12
	.byte N11, 67, 86, W12
	.byte N11, 62, 86, W12
	.byte N11, 73, 104, W12
	.byte N11, 69, 86, W12
	.byte N11, 64, 86, W12
	.byte N11, 61, 86, W12
	.byte N11, 69, 104, W12
	.byte N11, 64, 86, W12
	.byte N11, 61, 86, W12
	.byte N11, 57, 86, W12
	.byte GOTO
	.4byte OmnexionBgmLoop0
	.byte FINE
OmnexionBgmTrack1:
	.byte KEYSH, 0, VOICE, 34, VOL, 92, PAN, 64
OmnexionBgmLoop1:
	.byte N09, 38, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 38, 85, W12
	.byte N09, 45, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 38, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 38, 85, W12
	.byte N09, 45, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 41, 108, W12
	.byte N09, 41, 85, W12
	.byte N09, 53, 85, W12
	.byte N09, 41, 85, W12
	.byte N09, 48, 108, W12
	.byte N09, 41, 85, W12
	.byte N09, 53, 85, W12
	.byte N09, 48, 85, W12
	.byte N09, 38, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 38, 85, W12
	.byte N09, 45, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 38, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 38, 85, W12
	.byte N09, 45, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 34, 108, W12
	.byte N09, 34, 85, W12
	.byte N09, 46, 85, W12
	.byte N09, 34, 85, W12
	.byte N09, 41, 108, W12
	.byte N09, 34, 85, W12
	.byte N09, 46, 85, W12
	.byte N09, 41, 85, W12
	.byte N09, 36, 108, W12
	.byte N09, 36, 85, W12
	.byte N09, 48, 85, W12
	.byte N09, 36, 85, W12
	.byte N09, 43, 108, W12
	.byte N09, 36, 85, W12
	.byte N09, 48, 85, W12
	.byte N09, 43, 85, W12
	.byte N09, 33, 108, W12
	.byte N09, 33, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 33, 85, W12
	.byte N09, 40, 108, W12
	.byte N09, 33, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 40, 85, W12
	.byte N09, 38, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 38, 85, W12
	.byte N09, 45, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 34, 108, W12
	.byte N09, 34, 85, W12
	.byte N09, 46, 85, W12
	.byte N09, 34, 85, W12
	.byte N09, 41, 108, W12
	.byte N09, 34, 85, W12
	.byte N09, 46, 85, W12
	.byte N09, 41, 85, W12
	.byte N09, 36, 108, W12
	.byte N09, 36, 85, W12
	.byte N09, 48, 85, W12
	.byte N09, 36, 85, W12
	.byte N09, 43, 108, W12
	.byte N09, 36, 85, W12
	.byte N09, 48, 85, W12
	.byte N09, 43, 85, W12
	.byte N09, 33, 108, W12
	.byte N09, 33, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 33, 85, W12
	.byte N09, 40, 108, W12
	.byte N09, 33, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 40, 85, W12
	.byte N09, 38, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 38, 85, W12
	.byte N09, 45, 108, W12
	.byte N09, 38, 85, W12
	.byte N09, 50, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 41, 108, W12
	.byte N09, 41, 85, W12
	.byte N09, 53, 85, W12
	.byte N09, 41, 85, W12
	.byte N09, 48, 108, W12
	.byte N09, 41, 85, W12
	.byte N09, 53, 85, W12
	.byte N09, 48, 85, W12
	.byte N09, 36, 108, W12
	.byte N09, 36, 85, W12
	.byte N09, 48, 85, W12
	.byte N09, 36, 85, W12
	.byte N09, 43, 108, W12
	.byte N09, 36, 85, W12
	.byte N09, 48, 85, W12
	.byte N09, 43, 85, W12
	.byte N09, 33, 108, W12
	.byte N09, 33, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 33, 85, W12
	.byte N09, 40, 108, W12
	.byte N09, 33, 85, W12
	.byte N09, 45, 85, W12
	.byte N09, 40, 85, W12
	.byte GOTO
	.4byte OmnexionBgmLoop1
	.byte FINE
OmnexionBgmTrack2:
	.byte KEYSH, 0, VOICE, 48, VOL, 64, PAN, 44
OmnexionBgmLoop2:
	.byte N22, 62, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 69, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 62, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 69, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 69, 91, W24
	.byte N22, 72, 91, W24
	.byte N22, 69, 91, W24
	.byte N22, 62, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 69, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 62, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 69, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 58, 91, W24
	.byte N22, 62, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 62, 91, W24
	.byte N22, 60, 91, W24
	.byte N22, 63, 91, W24
	.byte N22, 67, 91, W24
	.byte N22, 63, 91, W24
	.byte N22, 57, 91, W24
	.byte N22, 60, 91, W24
	.byte N22, 64, 91, W24
	.byte N22, 60, 91, W24
	.byte N22, 62, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 69, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 58, 91, W24
	.byte N22, 62, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 62, 91, W24
	.byte N22, 60, 91, W24
	.byte N22, 63, 91, W24
	.byte N22, 67, 91, W24
	.byte N22, 63, 91, W24
	.byte N22, 57, 91, W24
	.byte N22, 60, 91, W24
	.byte N22, 64, 91, W24
	.byte N22, 60, 91, W24
	.byte N22, 62, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 69, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 65, 91, W24
	.byte N22, 69, 91, W24
	.byte N22, 72, 91, W24
	.byte N22, 69, 91, W24
	.byte N22, 60, 91, W24
	.byte N22, 63, 91, W24
	.byte N22, 67, 91, W24
	.byte N22, 63, 91, W24
	.byte N22, 57, 91, W24
	.byte N22, 60, 91, W24
	.byte N22, 64, 91, W24
	.byte N22, 60, 91, W24
	.byte GOTO
	.4byte OmnexionBgmLoop2
	.byte FINE
OmnexionBgmTrack3:
	.byte KEYSH, 0, VOICE, 46, VOL, 59, PAN, 84
OmnexionBgmLoop3:
	.byte N06, 62, 84, W12
	.byte N06, 69, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 74, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 65, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 62, 66, W12
	.byte N06, 62, 84, W12
	.byte N06, 69, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 74, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 65, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 62, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 72, 66, W12
	.byte N06, 68, 84, W12
	.byte N06, 77, 66, W12
	.byte N06, 72, 84, W12
	.byte N06, 68, 66, W12
	.byte N06, 72, 84, W12
	.byte N06, 65, 66, W12
	.byte N06, 62, 84, W12
	.byte N06, 69, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 74, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 65, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 62, 66, W12
	.byte N06, 62, 84, W12
	.byte N06, 69, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 74, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 65, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 62, 66, W12
	.byte N06, 58, 84, W12
	.byte N06, 65, 66, W12
	.byte N06, 61, 84, W12
	.byte N06, 70, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 61, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 58, 66, W12
	.byte N06, 60, 84, W12
	.byte N06, 67, 66, W12
	.byte N06, 63, 84, W12
	.byte N06, 72, 66, W12
	.byte N06, 67, 84, W12
	.byte N06, 63, 66, W12
	.byte N06, 67, 84, W12
	.byte N06, 60, 66, W12
	.byte N06, 57, 84, W12
	.byte N06, 64, 66, W12
	.byte N06, 60, 84, W12
	.byte N06, 69, 66, W12
	.byte N06, 64, 84, W12
	.byte N06, 60, 66, W12
	.byte N06, 64, 84, W12
	.byte N06, 57, 66, W12
	.byte N06, 62, 84, W12
	.byte N06, 69, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 74, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 65, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 62, 66, W12
	.byte N06, 58, 84, W12
	.byte N06, 65, 66, W12
	.byte N06, 61, 84, W12
	.byte N06, 70, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 61, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 58, 66, W12
	.byte N06, 60, 84, W12
	.byte N06, 67, 66, W12
	.byte N06, 63, 84, W12
	.byte N06, 72, 66, W12
	.byte N06, 67, 84, W12
	.byte N06, 63, 66, W12
	.byte N06, 67, 84, W12
	.byte N06, 60, 66, W12
	.byte N06, 57, 84, W12
	.byte N06, 64, 66, W12
	.byte N06, 60, 84, W12
	.byte N06, 69, 66, W12
	.byte N06, 64, 84, W12
	.byte N06, 60, 66, W12
	.byte N06, 64, 84, W12
	.byte N06, 57, 66, W12
	.byte N06, 62, 84, W12
	.byte N06, 69, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 74, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 65, 66, W12
	.byte N06, 69, 84, W12
	.byte N06, 62, 66, W12
	.byte N06, 65, 84, W12
	.byte N06, 72, 66, W12
	.byte N06, 68, 84, W12
	.byte N06, 77, 66, W12
	.byte N06, 72, 84, W12
	.byte N06, 68, 66, W12
	.byte N06, 72, 84, W12
	.byte N06, 65, 66, W12
	.byte N06, 60, 84, W12
	.byte N06, 67, 66, W12
	.byte N06, 63, 84, W12
	.byte N06, 72, 66, W12
	.byte N06, 67, 84, W12
	.byte N06, 63, 66, W12
	.byte N06, 67, 84, W12
	.byte N06, 60, 66, W12
	.byte N06, 57, 84, W12
	.byte N06, 64, 66, W12
	.byte N06, 60, 84, W12
	.byte N06, 69, 66, W12
	.byte N06, 64, 84, W12
	.byte N06, 60, 66, W12
	.byte N06, 64, 84, W12
	.byte N06, 57, 66, W12
	.byte GOTO
	.4byte OmnexionBgmLoop3
	.byte FINE
	.align 2
mus_omnexion_origin::
	.byte 4, 0, 1, 0
	.4byte voicegroup_vs_champion, OmnexionBgmTrack0, OmnexionBgmTrack1, OmnexionBgmTrack2, OmnexionBgmTrack3
