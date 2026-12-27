@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Zoutvlakte_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Zoutvlakte_Gym_OnLoad
	.byte 0

Zoutvlakte_Gym_OnLoad:
	call_if_set FLAG_ZANDLOPER_STOP1, Zoutvlakte_Gym_Zand0_2
	call_if_set FLAG_ZANDLOPER_STOP2, Zoutvlakte_Gym_Zand1_2
	call_if_set FLAG_ZANDLOPER_STOP3, Zoutvlakte_Gym_Zand2_2
	call_if_set FLAG_ZANDLOPER_STOP4, Zoutvlakte_Gym_Zand3_2
	call_if_set FLAG_ZANDLOPER_STOP5, Zoutvlakte_Gym_Zand4_2
	call_if_set FLAG_ZANDLOPER_STOP6, Zoutvlakte_Gym_Zand5_2
	end

Zoutvlakte_Gym_Zand0B_1:
	setmetatile 7, 34, 104, TRUE
	setmetatile 7, 35, 450, TRUE
	setmetatile 4, 42, 435, TRUE
	setmetatile 5, 42, 436, TRUE
	setmetatile 4, 43, 448, TRUE
	setmetatile 5, 43, 449, TRUE
	return

Zoutvlakte_Gym_Zand0O_1:
	setmetatile 27, 42, 437, TRUE
	setmetatile 28, 42, 438, TRUE
	setmetatile 27, 43, 448, TRUE
	setmetatile 28, 43, 449, TRUE
	return

Zoutvlakte_Gym_Zand0B_2:
	setmetatile 7, 34, 104, TRUE
	setmetatile 7, 35, 450, TRUE
	setmetatile 4, 42, 453, TRUE
	setmetatile 5, 42, 454, TRUE
	setmetatile 4, 43, 246, TRUE
	setmetatile 5, 43, 247, TRUE
	return

Zoutvlakte_Gym_Zand0O_2:
	setmetatile 27, 42, 184, FALSE
	setmetatile 28, 42, 185, FALSE
	setmetatile 27, 43, 314, FALSE
	setmetatile 28, 43, 315, FALSE
	return

Zoutvlakte_Gym_Zand0_2:
	call Zoutvlakte_Gym_Zand0B_2
	call Zoutvlakte_Gym_Zand0O_2
	return

Zoutvlakte_Gym_Movement_Kijk0:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Zoutvlakte_Gym_Movement_Terug0:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Zoutvlakte_Gym_EventScript_Stop0::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP1, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk0
	waitmovement 0
	call Zoutvlakte_Gym_Zand0B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand0B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand0O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand0O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug0
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP1
	releaseall
	end

Zoutvlakte_Gym_Zand1B_1:
	setmetatile 13, 23, 104, TRUE
	setmetatile 13, 24, 450, TRUE
	setmetatile 4, 26, 435, TRUE
	setmetatile 5, 26, 436, TRUE
	setmetatile 4, 27, 448, TRUE
	setmetatile 5, 27, 449, TRUE
	return

Zoutvlakte_Gym_Zand1O_1:
	setmetatile 27, 26, 437, TRUE
	setmetatile 28, 26, 438, TRUE
	setmetatile 27, 27, 448, TRUE
	setmetatile 28, 27, 449, TRUE
	return

Zoutvlakte_Gym_Zand1B_2:
	setmetatile 13, 23, 104, TRUE
	setmetatile 13, 24, 450, TRUE
	setmetatile 4, 26, 453, TRUE
	setmetatile 5, 26, 454, TRUE
	setmetatile 4, 27, 246, TRUE
	setmetatile 5, 27, 247, TRUE
	return

Zoutvlakte_Gym_Zand1O_2:
	setmetatile 27, 26, 184, FALSE
	setmetatile 28, 26, 185, FALSE
	setmetatile 27, 27, 314, FALSE
	setmetatile 28, 27, 315, FALSE
	return

Zoutvlakte_Gym_Zand1_2:
	call Zoutvlakte_Gym_Zand1B_2
	call Zoutvlakte_Gym_Zand1O_2
	return

Zoutvlakte_Gym_Movement_Kijk1:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	step_end

Zoutvlakte_Gym_Movement_Terug1:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	step_end

Zoutvlakte_Gym_EventScript_Stop1::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP2, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk1
	waitmovement 0
	call Zoutvlakte_Gym_Zand1B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand1B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand1O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand1O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug1
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP2
	releaseall
	end

Zoutvlakte_Gym_Zand2B_1:
	setmetatile 11, 23, 104, TRUE
	setmetatile 11, 24, 434, TRUE
	setmetatile 6, 28, 442, TRUE
	setmetatile 7, 28, 443, TRUE
	setmetatile 6, 29, 451, TRUE
	setmetatile 7, 29, 452, TRUE
	return

Zoutvlakte_Gym_Zand2O_1:
	setmetatile 29, 28, 442, TRUE
	setmetatile 30, 28, 443, TRUE
	setmetatile 29, 29, 451, TRUE
	setmetatile 30, 29, 452, TRUE
	return

