@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Sneeuwbergen_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Sneeuwbergen_Gym_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Sneeuwbergen_Gym_OnLoad
	map_script MAP_SCRIPT_ON_RESUME, Sneeuwbergen_Gym_OnResume
	.byte 0

Sneeuwbergen_Gym_OnTransition:
	special Ontdooi_Overgang
	end

Sneeuwbergen_Gym_OnLoad:
	special Ontdooi_Laden
	end

Sneeuwbergen_Gym_OnResume:
	special Ontdooi_Hervat
	end

Sneeuwbergen_Gym_EventScript_Wie1_0::
	lockall
	setvar VAR_0x8004, 0
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie1_0Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie1_0, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 0
	special Ontdooi_Smelt
	waitstate
	setvar VAR_0x8004, 0
	special Ontdooi_Vecht
	goto_if_eq VAR_RESULT, FALSE, Sneeuwbergen_Gym_EventScript_Wie1_0Niet
	goto_if_defeated TRAINER_SIELO_HERNANDO, Sneeuwbergen_Gym_EventScript_Wie1_0Al
	msgbox Sneeuwbergen_Gym_Text_Wie1_0Zin, MSGBOX_DEFAULT
	msgbox Sneeuwbergen_Gym_Text_Eerst, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_HERNANDO, Sneeuwbergen_Gym_Text_HernandoDefeat
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie1_0Al::
	msgbox Sneeuwbergen_Gym_Text_AlGehad, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie1_0Niet::
	msgbox Sneeuwbergen_Gym_Text_Wie1_0Zin, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie1_0Na::
	faceplayer
	msgbox Sneeuwbergen_Gym_Text_Wie1_0Na, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie1_1::
	lockall
	setvar VAR_0x8004, 1
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie1_1Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie1_1, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 1
	special Ontdooi_Smelt
	waitstate
	playmoncry SPECIES_DELIBIRD, CRY_MODE_NORMAL
	waitmoncry
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie1_1Na::
	playmoncry SPECIES_DELIBIRD, CRY_MODE_NORMAL
	msgbox Sneeuwbergen_Gym_Text_Wie1_1Na, MSGBOX_DEFAULT
	waitmoncry
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie1_2::
	lockall
	setvar VAR_0x8004, 2
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie1_2Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie1_2, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 2
	special Ontdooi_Smelt
	waitstate
	setvar VAR_0x8004, 2
	special Ontdooi_Vecht
	goto_if_eq VAR_RESULT, FALSE, Sneeuwbergen_Gym_EventScript_Wie1_2Niet
	goto_if_defeated TRAINER_SIELO_CASIMIRO, Sneeuwbergen_Gym_EventScript_Wie1_2Al
	msgbox Sneeuwbergen_Gym_Text_Wie1_2Zin, MSGBOX_DEFAULT
	msgbox Sneeuwbergen_Gym_Text_Eerst, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_CASIMIRO, Sneeuwbergen_Gym_Text_CasimiroDefeat
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie1_2Al::
	msgbox Sneeuwbergen_Gym_Text_AlGehad, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie1_2Niet::
	msgbox Sneeuwbergen_Gym_Text_Wie1_2Zin, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie1_2Na::
	faceplayer
	msgbox Sneeuwbergen_Gym_Text_Wie1_2Na, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_0::
	lockall
	setvar VAR_0x8004, 0
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie2_0Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie2_0, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 0
	special Ontdooi_Smelt
	waitstate
	setvar VAR_0x8004, 0
	special Ontdooi_Vecht
	goto_if_eq VAR_RESULT, FALSE, Sneeuwbergen_Gym_EventScript_Wie2_0Niet
	goto_if_defeated TRAINER_SIELO_OFELIA, Sneeuwbergen_Gym_EventScript_Wie2_0Al
	msgbox Sneeuwbergen_Gym_Text_Wie2_0Zin, MSGBOX_DEFAULT
	msgbox Sneeuwbergen_Gym_Text_Eerst, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_OFELIA, Sneeuwbergen_Gym_Text_OfeliaDefeat
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_0Al::
	msgbox Sneeuwbergen_Gym_Text_AlGehad, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_0Niet::
	msgbox Sneeuwbergen_Gym_Text_Wie2_0Zin, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_0Na::
	faceplayer
	msgbox Sneeuwbergen_Gym_Text_Wie2_0Na, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_1::
	lockall
	setvar VAR_0x8004, 1
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie2_1Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie2_1, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 1
	special Ontdooi_Smelt
	waitstate
	playmoncry SPECIES_SPHEAL, CRY_MODE_NORMAL
	waitmoncry
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_1Na::
	msgbox Sneeuwbergen_Gym_Text_Wie2_1Na, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_2::
	lockall
	setvar VAR_0x8004, 2
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie2_2Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie2_2, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 2
	special Ontdooi_Smelt
	waitstate
	playmoncry SPECIES_TEDDIURSA, CRY_MODE_NORMAL
	waitmoncry
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_2Na::
	playmoncry SPECIES_TEDDIURSA, CRY_MODE_NORMAL
	msgbox Sneeuwbergen_Gym_Text_Wie2_2Na, MSGBOX_DEFAULT
	waitmoncry
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_3::
	lockall
	setvar VAR_0x8004, 3
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie2_3Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie2_3, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 3
	special Ontdooi_Smelt
	waitstate
	playmoncry SPECIES_SNOVER, CRY_MODE_NORMAL
	waitmoncry
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_3Na::
	playmoncry SPECIES_SNOVER, CRY_MODE_NORMAL
	msgbox Sneeuwbergen_Gym_Text_Wie2_3Na, MSGBOX_DEFAULT
	waitmoncry
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_4::
	lockall
	setvar VAR_0x8004, 4
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie2_4Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie2_4, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 4
	special Ontdooi_Smelt
	waitstate
	setvar VAR_0x8004, 4
	special Ontdooi_Vecht
	goto_if_eq VAR_RESULT, FALSE, Sneeuwbergen_Gym_EventScript_Wie2_4Niet
	goto_if_defeated TRAINER_SIELO_TEODULO, Sneeuwbergen_Gym_EventScript_Wie2_4Al
	msgbox Sneeuwbergen_Gym_Text_Wie2_4Zin, MSGBOX_DEFAULT
	msgbox Sneeuwbergen_Gym_Text_Eerst, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_TEODULO, Sneeuwbergen_Gym_Text_TeoduloDefeat
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_4Al::
	msgbox Sneeuwbergen_Gym_Text_AlGehad, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_4Niet::
	msgbox Sneeuwbergen_Gym_Text_Wie2_4Zin, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie2_4Na::
	faceplayer
	msgbox Sneeuwbergen_Gym_Text_Wie2_4Na, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_0::
	lockall
	setvar VAR_0x8004, 0
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie3_0Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie3_0, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 0
	special Ontdooi_Smelt
	waitstate
	setvar VAR_0x8004, 0
	special Ontdooi_Vecht
	goto_if_eq VAR_RESULT, FALSE, Sneeuwbergen_Gym_EventScript_Wie3_0Niet
	goto_if_defeated TRAINER_SIELO_REMIGIO, Sneeuwbergen_Gym_EventScript_Wie3_0Al
	msgbox Sneeuwbergen_Gym_Text_Wie3_0Zin, MSGBOX_DEFAULT
	msgbox Sneeuwbergen_Gym_Text_Eerst, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_REMIGIO, Sneeuwbergen_Gym_Text_RemigioDefeat
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_0Al::
	msgbox Sneeuwbergen_Gym_Text_AlGehad, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_0Niet::
	msgbox Sneeuwbergen_Gym_Text_Wie3_0Zin, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_0Na::
	faceplayer
	msgbox Sneeuwbergen_Gym_Text_Wie3_0Na, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_1::
	lockall
	setvar VAR_0x8004, 1
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie3_1Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie3_1, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 1
	special Ontdooi_Smelt
	waitstate
	playmoncry SPECIES_SPHEAL, CRY_MODE_NORMAL
	waitmoncry
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_1Na::
	msgbox Sneeuwbergen_Gym_Text_Wie3_1Na, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_2::
	lockall
	setvar VAR_0x8004, 2
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie3_2Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie3_2, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 2
	special Ontdooi_Smelt
	waitstate
	playmoncry SPECIES_SNEASEL, CRY_MODE_NORMAL
	waitmoncry
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_2Na::
	playmoncry SPECIES_SNEASEL, CRY_MODE_NORMAL
	msgbox Sneeuwbergen_Gym_Text_Wie3_2Na, MSGBOX_DEFAULT
	waitmoncry
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_3::
	lockall
	setvar VAR_0x8004, 3
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie3_3Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie3_3, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 3
	special Ontdooi_Smelt
	waitstate
	setvar VAR_0x8004, 3
	special Ontdooi_Vecht
	goto_if_eq VAR_RESULT, FALSE, Sneeuwbergen_Gym_EventScript_Wie3_3Niet
	goto_if_defeated TRAINER_SIELO_MARTINA, Sneeuwbergen_Gym_EventScript_Wie3_3Al
	msgbox Sneeuwbergen_Gym_Text_Wie3_3Zin, MSGBOX_DEFAULT
	msgbox Sneeuwbergen_Gym_Text_Eerst, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_MARTINA, Sneeuwbergen_Gym_Text_MartinaDefeat
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_3Al::
	msgbox Sneeuwbergen_Gym_Text_AlGehad, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_3Niet::
	msgbox Sneeuwbergen_Gym_Text_Wie3_3Zin, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_3Na::
	faceplayer
	msgbox Sneeuwbergen_Gym_Text_Wie3_3Na, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_4::
	lockall
	setvar VAR_0x8004, 4
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie3_4Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie3_4, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 4
	special Ontdooi_Smelt
	waitstate
	setvar VAR_0x8004, 4
	special Ontdooi_Vecht
	goto_if_eq VAR_RESULT, FALSE, Sneeuwbergen_Gym_EventScript_Wie3_4Niet
	goto_if_defeated TRAINER_SIELO_ANACLETO, Sneeuwbergen_Gym_EventScript_Wie3_4Al
	msgbox Sneeuwbergen_Gym_Text_Wie3_4Zin, MSGBOX_DEFAULT
	msgbox Sneeuwbergen_Gym_Text_Eerst, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_ANACLETO, Sneeuwbergen_Gym_Text_AnacletoDefeat
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_4Al::
	msgbox Sneeuwbergen_Gym_Text_AlGehad, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_4Niet::
	msgbox Sneeuwbergen_Gym_Text_Wie3_4Zin, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_4Na::
	faceplayer
	msgbox Sneeuwbergen_Gym_Text_Wie3_4Na, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_5::
	lockall
	setvar VAR_0x8004, 5
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie3_5Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie3_5, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 5
	special Ontdooi_Smelt
	waitstate
	playmoncry SPECIES_MUDBRAY, CRY_MODE_NORMAL
	waitmoncry
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_5Na::
	playmoncry SPECIES_MUDBRAY, CRY_MODE_NORMAL
	msgbox Sneeuwbergen_Gym_Text_Wie3_5Na, MSGBOX_DEFAULT
	waitmoncry
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_6::
	lockall
	setvar VAR_0x8004, 6
	special Ontdooi_Mag
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_Wie3_6Na
	copyvar VAR_0x8005, VAR_RESULT
	msgbox Sneeuwbergen_Gym_Text_Wie3_6, MSGBOX_DEFAULT
	goto_if_eq VAR_0x8005, 2, Sneeuwbergen_Gym_EventScript_InDeWeg
	goto_if_ne VAR_0x8005, 1, Sneeuwbergen_Gym_EventScript_Niet
	msgbox Sneeuwbergen_Gym_Text_Schenk, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	setvar VAR_0x8004, 6
	special Ontdooi_Smelt
	waitstate
	setvar VAR_0x8004, 6
	special Ontdooi_Vecht
	goto_if_eq VAR_RESULT, FALSE, Sneeuwbergen_Gym_EventScript_Wie3_6Niet
	goto_if_defeated TRAINER_SIELO_LEOCADIA, Sneeuwbergen_Gym_EventScript_Wie3_6Al
	msgbox Sneeuwbergen_Gym_Text_Wie3_6Zin, MSGBOX_DEFAULT
	msgbox Sneeuwbergen_Gym_Text_Eerst, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_LEOCADIA, Sneeuwbergen_Gym_Text_LeocadiaDefeat
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_6Al::
	msgbox Sneeuwbergen_Gym_Text_AlGehad, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_6Niet::
	msgbox Sneeuwbergen_Gym_Text_Wie3_6Zin, MSGBOX_DEFAULT
	closemessage
	special Ontdooi_Loop
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Wie3_6Na::
	faceplayer
	msgbox Sneeuwbergen_Gym_Text_Wie3_6Na, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_InDeWeg::
	msgbox Sneeuwbergen_Gym_Text_InDeWeg, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Niet::
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Slee::
	lockall
	msgbox Sneeuwbergen_Gym_Text_Slee, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Hendel::
	lockall
	msgbox Sneeuwbergen_Gym_Text_Hendel, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Balk::
	lockall
	msgbox Sneeuwbergen_Gym_Text_Balk, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Kachel::
	lockall
	special Ontdooi_Kachel
	goto_if_eq VAR_RESULT, 1, Sneeuwbergen_Gym_EventScript_KachelHeb
	goto_if_eq VAR_RESULT, 2, Sneeuwbergen_Gym_EventScript_KachelTerug
	goto_if_eq VAR_RESULT, 3, Sneeuwbergen_Gym_EventScript_KachelKlaar
	playse SE_SELECT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_KachelHeb::
	msgbox Sneeuwbergen_Gym_Text_KachelHeb, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_KachelKlaar::
	msgbox Sneeuwbergen_Gym_Text_KachelKlaar, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_KachelTerug::
	msgbox Sneeuwbergen_Gym_Text_KachelTerug, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Sneeuwbergen_Gym_EventScript_Niet
	closemessage
	playse SE_M_ICY_WIND
	fadescreenspeed FADE_TO_WHITE, 0
	special Ontdooi_Terug
	delay 8
	fadescreenspeed FADE_FROM_WHITE, 0
	releaseall
	end

