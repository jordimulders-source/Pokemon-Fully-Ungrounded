@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Havenstad_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, Havenstad_Gym_OnTransition
	map_script MAP_SCRIPT_ON_LOAD, Havenstad_Gym_OnLoad
	map_script MAP_SCRIPT_ON_RESUME, Havenstad_Gym_OnResume
	.byte 0

Havenstad_Gym_OnTransition:
	special Veel_Overgang
	end

Havenstad_Gym_OnLoad:
	special Veel_Laden
	end

Havenstad_Gym_OnResume:
	special Veel_Hervat
	end

Havenstad_Gym_EventScript_Nazario::
	lockall
	faceplayer
	goto_if_defeated TRAINER_SIELO_NAZARIO, Havenstad_Gym_EventScript_NazarioNa
	msgbox Havenstad_Gym_Text_NazarioIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_NAZARIO, Havenstad_Gym_Text_NazarioDefeat
	goto Havenstad_Gym_EventScript_NazarioKlaar

Havenstad_Gym_EventScript_NazarioKlaar::
	msgbox Havenstad_Gym_Text_NazarioWeg, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_NazarioNa::
	special Veel_Kan
	goto_if_eq VAR_RESULT, 1, Havenstad_Gym_EventScript_NazarioKlaar
	goto_if_eq VAR_RESULT, 2, Havenstad_Gym_EventScript_NazarioVol
	goto_if_eq VAR_0x8005, FALSE, Havenstad_Gym_EventScript_NazarioWeer
	msgbox Havenstad_Gym_Text_NazarioErin, MSGBOX_DEFAULT
	closemessage
	special Veel_Slik
	waitstate
	delay 10
	msgbox Havenstad_Gym_Text_NazarioBuik, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_NazarioWeer::
	special Veel_Slik
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_NazarioVol::
	msgbox Havenstad_Gym_Text_NazarioVol, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_Epifanio::
	lockall
	faceplayer
	goto_if_defeated TRAINER_SIELO_EPIFANIO, Havenstad_Gym_EventScript_EpifanioNa
	msgbox Havenstad_Gym_Text_EpifanioIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_EPIFANIO, Havenstad_Gym_Text_EpifanioDefeat
	goto Havenstad_Gym_EventScript_EpifanioKlaar

Havenstad_Gym_EventScript_EpifanioKlaar::
	msgbox Havenstad_Gym_Text_EpifanioWeg, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_EpifanioNa::
	special Veel_Kan
	goto_if_eq VAR_RESULT, 1, Havenstad_Gym_EventScript_EpifanioKlaar
	goto_if_eq VAR_RESULT, 2, Havenstad_Gym_EventScript_EpifanioVol
	goto_if_eq VAR_0x8005, FALSE, Havenstad_Gym_EventScript_EpifanioWeer
	msgbox Havenstad_Gym_Text_EpifanioErin, MSGBOX_DEFAULT
	closemessage
	special Veel_Slik
	waitstate
	delay 10
	msgbox Havenstad_Gym_Text_EpifanioBuik, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_EpifanioWeer::
	special Veel_Slik
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_EpifanioVol::
	msgbox Havenstad_Gym_Text_EpifanioVol, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_Candela::
	lockall
	faceplayer
	goto_if_defeated TRAINER_SIELO_CANDELA, Havenstad_Gym_EventScript_CandelaNa
	msgbox Havenstad_Gym_Text_CandelaIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_CANDELA, Havenstad_Gym_Text_CandelaDefeat
	goto Havenstad_Gym_EventScript_CandelaKlaar

Havenstad_Gym_EventScript_CandelaKlaar::
	msgbox Havenstad_Gym_Text_CandelaWeg, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_CandelaNa::
	special Veel_Kan
	goto_if_eq VAR_RESULT, 1, Havenstad_Gym_EventScript_CandelaKlaar
	goto_if_eq VAR_RESULT, 2, Havenstad_Gym_EventScript_CandelaVol
	goto_if_eq VAR_0x8005, FALSE, Havenstad_Gym_EventScript_CandelaWeer
	msgbox Havenstad_Gym_Text_CandelaErin, MSGBOX_DEFAULT
	closemessage
	special Veel_Slik
	waitstate
	delay 10
	msgbox Havenstad_Gym_Text_CandelaBuik, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_CandelaWeer::
	special Veel_Slik
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_CandelaVol::
	msgbox Havenstad_Gym_Text_CandelaVol, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_Fulgencio::
	lockall
	faceplayer
	goto_if_defeated TRAINER_SIELO_FULGENCIO, Havenstad_Gym_EventScript_FulgencioNa
	msgbox Havenstad_Gym_Text_FulgencioIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_SIELO_FULGENCIO, Havenstad_Gym_Text_FulgencioDefeat
	goto Havenstad_Gym_EventScript_FulgencioKlaar