Zoutvlakte_Gym_Zand2B_2:
	setmetatile 11, 23, 104, TRUE
	setmetatile 11, 24, 434, TRUE
	setmetatile 6, 28, 184, FALSE
	setmetatile 7, 28, 185, FALSE
	setmetatile 6, 29, 203, FALSE
	setmetatile 7, 29, 204, FALSE
	return

Zoutvlakte_Gym_Zand2O_2:
	setmetatile 29, 28, 230, TRUE
	setmetatile 30, 28, 231, TRUE
	setmetatile 29, 29, 330, TRUE
	setmetatile 30, 29, 331, TRUE
	return

Zoutvlakte_Gym_Zand2_2:
	call Zoutvlakte_Gym_Zand2B_2
	call Zoutvlakte_Gym_Zand2O_2
	return

Zoutvlakte_Gym_Movement_Kijk2:
	walk_faster_left
	walk_faster_down
	step_end

Zoutvlakte_Gym_Movement_Terug2:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_right
	walk_faster_up
	step_end

Zoutvlakte_Gym_EventScript_Stop2::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP3, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk2
	waitmovement 0
	call Zoutvlakte_Gym_Zand2B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand2B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand2O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand2O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug2
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP3
	releaseall
	end

Zoutvlakte_Gym_Zand3B_1:
	setmetatile 13, 12, 104, TRUE
	setmetatile 13, 13, 434, TRUE
	setmetatile 1, 17, 435, TRUE
	setmetatile 2, 17, 436, TRUE
	setmetatile 1, 18, 439, TRUE
	setmetatile 2, 18, 440, TRUE
	return

Zoutvlakte_Gym_Zand3O_1:
	setmetatile 24, 17, 437, TRUE
	setmetatile 25, 17, 438, TRUE
	setmetatile 24, 18, 439, TRUE
	setmetatile 25, 18, 440, TRUE
	return

Zoutvlakte_Gym_Zand3B_2:
	setmetatile 13, 12, 104, TRUE
	setmetatile 13, 13, 434, TRUE
	setmetatile 1, 17, 453, TRUE
	setmetatile 2, 17, 454, TRUE
	setmetatile 1, 18, 212, TRUE
	setmetatile 2, 18, 213, TRUE
	return

Zoutvlakte_Gym_Zand3O_2:
	setmetatile 24, 17, 184, FALSE
	setmetatile 25, 17, 185, FALSE
	setmetatile 24, 18, 203, FALSE
	setmetatile 25, 18, 204, FALSE
	return

Zoutvlakte_Gym_Zand3_2:
	call Zoutvlakte_Gym_Zand3B_2
	call Zoutvlakte_Gym_Zand3O_2
	return

Zoutvlakte_Gym_Movement_Kijk3:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_down
	step_end

Zoutvlakte_Gym_Movement_Terug3:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_up
	step_end

Zoutvlakte_Gym_EventScript_Stop3::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP4, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk3
	waitmovement 0
	call Zoutvlakte_Gym_Zand3B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand3B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand3O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand3O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug3
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP4
	releaseall
	end

Zoutvlakte_Gym_Zand4B_1:
	setmetatile 11, 12, 104, TRUE
	setmetatile 11, 13, 433, TRUE
	setmetatile 4, 20, 435, TRUE
	setmetatile 5, 20, 436, TRUE
	setmetatile 4, 21, 444, TRUE
	setmetatile 5, 21, 445, TRUE
	return

Zoutvlakte_Gym_Zand4O_1:
	setmetatile 27, 20, 437, TRUE
	setmetatile 28, 20, 438, TRUE
	setmetatile 27, 21, 444, TRUE
	setmetatile 28, 21, 445, TRUE
	return

Zoutvlakte_Gym_Zand4B_2:
	setmetatile 11, 12, 104, TRUE
	setmetatile 11, 13, 433, TRUE
	setmetatile 4, 20, 453, TRUE
	setmetatile 5, 20, 454, TRUE
	setmetatile 4, 21, 244, TRUE
	setmetatile 5, 21, 245, TRUE
	return

Zoutvlakte_Gym_Zand4O_2:
	setmetatile 27, 20, 184, FALSE
	setmetatile 28, 20, 185, FALSE
	setmetatile 27, 21, 237, FALSE
	setmetatile 28, 21, 238, FALSE
	return

Zoutvlakte_Gym_Zand4_2:
	call Zoutvlakte_Gym_Zand4B_2
	call Zoutvlakte_Gym_Zand4O_2
	return

Zoutvlakte_Gym_Movement_Kijk4:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Zoutvlakte_Gym_Movement_Terug4:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Zoutvlakte_Gym_EventScript_Stop4::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP5, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk4
	waitmovement 0
	call Zoutvlakte_Gym_Zand4B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand4B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand4O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand4O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug4
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP5
	releaseall
	end

Zoutvlakte_Gym_Zand5B_1:
	setmetatile 13, 17, 186, TRUE
	setmetatile 13, 18, 441, TRUE
	setmetatile 9, 20, 442, TRUE
	setmetatile 10, 20, 443, TRUE
	setmetatile 9, 21, 446, TRUE
	setmetatile 10, 21, 447, TRUE
	return

