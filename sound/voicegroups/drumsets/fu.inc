@ Fully Ungrounded: drumkit van de gedeelde instrumentenset (fu_samples.py):
@ 36 dembow-kick, 37 dembow-snare, 38 clap, 39 bombo, 40 bombo-aro (rand), 41 cajón-bas, 42 cajón-slap,
@ 43/44 bongó hoog/laag, 45 conga slap, 46 conga open, 47 tumba, 48/49 güiro lang/kort, 50 shaker,
@ 51 claves, 52 cowbell, 53 crash, 54 caixa (snare), 55/56 hihat dicht/open, 57/58 surdo laag/hoog,
@ 59 tamborim, 60/61 agogô hoog/laag, 62 apito, 63 rock-kick (Emerald), 64 rock-snare (Emerald), 65/66 schone bombo/aro,
@ 67 dembow-tum, 68 dembow-pa (snare), 69 dembow-tak (timbale),
@ 70 klaplaag rechts, 71/72 heldere hihat dicht/open, 73/74 timbales hoog/laag, 75 klaplaag links
@ 76 droge kick, 77 droge snare, 78/79 droge tom hoog/laag, 80 lange crash, 81 crash-ride (ruis)
voice_group fu_drumset, 36
	voice_directsound 60, 64, DirectSoundWaveData_fu_kick, 255, 0, 255, 0
	voice_directsound 60, 64, DirectSoundWaveData_fu_snare_rg, 255, 0, 255, 60
	voice_directsound_no_resample 60, 64, DirectSoundWaveData_sc88pro_tr909_hand_clap, 255, 0, 255, 60
	voice_directsound 60, 64, DirectSoundWaveData_fu_bombo, 255, 0, 255, 120
	voice_directsound 60, 64, DirectSoundWaveData_fu_bombo_aro, 255, 0, 255, 40
	voice_directsound 60, 64, DirectSoundWaveData_fu_cajon_bass, 255, 0, 255, 60
	voice_directsound 60, 64, DirectSoundWaveData_fu_cajon_slap, 255, 0, 255, 60
	voice_directsound 60, 88, DirectSoundWaveData_fu_bongo_hi, 255, 0, 255, 80
	voice_directsound 60, 84, DirectSoundWaveData_fu_bongo_lo, 255, 0, 255, 80
	voice_directsound 60, 50, DirectSoundWaveData_fu_conga_slap, 255, 0, 255, 60
	voice_directsound 60, 50, DirectSoundWaveData_fu_conga_open, 255, 0, 255, 60
	voice_directsound 60, 44, DirectSoundWaveData_fu_tumba, 255, 0, 255, 60
	voice_directsound 60, 76, DirectSoundWaveData_fu_guiro_long, 255, 0, 255, 160
	voice_directsound 60, 76, DirectSoundWaveData_fu_guiro_short, 255, 0, 255, 60
	voice_directsound 60, 80, DirectSoundWaveData_fu_shaker, 255, 0, 255, 40
	voice_directsound 60, 58, DirectSoundWaveData_fu_claves, 255, 0, 255, 100
	voice_directsound 60, 72, DirectSoundWaveData_fu_cowbell, 255, 0, 255, 120
	voice_directsound_no_resample 60, 64, DirectSoundWaveData_trinity_cymbal_crash, 255, 0, 255, 165
	voice_directsound 60, 70, DirectSoundWaveData_fu_caixa, 255, 0, 255, 60
	voice_directsound_no_resample 60, 76, DirectSoundWaveData_unknown_close_hihat, 255, 0, 255, 40
	voice_directsound_no_resample 60, 76, DirectSoundWaveData_unknown_open_hihat, 255, 0, 255, 120
	voice_directsound 60, 60, DirectSoundWaveData_fu_surdo, 255, 0, 255, 140
	voice_directsound 64, 68, DirectSoundWaveData_fu_surdo, 255, 0, 255, 140
	voice_directsound 60, 86, DirectSoundWaveData_fu_tamborim, 255, 0, 255, 40
	voice_directsound 60, 44, DirectSoundWaveData_fu_agogo_hi, 255, 0, 255, 100
	voice_directsound 60, 44, DirectSoundWaveData_fu_agogo_lo, 255, 0, 255, 100
	voice_directsound 60, 64, DirectSoundWaveData_fu_apito, 255, 0, 255, 60
	voice_directsound_no_resample 60, 64, DirectSoundWaveData_sc88pro_taiko, 255, 0, 255, 0
	voice_directsound_no_resample 64, 64, DirectSoundWaveData_sd90_solo_snare, 255, 0, 255, 120
	voice_directsound 60, 64, DirectSoundWaveData_fu_schoon_bombo, 255, 0, 255, 120
	voice_directsound 60, 64, DirectSoundWaveData_fu_schoon_bombo_aro, 255, 0, 255, 40
	voice_directsound 60, 64, DirectSoundWaveData_fu_dembow_kick, 255, 0, 255, 0
	voice_directsound 60, 64, DirectSoundWaveData_fu_dembow_pa, 255, 0, 255, 0
	voice_directsound 60, 64, DirectSoundWaveData_fu_dembow_tak, 255, 0, 255, 0
	voice_directsound 60, 104, DirectSoundWaveData_fu_dembow_pa2, 255, 0, 255, 0
	voice_directsound 60, 78, DirectSoundWaveData_fu_dembow_hat, 255, 0, 255, 0
	voice_directsound 60, 78, DirectSoundWaveData_fu_dembow_hat_open, 255, 0, 255, 0
	voice_directsound 60, 40, DirectSoundWaveData_fu_dembow_timb_hi, 255, 0, 255, 0
	voice_directsound 60, 48, DirectSoundWaveData_fu_dembow_timb_lo, 255, 0, 255, 0
	voice_directsound 60, 24, DirectSoundWaveData_fu_dembow_oud, 255, 0, 255, 0
	voice_directsound 60, 64, DirectSoundWaveData_fu_dada_kick, 255, 0, 255, 0
	voice_directsound 60, 64, DirectSoundWaveData_fu_dada_snare, 255, 0, 255, 0
	voice_directsound 64, 80, DirectSoundWaveData_fu_dada_tom, 255, 0, 255, 0
	voice_directsound 57, 48, DirectSoundWaveData_fu_dada_tom, 255, 0, 255, 0
	voice_directsound 60, 40, DirectSoundWaveData_fu_dada_crash, 255, 0, 255, 200
	voice_directsound 60, 92, DirectSoundWaveData_fu_dada_ruis, 255, 0, 255, 200