Havenstad_Gym_EventScript_FulgencioKlaar::
	msgbox Havenstad_Gym_Text_FulgencioWeg, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_FulgencioNa::
	special Veel_Kan
	goto_if_eq VAR_RESULT, 1, Havenstad_Gym_EventScript_FulgencioKlaar
	goto_if_eq VAR_RESULT, 2, Havenstad_Gym_EventScript_FulgencioVol
	goto_if_eq VAR_0x8005, FALSE, Havenstad_Gym_EventScript_FulgencioWeer
	msgbox Havenstad_Gym_Text_FulgencioErin, MSGBOX_DEFAULT
	closemessage
	special Veel_Slik
	waitstate
	delay 10
	msgbox Havenstad_Gym_Text_FulgencioBuik, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_FulgencioWeer::
	special Veel_Slik
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_FulgencioVol::
	msgbox Havenstad_Gym_Text_FulgencioVol, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_Vat::
	lockall
	special Veel_Kan
	goto_if_eq VAR_RESULT, 1, Havenstad_Gym_EventScript_VatWeg
	goto_if_eq VAR_RESULT, 2, Havenstad_Gym_EventScript_Vol
	special Veel_Slik
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_VatWeg::
	msgbox Havenstad_Gym_Text_VatWeg, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_Vol::
	playmoncry SPECIES_GULPIN, CRY_MODE_NORMAL
	msgbox Havenstad_Gym_Text_Vol, MSGBOX_DEFAULT
	waitmoncry
	releaseall
	end

Havenstad_Gym_EventScript_Gulpin::
	lockall
	special Veel_Gulpin
	goto_if_eq VAR_RESULT, 2, Havenstad_Gym_EventScript_GulpinGat
	goto_if_eq VAR_0x8005, 0, Havenstad_Gym_EventScript_Wissel
	copyvar VAR_0x8006, VAR_RESULT
	call_if_eq VAR_RESULT, 0, Havenstad_Gym_EventScript_KeuzeWacht
	call_if_eq VAR_0x8006, 1, Havenstad_Gym_EventScript_KeuzeMee
	goto_if_eq VAR_RESULT, 0, Havenstad_Gym_EventScript_Spuug
	goto_if_eq VAR_RESULT, 1, Havenstad_Gym_EventScript_Wissel
	releaseall
	end

Havenstad_Gym_EventScript_KeuzeWacht::
	dynmultichoice 0, 0, FALSE, 2, 0, DYN_MULTICHOICE_CB_NONE, Havenstad_Gym_Text_KeuzeSpuug, Havenstad_Gym_Text_KeuzeWacht
	return

Havenstad_Gym_EventScript_KeuzeMee::
	dynmultichoice 0, 0, FALSE, 2, 0, DYN_MULTICHOICE_CB_NONE, Havenstad_Gym_Text_KeuzeSpuug, Havenstad_Gym_Text_KeuzeMee
	return

Havenstad_Gym_EventScript_Spuug::
	special Veel_Spuug
	goto_if_eq VAR_RESULT, FALSE, Havenstad_Gym_EventScript_GeenPlek
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_GeenPlek::
	msgbox Havenstad_Gym_Text_GeenPlek, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_Wissel::
	special Veel_Wissel
	special Veel_Gulpin
	playmoncry SPECIES_GULPIN, CRY_MODE_NORMAL
	goto_if_eq VAR_RESULT, 1, Havenstad_Gym_EventScript_Wacht
	msgbox Havenstad_Gym_Text_Mee, MSGBOX_DEFAULT
	waitmoncry
	releaseall
	end

Havenstad_Gym_EventScript_Wacht::
	msgbox Havenstad_Gym_Text_Wacht, MSGBOX_DEFAULT
	waitmoncry
	releaseall
	end

