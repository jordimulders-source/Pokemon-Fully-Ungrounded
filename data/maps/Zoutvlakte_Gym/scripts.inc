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
	setmetatile 8, 34, 336, TRUE
	setmetatile 8, 35, 311, TRUE
	setmetatile 4, 41, 313, TRUE
	setmetatile 5, 41, 314, TRUE
	setmetatile 4, 42, 327, TRUE
	setmetatile 5, 42, 328, TRUE
	return

Zoutvlakte_Gym_Zand0O_1:
	setmetatile 27, 41, 315, TRUE
	setmetatile 28, 41, 316, TRUE
	setmetatile 27, 42, 327, TRUE
	setmetatile 28, 42, 328, TRUE
	return

Zoutvlakte_Gym_Zand0B_2:
	setmetatile 8, 34, 336, TRUE
	setmetatile 8, 35, 311, TRUE
	setmetatile 4, 41, 337, TRUE
	setmetatile 5, 41, 338, TRUE
	setmetatile 4, 42, 343, TRUE
	setmetatile 5, 42, 344, TRUE
	return

Zoutvlakte_Gym_Zand0O_2:
	setmetatile 27, 41, 137, FALSE
	setmetatile 28, 41, 138, FALSE
	setmetatile 27, 42, 220, FALSE
	setmetatile 28, 42, 221, FALSE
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
	setmetatile 13, 23, 330, TRUE
	setmetatile 13, 24, 320, TRUE
	setmetatile 4, 25, 313, TRUE
	setmetatile 5, 25, 314, TRUE
	setmetatile 4, 26, 327, TRUE
	setmetatile 5, 26, 328, TRUE
	return

Zoutvlakte_Gym_Zand1O_1:
	setmetatile 27, 25, 315, TRUE
	setmetatile 28, 25, 316, TRUE
	setmetatile 27, 26, 327, TRUE
	setmetatile 28, 26, 328, TRUE
	return

Zoutvlakte_Gym_Zand1B_2:
	setmetatile 13, 23, 330, TRUE
	setmetatile 13, 24, 320, TRUE
	setmetatile 4, 25, 337, TRUE
	setmetatile 5, 25, 338, TRUE
	setmetatile 4, 26, 343, TRUE
	setmetatile 5, 26, 344, TRUE
	return

Zoutvlakte_Gym_Zand1O_2:
	setmetatile 27, 25, 137, FALSE
	setmetatile 28, 25, 138, FALSE
	setmetatile 27, 26, 220, FALSE
	setmetatile 28, 26, 221, FALSE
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
	setmetatile 12, 23, 329, TRUE
	setmetatile 12, 24, 331, TRUE
	setmetatile 6, 26, 130, FALSE
	setmetatile 7, 26, 129, FALSE
	setmetatile 6, 27, 321, TRUE
	setmetatile 7, 27, 322, TRUE
	setmetatile 6, 28, 333, TRUE
	setmetatile 7, 28, 334, TRUE
	return

Zoutvlakte_Gym_Zand2O_1:
	setmetatile 29, 26, 58, FALSE
	setmetatile 30, 26, 57, FALSE
	setmetatile 29, 27, 332, TRUE
	setmetatile 30, 27, 322, TRUE
	setmetatile 29, 28, 335, TRUE
	setmetatile 30, 28, 334, TRUE
	return

Zoutvlakte_Gym_Zand2B_2:
	setmetatile 12, 23, 329, TRUE
	setmetatile 12, 24, 331, TRUE
	setmetatile 6, 26, 130, FALSE
	setmetatile 7, 26, 129, FALSE
	setmetatile 6, 27, 137, FALSE
	setmetatile 7, 27, 138, FALSE
	setmetatile 6, 28, 153, FALSE
	setmetatile 7, 28, 154, FALSE
	return

Zoutvlakte_Gym_Zand2O_2:
	setmetatile 29, 26, 345, FALSE
	setmetatile 30, 26, 346, FALSE
	setmetatile 29, 27, 347, TRUE
	setmetatile 30, 27, 183, TRUE
	setmetatile 29, 28, 348, TRUE
	setmetatile 30, 28, 233, TRUE
	return

Zoutvlakte_Gym_Zand2_2:
	call Zoutvlakte_Gym_Zand2B_2
	call Zoutvlakte_Gym_Zand2O_2
	return