Sneeuwbergen_Gym_EventScript_LiftIn::
	lockall
	goto_if_set FLAG_ONTDOOIERS_ZAAL3, Sneeuwbergen_Gym_EventScript_LiftNaar4
	goto_if_set FLAG_ONTDOOIERS_ZAAL2, Sneeuwbergen_Gym_EventScript_LiftNaar3
	goto_if_set FLAG_ONTDOOIERS_ZAAL1, Sneeuwbergen_Gym_EventScript_LiftNaar2
	msgbox Sneeuwbergen_Gym_Text_Vast, MSGBOX_DEFAULT
	releaseall
	end

Sneeuwbergen_Gym_EventScript_LiftNaar2::
	playse SE_ELEVATOR
	warp MAP_SNEEUWBERGEN_GYM, 7, 34
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_LiftNaar3::
	playse SE_ELEVATOR
	warp MAP_SNEEUWBERGEN_GYM, 7, 22
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_LiftNaar4::
	playse SE_ELEVATOR
	warp MAP_SNEEUWBERGEN_GYM, 11, 3
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_LiftUit::
	lockall
	playse SE_ELEVATOR
	warp MAP_SNEEUWBERGEN_GYM, 9, 50
	waitstate
	releaseall
	end

Sneeuwbergen_Gym_EventScript_Npc1::
	msgbox Sneeuwbergen_Gym_Text_Npc1, MSGBOX_NPC
	end

