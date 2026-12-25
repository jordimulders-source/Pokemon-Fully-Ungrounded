@ Project Grounded: gedeelde gift-afhandeling.

@ Geef een Pokémon: VAR_0x8004 = soort, VAR_0x8005 = level, VAR_0x8006 = vastgehouden item (ITEM_NONE = geen).
@ Team vol: naar de pc. Pc ook vol: melding. VAR_RESULT = TRUE als hij gegeven is, anders FALSE.
Grounded_EventScript_GiveGiftMon::
	copyvar VAR_TEMP_TRANSFERRED_SPECIES, VAR_0x8004
	givemon VAR_0x8004, VAR_0x8005, VAR_0x8006
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PARTY, Grounded_EventScript_GiftToParty
	goto_if_eq VAR_RESULT, MON_GIVEN_TO_PC, Grounded_EventScript_GiftToPC
	msgbox gText_NoMoreRoomForPokemon, MSGBOX_DEFAULT
	setvar VAR_RESULT, FALSE
	return

Grounded_EventScript_GiftToParty::
	call Grounded_EventScript_GiftFanfare
	setvar VAR_RESULT, TRUE
	return

Grounded_EventScript_GiftToPC::
	call Grounded_EventScript_GiftFanfare
	call Common_EventScript_TransferredToPC
	setvar VAR_RESULT, TRUE
	return

Grounded_EventScript_GiftFanfare::
	bufferspeciesname STR_VAR_2, VAR_0x8004
	playfanfare MUS_OBTAIN_ITEM
	message Grounded_Text_ReceivedGiftMon
	waitmessage
	waitfanfare
	return

