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
	call_if_set FLAG_ZANDLOPER_STOP7, Zoutvlakte_Gym_Zand6_2
	call_if_set FLAG_ZANDLOPER_STOP8, Zoutvlakte_Gym_Zand7_2
	call_if_set FLAG_ZANDLOPER_STOP9, Zoutvlakte_Gym_Zand8_2
	call_if_set FLAG_ZANDLOPER_STOP10, Zoutvlakte_Gym_Zand9_2
	call_if_set FLAG_ZANDLOPER_STOP11, Zoutvlakte_Gym_Zand10_2
	call_if_set FLAG_ZANDLOPER_STOP12, Zoutvlakte_Gym_Zand11_2
	end

Zoutvlakte_Gym_Zand0B_1:
	setmetatile 1, 34, 459, TRUE
	setmetatile 1, 35, 460, TRUE
	setmetatile 9, 42, 440, TRUE
	setmetatile 10, 42, 441, TRUE
	setmetatile 9, 43, 449, TRUE
	setmetatile 10, 43, 450, TRUE
	return

Zoutvlakte_Gym_Zand0O_1:
	setmetatile 32, 42, 432, TRUE
	setmetatile 33, 42, 433, TRUE
	setmetatile 32, 43, 449, TRUE
	setmetatile 33, 43, 450, TRUE
	return

Zoutvlakte_Gym_Zand0B_2:
	setmetatile 1, 34, 459, TRUE
	setmetatile 1, 35, 460, TRUE
	setmetatile 9, 42, 464, TRUE
	setmetatile 10, 42, 465, TRUE
	setmetatile 9, 43, 252, TRUE
	setmetatile 10, 43, 253, TRUE
	return

Zoutvlakte_Gym_Zand0O_2:
	setmetatile 32, 42, 176, FALSE
	setmetatile 33, 42, 177, FALSE
	setmetatile 32, 43, 412, FALSE
	setmetatile 33, 43, 413, FALSE
	return

Zoutvlakte_Gym_Zand0_2:
	call Zoutvlakte_Gym_Zand0B_2
	call Zoutvlakte_Gym_Zand0O_2
	return

Zoutvlakte_Gym_Movement_Kijk0:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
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
	setmetatile 13, 34, 105, TRUE
	setmetatile 13, 35, 451, TRUE
	setmetatile 4, 37, 430, TRUE
	setmetatile 5, 37, 431, TRUE
	setmetatile 4, 38, 436, TRUE
	setmetatile 5, 38, 437, TRUE
	return

Zoutvlakte_Gym_Zand1O_1:
	setmetatile 27, 37, 430, TRUE
	setmetatile 28, 37, 431, TRUE
	setmetatile 27, 38, 436, TRUE
	setmetatile 28, 38, 437, TRUE
	return

Zoutvlakte_Gym_Zand1B_2:
	setmetatile 13, 34, 105, TRUE
	setmetatile 13, 35, 451, TRUE
	setmetatile 4, 37, 176, FALSE
	setmetatile 5, 37, 177, FALSE
	setmetatile 4, 38, 189, FALSE
	setmetatile 5, 38, 190, FALSE
	return

Zoutvlakte_Gym_Zand1O_2:
	setmetatile 27, 37, 167, TRUE
	setmetatile 28, 37, 168, TRUE
	setmetatile 27, 38, 185, TRUE
	setmetatile 28, 38, 186, TRUE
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
	setmetatile 11, 34, 105, TRUE
	setmetatile 11, 35, 461, TRUE
	setmetatile 11, 39, 440, TRUE
	setmetatile 12, 39, 441, TRUE
	setmetatile 11, 40, 442, TRUE
	setmetatile 12, 40, 443, TRUE
	return

Zoutvlakte_Gym_Zand2O_1:
	setmetatile 34, 39, 432, TRUE
	setmetatile 35, 39, 433, TRUE
	setmetatile 34, 40, 442, TRUE
	setmetatile 35, 40, 443, TRUE
	return

Zoutvlakte_Gym_Zand2B_2:
	setmetatile 11, 34, 105, TRUE
	setmetatile 11, 35, 461, TRUE
	setmetatile 11, 39, 464, TRUE
	setmetatile 12, 39, 465, TRUE
	setmetatile 11, 40, 226, TRUE
	setmetatile 12, 40, 227, TRUE
	return