Sneeuwbergen_Gym_EventScript_Podium::
	msgbox Sneeuwbergen_Gym_Text_Podium, MSGBOX_SIGN
	end

Sneeuwbergen_Gym_Text_Wie1_0:
	.string "A hiker, frozen mid-step. He has\n"
	.string "his eye on the lever.$"

Sneeuwbergen_Gym_Text_Wie1_0Zin:
	.string "...so I said: gloves! Always wear\n"
	.string "gloves! Now, that lever.$"

Sneeuwbergen_Gym_Text_Wie1_0Na:
	.string "Where was I? Right. Gloves.$"

Sneeuwbergen_Gym_Text_HernandoDefeat:
	.string "Cold hands. That must be it.$"

Sneeuwbergen_Gym_Text_Wie1_1:
	.string "A Delibird, frozen mid-push. There\n"
	.string "is a sled right in front of its\l"
	.string "beak.$"

Sneeuwbergen_Gym_Text_Wie1_1Na:
	.string "The Delibird looks proud of its\n"
	.string "work.$"

Sneeuwbergen_Gym_Text_Wie1_2:
	.string "A camper, frozen mid-step. He was\n"
	.string "about to charge straight ahead.$"

Sneeuwbergen_Gym_Text_Wie1_2Zin:
	.string "...and nobody gets past me! Huh.\n"
	.string "Did it get late?$"