Zoutvlakte_Gym_Zand5O_1:
	setmetatile 32, 20, 437, TRUE
	setmetatile 33, 20, 438, TRUE
	setmetatile 32, 21, 448, TRUE
	setmetatile 33, 21, 449, TRUE
	return

Zoutvlakte_Gym_Zand5B_2:
	setmetatile 13, 17, 186, TRUE
	setmetatile 13, 18, 441, TRUE
	setmetatile 9, 20, 184, FALSE
	setmetatile 10, 20, 185, FALSE
	setmetatile 9, 21, 314, FALSE
	setmetatile 10, 21, 315, FALSE
	return

Zoutvlakte_Gym_Zand5O_2:
	setmetatile 32, 20, 184, FALSE
	setmetatile 33, 20, 185, FALSE
	setmetatile 32, 21, 314, FALSE
	setmetatile 33, 21, 315, FALSE
	return

Zoutvlakte_Gym_Zand5_2:
	call Zoutvlakte_Gym_Zand5B_2
	call Zoutvlakte_Gym_Zand5O_2
	return

Zoutvlakte_Gym_Movement_Kijk5:
	step_end

Zoutvlakte_Gym_Movement_Terug5:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	step_end

Zoutvlakte_Gym_EventScript_Stop5::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP6, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk5
	waitmovement 0
	call Zoutvlakte_Gym_Zand5B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand5B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand5O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand5O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug5
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP6
	releaseall
	end

Zoutvlakte_Gym_Movement_Heen:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	step_end

Zoutvlakte_Gym_EventScript_Leeg::
	msgbox Zoutvlakte_Gym_Text_Leeg, MSGBOX_DEFAULT
	releaseall
	end

Zoutvlakte_Gym_EventScript_Lift1::
	lockall
	msgbox Zoutvlakte_Gym_Text_Lift, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Zoutvlakte_Gym_EventScript_Niet
	playse SE_ELEVATOR
	clearflag FLAG_ZANDLOPER_STOP2
	clearflag FLAG_ZANDLOPER_STOP3
	warp MAP_ZOUTVLAKTE_GYM, 35, 32
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_Lift2::
	lockall
	msgbox Zoutvlakte_Gym_Text_Lift, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Zoutvlakte_Gym_EventScript_Niet
	playse SE_ELEVATOR
	clearflag FLAG_ZANDLOPER_STOP4
	clearflag FLAG_ZANDLOPER_STOP5
	clearflag FLAG_ZANDLOPER_STOP6
	warp MAP_ZOUTVLAKTE_GYM, 2, 21
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_Niet::
	releaseall
	end

Zoutvlakte_Gym_EventScript_LiftIn::
	lockall
	goto_if_unset FLAG_ZANDLOPER_KLAAR, Zoutvlakte_Gym_EventScript_Vast
	playse SE_ELEVATOR
	warp MAP_ZOUTVLAKTE_GYM, 35, 9
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_Vast::
	msgbox Zoutvlakte_Gym_Text_Vast, MSGBOX_DEFAULT
	releaseall
	end

Zoutvlakte_Gym_EventScript_LiftUit::
	lockall
	setflag FLAG_ZANDLOPER_KLAAR
	playse SE_ELEVATOR
	warp MAP_ZOUTVLAKTE_GYM, 2, 41
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_Npc1::
	msgbox Zoutvlakte_Gym_Text_Npc1, MSGBOX_NPC
	end

Zoutvlakte_Gym_EventScript_Npc2::
	msgbox Zoutvlakte_Gym_Text_Npc2, MSGBOX_NPC
	end

Zoutvlakte_Gym_EventScript_Podium::
	msgbox Zoutvlakte_Gym_Text_Podium, MSGBOX_SIGN
	end

Zoutvlakte_Gym_Text_Leeg:
	.string "The plug is out. All of the sand\n"
	.string "went down.$"

Zoutvlakte_Gym_Text_Lift:
	.string "A sand lift. It carries all of the\n"
	.string "sand in this room back up, and you\l"
	.string "to the start of the room.\p"
	.string "Use it?$"

Zoutvlakte_Gym_Text_Vast:
	.string "A lift to the very bottom. There\n"
	.string "is no sand down there to pull it\l"
	.string "up. Not yet.$"

Zoutvlakte_Gym_Text_Npc1:
	.string "Welcome, traveler! This Gym is one\n"
	.string "big hourglass.\p"
	.string "Pull a plug, and the sand up here\n"
	.string "falls to the very same spot one\l"
	.string "ring down.\p"
	.string "A pit gets filled. A path gets\n"
	.string "buried. And what was sand up here\l"
	.string "is now a hole.$"

Zoutvlakte_Gym_Text_Npc2:
	.string "Sand is honest. It is either up\n"
	.string "here or down there. It has never\l"
	.string "once been in between.$"

Zoutvlakte_Gym_Text_Podium:
	.string "Reserved for the Gym Leader. There\n"
	.string "is a thin layer of salt on it.$"

