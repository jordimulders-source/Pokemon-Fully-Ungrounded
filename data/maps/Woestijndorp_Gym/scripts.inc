@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Woestijndorp_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Woestijndorp_Gym_OnLoad
	map_script MAP_SCRIPT_ON_RESUME, Woestijndorp_Gym_OnResume
	.byte 0

Woestijndorp_Gym_OnLoad:
	special LontLaden
	end

Woestijndorp_Gym_OnResume:
	special LontHervat
	end

Woestijndorp_Gym_EventScript_Vat::
	lockall
	special LontVat
	playse SE_M_SAND_TOMB
	goto_if_eq VAR_RESULT, 2, Woestijndorp_Gym_EventScript_VatKlaar
	goto_if_ne VAR_RESULT, 3, Woestijndorp_Gym_EventScript_Niet
	msgbox Woestijndorp_Gym_Text_Vat, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_VatKlaar::
	msgbox Woestijndorp_Gym_Text_VatKlaar, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Niet::
	releaseall
	end

Woestijndorp_Gym_EventScript_Kwijt::
	lockall
	playse SE_M_SAND_ATTACK
	msgbox Woestijndorp_Gym_Text_Kwijt, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Mond::
	lockall
	special LontAansteken
	goto_if_eq VAR_RESULT, FALSE, Woestijndorp_Gym_EventScript_MondLeeg
	waitstate
	releaseall
	end

Woestijndorp_Gym_EventScript_MondLeeg::
	msgbox Woestijndorp_Gym_Text_Mond, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Emmer::
	lockall
	special LontIetsVerbrand
	goto_if_eq VAR_RESULT, FALSE, Woestijndorp_Gym_EventScript_EmmerNiets
	msgbox Woestijndorp_Gym_Text_Emmer, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Woestijndorp_Gym_EventScript_Niet
	playse SE_M_BUBBLE_BEAM
	special LontZaalTerug
	delay 20
	releaseall
	end

Woestijndorp_Gym_EventScript_EmmerNiets::
	msgbox Woestijndorp_Gym_Text_EmmerNiets, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_LiftIn::
	lockall
	goto_if_unset FLAG_LONT_KLAAR, Woestijndorp_Gym_EventScript_Vast
	playse SE_ELEVATOR
	warp MAP_WOESTIJNDORP_GYM, 14, 9
	waitstate
	releaseall
	end

Woestijndorp_Gym_EventScript_Vast::
	msgbox Woestijndorp_Gym_Text_Vast, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_LiftUit::
	lockall
	setflag FLAG_LONT_KLAAR
	playse SE_ELEVATOR
	warp MAP_WOESTIJNDORP_GYM, 12, 47
	waitstate
	releaseall
	end

Woestijndorp_Gym_EventScript_Npc1::
	msgbox Woestijndorp_Gym_Text_Npc1, MSGBOX_NPC
	end

Woestijndorp_Gym_EventScript_Npc2::
	msgbox Woestijndorp_Gym_Text_Npc2, MSGBOX_NPC
	end

Woestijndorp_Gym_EventScript_Npc3::
	msgbox Woestijndorp_Gym_Text_Npc3, MSGBOX_NPC
	end

Woestijndorp_Gym_EventScript_Npc4::
	lockall
	msgbox Woestijndorp_Gym_Text_Npc4, MSGBOX_DEFAULT
	releaseall
	end

Woestijndorp_Gym_EventScript_Podium::
	msgbox Woestijndorp_Gym_Text_Podium, MSGBOX_SIGN
	end

Woestijndorp_Gym_Text_Vat:
	.string "You pick up a bag of black powder.\n"
	.string "There is a hole in it.\p"
	.string "That seems to be the idea.$"

Woestijndorp_Gym_Text_VatKlaar:
	.string "The bowls are burning nicely.\n"
	.string "Better leave the powder alone.$"

Woestijndorp_Gym_Text_Kwijt:
	.string "You leave the leaky bag behind and\n"
	.string "sweep up after yourself.$"

Woestijndorp_Gym_Text_Mond:
	.string "The kiln is roaring. All it needs\n"
	.string "is a trail of powder that ends\l"
	.string "right here.$"

Woestijndorp_Gym_Text_Emmer:
	.string "A bucket of water and a coil of\n"
	.string "new rope.\p"
	.string "Put everything in this room back\n"
	.string "the way it was?$"

Woestijndorp_Gym_Text_EmmerNiets:
	.string "A bucket of water. For\n"
	.string "emergencies, and for tea.$"

Woestijndorp_Gym_Text_Vast:
	.string "A lift for finished pots. It is\n"
	.string "parked at the top, and nobody up\l"
	.string "there is sending it down.$"

Woestijndorp_Gym_Text_Npc1:
	.string "Welcome to the kiln Gym! See the\n"
	.string "barrel next to the fire? Yes, it\l"
	.string "is powder. Yes, next to the fire.\p"
	.string "Grab a bag, walk a lap and come\n"
	.string "back to the kiln. Whatever sits\l"
	.string "right beside your trail will burn.\p"
	.string "All the bowls in a room have to\n"
	.string "burn in one go, or they fizzle\l"
	.string "out.$"

Woestijndorp_Gym_Text_Npc2:
	.string "Do not cross your own trail! The\n"
	.string "flame is lazy. It takes the\l"
	.string "shortcut and skips the whole loop.\p"
	.string "I have relit this place eleven\n"
	.string "times. Ask me how I know.$"

Woestijndorp_Gym_Text_Npc3:
	.string "Each rope holds something. The\n"
	.string "sign on the post tells you what.\p"
	.string "Some ropes hold up a bridge. Some\n"
	.string "hold down a gate. I would look\l"
	.string "before I burn.$"

Woestijndorp_Gym_Text_Npc4:
	.string "Zzz... I sleep with my eyes open.\n"
	.string "It is a gift. Mind the bowls...\l"
	.string "Zzz...$"

Woestijndorp_Gym_Text_Podium:
	.string "Reserved for the Gym Leader. The\n"
	.string "seat is still warm. So is\l"
	.string "everything else in here.$"