Sneeuwbergen_Gym_Text_Wie1_2Na:
	.string "I was going somewhere. This must\n"
	.string "be it.$"

Sneeuwbergen_Gym_Text_CasimiroDefeat:
	.string "I was a lot better before I froze.$"

Sneeuwbergen_Gym_Text_Wie2_0:
	.string "A picnicker, frozen mid-step. She\n"
	.string "was about to take one step\l"
	.string "forward. Just the one.$"

Sneeuwbergen_Gym_Text_Wie2_0Zin:
	.string "...and with one more step, I win!\n"
	.string "Wait, who are you?$"

Sneeuwbergen_Gym_Text_Wie2_0Na:
	.string "I did take that step, though.$"

Sneeuwbergen_Gym_Text_OfeliaDefeat:
	.string "My fingers are still stiff. That\n"
	.string "counts as an excuse.$"

Sneeuwbergen_Gym_Text_Wie2_1:
	.string "A Spheal, stuck in an ice floe. It\n"
	.string "was swimming up the stream.\p"
	.string "The floe looks thick enough to\n"
	.string "walk on.$"

Sneeuwbergen_Gym_Text_Wie2_1Na:
	.string "Nothing but water. The floe is\n"
	.string "gone, and so is the Spheal.$"

Sneeuwbergen_Gym_Text_Wie2_2:
	.string "A Teddiursa, frozen mid-push. The\n"
	.string "sled in front of it points\l"
	.string "straight at the fence.$"