Havenstad_Gym_EventScript_GulpinGat::
	msgbox Havenstad_Gym_Text_GulpinGat, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_Kier::
	lockall
	special Veel_Kier
	goto_if_eq VAR_RESULT, 1, Havenstad_Gym_EventScript_KierWeg
	goto_if_eq VAR_RESULT, 2, Havenstad_Gym_EventScript_KierDik
	goto_if_eq VAR_RESULT, 3, Havenstad_Gym_EventScript_KierVol
	goto_if_eq VAR_RESULT, 4, Havenstad_Gym_EventScript_GeenPlek
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_KierWeg::
	msgbox Havenstad_Gym_Text_KierWeg, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_KierDik::
	msgbox Havenstad_Gym_Text_KierDik, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_KierVol::
	msgbox Havenstad_Gym_Text_KierVol, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_Gat::
	lockall
	special Veel_Gat
	goto_if_eq VAR_RESULT, 1, Havenstad_Gym_EventScript_GatWeg
	goto_if_eq VAR_RESULT, 2, Havenstad_Gym_EventScript_GatDun
	goto_if_eq VAR_RESULT, 3, Havenstad_Gym_EventScript_GulpinGat
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_GatWeg::
	msgbox Havenstad_Gym_Text_GatWeg, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_GatDun::
	msgbox Havenstad_Gym_Text_GatDun, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_Poort::
	lockall
	msgbox Havenstad_Gym_Text_Poort, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_LiftIn::
	lockall
	goto_if_set FLAG_VEELVRAAT_ZAAL3, Havenstad_Gym_EventScript_LiftNaar4
	goto_if_set FLAG_VEELVRAAT_ZAAL2, Havenstad_Gym_EventScript_LiftNaar3
	goto_if_set FLAG_VEELVRAAT_ZAAL1, Havenstad_Gym_EventScript_LiftNaar2
	msgbox Havenstad_Gym_Text_Vast, MSGBOX_DEFAULT
	releaseall
	end

Havenstad_Gym_EventScript_LiftNaar2::
	playse SE_ELEVATOR
	warp MAP_HAVENSTAD_GYM, 7, 34
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_LiftNaar3::
	playse SE_ELEVATOR
	warp MAP_HAVENSTAD_GYM, 7, 22
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_LiftNaar4::
	playse SE_ELEVATOR
	warp MAP_HAVENSTAD_GYM, 11, 3
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_LiftUit::
	lockall
	playse SE_ELEVATOR
	warp MAP_HAVENSTAD_GYM, 9, 50
	waitstate
	releaseall
	end

Havenstad_Gym_EventScript_Npc1::
	msgbox Havenstad_Gym_Text_Npc1, MSGBOX_NPC
	end

Havenstad_Gym_Text_NazarioDefeat:
	.string "All right. That scared me a\n"
	.string "little.$"

Havenstad_Gym_Text_NazarioIntro:
	.string "I work the docks. Heavy lifting,\n"
	.string "rough seas, bad coffee.\p"
	.string "A Gym does not scare me.$"

Havenstad_Gym_Text_NazarioErin:
	.string "You need something heavy? Say no\n"
	.string "more.$"

Havenstad_Gym_Text_NazarioBuik:
	.string "It is roomier than my cabin.$"

Havenstad_Gym_Text_NazarioWeg:
	.string "I am good for eighty kilos. You\n"
	.string "just need someone to carry me.$"

Havenstad_Gym_Text_NazarioVol:
	.string "It has no room left? I can wait. I\n"
	.string "am paid by the hour.$"

Havenstad_Gym_Text_EpifanioDefeat:
	.string "The wall is fine. I am not.$"

Havenstad_Gym_Text_EpifanioIntro:
	.string "I am holding up this wall. If I\n"
	.string "leave, someone has to do it for\l"
	.string "me.\p"
	.string "Can you hold up a wall?$"

Havenstad_Gym_Text_EpifanioErin:
	.string "Inside? Is it dry in there?$"

Havenstad_Gym_Text_EpifanioBuik:
	.string "It is not dry in here.$"

Havenstad_Gym_Text_EpifanioWeg:
	.string "I would move, but I would only go\n"
	.string "and lean on something else.$"

Havenstad_Gym_Text_EpifanioVol:
	.string "Full? Then I will keep holding\n"
	.string "this wall.$"

Havenstad_Gym_Text_CandelaDefeat:
	.string "I am still waiting for that sorry.$"

Havenstad_Gym_Text_CandelaIntro:
	.string "I came here for a mud bath. They\n"
	.string "sent me to the wrong building.\p"
	.string "Nobody has said sorry yet.$"

