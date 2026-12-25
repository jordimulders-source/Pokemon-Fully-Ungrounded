@ Fully Ungrounded: de gedeelde instrumentenset (gegenereerd door tools/grounded/fu_samples.py).
@ 4/6 PSG (Emerald-gevecht), 17 orgel, 47 pauken, 117 tom, 48 strijkers, 52 koor, 60 hoorn (vanilla), 21 accordeon, 24 nylongitaar, 25 charango, 26 charango-rasgueo (kwintakkoord), 29-31 elektrische gitaar, 33 bas, 38 808,
@ 56 trompet, 57 trombone, 58 tuba, 73 quena, 75 zampona, 78 cuica, 80/82/83 PSG-blokgolven, 81 supersaw,
@ 5 rhodes, 11 vibrafoon, 12 marimba, 28 nylongitaar solo, 39 synthbas, 87 synthpluck, 108 kalimba, 121/122 PSG-ruis, 127 drumkit (drumsets/fu.inc).
voice_group fu
	voice_keysplit voicegroup_piano_keysplit, keysplit_piano  @ 0
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 1
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 2
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 3
	voice_square_2 60, 0, 0, 0, 2, 4, 1  @ 4
	voice_keysplit voicegroup_fu_rhodes_keysplit, keysplit_fu_s59  @ 5
	voice_square_2 60, 0, 3, 0, 1, 7, 1  @ 6
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 7
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 8
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 9
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 10
	voice_keysplit voicegroup_fu_vibes_keysplit, keysplit_fu_s71  @ 11
	voice_directsound 60, 0, DirectSoundWaveData_fu_marimba, 255, 0, 255, 150  @ 12
	voice_directsound 60, 0, DirectSoundWaveData_sc88pro_xylophone, 255, 235, 0, 120  @ 13
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 14
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 15
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 16
	voice_directsound 60, 0, DirectSoundWaveData_sc88pro_organ2, 255, 0, 255, 127  @ 17
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 18
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 19
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 20
	voice_keysplit voicegroup_fu_accordion_keysplit, keysplit_fu_s66  @ 21
	voice_keysplit voicegroup_fu_nylon_keysplit, keysplit_fu_s58  @ 22
	voice_directsound 60, 0, DirectSoundWaveData_fu_charango_strum, 255, 0, 255, 170  @ 23
	voice_keysplit voicegroup_fu_nylon_keysplit, keysplit_fu_s58  @ 24
	voice_keysplit voicegroup_fu_charango_keysplit, keysplit_fu_s70  @ 25
	voice_directsound 60, 0, DirectSoundWaveData_fu_charango_strum, 255, 0, 255, 170  @ 26
	voice_keysplit voicegroup_fu_charango_keysplit, keysplit_fu_s70  @ 27
	voice_directsound 60, 0, DirectSoundWaveData_fu_nylonsolo, 255, 0, 255, 200  @ 28
	voice_directsound 60, 0, DirectSoundWaveData_sd90_classical_overdrive_guitar, 255, 0, 255, 200  @ 29
	voice_directsound 60, 0, DirectSoundWaveData_sd90_classical_distortion_guitar_high, 255, 0, 255, 165  @ 30
	voice_directsound 60, 0, DirectSoundWaveData_sd90_classical_distortion_guitar_low, 255, 0, 255, 165  @ 31
	voice_directsound 60, 0, DirectSoundWaveData_sd90_classical_distortion_guitar_low, 255, 224, 0, 90  @ 32
	voice_directsound 60, 0, DirectSoundWaveData_sc88pro_fingered_bass, 255, 253, 0, 149  @ 33
	voice_directsound 60, 0, DirectSoundWaveData_sd90_classical_distortion_guitar_low, 255, 253, 110, 165  @ 34
	voice_directsound 60, 0, DirectSoundWaveData_sd90_classical_overdrive_guitar, 255, 254, 130, 200  @ 35
	voice_directsound 60, 0, DirectSoundWaveData_sd90_classical_distortion_guitar_high, 255, 253, 110, 165  @ 36
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 37
	voice_directsound 60, 0, DirectSoundWaveData_fu_808, 255, 0, 255, 200  @ 38
	voice_directsound 60, 0, DirectSoundWaveData_fu_reese, 255, 0, 255, 120  @ 39
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 40
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 41
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 42
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 43
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 44
	voice_directsound 60, 0, DirectSoundWaveData_sc88pro_pizzicato_strings, 255, 226, 0, 100  @ 45
	voice_directsound 60, 0, DirectSoundWaveData_sc88pro_timpani, 255, 240, 0, 150  @ 46
	voice_directsound 60, 0, DirectSoundWaveData_sc88pro_timpani, 255, 246, 0, 226  @ 47
	voice_keysplit voicegroup_strings_keysplit, keysplit_strings  @ 48
	voice_directsound 60, 0, DirectSoundWaveData_sc88pro_string_ensemble_84, 255, 0, 255, 60  @ 49
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 50
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 51
	voice_directsound 60, 0, DirectSoundWaveData_classical_choir_voice_ahhs, 255, 0, 255, 165  @ 52
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 53
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 54
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 55
	voice_keysplit voicegroup_trumpet_keysplit, keysplit_trumpet  @ 56
	voice_keysplit voicegroup_fu_trombone_keysplit, keysplit_fu_s61  @ 57
	voice_keysplit voicegroup_tuba_keysplit, keysplit_tuba  @ 58
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 59
	voice_keysplit voicegroup_french_horn_keysplit, keysplit_french_horn  @ 60
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 61
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 62
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 63
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 64
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 65
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 66
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 67
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 68
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 69
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 70
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 71
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 72
	voice_keysplit voicegroup_fu_quena_keysplit, keysplit_fu_s75  @ 73
	voice_keysplit voicegroup_fu_schoon_quena_keysplit, keysplit_fu_s75  @ 74
	voice_keysplit voicegroup_fu_zampona_keysplit, keysplit_fu_s73  @ 75
	voice_keysplit voicegroup_fu_schoon_zampona_keysplit, keysplit_fu_s73  @ 76
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 77
	voice_directsound 60, 0, DirectSoundWaveData_fu_cuica, 255, 0, 255, 150  @ 78
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 79
	voice_square_1 60, 0, 0, 2, 0, 0, 15, 0  @ 80
	voice_directsound 60, 0, DirectSoundWaveData_fu_supersaw, 255, 0, 255, 165  @ 81
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 82
	voice_square_2 60, 0, 1, 0, 2, 9, 3  @ 83
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 84
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 85
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 86
	voice_directsound 60, 0, DirectSoundWaveData_fu_synthpluck, 255, 0, 255, 150  @ 87
	voice_keysplit voicegroup_fu_dada_h0_keysplit, keysplit_fu_dada7  @ 88
	voice_keysplit voicegroup_fu_dada_h1_keysplit, keysplit_fu_dada7  @ 89
	voice_keysplit voicegroup_fu_dada_h2_keysplit, keysplit_fu_dada7  @ 90
	voice_keysplit voicegroup_fu_dada_h3_keysplit, keysplit_fu_dada7  @ 91
	voice_directsound 60, 0, DirectSoundWaveData_fu_dada_bas_38, 255, 0, 255, 25  @ 92
	voice_directsound 60, 0, DirectSoundWaveData_fu_dada_bleh, 255, 0, 255, 120  @ 93
	voice_keysplit voicegroup_fu_dada_z0_keysplit, keysplit_fu_dada7  @ 94
	voice_keysplit voicegroup_fu_dada_z1_keysplit, keysplit_fu_dada7  @ 95
	voice_keysplit voicegroup_fu_dada_z2_keysplit, keysplit_fu_dada7  @ 96
	voice_keysplit voicegroup_fu_dada_z3_keysplit, keysplit_fu_dada7  @ 97
	voice_keysplit voicegroup_fu_dada_p0_keysplit, keysplit_fu_dada6  @ 98
	voice_keysplit voicegroup_fu_dada_p1_keysplit, keysplit_fu_dada6  @ 99
	voice_directsound 60, 0, DirectSoundWaveData_fu_trio_mix_l0, 255, 0, 255, 0  @ 100
	voice_directsound 60, 0, DirectSoundWaveData_fu_trio_mix_l1, 255, 0, 255, 0  @ 101
	voice_directsound 60, 0, DirectSoundWaveData_fu_trio_mix_l2, 255, 0, 255, 0  @ 102
	voice_directsound 60, 0, DirectSoundWaveData_fu_trio_mix_r0, 255, 0, 255, 0  @ 103
	voice_directsound 60, 0, DirectSoundWaveData_fu_trio_mix_r1, 255, 0, 255, 0  @ 104
	voice_directsound 60, 0, DirectSoundWaveData_fu_trio_mix_r2, 255, 0, 255, 0  @ 105
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 106
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 107
	voice_directsound 60, 0, DirectSoundWaveData_fu_kalimba, 255, 0, 255, 200  @ 108
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 109
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 110
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 111
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 112
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 113
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 114
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 115
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 116
	voice_directsound 60, 0, DirectSoundWaveData_unused_sc55_tom, 255, 210, 77, 204  @ 117
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 118
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 119
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 120
	voice_noise_alt 60, 0, 0, 0, 2, 6, 0  @ 121
	voice_noise_alt 60, 0, 0, 0, 1, 0, 0  @ 122
	voice_noise_alt 60, 0, 0, 5, 0, 12, 5  @ 123
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 124
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 125
	voice_square_2 60, 0, 2, 0, 1, 7, 1  @ 126
	voice_keysplit_all voicegroup_fu_drumset  @ 127