Sneeuwbergen_Gym_Text_Wie2_2Na:
	.string "The Teddiursa parked the sled\n"
	.string "against the fence. It is very\l"
	.string "proud.$"

Sneeuwbergen_Gym_Text_Wie2_3:
	.string "A Snover, stepping out of line. It\n"
	.string "looks like it was done waiting.$"

Sneeuwbergen_Gym_Text_Wie2_3Na:
	.string "The Snover likes this corner a lot\n"
	.string "better.$"

Sneeuwbergen_Gym_Text_Wie2_4:
	.string "An old man, frozen mid-stride. He\n"
	.string "is staring at the lever on the far\l"
	.string "side of the room.\p"
	.string "There is quite a line in front of\n"
	.string "him.$"

Sneeuwbergen_Gym_Text_Wie2_4Zin:
	.string "...forty years I have pulled that\n"
	.string "lever, and I will pull it today!$"

Sneeuwbergen_Gym_Text_Wie2_4Na:
	.string "That is as far as I go. My knees\n"
	.string "are still frozen.$"

Sneeuwbergen_Gym_Text_TeoduloDefeat:
	.string "Forty years, and now this.$"

Sneeuwbergen_Gym_Text_Wie3_0:
	.string "A man, frozen mid-step. He was\n"
	.string "marching to the edge of the water.$"

Sneeuwbergen_Gym_Text_Wie3_0Zin:
	.string "...and I have never been cold in\n"
	.string "my life! Oh. Hello.$"

Sneeuwbergen_Gym_Text_Wie3_0Na:
	.string "I will just stand here and look at\n"
	.string "the water for a while.$"

Sneeuwbergen_Gym_Text_RemigioDefeat:
	.string "All right. Now I am a little cold.$"

Sneeuwbergen_Gym_Text_Wie3_1:
	.string "A Spheal, stuck in an ice floe.\n"
	.string "There is a lever at the end of the\l"
	.string "water, and the Spheal has seen it.$"

Sneeuwbergen_Gym_Text_Wie3_1Na:
	.string "Nothing but water. The floe is\n"
	.string "gone, and so is the Spheal.$"

Sneeuwbergen_Gym_Text_Wie3_2:
	.string "A Sneasel, ready to push whatever\n"
	.string "ends up in front of it.$"

Sneeuwbergen_Gym_Text_Wie3_2Na:
	.string "The Sneasel is looking for\n"
	.string "something else to push.$"

Sneeuwbergen_Gym_Text_Wie3_3:
	.string "A girl on her way to the lever.\n"
	.string "She has not noticed the water in\l"
	.string "between.$"

Sneeuwbergen_Gym_Text_Wie3_3Zin:
	.string "...I will just grab that lever!\n"
	.string "Oh. Water.$"