Zoutvlakte_Gym_Zand2O_2:
	setmetatile 34, 39, 176, FALSE
	setmetatile 35, 39, 177, FALSE
	setmetatile 34, 40, 214, FALSE
	setmetatile 35, 40, 215, FALSE
	return

Zoutvlakte_Gym_Zand2_2:
	call Zoutvlakte_Gym_Zand2B_2
	call Zoutvlakte_Gym_Zand2O_2
	return

Zoutvlakte_Gym_Movement_Kijk2:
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
	setmetatile 13, 23, 105, TRUE
	setmetatile 13, 24, 426, TRUE
	setmetatile 6, 28, 430, TRUE
	setmetatile 7, 28, 431, TRUE
	setmetatile 6, 29, 445, TRUE
	setmetatile 7, 29, 446, TRUE
	return

Zoutvlakte_Gym_Zand3O_1:
	setmetatile 29, 28, 432, TRUE
	setmetatile 30, 28, 433, TRUE
	setmetatile 29, 29, 449, TRUE
	setmetatile 30, 29, 450, TRUE
	return

Zoutvlakte_Gym_Zand3B_2:
	setmetatile 13, 23, 105, TRUE
	setmetatile 13, 24, 426, TRUE
	setmetatile 6, 28, 176, FALSE
	setmetatile 7, 28, 177, FALSE
	setmetatile 6, 29, 412, FALSE
	setmetatile 7, 29, 413, FALSE
	return

Zoutvlakte_Gym_Zand3O_2:
	setmetatile 29, 28, 176, FALSE
	setmetatile 30, 28, 177, FALSE
	setmetatile 29, 29, 412, FALSE
	setmetatile 30, 29, 413, FALSE
	return

Zoutvlakte_Gym_Zand3_2:
	call Zoutvlakte_Gym_Zand3B_2
	call Zoutvlakte_Gym_Zand3O_2
	return

Zoutvlakte_Gym_Movement_Kijk3:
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
	setmetatile 11, 23, 105, TRUE
	setmetatile 11, 24, 451, TRUE
	setmetatile 1, 28, 440, TRUE
	setmetatile 2, 28, 441, TRUE
	setmetatile 1, 29, 453, TRUE
	setmetatile 2, 29, 454, TRUE
	return

Zoutvlakte_Gym_Zand4O_1:
	setmetatile 24, 28, 432, TRUE
	setmetatile 25, 28, 433, TRUE
	setmetatile 24, 29, 453, TRUE
	setmetatile 25, 29, 454, TRUE
	return

Zoutvlakte_Gym_Zand4B_2:
	setmetatile 11, 23, 105, TRUE
	setmetatile 11, 24, 451, TRUE
	setmetatile 1, 28, 464, TRUE
	setmetatile 2, 28, 465, TRUE
	setmetatile 1, 29, 333, TRUE
	setmetatile 2, 29, 334, TRUE
	return

Zoutvlakte_Gym_Zand4O_2:
	setmetatile 24, 28, 176, FALSE
	setmetatile 25, 28, 177, FALSE
	setmetatile 24, 29, 189, FALSE
	setmetatile 25, 29, 190, FALSE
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
	walk_faster_left
	walk_faster_left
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
	walk_faster_right
	walk_faster_right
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
	setmetatile 3, 28, 321, TRUE
	setmetatile 11, 28, 430, TRUE
	setmetatile 12, 28, 431, TRUE
	setmetatile 3, 29, 455, TRUE
	setmetatile 11, 29, 457, TRUE
	setmetatile 12, 29, 458, TRUE
	return

Zoutvlakte_Gym_Zand5O_1:
	setmetatile 34, 28, 430, TRUE
	setmetatile 35, 28, 431, TRUE
	setmetatile 34, 29, 457, TRUE
	setmetatile 35, 29, 458, TRUE
	return

Zoutvlakte_Gym_Zand5B_2:
	setmetatile 3, 28, 321, TRUE
	setmetatile 11, 28, 176, FALSE
	setmetatile 12, 28, 177, FALSE
	setmetatile 3, 29, 455, TRUE
	setmetatile 11, 29, 250, FALSE
	setmetatile 12, 29, 251, FALSE
	return

Zoutvlakte_Gym_Zand5O_2:
	setmetatile 34, 28, 167, TRUE
	setmetatile 35, 28, 168, TRUE
	setmetatile 34, 29, 331, TRUE
	setmetatile 35, 29, 332, TRUE
	return

Zoutvlakte_Gym_Zand5_2:
	call Zoutvlakte_Gym_Zand5B_2
	call Zoutvlakte_Gym_Zand5O_2
	return