Zoutvlakte_Gym_Movement_Kijk2:
	walk_faster_left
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
	setmetatile 13, 12, 310, TRUE
	setmetatile 13, 13, 312, TRUE
	setmetatile 1, 16, 313, TRUE
	setmetatile 2, 16, 314, TRUE
	setmetatile 1, 17, 317, TRUE
	setmetatile 2, 17, 318, TRUE
	return

Zoutvlakte_Gym_Zand3O_1:
	setmetatile 24, 16, 315, TRUE
	setmetatile 25, 16, 316, TRUE
	setmetatile 24, 17, 317, TRUE
	setmetatile 25, 17, 318, TRUE
	return

Zoutvlakte_Gym_Zand3B_2:
	setmetatile 13, 12, 310, TRUE
	setmetatile 13, 13, 312, TRUE
	setmetatile 1, 16, 337, TRUE
	setmetatile 2, 16, 338, TRUE
	setmetatile 1, 17, 339, TRUE
	setmetatile 2, 17, 340, TRUE
	return

Zoutvlakte_Gym_Zand3O_2:
	setmetatile 24, 16, 137, FALSE
	setmetatile 25, 16, 138, FALSE
	setmetatile 24, 17, 153, FALSE
	setmetatile 25, 17, 154, FALSE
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
	setmetatile 12, 12, 309, TRUE
	setmetatile 12, 13, 311, TRUE
	setmetatile 4, 19, 313, TRUE
	setmetatile 5, 19, 314, TRUE
	setmetatile 4, 20, 323, TRUE
	setmetatile 5, 20, 324, TRUE
	return

Zoutvlakte_Gym_Zand4O_1:
	setmetatile 27, 19, 315, TRUE
	setmetatile 28, 19, 316, TRUE
	setmetatile 27, 20, 323, TRUE
	setmetatile 28, 20, 324, TRUE
	return

Zoutvlakte_Gym_Zand4B_2:
	setmetatile 12, 12, 309, TRUE
	setmetatile 12, 13, 311, TRUE
	setmetatile 4, 19, 337, TRUE
	setmetatile 5, 19, 338, TRUE
	setmetatile 4, 20, 341, TRUE
	setmetatile 5, 20, 342, TRUE
	return

Zoutvlakte_Gym_Zand4O_2:
	setmetatile 27, 19, 137, FALSE
	setmetatile 28, 19, 138, FALSE
	setmetatile 27, 20, 186, FALSE
	setmetatile 28, 20, 187, FALSE
	return

Zoutvlakte_Gym_Zand4_2:
	call Zoutvlakte_Gym_Zand4B_2
	call Zoutvlakte_Gym_Zand4O_2
	return

Zoutvlakte_Gym_Movement_Kijk4:
	walk_faster_left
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
	setmetatile 13, 17, 319, TRUE
	setmetatile 9, 18, 123, TRUE
	setmetatile 10, 18, 122, TRUE
	setmetatile 13, 18, 320, TRUE
	setmetatile 9, 19, 321, TRUE
	setmetatile 10, 19, 322, TRUE
	setmetatile 9, 20, 325, TRUE
	setmetatile 10, 20, 326, TRUE
	return

Zoutvlakte_Gym_Zand5O_1:
	setmetatile 32, 19, 315, TRUE
	setmetatile 33, 19, 316, TRUE
	setmetatile 32, 20, 327, TRUE
	setmetatile 33, 20, 328, TRUE
	return

Zoutvlakte_Gym_Zand5B_2:
	setmetatile 13, 17, 319, TRUE
	setmetatile 9, 18, 123, TRUE
	setmetatile 10, 18, 122, TRUE
	setmetatile 13, 18, 320, TRUE
	setmetatile 9, 19, 137, FALSE
	setmetatile 10, 19, 138, FALSE
	setmetatile 9, 20, 220, FALSE
	setmetatile 10, 20, 221, FALSE
	return

Zoutvlakte_Gym_Zand5O_2:
	setmetatile 32, 19, 137, FALSE
	setmetatile 33, 19, 138, FALSE
	setmetatile 32, 20, 220, FALSE
	setmetatile 33, 20, 221, FALSE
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
	warp MAP_ZOUTVLAKTE_GYM, 35, 31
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
	warp MAP_ZOUTVLAKTE_GYM, 2, 20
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
	warp MAP_ZOUTVLAKTE_GYM, 34, 8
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
	warp MAP_ZOUTVLAKTE_GYM, 2, 40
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

