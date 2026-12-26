@ Project Grounded: debugmenu Utilities > Legendary battle - start een legendary-gevecht via dezelfde special als het echte event (thema + transitie testen)

Debug_EventScript_Legend_Regiaqua::
	lockall
	setwildbattle SPECIES_REGIAQUA, 50
	special StartRegiBattle
	releaseall
	end

Debug_EventScript_Legend_Regicosmo::
	lockall
	setwildbattle SPECIES_REGICOSMO, 50
	special StartRegiBattle
	releaseall
	end

Debug_EventScript_Legend_DeoxysNormal::
	lockall
	setwildbattle SPECIES_DEOXYS_NORMAL, 50
	special BattleSetup_StartLegendaryBattle
	releaseall
	end

Debug_EventScript_Legend_Mew::
	lockall
	setwildbattle SPECIES_MEW, 50
	special BattleSetup_StartLegendaryBattle
	releaseall
	end

Debug_EventScript_WildFromMap::
	lockall
	special Debug_StartMapWildBattle
	goto_if_eq VAR_RESULT, FALSE, Debug_EventScript_WildFromMap_None
	waitstate
	releaseall
	end

Debug_EventScript_WildFromMap_None::
	msgbox Debug_Text_WildFromMap_None, MSGBOX_DEFAULT
	releaseall
	end

Debug_Text_WildFromMap_None:
	.string "Deze kaart heeft geen wilde Pokémon.$"

@ Project Grounded: debugmenu Utilities > Force encounter - bevestiging
Debug_EventScript_ForcedEncounterSet::
	msgbox Debug_Text_ForcedEncounterSet, MSGBOX_DEFAULT
	releaseall
	end

Debug_Text_ForcedEncounterSet:
	.string "All wild encounters: {STR_VAR_1}.\n"
	.string "Turn off: Force encounter: off.$"

@ Project Grounded: debugmenu Utilities > Force encounter: off - weer gewone encounters
Debug_EventScript_ForcedEncounterOff::
	special Debug_ClearForcedEncounter
	msgbox Debug_Text_ForcedEncounterOff, MSGBOX_DEFAULT
	releaseall
	end

Debug_Text_ForcedEncounterOff:
	.string "Wild encounters are back to normal.$"

Debug_EventScript_Legend_Mewtwo::
	lockall
	setwildbattle SPECIES_MEWTWO, 70
	special BattleSetup_StartLegendaryBattle
	releaseall
	end

Debug_EventScript_Legend_G_ArceusNormal::
	lockall
	setwildbattle SPECIES_ARCEUS_NORMAL, 80
	special BattleSetup_StartLegendaryBattle
	releaseall
	end

Debug_EventScript_Legend_G_Zarude::
	lockall
	setwildbattle SPECIES_ZARUDE, 70
	special BattleSetup_StartLegendaryBattle
	releaseall
	end

Debug_EventScript_Legend_Kunturay::
	lockall
	setwildbattle SPECIES_KUNTURAY, 70
	special BattleSetup_StartLegendaryBattle
	releaseall
	end

Debug_EventScript_Legend_Pumakay::
	lockall
	setwildbattle SPECIES_PUMAKAY, 70
	special BattleSetup_StartLegendaryBattle
	releaseall
	end

Debug_EventScript_Legend_Yakuray::
	lockall
	setwildbattle SPECIES_YAKURAY, 70
	special BattleSetup_StartLegendaryBattle
	releaseall
	end

Debug_EventScript_Legend_Mamallpa::
	lockall
	setwildbattle SPECIES_MAMALLPA, 70
	special BattleSetup_StartLegendaryBattle
	releaseall
	end