Zoutvlakte_Gym_Movement_Kijk5:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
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

Zoutvlakte_Gym_Zand6B_1:
	setmetatile 9, 26, 440, TRUE
	setmetatile 10, 26, 441, TRUE
	setmetatile 9, 27, 442, TRUE
	setmetatile 10, 27, 443, TRUE
	setmetatile 8, 28, 452, TRUE
	setmetatile 8, 29, 456, TRUE
	return

Zoutvlakte_Gym_Zand6O_1:
	setmetatile 32, 26, 432, TRUE
	setmetatile 33, 26, 433, TRUE
	setmetatile 32, 27, 442, TRUE
	setmetatile 33, 27, 443, TRUE
	return

Zoutvlakte_Gym_Zand6B_2:
	setmetatile 9, 26, 464, TRUE
	setmetatile 10, 26, 465, TRUE
	setmetatile 9, 27, 226, TRUE
	setmetatile 10, 27, 227, TRUE
	setmetatile 8, 28, 452, TRUE
	setmetatile 8, 29, 456, TRUE
	return

Zoutvlakte_Gym_Zand6O_2:
	setmetatile 32, 26, 176, FALSE
	setmetatile 33, 26, 177, FALSE
	setmetatile 32, 27, 214, FALSE
	setmetatile 33, 27, 215, FALSE
	return

Zoutvlakte_Gym_Zand6_2:
	call Zoutvlakte_Gym_Zand6B_2
	call Zoutvlakte_Gym_Zand6O_2
	return

Zoutvlakte_Gym_Movement_Kijk6:
	walk_faster_up
	walk_faster_up
	step_end

Zoutvlakte_Gym_Movement_Terug6:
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
	walk_faster_down
	walk_faster_down
	step_end

Zoutvlakte_Gym_EventScript_Stop6::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP7, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk6
	waitmovement 0
	call Zoutvlakte_Gym_Zand6B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand6B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand6O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand6O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug6
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP7
	releaseall
	end

Zoutvlakte_Gym_Zand7B_1:
	setmetatile 3, 12, 105, TRUE
	setmetatile 3, 13, 426, TRUE
	setmetatile 4, 20, 430, TRUE
	setmetatile 5, 20, 431, TRUE
	setmetatile 4, 21, 445, TRUE
	setmetatile 5, 21, 446, TRUE
	return

Zoutvlakte_Gym_Zand7O_1:
	setmetatile 27, 20, 432, TRUE
	setmetatile 28, 20, 433, TRUE
	setmetatile 27, 21, 449, TRUE
	setmetatile 28, 21, 450, TRUE
	return

Zoutvlakte_Gym_Zand7B_2:
	setmetatile 3, 12, 105, TRUE
	setmetatile 3, 13, 426, TRUE
	setmetatile 4, 20, 176, FALSE
	setmetatile 5, 20, 177, FALSE
	setmetatile 4, 21, 412, FALSE
	setmetatile 5, 21, 413, FALSE
	return

Zoutvlakte_Gym_Zand7O_2:
	setmetatile 27, 20, 176, FALSE
	setmetatile 28, 20, 177, FALSE
	setmetatile 27, 21, 412, FALSE
	setmetatile 28, 21, 413, FALSE
	return

Zoutvlakte_Gym_Zand7_2:
	call Zoutvlakte_Gym_Zand7B_2
	call Zoutvlakte_Gym_Zand7O_2
	return

Zoutvlakte_Gym_Movement_Kijk7:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Zoutvlakte_Gym_Movement_Terug7:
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

Zoutvlakte_Gym_EventScript_Stop7::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP8, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk7
	waitmovement 0
	call Zoutvlakte_Gym_Zand7B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand7B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand7O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand7O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug7
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP8
	releaseall
	end

Zoutvlakte_Gym_Zand8B_1:
	setmetatile 8, 12, 106, TRUE
	setmetatile 8, 13, 428, TRUE
	setmetatile 11, 17, 440, TRUE
	setmetatile 12, 17, 441, TRUE
	setmetatile 11, 18, 442, TRUE
	setmetatile 12, 18, 443, TRUE
	return

Zoutvlakte_Gym_Zand8O_1:
	setmetatile 34, 17, 432, TRUE
	setmetatile 35, 17, 433, TRUE
	setmetatile 34, 18, 442, TRUE
	setmetatile 35, 18, 443, TRUE
	return