Sneeuwbergen_Gym_Text_Wie3_3Na:
	.string "My arms are too short. By about a\n"
	.string "room.$"

Sneeuwbergen_Gym_Text_MartinaDefeat:
	.string "I should have stayed frozen!$"

Sneeuwbergen_Gym_Text_Wie3_4:
	.string "An old man on his way to the\n"
	.string "stove. There is a fence in\l"
	.string "between.\p"
	.string "He does not look like someone who\n"
	.string "walks around things.$"

Sneeuwbergen_Gym_Text_Wie3_4Zin:
	.string "...the shortest route is a\n"
	.string "straight line!$"

Sneeuwbergen_Gym_Text_Wie3_4Na:
	.string "The fence won.$"

Sneeuwbergen_Gym_Text_AnacletoDefeat:
	.string "I went straight for it. It did not\n"
	.string "work.$"

Sneeuwbergen_Gym_Text_Wie3_5:
	.string "A Mudbray, right behind a sled.\n"
	.string "Once it pushes, that sled will not\l"
	.string "stop on its own.$"

Sneeuwbergen_Gym_Text_Wie3_5Na:
	.string "The Mudbray is done. It did not\n"
	.string "check where the sled went.$"

Sneeuwbergen_Gym_Text_Wie3_6:
	.string "A woman, frozen mid-step. She was\n"
	.string "walking away from the water.$"

Sneeuwbergen_Gym_Text_Wie3_6Zin:
	.string "...and nobody ever makes it\n"
	.string "across! Oh. You did.$"

Sneeuwbergen_Gym_Text_Wie3_6Na:
	.string "Go on through. It only gets\n"
	.string "colder.$"

Sneeuwbergen_Gym_Text_LeocadiaDefeat:
	.string "That was over fast. And I just got\n"
	.string "moving again.$"

Sneeuwbergen_Gym_Text_Schenk:
	.string "Pour the hot water over the ice?$"

Sneeuwbergen_Gym_Text_AlGehad:
	.string "...wait. I already lost to you,\n"
	.string "didn't I?$"

Sneeuwbergen_Gym_Text_Eerst:
	.string "Hold on. You are a Trainer! Then\n"
	.string "that comes first.$"

Sneeuwbergen_Gym_Text_InDeWeg:
	.string "You are standing right in the way.\n"
	.string "Better pour it from another side.$"

Sneeuwbergen_Gym_Text_Slee:
	.string "A crate of firewood on a sled. It\n"
	.string "is too heavy for you.$"

Sneeuwbergen_Gym_Text_Hendel:
	.string "A lever, cold as ice. Your fingers\n"
	.string "would stick to it. The people here\l"
	.string "wear gloves.$"

Sneeuwbergen_Gym_Text_Balk:
	.string "A beam in the floor. It goes up or\n"
	.string "down with the lever that has the\l"
	.string "same sign.$"

Sneeuwbergen_Gym_Text_KachelHeb:
	.string "You already have a kettle. One is\n"
	.string "enough for one block of ice.$"

Sneeuwbergen_Gym_Text_KachelKlaar:
	.string "The stove is humming. Everyone\n"
	.string "here is where they want to be.\l"
	.string "Best leave it that way.$"

Sneeuwbergen_Gym_Text_KachelTerug:
	.string "You could open the window and let\n"
	.string "the cold in. Everyone would be\l"
	.string "frozen again, right where they\l"
	.string "were.\p"
	.string "Do it?$"

Sneeuwbergen_Gym_Text_Vast:
	.string "A chairlift. It only goes to rooms\n"
	.string "you have already walked to. House\l"
	.string "rules.$"

Sneeuwbergen_Gym_Text_Npc1:
	.string "Hey there! Everyone in this Gym\n"
	.string "froze in the middle of something.\p"
	.string "Take a kettle from the stove and\n"
	.string "pour it over a block of ice. One\l"
	.string "kettle, one block.\p"
	.string "Once they thaw, they do exactly\n"
	.string "what they were about to do. They\l"
	.string "won't ask if it suits you.\p"
	.string "So look which way they are facing\n"
	.string "first. Some of them are more\l"
	.string "useful frozen.$"

Sneeuwbergen_Gym_Text_Podium:
	.string "Reserved for the Gym Leader.\n"
	.string "Someone has left a pair of mittens\l"
	.string "on it.$"

