@ Fully Ungrounded: kies een Pokémon, dan alles op één scherm (L/R: level, egg, TM, tutor). Daarna
@ meteen de volgende Pokémon; B stopt.
Common_EventScript_MoveRelearner::
	lockall
	faceplayer
	getpartysize
	goto_if_eq VAR_RESULT, 0, MoveRelearner_EventScript_NoPkmn
	msgbox MoveRelearner_Text_ChoosePkmn, MSGBOX_DEFAULT
	setmoverelearnerstate MOVE_RELEARNER_LEVEL_UP_MOVES
MoveRelearner_EventScript_TeachMove::
	chooseboxmon SELECT_PC_MON_MOVE_RELEARNER
	waitstate
	goto_if_eq VAR_0x8004, PARTY_NOTHING_CHOSEN, MoveRelearner_EventScript_PleaseComeAgain
	special IsSelectedMonEgg
	goto_if_eq VAR_RESULT, TRUE, MoveRelearner_EventScript_CantTeachMoveToEgg
	special Special_HasMoveToRelearn
	goto_if_eq VAR_RESULT, FALSE, MoveRelearner_EventScript_CantTeachMoveToPkmn
	special TeachMoveRelearnerMove
	goto MoveRelearner_EventScript_TeachMove

MoveRelearner_EventScript_PleaseComeAgain:
	msgbox MoveRelearner_Text_ThankYouComeAgain, MSGBOX_DEFAULT
	releaseall
	end

MoveRelearner_EventScript_NoPkmn:
	msgbox MoveRelearner_Text_HaveNoPkmn, MSGBOX_AUTOCLOSE
	releaseall
	end

MoveRelearner_EventScript_CantTeachMoveToEgg:
	msgbox MoveRelearner_Text_CantTeachMoveToEgg, MSGBOX_DEFAULT
	goto MoveRelearner_EventScript_TeachMove

MoveRelearner_EventScript_CantTeachMoveToPkmn:
	msgbox MoveRelearner_Text_CantTeachMoveToPkmn, MSGBOX_DEFAULT
	goto MoveRelearner_EventScript_TeachMove