Zoutvlakte_Gym_Zand8B_2:
	setmetatile 8, 12, 106, TRUE
	setmetatile 8, 13, 428, TRUE
	setmetatile 11, 17, 464, TRUE
	setmetatile 12, 17, 465, TRUE
	setmetatile 11, 18, 226, TRUE
	setmetatile 12, 18, 227, TRUE
	return

Zoutvlakte_Gym_Zand8O_2:
	setmetatile 34, 17, 176, FALSE
	setmetatile 35, 17, 177, FALSE
	setmetatile 34, 18, 214, FALSE
	setmetatile 35, 18, 215, FALSE
	return

Zoutvlakte_Gym_Zand8_2:
	call Zoutvlakte_Gym_Zand8B_2
	call Zoutvlakte_Gym_Zand8O_2
	return

Zoutvlakte_Gym_Movement_Kijk8:
	walk_faster_down
	step_end

Zoutvlakte_Gym_Movement_Terug8:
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
	step_end

Zoutvlakte_Gym_EventScript_Stop8::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP9, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk8
	waitmovement 0
	call Zoutvlakte_Gym_Zand8B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand8B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand8O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand8O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug8
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP9
	releaseall
	end

Zoutvlakte_Gym_Zand9B_1:
	setmetatile 6, 12, 106, TRUE
	setmetatile 6, 13, 427, TRUE
	setmetatile 9, 20, 440, TRUE
	setmetatile 10, 20, 441, TRUE
	setmetatile 9, 21, 447, TRUE
	setmetatile 10, 21, 448, TRUE
	return

Zoutvlakte_Gym_Zand9O_1:
	setmetatile 32, 20, 432, TRUE
	setmetatile 33, 20, 433, TRUE
	setmetatile 32, 21, 447, TRUE
	setmetatile 33, 21, 448, TRUE
	return

Zoutvlakte_Gym_Zand9B_2:
	setmetatile 6, 12, 106, TRUE
	setmetatile 6, 13, 427, TRUE
	setmetatile 9, 20, 464, TRUE
	setmetatile 10, 20, 465, TRUE
	setmetatile 9, 21, 254, TRUE
	setmetatile 10, 21, 255, TRUE
	return

Zoutvlakte_Gym_Zand9O_2:
	setmetatile 32, 20, 176, FALSE
	setmetatile 33, 20, 177, FALSE
	setmetatile 32, 21, 250, FALSE
	setmetatile 33, 21, 251, FALSE
	return

Zoutvlakte_Gym_Zand9_2:
	call Zoutvlakte_Gym_Zand9B_2
	call Zoutvlakte_Gym_Zand9O_2
	return

Zoutvlakte_Gym_Movement_Kijk9:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Zoutvlakte_Gym_Movement_Terug9:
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

Zoutvlakte_Gym_EventScript_Stop9::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP10, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk9
	waitmovement 0
	call Zoutvlakte_Gym_Zand9B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand9B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand9O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand9O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug9
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP10
	releaseall
	end

Zoutvlakte_Gym_Zand10B_1:
	setmetatile 13, 12, 105, TRUE
	setmetatile 13, 13, 429, TRUE
	setmetatile 4, 15, 430, TRUE
	setmetatile 5, 15, 431, TRUE
	setmetatile 4, 16, 434, TRUE
	setmetatile 5, 16, 435, TRUE
	return

Zoutvlakte_Gym_Zand10O_1:
	setmetatile 27, 15, 432, TRUE
	setmetatile 28, 15, 433, TRUE
	setmetatile 27, 16, 438, TRUE
	setmetatile 28, 16, 439, TRUE
	return

Zoutvlakte_Gym_Zand10B_2:
	setmetatile 13, 12, 105, TRUE
	setmetatile 13, 13, 429, TRUE
	setmetatile 4, 15, 176, FALSE
	setmetatile 5, 15, 177, FALSE
	setmetatile 4, 16, 462, FALSE
	setmetatile 5, 16, 463, FALSE
	return

Zoutvlakte_Gym_Zand10O_2:
	setmetatile 27, 15, 176, FALSE
	setmetatile 28, 15, 177, FALSE
	setmetatile 27, 16, 462, FALSE
	setmetatile 28, 16, 463, FALSE
	return

Zoutvlakte_Gym_Zand10_2:
	call Zoutvlakte_Gym_Zand10B_2
	call Zoutvlakte_Gym_Zand10O_2
	return