Havenstad_Gym_Text_CandelaErin:
	.string "Fine. This is the closest thing to\n"
	.string "a mud bath today.$"

Havenstad_Gym_Text_CandelaBuik:
	.string "My skin has never been this soft!$"

Havenstad_Gym_Text_CandelaWeg:
	.string "No Gulpin, no treatment. I have an\n"
	.string "appointment.$"

Havenstad_Gym_Text_CandelaVol:
	.string "Fully booked? Typical.$"

Havenstad_Gym_Text_FulgencioDefeat:
	.string "Now I am finished. The theory is\n"
	.string "not.$"

Havenstad_Gym_Text_FulgencioIntro:
	.string "I have a theory about how much\n"
	.string "fits in one Gulpin.\p"
	.string "It is not finished. Neither am I.$"

Havenstad_Gym_Text_FulgencioErin:
	.string "At last! Field work!$"

Havenstad_Gym_Text_FulgencioBuik:
	.string "Two. The answer is two!$"

Havenstad_Gym_Text_FulgencioWeg:
	.string "I need a Gulpin for this. It is\n"
	.string "all in the theory.$"

Havenstad_Gym_Text_FulgencioVol:
	.string "See? Two. Please write that down.$"

Havenstad_Gym_Text_VatWeg:
	.string "An empty barrel. It is far too\n"
	.string "heavy for you, but Gulpin would\l"
	.string "not mind.$"

Havenstad_Gym_Text_Vol:
	.string "Gulpin is full. It has two things\n"
	.string "inside, and it is very happy about\l"
	.string "both.$"

Havenstad_Gym_Text_KeuzeSpuug:
	.string "Spit it out$"

Havenstad_Gym_Text_KeuzeWacht:
	.string "Wait here$"

Havenstad_Gym_Text_KeuzeMee:
	.string "Come along$"

Havenstad_Gym_Text_GeenPlek:
	.string "There is no room behind Gulpin. It\n"
	.string "holds it in.$"

Havenstad_Gym_Text_Mee:
	.string "Gulpin is coming along!$"

Havenstad_Gym_Text_Wacht:
	.string "Gulpin sits down and waits.$"

Havenstad_Gym_Text_GulpinGat:
	.string "Gulpin fits the hole exactly. It\n"
	.string "looks proud. You can walk over it.$"

Havenstad_Gym_Text_KierWeg:
	.string "A crack in the wall. You will\n"
	.string "never fit through there. Something\l"
	.string "soft might.$"

Havenstad_Gym_Text_KierDik:
	.string "Gulpin pushes its face into the\n"
	.string "crack. It is too fat right now. It\l"
	.string "has something inside.$"

Havenstad_Gym_Text_KierVol:
	.string "Something is standing right behind\n"
	.string "the crack. Gulpin cannot get\l"
	.string "through.$"

Havenstad_Gym_Text_GatWeg:
	.string "A hole in the floor. It is too\n"
	.string "wide to step over.$"

Havenstad_Gym_Text_GatDun:
	.string "Gulpin looks at the hole. It would\n"
	.string "fall right through. It needs to be\l"
	.string "a lot rounder.$"

Havenstad_Gym_Text_Poort:
	.string "A steel gate. It opens when the\n"
	.string "plate with the same sign goes\l"
	.string "down. You are too light for that.$"

Havenstad_Gym_Text_Vast:
	.string "A freight lift. It only goes to\n"
	.string "rooms you have already walked to.\l"
	.string "House rules.$"

Havenstad_Gym_Text_Npc1:
	.string "Hey there! This place used to be a\n"
	.string "distillery. The Gulpin stayed.\l"
	.string "There is one in every room, and it\l"
	.string "will follow you.\p"
	.string "It swallows barrels whole.\n"
	.string "Trainers too, once you have beaten\l"
	.string "them. Nobody gets hurt. Everybody\l"
	.string "gets sticky.\p"
	.string "Empty, it fits through a crack.\n"
	.string "With something inside, it is\l"
	.string "heavy. With two things inside, it\l"
	.string "is as round as the holes in our\l"
	.string "floor.\p"
	.string "Talk to it if you want something\n"
	.string "back.$"

Havenstad_Gym_EventScript_Leader::
	msgbox Havenstad_Gym_Text_Leader, MSGBOX_NPC
	end

Havenstad_Gym_Text_Leader:
	.string "I am Siouxsie, the Gym Leader of\n"
	.string "Malos Aires.$"