Zoutvlakte_Gym_Movement_Kijk10:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	step_end

Zoutvlakte_Gym_Movement_Terug10:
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

Zoutvlakte_Gym_EventScript_Stop10::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP11, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk10
	waitmovement 0
	call Zoutvlakte_Gym_Zand10B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand10B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand10O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand10O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug10
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP11
	releaseall
	end

Zoutvlakte_Gym_Zand11B_1:
	setmetatile 9, 15, 430, TRUE
	setmetatile 10, 15, 431, TRUE
	setmetatile 9, 16, 436, TRUE
	setmetatile 10, 16, 437, TRUE
	setmetatile 13, 17, 191, TRUE
	setmetatile 13, 18, 444, TRUE
	return

Zoutvlakte_Gym_Zand11O_1:
	setmetatile 32, 15, 430, TRUE
	setmetatile 33, 15, 431, TRUE
	setmetatile 32, 16, 436, TRUE
	setmetatile 33, 16, 437, TRUE
	return

Zoutvlakte_Gym_Zand11B_2:
	setmetatile 9, 15, 176, FALSE
	setmetatile 10, 15, 177, FALSE
	setmetatile 9, 16, 189, FALSE
	setmetatile 10, 16, 190, FALSE
	setmetatile 13, 17, 191, TRUE
	setmetatile 13, 18, 444, TRUE
	return

Zoutvlakte_Gym_Zand11O_2:
	setmetatile 32, 15, 167, TRUE
	setmetatile 33, 15, 168, TRUE
	setmetatile 32, 16, 185, TRUE
	setmetatile 33, 16, 186, TRUE
	return

Zoutvlakte_Gym_Zand11_2:
	call Zoutvlakte_Gym_Zand11B_2
	call Zoutvlakte_Gym_Zand11O_2
	return

Zoutvlakte_Gym_Movement_Kijk11:
	walk_faster_up
	walk_faster_up
	step_end

Zoutvlakte_Gym_Movement_Terug11:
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
	walk_faster_down
	walk_faster_down
	step_end

Zoutvlakte_Gym_EventScript_Stop11::
	lockall
	goto_if_set FLAG_ZANDLOPER_STOP12, Zoutvlakte_Gym_EventScript_Leeg
	playse SE_SWITCH
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Kijk11
	waitmovement 0
	call Zoutvlakte_Gym_Zand11B_1
	special DrawWholeMapView
	playse SE_M_SAND_ATTACK
	delay 14
	call Zoutvlakte_Gym_Zand11B_2
	special DrawWholeMapView
	delay 18
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Heen
	waitmovement 0
	playse SE_M_SAND_TOMB
	call Zoutvlakte_Gym_Zand11O_1
	special DrawWholeMapView
	delay 14
	call Zoutvlakte_Gym_Zand11O_2
	special DrawWholeMapView
	delay 34
	applymovement LOCALID_CAMERA, Zoutvlakte_Gym_Movement_Terug11
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_ZANDLOPER_STOP12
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

Zoutvlakte_Gym_EventScript_Lift0::
	lockall
	msgbox Zoutvlakte_Gym_Text_Lift, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Zoutvlakte_Gym_EventScript_Niet
	playse SE_ELEVATOR
	clearflag FLAG_ZANDLOPER_STOP1
	clearflag FLAG_ZANDLOPER_STOP2
	clearflag FLAG_ZANDLOPER_STOP3
	warp MAP_ZOUTVLAKTE_GYM, 7, 43
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_Lift1::
	lockall
	msgbox Zoutvlakte_Gym_Text_Lift, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Zoutvlakte_Gym_EventScript_Niet
	playse SE_ELEVATOR
	clearflag FLAG_ZANDLOPER_STOP4
	clearflag FLAG_ZANDLOPER_STOP5
	clearflag FLAG_ZANDLOPER_STOP6
	clearflag FLAG_ZANDLOPER_STOP7
	warp MAP_ZOUTVLAKTE_GYM, 35, 32
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_Lift2::
	lockall
	msgbox Zoutvlakte_Gym_Text_Lift, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Zoutvlakte_Gym_EventScript_Niet
	playse SE_ELEVATOR
	clearflag FLAG_ZANDLOPER_STOP8
	clearflag FLAG_ZANDLOPER_STOP9
	clearflag FLAG_ZANDLOPER_STOP10
	clearflag FLAG_ZANDLOPER_STOP11
	clearflag FLAG_ZANDLOPER_STOP12
	warp MAP_ZOUTVLAKTE_GYM, 25, 21
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_Niet::
	releaseall
	end

Zoutvlakte_Gym_EventScript_Placido::
	trainerbattle_single TRAINER_SIELO_PLACIDO, Zoutvlakte_Gym_Text_PlacidoIntro, Zoutvlakte_Gym_Text_PlacidoDefeat
	msgbox Zoutvlakte_Gym_Text_PlacidoPost, MSGBOX_AUTOCLOSE
	end

Zoutvlakte_Gym_EventScript_Salome::
	trainerbattle_single TRAINER_SIELO_SALOME, Zoutvlakte_Gym_Text_SalomeIntro, Zoutvlakte_Gym_Text_SalomeDefeat
	msgbox Zoutvlakte_Gym_Text_SalomePost, MSGBOX_AUTOCLOSE
	end

Zoutvlakte_Gym_EventScript_Eusebio::
	trainerbattle_single TRAINER_SIELO_EUSEBIO, Zoutvlakte_Gym_Text_EusebioIntro, Zoutvlakte_Gym_Text_EusebioDefeat
	msgbox Zoutvlakte_Gym_Text_EusebioPost, MSGBOX_AUTOCLOSE
	end

Zoutvlakte_Gym_EventScript_LiftIn::
	lockall
	goto_if_set FLAG_ZANDLOPER_KLAAR, Zoutvlakte_Gym_EventScript_LiftNaar3
	goto_if_defeated TRAINER_SIELO_SALOME, Zoutvlakte_Gym_EventScript_LiftNaar2
	goto_if_defeated TRAINER_SIELO_PLACIDO, Zoutvlakte_Gym_EventScript_LiftNaar1
	msgbox Zoutvlakte_Gym_Text_Vast, MSGBOX_DEFAULT
	releaseall
	end

Zoutvlakte_Gym_EventScript_LiftNaar1::
	playse SE_ELEVATOR
	warp MAP_ZOUTVLAKTE_GYM, 35, 32
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_LiftNaar2::
	playse SE_ELEVATOR
	warp MAP_ZOUTVLAKTE_GYM, 25, 21
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_LiftNaar3::
	playse SE_ELEVATOR
	warp MAP_ZOUTVLAKTE_GYM, 35, 9
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_LiftUit::
	lockall
	setflag FLAG_ZANDLOPER_KLAAR
	playse SE_ELEVATOR
	warp MAP_ZOUTVLAKTE_GYM, 2, 43
	waitstate
	releaseall
	end

Zoutvlakte_Gym_EventScript_Npc1::
	msgbox Zoutvlakte_Gym_Text_Npc1, MSGBOX_NPC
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

Zoutvlakte_Gym_Text_PlacidoDefeat:
	.string "Down here, then. That was me.$"

Zoutvlakte_Gym_Text_PlacidoIntro:
	.string "Sand is honest. It is either up\n"
	.string "there or down here. Which one are\l"
	.string "you?$"

Zoutvlakte_Gym_Text_PlacidoPost:
	.string "The lever closest to you is not\n"
	.string "always the one to pull first. I\l"
	.string "sat in this ring for a whole\l"
	.string "afternoon.$"

Zoutvlakte_Gym_Text_SalomeDefeat:
	.string "And now I have salt in my eyes.$"

Zoutvlakte_Gym_Text_SalomeIntro:
	.string "I came for the salt and stayed for\n"
	.string "the battles!$"

Zoutvlakte_Gym_Text_SalomePost:
	.string "Before you climb up, look across\n"
	.string "this ring. Something down here is\l"
	.string "still open. I would keep it that\l"
	.string "way.$"

Zoutvlakte_Gym_Text_EusebioDefeat:
	.string "It said nothing about me.$"

Zoutvlakte_Gym_Text_EusebioIntro:
	.string "Shh! I am listening to the sand.\n"
	.string "It says you are in trouble!$"

Zoutvlakte_Gym_Text_EusebioPost:
	.string "Count the pits below. Each of them\n"
	.string "needs its own plug, and one plug\l"
	.string "up here does more harm than good.$"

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
	.string "is now a hole.\p"
	.string "So look at the road back before\n"
	.string "you pull. A plug does not go back\l"
	.string "in.$"

Zoutvlakte_Gym_Text_Podium:
	.string "Reserved for the Gym Leader. There\n"
	.string "is a thin layer of salt on it.$"

