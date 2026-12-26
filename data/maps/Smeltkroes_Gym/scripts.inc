@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Smeltkroes_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Smeltkroes_Gym_OnLoad
	.byte 0

Smeltkroes_Gym_OnLoad:
	call_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_Laad0_1
	call_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_Laad1_1
	call_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_Laad1_2
	call_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_Laad2_1
	call_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_Laad2_2
	call_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_Laad2_3
	end

Smeltkroes_Gym_Dicht0_0:
	setmetatile 3, 51, 124, TRUE
	setmetatile 3, 52, 538, TRUE
	setmetatile 10, 54, 283, FALSE
	setmetatile 13, 54, 400, FALSE
	setmetatile 9, 55, 518, FALSE
	setmetatile 10, 55, 569, TRUE
	setmetatile 11, 55, 190, TRUE
	setmetatile 12, 55, 191, TRUE
	setmetatile 13, 55, 570, TRUE
	setmetatile 14, 55, 518, FALSE
	setmetatile 9, 56, 166, FALSE
	setmetatile 10, 56, 165, TRUE
	setmetatile 11, 56, 190, TRUE
	setmetatile 12, 56, 191, TRUE
	setmetatile 13, 56, 166, FALSE
	setmetatile 14, 56, 166, FALSE
	setmetatile 3, 57, 208, TRUE
	setmetatile 8, 57, 198, TRUE
	setmetatile 9, 57, 197, TRUE
	setmetatile 10, 57, 200, TRUE
	setmetatile 11, 57, 201, TRUE
	setmetatile 12, 57, 202, TRUE
	setmetatile 13, 57, 338, TRUE
	setmetatile 14, 57, 376, TRUE
	setmetatile 3, 58, 505, TRUE
	setmetatile 8, 58, 530, TRUE
	setmetatile 9, 58, 575, TRUE
	setmetatile 10, 58, 212, TRUE
	setmetatile 11, 58, 213, TRUE
	setmetatile 12, 58, 214, TRUE
	setmetatile 13, 58, 343, TRUE
	setmetatile 14, 58, 576, TRUE
	setmetatile 9, 59, 577, TRUE
	setmetatile 10, 59, 153, FALSE
	setmetatile 11, 59, 224, TRUE
	setmetatile 12, 59, 225, TRUE
	setmetatile 13, 59, 227, FALSE
	setmetatile 14, 59, 578, TRUE
	setmetatile 9, 60, 518, FALSE
	setmetatile 10, 60, 583, FALSE
	setmetatile 11, 60, 231, TRUE
	setmetatile 12, 60, 232, TRUE
	setmetatile 13, 60, 166, FALSE
	setmetatile 14, 60, 518, FALSE
	return

Smeltkroes_Gym_Half0_0:
	setmetatile 3, 51, 129, TRUE
	setmetatile 3, 52, 311, TRUE
	setmetatile 10, 54, 438, FALSE
	setmetatile 13, 54, 439, FALSE
	setmetatile 9, 55, 239, FALSE
	setmetatile 10, 55, 443, TRUE
	setmetatile 11, 55, 444, TRUE
	setmetatile 12, 55, 445, TRUE
	setmetatile 13, 55, 446, TRUE
	setmetatile 14, 55, 244, FALSE
	setmetatile 9, 56, 282, FALSE
	setmetatile 10, 56, 448, TRUE
	setmetatile 11, 56, 444, TRUE
	setmetatile 12, 56, 445, TRUE
	setmetatile 13, 56, 282, FALSE
	setmetatile 14, 56, 250, FALSE
	setmetatile 3, 57, 199, TRUE
	setmetatile 8, 57, 251, TRUE
	setmetatile 9, 57, 452, TRUE
	setmetatile 10, 57, 253, TRUE
	setmetatile 11, 57, 453, TRUE
	setmetatile 12, 57, 454, TRUE
	setmetatile 13, 57, 634, FALSE
	setmetatile 14, 57, 455, TRUE
	setmetatile 3, 58, 211, TRUE
	setmetatile 8, 58, 261, TRUE
	setmetatile 9, 58, 460, TRUE
	setmetatile 10, 58, 263, TRUE
	setmetatile 11, 58, 461, TRUE
	setmetatile 12, 58, 462, TRUE
	setmetatile 13, 58, 636, FALSE
	setmetatile 14, 58, 463, TRUE
	setmetatile 9, 59, 467, TRUE
	setmetatile 10, 59, 272, FALSE
	setmetatile 11, 59, 643, FALSE
	setmetatile 12, 59, 644, FALSE
	setmetatile 13, 59, 645, FALSE
	setmetatile 14, 59, 471, TRUE
	setmetatile 9, 60, 244, FALSE
	setmetatile 10, 60, 476, FALSE
	setmetatile 11, 60, 646, FALSE
	setmetatile 12, 60, 647, FALSE
	setmetatile 13, 60, 282, FALSE
	setmetatile 14, 60, 239, FALSE
	return

Smeltkroes_Gym_Vol0_0:
	setmetatile 13, 56, 449, FALSE
	setmetatile 13, 57, 378, FALSE
	setmetatile 13, 58, 384, FALSE
	setmetatile 11, 59, 468, FALSE
	setmetatile 12, 59, 469, FALSE
	setmetatile 13, 59, 470, FALSE
	setmetatile 11, 60, 477, FALSE
	setmetatile 12, 60, 478, FALSE
	return

Smeltkroes_Gym_Dicht0_1:
	setmetatile 9, 51, 124, TRUE
	setmetatile 14, 51, 124, TRUE
	setmetatile 9, 52, 138, TRUE
	setmetatile 14, 52, 425, TRUE
	setmetatile 5, 54, 436, TRUE
	setmetatile 6, 54, 437, TRUE
	setmetatile 3, 55, 442, FALSE
	setmetatile 4, 55, 174, FALSE
	setmetatile 5, 55, 181, FALSE
	setmetatile 6, 55, 182, FALSE
	setmetatile 7, 55, 183, FALSE
	setmetatile 8, 55, 184, FALSE
	setmetatile 3, 56, 192, TRUE
	setmetatile 4, 56, 166, FALSE
	setmetatile 5, 56, 194, FALSE
	setmetatile 6, 56, 195, FALSE
	setmetatile 7, 56, 166, FALSE
	setmetatile 8, 56, 166, FALSE
	setmetatile 2, 57, 198, TRUE
	setmetatile 3, 57, 208, TRUE
	setmetatile 4, 57, 204, TRUE
	setmetatile 5, 57, 205, TRUE
	setmetatile 6, 57, 206, TRUE
	setmetatile 7, 57, 338, TRUE
	setmetatile 8, 57, 198, TRUE
	setmetatile 2, 58, 221, TRUE
	setmetatile 3, 58, 505, TRUE
	setmetatile 4, 58, 217, TRUE
	setmetatile 5, 58, 458, TRUE
	setmetatile 6, 58, 459, TRUE
	setmetatile 7, 58, 343, TRUE
	setmetatile 8, 58, 530, TRUE
	setmetatile 3, 59, 154, TRUE
	setmetatile 4, 59, 227, FALSE
	setmetatile 5, 59, 429, TRUE
	setmetatile 6, 59, 430, TRUE
	setmetatile 7, 59, 227, FALSE
	setmetatile 8, 59, 159, TRUE
	setmetatile 3, 60, 442, FALSE
	setmetatile 4, 60, 283, FALSE
	setmetatile 5, 60, 474, TRUE
	setmetatile 6, 60, 475, TRUE
	setmetatile 7, 60, 166, FALSE
	setmetatile 8, 60, 184, FALSE
	return

Smeltkroes_Gym_Half0_1:
	setmetatile 9, 51, 489, TRUE
	setmetatile 14, 51, 489, TRUE
	setmetatile 9, 52, 490, TRUE
	setmetatile 14, 52, 565, TRUE
	setmetatile 3, 55, 568, FALSE
	setmetatile 4, 55, 495, FALSE
	setmetatile 5, 55, 648, TRUE
	setmetatile 6, 55, 649, TRUE
	setmetatile 7, 55, 368, FALSE
	setmetatile 8, 55, 496, FALSE
	setmetatile 3, 56, 571, TRUE
	setmetatile 4, 56, 250, FALSE
	setmetatile 5, 56, 650, TRUE
	setmetatile 6, 56, 651, TRUE
	setmetatile 7, 56, 282, FALSE
	setmetatile 8, 56, 250, FALSE
	setmetatile 2, 57, 526, TRUE
	setmetatile 3, 57, 252, TRUE
	setmetatile 4, 57, 633, FALSE
	setmetatile 5, 57, 254, TRUE
	setmetatile 6, 57, 255, TRUE
	setmetatile 7, 57, 634, FALSE
	setmetatile 8, 57, 257, TRUE
	setmetatile 2, 58, 529, TRUE
	setmetatile 3, 58, 506, TRUE
	setmetatile 4, 58, 635, FALSE
	setmetatile 5, 58, 572, TRUE
	setmetatile 6, 58, 573, TRUE
	setmetatile 7, 58, 636, FALSE
	setmetatile 8, 58, 574, TRUE
	setmetatile 3, 59, 271, TRUE
	setmetatile 4, 59, 657, FALSE
	setmetatile 5, 59, 98, TRUE
	setmetatile 6, 59, 99, TRUE
	setmetatile 7, 59, 645, FALSE
	setmetatile 8, 59, 276, TRUE
	setmetatile 3, 60, 579, FALSE
	setmetatile 4, 60, 580, FALSE
	setmetatile 5, 60, 581, TRUE
	setmetatile 6, 60, 582, TRUE
	setmetatile 7, 60, 282, FALSE
	setmetatile 8, 60, 517, FALSE
	return

Smeltkroes_Gym_Vol0_1:
	setmetatile 5, 54, 566, TRUE
	setmetatile 6, 54, 567, TRUE
	setmetatile 5, 55, 273, TRUE
	setmetatile 6, 55, 274, TRUE
	setmetatile 4, 56, 498, FALSE
	setmetatile 5, 56, 499, TRUE
	setmetatile 6, 56, 500, TRUE
	setmetatile 7, 56, 449, FALSE
	setmetatile 4, 57, 377, FALSE
	setmetatile 7, 57, 378, FALSE
	setmetatile 4, 58, 383, FALSE
	setmetatile 7, 58, 384, FALSE
	setmetatile 4, 59, 511, FALSE
	setmetatile 7, 59, 470, FALSE
	return

Smeltkroes_Gym_Laad0_1:
	setmetatile 3, 51, 124, TRUE
	setmetatile 9, 51, 489, TRUE
	setmetatile 14, 51, 489, TRUE
	setmetatile 3, 52, 538, TRUE
	setmetatile 9, 52, 490, TRUE
	setmetatile 14, 52, 565, TRUE
	setmetatile 5, 54, 566, TRUE
	setmetatile 6, 54, 567, TRUE
	setmetatile 10, 54, 283, FALSE
	setmetatile 13, 54, 400, FALSE
	setmetatile 3, 55, 568, FALSE
	setmetatile 4, 55, 495, FALSE
	setmetatile 5, 55, 273, TRUE
	setmetatile 6, 55, 274, TRUE
	setmetatile 7, 55, 368, FALSE
	setmetatile 8, 55, 496, FALSE
	setmetatile 9, 55, 518, FALSE
	setmetatile 10, 55, 569, TRUE
	setmetatile 11, 55, 190, TRUE
	setmetatile 12, 55, 191, TRUE
	setmetatile 13, 55, 570, TRUE
	setmetatile 14, 55, 518, FALSE
	setmetatile 3, 56, 571, TRUE
	setmetatile 4, 56, 498, FALSE
	setmetatile 5, 56, 499, TRUE
	setmetatile 6, 56, 500, TRUE
	setmetatile 7, 56, 449, FALSE
	setmetatile 8, 56, 250, FALSE
	setmetatile 9, 56, 166, FALSE
	setmetatile 10, 56, 165, TRUE
	setmetatile 11, 56, 190, TRUE
	setmetatile 12, 56, 191, TRUE
	setmetatile 13, 56, 166, FALSE
	setmetatile 14, 56, 166, FALSE
	setmetatile 2, 57, 526, TRUE
	setmetatile 3, 57, 252, TRUE
	setmetatile 4, 57, 377, FALSE
	setmetatile 5, 57, 254, TRUE
	setmetatile 6, 57, 255, TRUE
	setmetatile 7, 57, 378, FALSE
	setmetatile 8, 57, 257, TRUE
	setmetatile 9, 57, 197, TRUE
	setmetatile 10, 57, 200, TRUE
	setmetatile 11, 57, 201, TRUE
	setmetatile 12, 57, 202, TRUE
	setmetatile 13, 57, 338, TRUE
	setmetatile 14, 57, 376, TRUE
	setmetatile 2, 58, 529, TRUE
	setmetatile 3, 58, 506, TRUE
	setmetatile 4, 58, 383, FALSE
	setmetatile 5, 58, 572, TRUE
	setmetatile 6, 58, 573, TRUE
	setmetatile 7, 58, 384, FALSE
	setmetatile 8, 58, 574, TRUE
	setmetatile 9, 58, 575, TRUE
	setmetatile 10, 58, 212, TRUE
	setmetatile 11, 58, 213, TRUE
	setmetatile 12, 58, 214, TRUE
	setmetatile 13, 58, 343, TRUE
	setmetatile 14, 58, 576, TRUE
	setmetatile 3, 59, 271, TRUE
	setmetatile 4, 59, 511, FALSE
	setmetatile 5, 59, 98, TRUE
	setmetatile 6, 59, 99, TRUE
	setmetatile 7, 59, 470, FALSE
	setmetatile 8, 59, 276, TRUE
	setmetatile 9, 59, 577, TRUE
	setmetatile 10, 59, 153, FALSE
	setmetatile 11, 59, 224, TRUE
	setmetatile 12, 59, 225, TRUE
	setmetatile 13, 59, 227, FALSE
	setmetatile 14, 59, 578, TRUE
	setmetatile 3, 60, 579, FALSE
	setmetatile 4, 60, 580, FALSE
	setmetatile 5, 60, 581, TRUE
	setmetatile 6, 60, 582, TRUE
	setmetatile 7, 60, 282, FALSE
	setmetatile 8, 60, 517, FALSE
	setmetatile 9, 60, 518, FALSE
	setmetatile 10, 60, 583, FALSE
	setmetatile 11, 60, 231, TRUE
	setmetatile 12, 60, 232, TRUE
	setmetatile 13, 60, 166, FALSE
	setmetatile 14, 60, 518, FALSE
	return

Smeltkroes_Gym_Dicht1_0:
	setmetatile 15, 32, 124, TRUE
	setmetatile 15, 33, 538, TRUE
	setmetatile 11, 41, 408, TRUE
	setmetatile 12, 41, 409, TRUE
	setmetatile 9, 42, 518, FALSE
	setmetatile 10, 42, 166, FALSE
	setmetatile 11, 42, 194, FALSE
	setmetatile 12, 42, 195, FALSE
	setmetatile 13, 42, 166, FALSE
	setmetatile 14, 42, 557, FALSE
	setmetatile 9, 43, 183, FALSE
	setmetatile 10, 43, 174, FALSE
	setmetatile 11, 43, 181, FALSE
	setmetatile 12, 43, 182, FALSE
	setmetatile 13, 43, 183, FALSE
	setmetatile 14, 43, 285, TRUE
	setmetatile 8, 44, 198, TRUE
	setmetatile 9, 44, 208, TRUE
	setmetatile 10, 44, 204, TRUE
	setmetatile 11, 44, 205, TRUE
	setmetatile 12, 44, 206, TRUE
	setmetatile 13, 44, 338, TRUE
	setmetatile 14, 44, 198, TRUE
	setmetatile 8, 45, 530, TRUE
	setmetatile 9, 45, 595, TRUE
	setmetatile 10, 45, 217, TRUE
	setmetatile 11, 45, 215, TRUE
	setmetatile 12, 45, 532, TRUE
	setmetatile 13, 45, 343, TRUE
	setmetatile 14, 45, 216, TRUE
	setmetatile 9, 46, 315, TRUE
	setmetatile 10, 46, 351, FALSE
	setmetatile 11, 46, 558, FALSE
	setmetatile 12, 46, 559, FALSE
	setmetatile 13, 46, 351, FALSE
	setmetatile 14, 46, 315, TRUE
	setmetatile 9, 47, 518, FALSE
	setmetatile 10, 47, 560, FALSE
	setmetatile 11, 47, 561, FALSE
	setmetatile 12, 47, 562, FALSE
	setmetatile 13, 47, 563, FALSE
	setmetatile 14, 47, 564, FALSE
	return

Smeltkroes_Gym_Half1_0:
	setmetatile 15, 32, 129, TRUE
	setmetatile 15, 33, 311, TRUE
	setmetatile 9, 42, 244, FALSE
	setmetatile 10, 42, 250, FALSE
	setmetatile 11, 42, 629, TRUE
	setmetatile 12, 42, 630, TRUE
	setmetatile 13, 42, 282, FALSE
	setmetatile 14, 42, 363, FALSE
	setmetatile 9, 43, 368, FALSE
	setmetatile 10, 43, 495, FALSE
	setmetatile 11, 43, 631, TRUE
	setmetatile 12, 43, 632, TRUE
	setmetatile 13, 43, 368, FALSE
	setmetatile 14, 43, 373, TRUE
	setmetatile 8, 44, 251, TRUE
	setmetatile 9, 44, 252, TRUE
	setmetatile 10, 44, 633, FALSE
	setmetatile 11, 44, 254, TRUE
	setmetatile 12, 44, 255, TRUE
	setmetatile 13, 44, 634, FALSE
	setmetatile 14, 44, 257, TRUE
	setmetatile 8, 45, 261, TRUE
	setmetatile 9, 45, 262, TRUE
	setmetatile 10, 45, 635, FALSE
	setmetatile 11, 45, 623, TRUE
	setmetatile 12, 45, 624, TRUE
	setmetatile 13, 45, 636, FALSE
	setmetatile 14, 45, 267, TRUE
	setmetatile 9, 46, 389, TRUE
	setmetatile 10, 46, 637, FALSE
	setmetatile 11, 46, 638, TRUE
	setmetatile 12, 46, 639, TRUE
	setmetatile 13, 46, 640, FALSE
	setmetatile 14, 46, 392, TRUE
	setmetatile 9, 47, 239, FALSE
	setmetatile 10, 47, 395, FALSE
	setmetatile 11, 47, 641, TRUE
	setmetatile 12, 47, 642, TRUE
	setmetatile 13, 47, 398, FALSE
	setmetatile 14, 47, 399, FALSE
	return

Smeltkroes_Gym_Vol1_0:
	setmetatile 11, 41, 359, TRUE
	setmetatile 12, 41, 360, TRUE
	setmetatile 11, 42, 273, TRUE
	setmetatile 12, 42, 274, TRUE
	setmetatile 10, 43, 369, FALSE
	setmetatile 11, 43, 370, TRUE
	setmetatile 12, 43, 371, TRUE
	setmetatile 13, 43, 372, FALSE
	setmetatile 10, 44, 377, FALSE
	setmetatile 13, 44, 378, FALSE
	setmetatile 10, 45, 383, FALSE
	setmetatile 11, 45, 264, TRUE
	setmetatile 12, 45, 265, TRUE
	setmetatile 13, 45, 384, FALSE
	setmetatile 10, 46, 390, FALSE
	setmetatile 11, 46, 273, TRUE
	setmetatile 12, 46, 274, TRUE
	setmetatile 13, 46, 391, FALSE
	setmetatile 11, 47, 396, TRUE
	setmetatile 12, 47, 397, TRUE
	return

Smeltkroes_Gym_Dicht1_1:
	setmetatile 3, 32, 124, TRUE
	setmetatile 3, 33, 138, TRUE
	setmetatile 9, 36, 184, FALSE
	setmetatile 10, 36, 166, FALSE
	setmetatile 11, 36, 329, FALSE
	setmetatile 12, 36, 330, FALSE
	setmetatile 13, 36, 166, FALSE
	setmetatile 14, 36, 184, FALSE
	setmetatile 9, 37, 333, TRUE
	setmetatile 10, 37, 326, TRUE
	setmetatile 11, 37, 334, TRUE
	setmetatile 12, 37, 335, TRUE
	setmetatile 13, 37, 183, FALSE
	setmetatile 14, 37, 174, FALSE
	setmetatile 2, 38, 198, TRUE
	setmetatile 8, 38, 198, TRUE
	setmetatile 9, 38, 197, TRUE
	setmetatile 10, 38, 339, TRUE
	setmetatile 11, 38, 205, TRUE
	setmetatile 12, 38, 206, TRUE
	setmetatile 13, 38, 338, TRUE
	setmetatile 14, 38, 200, TRUE
	setmetatile 2, 39, 221, TRUE
	setmetatile 8, 39, 221, TRUE
	setmetatile 9, 39, 344, TRUE
	setmetatile 10, 39, 345, TRUE
	setmetatile 11, 39, 346, TRUE
	setmetatile 12, 39, 347, TRUE
	setmetatile 13, 39, 343, TRUE
	setmetatile 14, 39, 212, TRUE
	setmetatile 9, 40, 325, TRUE
	setmetatile 10, 40, 352, TRUE
	setmetatile 11, 40, 353, TRUE
	setmetatile 12, 40, 354, TRUE
	setmetatile 13, 40, 351, FALSE
	setmetatile 14, 40, 314, FALSE
	setmetatile 9, 41, 184, FALSE
	setmetatile 10, 41, 174, FALSE
	setmetatile 11, 41, 408, TRUE
	setmetatile 12, 41, 409, TRUE
	setmetatile 13, 41, 183, FALSE
	setmetatile 14, 41, 184, FALSE
	setmetatile 9, 44, 208, TRUE
	setmetatile 9, 45, 595, TRUE
	return

Smeltkroes_Gym_Half1_1:
	setmetatile 3, 32, 489, TRUE
	setmetatile 3, 33, 490, TRUE
	setmetatile 9, 36, 496, FALSE
	setmetatile 10, 36, 250, FALSE
	setmetatile 11, 36, 539, FALSE
	setmetatile 12, 36, 540, FALSE
	setmetatile 13, 36, 282, FALSE
	setmetatile 14, 36, 517, FALSE
	setmetatile 9, 37, 541, TRUE
	setmetatile 10, 37, 542, TRUE
	setmetatile 11, 37, 543, TRUE
	setmetatile 12, 37, 544, TRUE
	setmetatile 13, 37, 368, FALSE
	setmetatile 14, 37, 495, FALSE
	setmetatile 2, 38, 526, TRUE
	setmetatile 8, 38, 526, TRUE
	setmetatile 9, 38, 452, TRUE
	setmetatile 10, 38, 545, TRUE
	setmetatile 11, 38, 254, TRUE
	setmetatile 12, 38, 255, TRUE
	setmetatile 13, 38, 634, FALSE
	setmetatile 14, 38, 253, TRUE
	setmetatile 2, 39, 529, TRUE
	setmetatile 8, 39, 529, TRUE
	setmetatile 9, 39, 546, TRUE
	setmetatile 10, 39, 547, TRUE
	setmetatile 11, 39, 548, TRUE
	setmetatile 12, 39, 549, TRUE
	setmetatile 13, 39, 636, FALSE
	setmetatile 14, 39, 263, TRUE
	setmetatile 9, 40, 550, TRUE
	setmetatile 10, 40, 551, TRUE
	setmetatile 11, 40, 552, TRUE
	setmetatile 12, 40, 553, TRUE
	setmetatile 13, 40, 640, FALSE
	setmetatile 14, 40, 554, FALSE
	setmetatile 9, 41, 517, FALSE
	setmetatile 10, 41, 495, FALSE
	setmetatile 11, 41, 555, TRUE
	setmetatile 12, 41, 556, TRUE
	setmetatile 13, 41, 368, FALSE
	setmetatile 14, 41, 496, FALSE
	setmetatile 9, 44, 527, TRUE
	setmetatile 9, 45, 531, TRUE
	return

Smeltkroes_Gym_Vol1_1:
	setmetatile 13, 37, 372, FALSE
	setmetatile 13, 38, 378, FALSE
	setmetatile 13, 39, 384, FALSE
	setmetatile 13, 40, 391, FALSE
	return

Smeltkroes_Gym_Laad1_1:
	setmetatile 3, 32, 489, TRUE
	setmetatile 15, 32, 124, TRUE
	setmetatile 3, 33, 490, TRUE
	setmetatile 15, 33, 538, TRUE
	setmetatile 9, 36, 496, FALSE
	setmetatile 10, 36, 250, FALSE
	setmetatile 11, 36, 539, FALSE
	setmetatile 12, 36, 540, FALSE
	setmetatile 13, 36, 282, FALSE
	setmetatile 14, 36, 517, FALSE
	setmetatile 9, 37, 541, TRUE
	setmetatile 10, 37, 542, TRUE
	setmetatile 11, 37, 543, TRUE
	setmetatile 12, 37, 544, TRUE
	setmetatile 13, 37, 372, FALSE
	setmetatile 14, 37, 495, FALSE
	setmetatile 2, 38, 526, TRUE
	setmetatile 8, 38, 526, TRUE
	setmetatile 9, 38, 452, TRUE
	setmetatile 10, 38, 545, TRUE
	setmetatile 11, 38, 254, TRUE
	setmetatile 12, 38, 255, TRUE
	setmetatile 13, 38, 378, FALSE
	setmetatile 14, 38, 253, TRUE
	setmetatile 2, 39, 529, TRUE
	setmetatile 8, 39, 529, TRUE
	setmetatile 9, 39, 546, TRUE
	setmetatile 10, 39, 547, TRUE
	setmetatile 11, 39, 548, TRUE
	setmetatile 12, 39, 549, TRUE
	setmetatile 13, 39, 384, FALSE
	setmetatile 14, 39, 263, TRUE
	setmetatile 9, 40, 550, TRUE
	setmetatile 10, 40, 551, TRUE
	setmetatile 11, 40, 552, TRUE
	setmetatile 12, 40, 553, TRUE
	setmetatile 13, 40, 391, FALSE
	setmetatile 14, 40, 554, FALSE
	setmetatile 9, 41, 517, FALSE
	setmetatile 10, 41, 495, FALSE
	setmetatile 11, 41, 555, TRUE
	setmetatile 12, 41, 556, TRUE
	setmetatile 13, 41, 368, FALSE
	setmetatile 14, 41, 496, FALSE
	setmetatile 9, 42, 518, FALSE
	setmetatile 10, 42, 166, FALSE
	setmetatile 11, 42, 194, FALSE
	setmetatile 12, 42, 195, FALSE
	setmetatile 13, 42, 166, FALSE
	setmetatile 14, 42, 557, FALSE
	setmetatile 9, 43, 183, FALSE
	setmetatile 10, 43, 174, FALSE
	setmetatile 11, 43, 181, FALSE
	setmetatile 12, 43, 182, FALSE
	setmetatile 13, 43, 183, FALSE
	setmetatile 14, 43, 285, TRUE
	setmetatile 8, 44, 198, TRUE
	setmetatile 9, 44, 527, TRUE
	setmetatile 10, 44, 204, TRUE
	setmetatile 11, 44, 205, TRUE
	setmetatile 12, 44, 206, TRUE
	setmetatile 13, 44, 338, TRUE
	setmetatile 14, 44, 198, TRUE
	setmetatile 8, 45, 530, TRUE
	setmetatile 9, 45, 531, TRUE
	setmetatile 10, 45, 217, TRUE
	setmetatile 11, 45, 215, TRUE
	setmetatile 12, 45, 532, TRUE
	setmetatile 13, 45, 343, TRUE
	setmetatile 14, 45, 216, TRUE
	setmetatile 9, 46, 315, TRUE
	setmetatile 10, 46, 351, FALSE
	setmetatile 11, 46, 558, FALSE
	setmetatile 12, 46, 559, FALSE
	setmetatile 13, 46, 351, FALSE
	setmetatile 14, 46, 315, TRUE
	setmetatile 9, 47, 518, FALSE
	setmetatile 10, 47, 560, FALSE
	setmetatile 11, 47, 561, FALSE
	setmetatile 12, 47, 562, FALSE
	setmetatile 13, 47, 563, FALSE
	setmetatile 14, 47, 564, FALSE
	return

Smeltkroes_Gym_Dicht1_2:
	setmetatile 9, 32, 124, TRUE
	setmetatile 9, 33, 144, TRUE
	setmetatile 3, 36, 278, FALSE
	setmetatile 4, 36, 166, FALSE
	setmetatile 5, 36, 190, TRUE
	setmetatile 6, 36, 191, TRUE
	setmetatile 7, 36, 166, FALSE
	setmetatile 8, 36, 278, FALSE
	setmetatile 3, 37, 183, FALSE
	setmetatile 4, 37, 174, FALSE
	setmetatile 5, 37, 190, TRUE
	setmetatile 6, 37, 191, TRUE
	setmetatile 7, 37, 183, FALSE
	setmetatile 8, 37, 174, FALSE
	setmetatile 3, 38, 208, TRUE
	setmetatile 4, 38, 337, TRUE
	setmetatile 5, 38, 201, TRUE
	setmetatile 6, 38, 202, TRUE
	setmetatile 7, 38, 338, TRUE
	setmetatile 8, 38, 198, TRUE
	setmetatile 3, 39, 260, TRUE
	setmetatile 4, 39, 342, TRUE
	setmetatile 5, 39, 213, TRUE
	setmetatile 6, 39, 214, TRUE
	setmetatile 7, 39, 343, TRUE
	setmetatile 8, 39, 221, TRUE
	setmetatile 3, 40, 315, TRUE
	setmetatile 4, 40, 350, FALSE
	setmetatile 5, 40, 224, TRUE
	setmetatile 6, 40, 225, TRUE
	setmetatile 7, 40, 351, FALSE
	setmetatile 8, 40, 315, TRUE
	setmetatile 3, 41, 278, FALSE
	setmetatile 4, 41, 357, FALSE
	setmetatile 5, 41, 231, TRUE
	setmetatile 6, 41, 232, TRUE
	setmetatile 7, 41, 358, FALSE
	setmetatile 8, 41, 278, FALSE
	setmetatile 14, 44, 198, TRUE
	setmetatile 14, 45, 216, TRUE
	return

Smeltkroes_Gym_Half1_2:
	setmetatile 9, 32, 584, TRUE
	setmetatile 9, 33, 311, TRUE
	setmetatile 3, 36, 598, FALSE
	setmetatile 4, 36, 250, FALSE
	setmetatile 5, 36, 444, TRUE
	setmetatile 6, 36, 445, TRUE
	setmetatile 7, 36, 282, FALSE
	setmetatile 8, 36, 600, FALSE
	setmetatile 3, 37, 368, FALSE
	setmetatile 4, 37, 495, FALSE
	setmetatile 5, 37, 444, TRUE
	setmetatile 6, 37, 445, TRUE
	setmetatile 7, 37, 368, FALSE
	setmetatile 8, 37, 495, FALSE
	setmetatile 3, 38, 591, TRUE
	setmetatile 4, 38, 660, FALSE
	setmetatile 5, 38, 453, TRUE
	setmetatile 6, 38, 454, TRUE
	setmetatile 7, 38, 634, FALSE
	setmetatile 8, 38, 257, TRUE
	setmetatile 3, 39, 661, TRUE
	setmetatile 4, 39, 662, TRUE
	setmetatile 5, 39, 663, TRUE
	setmetatile 6, 39, 462, TRUE
	setmetatile 7, 39, 636, FALSE
	setmetatile 8, 39, 606, TRUE
	setmetatile 3, 40, 389, TRUE
	setmetatile 4, 40, 607, TRUE
	setmetatile 5, 40, 643, FALSE
	setmetatile 6, 40, 644, FALSE
	setmetatile 7, 40, 640, FALSE
	setmetatile 8, 40, 392, TRUE
	setmetatile 3, 41, 600, FALSE
	setmetatile 4, 41, 608, FALSE
	setmetatile 5, 41, 646, FALSE
	setmetatile 6, 41, 647, FALSE
	setmetatile 7, 41, 609, FALSE
	setmetatile 8, 41, 598, FALSE
	setmetatile 14, 44, 585, TRUE
	setmetatile 14, 45, 261, TRUE
	return

Smeltkroes_Gym_Vol1_2:
	setmetatile 4, 37, 601, FALSE
	setmetatile 7, 37, 372, FALSE
	setmetatile 3, 38, 602, TRUE
	setmetatile 4, 38, 603, FALSE
	setmetatile 5, 38, 604, TRUE
	setmetatile 7, 38, 378, FALSE
	setmetatile 3, 39, 594, TRUE
	setmetatile 4, 39, 605, TRUE
	setmetatile 5, 39, 461, TRUE
	setmetatile 7, 39, 384, FALSE
	setmetatile 5, 40, 468, FALSE
	setmetatile 6, 40, 469, FALSE
	setmetatile 7, 40, 391, FALSE
	setmetatile 5, 41, 477, FALSE
	setmetatile 6, 41, 478, FALSE
	return

Smeltkroes_Gym_Laad1_2:
	setmetatile 9, 32, 584, TRUE
	setmetatile 15, 32, 124, TRUE
	setmetatile 9, 33, 311, TRUE
	setmetatile 15, 33, 538, TRUE
	setmetatile 3, 36, 598, FALSE
	setmetatile 4, 36, 250, FALSE
	setmetatile 5, 36, 444, TRUE
	setmetatile 6, 36, 445, TRUE
	setmetatile 7, 36, 282, FALSE
	setmetatile 8, 36, 600, FALSE
	setmetatile 3, 37, 368, FALSE
	setmetatile 4, 37, 601, FALSE
	setmetatile 5, 37, 444, TRUE
	setmetatile 6, 37, 445, TRUE
	setmetatile 7, 37, 372, FALSE
	setmetatile 8, 37, 495, FALSE
	setmetatile 3, 38, 602, TRUE
	setmetatile 4, 38, 603, FALSE
	setmetatile 5, 38, 604, TRUE
	setmetatile 6, 38, 454, TRUE
	setmetatile 7, 38, 378, FALSE
	setmetatile 8, 38, 257, TRUE
	setmetatile 3, 39, 594, TRUE
	setmetatile 4, 39, 605, TRUE
	setmetatile 5, 39, 461, TRUE
	setmetatile 6, 39, 462, TRUE
	setmetatile 7, 39, 384, FALSE
	setmetatile 8, 39, 606, TRUE
	setmetatile 3, 40, 389, TRUE
	setmetatile 4, 40, 607, TRUE
	setmetatile 5, 40, 468, FALSE
	setmetatile 6, 40, 469, FALSE
	setmetatile 7, 40, 391, FALSE
	setmetatile 8, 40, 392, TRUE
	setmetatile 3, 41, 600, FALSE
	setmetatile 4, 41, 608, FALSE
	setmetatile 5, 41, 477, FALSE
	setmetatile 6, 41, 478, FALSE
	setmetatile 7, 41, 609, FALSE
	setmetatile 8, 41, 598, FALSE
	setmetatile 11, 41, 408, TRUE
	setmetatile 12, 41, 409, TRUE
	setmetatile 9, 42, 518, FALSE
	setmetatile 10, 42, 166, FALSE
	setmetatile 11, 42, 194, FALSE
	setmetatile 12, 42, 195, FALSE
	setmetatile 13, 42, 166, FALSE
	setmetatile 14, 42, 557, FALSE
	setmetatile 9, 43, 183, FALSE
	setmetatile 10, 43, 174, FALSE
	setmetatile 11, 43, 181, FALSE
	setmetatile 12, 43, 182, FALSE
	setmetatile 13, 43, 183, FALSE
	setmetatile 14, 43, 285, TRUE
	setmetatile 8, 44, 198, TRUE
	setmetatile 9, 44, 208, TRUE
	setmetatile 10, 44, 204, TRUE
	setmetatile 11, 44, 205, TRUE
	setmetatile 12, 44, 206, TRUE
	setmetatile 13, 44, 338, TRUE
	setmetatile 14, 44, 585, TRUE
	setmetatile 8, 45, 530, TRUE
	setmetatile 9, 45, 595, TRUE
	setmetatile 10, 45, 217, TRUE
	setmetatile 11, 45, 215, TRUE
	setmetatile 12, 45, 532, TRUE
	setmetatile 13, 45, 343, TRUE
	setmetatile 14, 45, 261, TRUE
	setmetatile 9, 46, 315, TRUE
	setmetatile 10, 46, 351, FALSE
	setmetatile 11, 46, 558, FALSE
	setmetatile 12, 46, 559, FALSE
	setmetatile 13, 46, 351, FALSE
	setmetatile 14, 46, 315, TRUE
	setmetatile 9, 47, 518, FALSE
	setmetatile 10, 47, 560, FALSE
	setmetatile 11, 47, 561, FALSE
	setmetatile 12, 47, 562, FALSE
	setmetatile 13, 47, 563, FALSE
	setmetatile 14, 47, 564, FALSE
	return

Smeltkroes_Gym_Dicht2_0:
	setmetatile 8, 13, 124, TRUE
	setmetatile 8, 14, 491, TRUE
	setmetatile 3, 19, 208, TRUE
	setmetatile 9, 19, 208, TRUE
	setmetatile 3, 20, 505, TRUE
	setmetatile 9, 20, 505, TRUE
	setmetatile 10, 22, 279, FALSE
	setmetatile 11, 22, 586, TRUE
	setmetatile 12, 22, 587, TRUE
	setmetatile 13, 22, 364, FALSE
	setmetatile 9, 23, 518, FALSE
	setmetatile 10, 23, 519, TRUE
	setmetatile 11, 23, 520, TRUE
	setmetatile 12, 23, 521, TRUE
	setmetatile 13, 23, 522, TRUE
	setmetatile 14, 23, 518, FALSE
	setmetatile 9, 24, 188, TRUE
	setmetatile 10, 24, 196, TRUE
	setmetatile 11, 24, 523, TRUE
	setmetatile 12, 24, 524, TRUE
	setmetatile 13, 24, 525, TRUE
	setmetatile 14, 24, 166, FALSE
	setmetatile 8, 25, 198, TRUE
	setmetatile 9, 25, 208, TRUE
	setmetatile 10, 25, 200, TRUE
	setmetatile 11, 25, 205, TRUE
	setmetatile 12, 25, 206, TRUE
	setmetatile 13, 25, 528, TRUE
	setmetatile 14, 25, 198, TRUE
	setmetatile 15, 25, 208, TRUE
	setmetatile 8, 26, 530, TRUE
	setmetatile 9, 26, 595, TRUE
	setmetatile 10, 26, 212, TRUE
	setmetatile 11, 26, 215, TRUE
	setmetatile 12, 26, 532, TRUE
	setmetatile 13, 26, 533, TRUE
	setmetatile 14, 26, 216, TRUE
	setmetatile 15, 26, 505, TRUE
	setmetatile 9, 27, 154, TRUE
	setmetatile 10, 27, 153, FALSE
	setmetatile 11, 27, 534, FALSE
	setmetatile 12, 27, 535, FALSE
	setmetatile 13, 27, 226, FALSE
	setmetatile 14, 27, 159, TRUE
	setmetatile 9, 28, 518, FALSE
	setmetatile 10, 28, 166, FALSE
	setmetatile 11, 28, 536, FALSE
	setmetatile 12, 28, 537, FALSE
	setmetatile 13, 28, 166, FALSE
	setmetatile 14, 28, 518, FALSE
	return

Smeltkroes_Gym_Half2_0:
	setmetatile 8, 13, 129, TRUE
	setmetatile 8, 14, 143, TRUE
	setmetatile 3, 19, 199, TRUE
	setmetatile 9, 19, 199, TRUE
	setmetatile 3, 20, 211, TRUE
	setmetatile 9, 20, 211, TRUE
	setmetatile 10, 22, 233, FALSE
	setmetatile 11, 22, 234, TRUE
	setmetatile 12, 22, 235, TRUE
	setmetatile 13, 22, 236, FALSE
	setmetatile 9, 23, 239, FALSE
	setmetatile 10, 23, 240, TRUE
	setmetatile 11, 23, 241, TRUE
	setmetatile 12, 23, 242, TRUE
	setmetatile 13, 23, 243, TRUE
	setmetatile 14, 23, 244, FALSE
	setmetatile 9, 24, 245, TRUE
	setmetatile 10, 24, 246, TRUE
	setmetatile 11, 24, 247, TRUE
	setmetatile 12, 24, 248, TRUE
	setmetatile 13, 24, 249, TRUE
	setmetatile 14, 24, 250, FALSE
	setmetatile 8, 25, 251, TRUE
	setmetatile 9, 25, 252, TRUE
	setmetatile 10, 25, 253, TRUE
	setmetatile 11, 25, 254, TRUE
	setmetatile 12, 25, 255, TRUE
	setmetatile 13, 25, 256, TRUE
	setmetatile 14, 25, 257, TRUE
	setmetatile 15, 25, 199, TRUE
	setmetatile 8, 26, 261, TRUE
	setmetatile 9, 26, 262, TRUE
	setmetatile 10, 26, 263, TRUE
	setmetatile 11, 26, 623, TRUE
	setmetatile 12, 26, 624, TRUE
	setmetatile 13, 26, 266, TRUE
	setmetatile 14, 26, 267, TRUE
	setmetatile 15, 26, 211, TRUE
	setmetatile 9, 27, 271, TRUE
	setmetatile 10, 27, 272, FALSE
	setmetatile 11, 27, 625, TRUE
	setmetatile 12, 27, 626, TRUE
	setmetatile 13, 27, 275, FALSE
	setmetatile 14, 27, 276, TRUE
	setmetatile 9, 28, 244, FALSE
	setmetatile 10, 28, 250, FALSE
	setmetatile 11, 28, 627, TRUE
	setmetatile 12, 28, 628, TRUE
	setmetatile 13, 28, 282, FALSE
	setmetatile 14, 28, 239, FALSE
	return

Smeltkroes_Gym_Vol2_0:
	setmetatile 11, 26, 264, TRUE
	setmetatile 12, 26, 265, TRUE
	setmetatile 11, 27, 273, TRUE
	setmetatile 12, 27, 274, TRUE
	setmetatile 11, 28, 280, TRUE
	setmetatile 12, 28, 281, TRUE
	return

Smeltkroes_Gym_Dicht2_1:
	setmetatile 3, 13, 124, TRUE
	setmetatile 3, 14, 138, TRUE
	setmetatile 11, 16, 171, TRUE
	setmetatile 12, 16, 172, TRUE
	setmetatile 9, 17, 180, FALSE
	setmetatile 10, 17, 174, FALSE
	setmetatile 11, 17, 181, FALSE
	setmetatile 12, 17, 182, FALSE
	setmetatile 13, 17, 183, FALSE
	setmetatile 14, 17, 184, FALSE
	setmetatile 9, 18, 193, TRUE
	setmetatile 10, 18, 166, FALSE
	setmetatile 11, 18, 194, FALSE
	setmetatile 12, 18, 195, FALSE
	setmetatile 13, 18, 166, FALSE
	setmetatile 14, 18, 166, FALSE
	setmetatile 9, 19, 208, TRUE
	setmetatile 10, 19, 204, TRUE
	setmetatile 11, 19, 205, TRUE
	setmetatile 12, 19, 206, TRUE
	setmetatile 13, 19, 207, TRUE
	setmetatile 14, 19, 198, TRUE
	setmetatile 9, 20, 505, TRUE
	setmetatile 10, 20, 217, TRUE
	setmetatile 11, 20, 218, TRUE
	setmetatile 12, 20, 219, TRUE
	setmetatile 13, 20, 220, TRUE
	setmetatile 14, 20, 221, TRUE
	setmetatile 9, 21, 154, TRUE
	setmetatile 10, 21, 227, FALSE
	setmetatile 11, 21, 161, TRUE
	setmetatile 12, 21, 162, TRUE
	setmetatile 13, 21, 228, FALSE
	setmetatile 14, 21, 159, TRUE
	setmetatile 9, 22, 184, FALSE
	setmetatile 10, 22, 279, FALSE
	setmetatile 11, 22, 586, TRUE
	setmetatile 12, 22, 587, TRUE
	setmetatile 13, 22, 364, FALSE
	setmetatile 14, 22, 184, FALSE
	setmetatile 2, 25, 198, TRUE
	setmetatile 9, 25, 208, TRUE
	setmetatile 2, 26, 221, TRUE
	setmetatile 9, 26, 595, TRUE
	return

Smeltkroes_Gym_Half2_1:
	setmetatile 3, 13, 489, TRUE
	setmetatile 3, 14, 490, TRUE
	setmetatile 9, 17, 494, FALSE
	setmetatile 10, 17, 495, FALSE
	setmetatile 11, 17, 648, TRUE
	setmetatile 12, 17, 649, TRUE
	setmetatile 13, 17, 368, FALSE
	setmetatile 14, 17, 496, FALSE
	setmetatile 9, 18, 497, TRUE
	setmetatile 10, 18, 250, FALSE
	setmetatile 11, 18, 650, TRUE
	setmetatile 12, 18, 651, TRUE
	setmetatile 13, 18, 282, FALSE
	setmetatile 14, 18, 250, FALSE
	setmetatile 9, 19, 252, TRUE
	setmetatile 10, 19, 633, FALSE
	setmetatile 11, 19, 254, TRUE
	setmetatile 12, 19, 255, TRUE
	setmetatile 13, 19, 652, FALSE
	setmetatile 14, 19, 653, TRUE
	setmetatile 9, 20, 506, TRUE
	setmetatile 10, 20, 635, FALSE
	setmetatile 11, 20, 507, TRUE
	setmetatile 12, 20, 654, TRUE
	setmetatile 13, 20, 655, TRUE
	setmetatile 14, 20, 656, TRUE
	setmetatile 9, 21, 271, TRUE
	setmetatile 10, 21, 657, FALSE
	setmetatile 11, 21, 100, TRUE
	setmetatile 12, 21, 101, TRUE
	setmetatile 13, 21, 512, TRUE
	setmetatile 14, 21, 276, TRUE
	setmetatile 9, 22, 496, FALSE
	setmetatile 10, 22, 513, FALSE
	setmetatile 11, 22, 514, TRUE
	setmetatile 12, 22, 515, TRUE
	setmetatile 13, 22, 516, FALSE
	setmetatile 14, 22, 517, FALSE
	setmetatile 2, 25, 526, TRUE
	setmetatile 9, 25, 527, TRUE
	setmetatile 2, 26, 529, TRUE
	setmetatile 9, 26, 531, TRUE
	return

Smeltkroes_Gym_Vol2_1:
	setmetatile 11, 16, 492, TRUE
	setmetatile 12, 16, 493, TRUE
	setmetatile 11, 17, 273, TRUE
	setmetatile 12, 17, 274, TRUE
	setmetatile 10, 18, 498, FALSE
	setmetatile 11, 18, 499, TRUE
	setmetatile 12, 18, 500, TRUE
	setmetatile 13, 18, 501, FALSE
	setmetatile 10, 19, 377, FALSE
	setmetatile 12, 19, 502, TRUE
	setmetatile 13, 19, 503, FALSE
	setmetatile 14, 19, 504, TRUE
	setmetatile 10, 20, 383, FALSE
	setmetatile 12, 20, 508, TRUE
	setmetatile 13, 20, 509, TRUE
	setmetatile 14, 20, 510, TRUE
	setmetatile 10, 21, 511, FALSE
	return

Smeltkroes_Gym_Laad2_1:
	setmetatile 3, 13, 489, TRUE
	setmetatile 8, 13, 124, TRUE
	setmetatile 3, 14, 490, TRUE
	setmetatile 8, 14, 491, TRUE
	setmetatile 11, 16, 492, TRUE
	setmetatile 12, 16, 493, TRUE
	setmetatile 9, 17, 494, FALSE
	setmetatile 10, 17, 495, FALSE
	setmetatile 11, 17, 273, TRUE
	setmetatile 12, 17, 274, TRUE
	setmetatile 13, 17, 368, FALSE
	setmetatile 14, 17, 496, FALSE
	setmetatile 9, 18, 497, TRUE
	setmetatile 10, 18, 498, FALSE
	setmetatile 11, 18, 499, TRUE
	setmetatile 12, 18, 500, TRUE
	setmetatile 13, 18, 501, FALSE
	setmetatile 14, 18, 250, FALSE
	setmetatile 3, 19, 208, TRUE
	setmetatile 9, 19, 252, TRUE
	setmetatile 10, 19, 377, FALSE
	setmetatile 11, 19, 254, TRUE
	setmetatile 12, 19, 502, TRUE
	setmetatile 13, 19, 503, FALSE
	setmetatile 14, 19, 504, TRUE
	setmetatile 3, 20, 505, TRUE
	setmetatile 9, 20, 506, TRUE
	setmetatile 10, 20, 383, FALSE
	setmetatile 11, 20, 507, TRUE
	setmetatile 12, 20, 508, TRUE
	setmetatile 13, 20, 509, TRUE
	setmetatile 14, 20, 510, TRUE
	setmetatile 9, 21, 271, TRUE
	setmetatile 10, 21, 511, FALSE
	setmetatile 11, 21, 100, TRUE
	setmetatile 12, 21, 101, TRUE
	setmetatile 13, 21, 512, TRUE
	setmetatile 14, 21, 276, TRUE
	setmetatile 9, 22, 496, FALSE
	setmetatile 10, 22, 513, FALSE
	setmetatile 11, 22, 514, TRUE
	setmetatile 12, 22, 515, TRUE
	setmetatile 13, 22, 516, FALSE
	setmetatile 14, 22, 517, FALSE
	setmetatile 9, 23, 518, FALSE
	setmetatile 10, 23, 519, TRUE
	setmetatile 11, 23, 520, TRUE
	setmetatile 12, 23, 521, TRUE
	setmetatile 13, 23, 522, TRUE
	setmetatile 14, 23, 518, FALSE
	setmetatile 9, 24, 188, TRUE
	setmetatile 10, 24, 196, TRUE
	setmetatile 11, 24, 523, TRUE
	setmetatile 12, 24, 524, TRUE
	setmetatile 13, 24, 525, TRUE
	setmetatile 14, 24, 166, FALSE
	setmetatile 2, 25, 526, TRUE
	setmetatile 8, 25, 198, TRUE
	setmetatile 9, 25, 527, TRUE
	setmetatile 10, 25, 200, TRUE
	setmetatile 11, 25, 205, TRUE
	setmetatile 12, 25, 206, TRUE
	setmetatile 13, 25, 528, TRUE
	setmetatile 14, 25, 198, TRUE
	setmetatile 15, 25, 208, TRUE
	setmetatile 2, 26, 529, TRUE
	setmetatile 8, 26, 530, TRUE
	setmetatile 9, 26, 531, TRUE
	setmetatile 10, 26, 212, TRUE
	setmetatile 11, 26, 215, TRUE
	setmetatile 12, 26, 532, TRUE
	setmetatile 13, 26, 533, TRUE
	setmetatile 14, 26, 216, TRUE
	setmetatile 15, 26, 505, TRUE
	setmetatile 9, 27, 154, TRUE
	setmetatile 10, 27, 153, FALSE
	setmetatile 11, 27, 534, FALSE
	setmetatile 12, 27, 535, FALSE
	setmetatile 13, 27, 226, FALSE
	setmetatile 14, 27, 159, TRUE
	setmetatile 9, 28, 518, FALSE
	setmetatile 10, 28, 166, FALSE
	setmetatile 11, 28, 536, FALSE
	setmetatile 12, 28, 537, FALSE
	setmetatile 13, 28, 166, FALSE
	setmetatile 14, 28, 518, FALSE
	return

Smeltkroes_Gym_Dicht2_2:
	setmetatile 9, 13, 124, TRUE
	setmetatile 9, 14, 144, TRUE
	setmetatile 8, 19, 198, TRUE
	setmetatile 8, 20, 216, TRUE
	setmetatile 3, 23, 238, FALSE
	setmetatile 4, 23, 174, FALSE
	setmetatile 5, 23, 190, TRUE
	setmetatile 6, 23, 191, TRUE
	setmetatile 7, 23, 183, FALSE
	setmetatile 8, 23, 238, FALSE
	setmetatile 3, 24, 193, TRUE
	setmetatile 4, 24, 166, FALSE
	setmetatile 5, 24, 190, TRUE
	setmetatile 6, 24, 191, TRUE
	setmetatile 7, 24, 166, FALSE
	setmetatile 8, 24, 193, TRUE
	setmetatile 3, 25, 208, TRUE
	setmetatile 4, 25, 204, TRUE
	setmetatile 5, 25, 201, TRUE
	setmetatile 6, 25, 202, TRUE
	setmetatile 7, 25, 207, TRUE
	setmetatile 8, 25, 198, TRUE
	setmetatile 14, 25, 198, TRUE
	setmetatile 3, 26, 260, TRUE
	setmetatile 4, 26, 217, TRUE
	setmetatile 5, 26, 213, TRUE
	setmetatile 6, 26, 214, TRUE
	setmetatile 7, 26, 220, TRUE
	setmetatile 8, 26, 530, TRUE
	setmetatile 14, 26, 216, TRUE
	setmetatile 3, 27, 154, TRUE
	setmetatile 4, 27, 227, FALSE
	setmetatile 5, 27, 270, TRUE
	setmetatile 6, 27, 225, TRUE
	setmetatile 7, 27, 228, FALSE
	setmetatile 8, 27, 159, TRUE
	setmetatile 3, 28, 278, FALSE
	setmetatile 4, 28, 279, FALSE
	setmetatile 5, 28, 190, TRUE
	setmetatile 6, 28, 191, TRUE
	setmetatile 7, 28, 279, FALSE
	setmetatile 8, 28, 278, FALSE
	return

Smeltkroes_Gym_Half2_2:
	setmetatile 9, 13, 584, TRUE
	setmetatile 9, 14, 311, TRUE
	setmetatile 8, 19, 585, TRUE
	setmetatile 8, 20, 261, TRUE
	setmetatile 3, 23, 588, FALSE
	setmetatile 4, 23, 495, FALSE
	setmetatile 5, 23, 444, TRUE
	setmetatile 6, 23, 445, TRUE
	setmetatile 7, 23, 368, FALSE
	setmetatile 8, 23, 589, FALSE
	setmetatile 3, 24, 497, TRUE
	setmetatile 4, 24, 250, FALSE
	setmetatile 5, 24, 444, TRUE
	setmetatile 6, 24, 445, TRUE
	setmetatile 7, 24, 282, FALSE
	setmetatile 8, 24, 590, TRUE
	setmetatile 3, 25, 591, TRUE
	setmetatile 4, 25, 633, FALSE
	setmetatile 5, 25, 453, TRUE
	setmetatile 6, 25, 454, TRUE
	setmetatile 7, 25, 652, FALSE
	setmetatile 8, 25, 257, TRUE
	setmetatile 14, 25, 585, TRUE
	setmetatile 3, 26, 594, TRUE
	setmetatile 4, 26, 635, FALSE
	setmetatile 5, 26, 461, TRUE
	setmetatile 6, 26, 658, TRUE
	setmetatile 7, 26, 655, TRUE
	setmetatile 8, 26, 659, TRUE
	setmetatile 14, 26, 261, TRUE
	setmetatile 3, 27, 271, TRUE
	setmetatile 4, 27, 657, FALSE
	setmetatile 5, 27, 596, TRUE
	setmetatile 6, 27, 597, TRUE
	setmetatile 7, 27, 512, TRUE
	setmetatile 8, 27, 276, TRUE
	setmetatile 3, 28, 598, FALSE
	setmetatile 4, 28, 513, FALSE
	setmetatile 5, 28, 444, TRUE
	setmetatile 6, 28, 445, TRUE
	setmetatile 7, 28, 599, FALSE
	setmetatile 8, 28, 600, FALSE
	return

Smeltkroes_Gym_Vol2_2:
	setmetatile 4, 24, 498, FALSE
	setmetatile 7, 24, 501, FALSE
	setmetatile 4, 25, 377, FALSE
	setmetatile 6, 25, 592, TRUE
	setmetatile 7, 25, 503, FALSE
	setmetatile 8, 25, 593, TRUE
	setmetatile 4, 26, 383, FALSE
	setmetatile 6, 26, 462, TRUE
	setmetatile 7, 26, 509, TRUE
	setmetatile 8, 26, 574, TRUE
	setmetatile 4, 27, 511, FALSE
	return

Smeltkroes_Gym_Laad2_2:
	setmetatile 8, 13, 124, TRUE
	setmetatile 9, 13, 584, TRUE
	setmetatile 8, 14, 491, TRUE
	setmetatile 9, 14, 311, TRUE
	setmetatile 3, 19, 208, TRUE
	setmetatile 8, 19, 585, TRUE
	setmetatile 9, 19, 208, TRUE
	setmetatile 3, 20, 505, TRUE
	setmetatile 8, 20, 261, TRUE
	setmetatile 9, 20, 505, TRUE
	setmetatile 10, 22, 279, FALSE
	setmetatile 11, 22, 586, TRUE
	setmetatile 12, 22, 587, TRUE
	setmetatile 13, 22, 364, FALSE
	setmetatile 3, 23, 588, FALSE
	setmetatile 4, 23, 495, FALSE
	setmetatile 5, 23, 444, TRUE
	setmetatile 6, 23, 445, TRUE
	setmetatile 7, 23, 368, FALSE
	setmetatile 8, 23, 589, FALSE
	setmetatile 9, 23, 518, FALSE
	setmetatile 10, 23, 519, TRUE
	setmetatile 11, 23, 520, TRUE
	setmetatile 12, 23, 521, TRUE
	setmetatile 13, 23, 522, TRUE
	setmetatile 14, 23, 518, FALSE
	setmetatile 3, 24, 497, TRUE
	setmetatile 4, 24, 498, FALSE
	setmetatile 5, 24, 444, TRUE
	setmetatile 6, 24, 445, TRUE
	setmetatile 7, 24, 501, FALSE
	setmetatile 8, 24, 590, TRUE
	setmetatile 9, 24, 188, TRUE
	setmetatile 10, 24, 196, TRUE
	setmetatile 11, 24, 523, TRUE
	setmetatile 12, 24, 524, TRUE
	setmetatile 13, 24, 525, TRUE
	setmetatile 14, 24, 166, FALSE
	setmetatile 3, 25, 591, TRUE
	setmetatile 4, 25, 377, FALSE
	setmetatile 5, 25, 453, TRUE
	setmetatile 6, 25, 592, TRUE
	setmetatile 7, 25, 503, FALSE
	setmetatile 8, 25, 593, TRUE
	setmetatile 9, 25, 208, TRUE
	setmetatile 10, 25, 200, TRUE
	setmetatile 11, 25, 205, TRUE
	setmetatile 12, 25, 206, TRUE
	setmetatile 13, 25, 528, TRUE
	setmetatile 14, 25, 585, TRUE
	setmetatile 15, 25, 208, TRUE
	setmetatile 3, 26, 594, TRUE
	setmetatile 4, 26, 383, FALSE
	setmetatile 5, 26, 461, TRUE
	setmetatile 6, 26, 462, TRUE
	setmetatile 7, 26, 509, TRUE
	setmetatile 8, 26, 574, TRUE
	setmetatile 9, 26, 595, TRUE
	setmetatile 10, 26, 212, TRUE
	setmetatile 11, 26, 215, TRUE
	setmetatile 12, 26, 532, TRUE
	setmetatile 13, 26, 533, TRUE
	setmetatile 14, 26, 261, TRUE
	setmetatile 15, 26, 505, TRUE
	setmetatile 3, 27, 271, TRUE
	setmetatile 4, 27, 511, FALSE
	setmetatile 5, 27, 596, TRUE
	setmetatile 6, 27, 597, TRUE
	setmetatile 7, 27, 512, TRUE
	setmetatile 8, 27, 276, TRUE
	setmetatile 9, 27, 154, TRUE
	setmetatile 10, 27, 153, FALSE
	setmetatile 11, 27, 534, FALSE
	setmetatile 12, 27, 535, FALSE
	setmetatile 13, 27, 226, FALSE
	setmetatile 14, 27, 159, TRUE
	setmetatile 3, 28, 598, FALSE
	setmetatile 4, 28, 513, FALSE
	setmetatile 5, 28, 444, TRUE
	setmetatile 6, 28, 445, TRUE
	setmetatile 7, 28, 599, FALSE
	setmetatile 8, 28, 600, FALSE
	setmetatile 9, 28, 518, FALSE
	setmetatile 10, 28, 166, FALSE
	setmetatile 11, 28, 536, FALSE
	setmetatile 12, 28, 537, FALSE
	setmetatile 13, 28, 166, FALSE
	setmetatile 14, 28, 518, FALSE
	return

Smeltkroes_Gym_Dicht2_3:
	setmetatile 15, 13, 124, TRUE
	setmetatile 15, 14, 150, TRUE
	setmetatile 3, 17, 175, FALSE
	setmetatile 4, 17, 176, FALSE
	setmetatile 5, 17, 177, FALSE
	setmetatile 6, 17, 177, FALSE
	setmetatile 7, 17, 178, FALSE
	setmetatile 8, 17, 179, FALSE
	setmetatile 3, 18, 188, TRUE
	setmetatile 4, 18, 189, TRUE
	setmetatile 5, 18, 190, TRUE
	setmetatile 6, 18, 191, TRUE
	setmetatile 7, 18, 188, TRUE
	setmetatile 8, 18, 192, TRUE
	setmetatile 2, 19, 198, TRUE
	setmetatile 3, 19, 208, TRUE
	setmetatile 4, 19, 200, TRUE
	setmetatile 5, 19, 201, TRUE
	setmetatile 6, 19, 202, TRUE
	setmetatile 7, 19, 203, TRUE
	setmetatile 8, 19, 198, TRUE
	setmetatile 15, 19, 208, TRUE
	setmetatile 2, 20, 210, TRUE
	setmetatile 3, 20, 505, TRUE
	setmetatile 4, 20, 212, TRUE
	setmetatile 5, 20, 213, TRUE
	setmetatile 6, 20, 214, TRUE
	setmetatile 7, 20, 215, TRUE
	setmetatile 8, 20, 216, TRUE
	setmetatile 15, 20, 222, TRUE
	setmetatile 3, 21, 154, TRUE
	setmetatile 4, 21, 153, FALSE
	setmetatile 5, 21, 224, TRUE
	setmetatile 6, 21, 225, TRUE
	setmetatile 7, 21, 226, FALSE
	setmetatile 8, 21, 159, TRUE
	setmetatile 3, 22, 175, FALSE
	setmetatile 4, 22, 166, FALSE
	setmetatile 5, 22, 231, TRUE
	setmetatile 6, 22, 232, TRUE
	setmetatile 7, 22, 166, FALSE
	setmetatile 8, 22, 175, FALSE
	return

Smeltkroes_Gym_Half2_3:
	setmetatile 15, 13, 610, TRUE
	setmetatile 15, 14, 311, TRUE
	setmetatile 3, 17, 611, FALSE
	setmetatile 4, 17, 612, FALSE
	setmetatile 5, 17, 613, FALSE
	setmetatile 6, 17, 613, FALSE
	setmetatile 7, 17, 614, FALSE
	setmetatile 8, 17, 615, FALSE
	setmetatile 3, 18, 245, TRUE
	setmetatile 4, 18, 616, TRUE
	setmetatile 5, 18, 444, TRUE
	setmetatile 6, 18, 445, TRUE
	setmetatile 7, 18, 245, TRUE
	setmetatile 8, 18, 617, TRUE
	setmetatile 2, 19, 618, TRUE
	setmetatile 3, 19, 252, TRUE
	setmetatile 4, 19, 253, TRUE
	setmetatile 5, 19, 453, TRUE
	setmetatile 6, 19, 454, TRUE
	setmetatile 7, 19, 619, TRUE
	setmetatile 8, 19, 257, TRUE
	setmetatile 15, 19, 620, TRUE
	setmetatile 2, 20, 261, TRUE
	setmetatile 3, 20, 506, TRUE
	setmetatile 4, 20, 263, TRUE
	setmetatile 5, 20, 461, TRUE
	setmetatile 6, 20, 462, TRUE
	setmetatile 7, 20, 621, TRUE
	setmetatile 8, 20, 267, TRUE
	setmetatile 15, 20, 211, TRUE
	setmetatile 3, 21, 271, TRUE
	setmetatile 4, 21, 272, FALSE
	setmetatile 5, 21, 643, FALSE
	setmetatile 6, 21, 644, FALSE
	setmetatile 7, 21, 275, FALSE
	setmetatile 8, 21, 276, TRUE
	setmetatile 3, 22, 622, FALSE
	setmetatile 4, 22, 250, FALSE
	setmetatile 5, 22, 646, FALSE
	setmetatile 6, 22, 647, FALSE
	setmetatile 7, 22, 282, FALSE
	setmetatile 8, 22, 611, FALSE
	return

Smeltkroes_Gym_Vol2_3:
	setmetatile 5, 21, 468, FALSE
	setmetatile 6, 21, 469, FALSE
	setmetatile 5, 22, 477, FALSE
	setmetatile 6, 22, 478, FALSE
	return

Smeltkroes_Gym_Laad2_3:
	setmetatile 8, 13, 124, TRUE
	setmetatile 15, 13, 610, TRUE
	setmetatile 8, 14, 491, TRUE
	setmetatile 15, 14, 311, TRUE
	setmetatile 3, 17, 611, FALSE
	setmetatile 4, 17, 612, FALSE
	setmetatile 5, 17, 613, FALSE
	setmetatile 6, 17, 613, FALSE
	setmetatile 7, 17, 614, FALSE
	setmetatile 8, 17, 615, FALSE
	setmetatile 3, 18, 245, TRUE
	setmetatile 4, 18, 616, TRUE
	setmetatile 5, 18, 444, TRUE
	setmetatile 6, 18, 445, TRUE
	setmetatile 7, 18, 245, TRUE
	setmetatile 8, 18, 617, TRUE
	setmetatile 2, 19, 618, TRUE
	setmetatile 3, 19, 252, TRUE
	setmetatile 4, 19, 253, TRUE
	setmetatile 5, 19, 453, TRUE
	setmetatile 6, 19, 454, TRUE
	setmetatile 7, 19, 619, TRUE
	setmetatile 8, 19, 257, TRUE
	setmetatile 9, 19, 208, TRUE
	setmetatile 15, 19, 620, TRUE
	setmetatile 2, 20, 261, TRUE
	setmetatile 3, 20, 506, TRUE
	setmetatile 4, 20, 263, TRUE
	setmetatile 5, 20, 461, TRUE
	setmetatile 6, 20, 462, TRUE
	setmetatile 7, 20, 621, TRUE
	setmetatile 8, 20, 267, TRUE
	setmetatile 9, 20, 505, TRUE
	setmetatile 15, 20, 211, TRUE
	setmetatile 3, 21, 271, TRUE
	setmetatile 4, 21, 272, FALSE
	setmetatile 5, 21, 468, FALSE
	setmetatile 6, 21, 469, FALSE
	setmetatile 7, 21, 275, FALSE
	setmetatile 8, 21, 276, TRUE
	setmetatile 3, 22, 622, FALSE
	setmetatile 4, 22, 250, FALSE
	setmetatile 5, 22, 477, FALSE
	setmetatile 6, 22, 478, FALSE
	setmetatile 7, 22, 282, FALSE
	setmetatile 8, 22, 611, FALSE
	setmetatile 10, 22, 279, FALSE
	setmetatile 11, 22, 586, TRUE
	setmetatile 12, 22, 587, TRUE
	setmetatile 13, 22, 364, FALSE
	setmetatile 9, 23, 518, FALSE
	setmetatile 10, 23, 519, TRUE
	setmetatile 11, 23, 520, TRUE
	setmetatile 12, 23, 521, TRUE
	setmetatile 13, 23, 522, TRUE
	setmetatile 14, 23, 518, FALSE
	setmetatile 9, 24, 188, TRUE
	setmetatile 10, 24, 196, TRUE
	setmetatile 11, 24, 523, TRUE
	setmetatile 12, 24, 524, TRUE
	setmetatile 13, 24, 525, TRUE
	setmetatile 14, 24, 166, FALSE
	setmetatile 8, 25, 198, TRUE
	setmetatile 9, 25, 208, TRUE
	setmetatile 10, 25, 200, TRUE
	setmetatile 11, 25, 205, TRUE
	setmetatile 12, 25, 206, TRUE
	setmetatile 13, 25, 528, TRUE
	setmetatile 14, 25, 198, TRUE
	setmetatile 15, 25, 208, TRUE
	setmetatile 8, 26, 530, TRUE
	setmetatile 9, 26, 595, TRUE
	setmetatile 10, 26, 212, TRUE
	setmetatile 11, 26, 215, TRUE
	setmetatile 12, 26, 532, TRUE
	setmetatile 13, 26, 533, TRUE
	setmetatile 14, 26, 216, TRUE
	setmetatile 15, 26, 505, TRUE
	setmetatile 9, 27, 154, TRUE
	setmetatile 10, 27, 153, FALSE
	setmetatile 11, 27, 534, FALSE
	setmetatile 12, 27, 535, FALSE
	setmetatile 13, 27, 226, FALSE
	setmetatile 14, 27, 159, TRUE
	setmetatile 9, 28, 518, FALSE
	setmetatile 10, 28, 166, FALSE
	setmetatile 11, 28, 536, FALSE
	setmetatile 12, 28, 537, FALSE
	setmetatile 13, 28, 166, FALSE
	setmetatile 14, 28, 518, FALSE
	return

Smeltkroes_Gym_Sluit0:
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_Sluit0_1
	goto Smeltkroes_Gym_Sluit0_0

Smeltkroes_Gym_Sluit0_0:
	call Smeltkroes_Gym_Dicht0_0
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	delay 16
	return

Smeltkroes_Gym_Sluit0_1:
	clearflag FLAG_DAKRAAM_ZAAL1_LUIK2
	call Smeltkroes_Gym_Dicht0_1
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	delay 16
	return

Smeltkroes_Gym_Sluit1:
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_Sluit1_1
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_Sluit1_2
	goto Smeltkroes_Gym_Sluit1_0

Smeltkroes_Gym_Sluit1_0:
	call Smeltkroes_Gym_Dicht1_0
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	delay 16
	return

Smeltkroes_Gym_Sluit1_1:
	clearflag FLAG_DAKRAAM_ZAAL2_LUIK2
	call Smeltkroes_Gym_Dicht1_1
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	delay 16
	return

Smeltkroes_Gym_Sluit1_2:
	clearflag FLAG_DAKRAAM_ZAAL2_LUIK3
	call Smeltkroes_Gym_Dicht1_2
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	call_if_eq VAR_TEMP_2, 3804, Smeltkroes_Gym_Omlaag
	delay 16
	return

Smeltkroes_Gym_Sluit2:
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_Sluit2_1
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_Sluit2_2
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_Sluit2_3
	goto Smeltkroes_Gym_Sluit2_0

Smeltkroes_Gym_Sluit2_0:
	call Smeltkroes_Gym_Dicht2_0
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	delay 16
	return

Smeltkroes_Gym_Sluit2_1:
	clearflag FLAG_DAKRAAM_ZAAL3_LUIK2
	call Smeltkroes_Gym_Dicht2_1
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	call_if_eq VAR_TEMP_2, 1913, Smeltkroes_Gym_Omlaag
	delay 16
	return

Smeltkroes_Gym_Sluit2_2:
	clearflag FLAG_DAKRAAM_ZAAL3_LUIK3
	call Smeltkroes_Gym_Dicht2_2
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	call_if_eq VAR_TEMP_2, 2507, Smeltkroes_Gym_Omlaag
	delay 16
	return

Smeltkroes_Gym_Sluit2_3:
	clearflag FLAG_DAKRAAM_ZAAL3_LUIK4
	call Smeltkroes_Gym_Dicht2_3
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	delay 16
	return

Smeltkroes_Gym_Omlaag:
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omlaag
	waitmovement 0
	return

Smeltkroes_Gym_Movement_Omlaag:
	lock_facing_direction
	walk_down
	walk_down
	unlock_facing_direction
	step_end

Smeltkroes_Gym_Movement_Omhoog:
	lock_facing_direction
	walk_up
	unlock_facing_direction
	step_end

Smeltkroes_Gym_EventScript_Touw0::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_Touw0Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw0Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw0Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw0Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw0Kijk:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw0Terug:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw1::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw1Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw1Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL1_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw1Kijk:
	walk_faster_right
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw1Terug:
	walk_faster_left
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw2::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_Touw2Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw2Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw2Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw2Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw2Kijk:
	walk_faster_right
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw2Terug:
	walk_faster_left
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw3::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_Touw3Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw3Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw3Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw3Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw3Kijk:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw3Terug:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw4::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw4Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw4Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL1_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw4Kijk:
	walk_faster_left
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw4Terug:
	walk_faster_right
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw5::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw5Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw5Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL1_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw5Kijk:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw5Terug:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw6::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw6Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw6Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw6Kijk:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw6Terug:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw7::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_Touw7Trek
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_Touw7Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw7Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw7Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw7Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw7Kijk:
	walk_faster_right
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw7Terug:
	walk_faster_left
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw8::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw8Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_2
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_2
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw8Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK3
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw8Kijk:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw8Terug:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw9::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	goto_if_eq VAR_TEMP_2, 4004, Smeltkroes_Gym_EventScript_Touw9Mee
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw9Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_2
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_2
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw9Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK3
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw9Mee:
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_2
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_2
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	setflag FLAG_DAKRAAM_ZAAL2_LUIK3
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw9Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw9Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw10::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw10Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw10Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw10Kijk:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw10Terug:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw11::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw11Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw11Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw11Kijk:
	walk_faster_right
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw11Terug:
	walk_faster_left
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw12::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw12Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw12Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw12Kijk:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw12Terug:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw13::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw13Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_2
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_2
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw13Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK3
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw13Kijk:
	walk_faster_left
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw13Terug:
	walk_faster_right
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw14::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_Touw14Trek
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_Touw14Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw14Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw14Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw14Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw14Kijk:
	walk_faster_left
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw14Terug:
	walk_faster_right
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw15::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw15Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_2
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_2
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw15Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK3
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw15Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw15Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw16::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw16Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw16Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw16Kijk:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw16Terug:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw17::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_Touw17Trek
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_EventScript_Touw17Trek
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_Touw17Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw17Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw17Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw17Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw17Kijk:
	walk_faster_right
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw17Terug:
	walk_faster_left
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw18::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw18Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw18Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw18Kijk:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw18Terug:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw19::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_Touw19Trek
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_EventScript_Touw19Trek
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_Touw19Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw19Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw19Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw19Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw19Kijk:
	walk_faster_left
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw19Terug:
	walk_faster_right
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw20::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw20Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_2
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_2
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw20Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK3
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw20Kijk:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw20Terug:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw21::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_Touw21Trek
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_EventScript_Touw21Trek
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_Touw21Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw21Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw21Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw21Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw21Kijk:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw21Terug:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw22::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw22Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_3
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_3
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw22Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw22Kijk:
	walk_faster_right
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw22Terug:
	walk_faster_left
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw23::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_Touw23Trek
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_EventScript_Touw23Trek
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_Touw23Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw23Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw23Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw23Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw23Kijk:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw23Terug:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw24::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw24Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_2
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_2
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw24Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK3
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw24Kijk:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw24Terug:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw25::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	goto_if_eq VAR_TEMP_2, 2113, Smeltkroes_Gym_EventScript_Touw25Mee
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw25Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw25Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw25Mee:
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_1
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_1
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	setflag FLAG_DAKRAAM_ZAAL3_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw25Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw25Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw26::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw26Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_3
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_3
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw26Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw26Kijk:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw26Terug:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw27::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw27Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw27Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw27Kijk:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw27Terug:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw28::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw28Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_2
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_2
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw28Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK3
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw28Kijk:
	walk_faster_left
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw28Terug:
	walk_faster_right
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw29::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_Touw29Trek
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK3, Smeltkroes_Gym_EventScript_Touw29Trek
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_Touw29Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw29Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw29Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw29Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw29Kijk:
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw29Terug:
	walk_faster_left
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw30::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw30Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_3
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_3
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw30Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw30Kijk:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw30Terug:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_Plaats:
	setvar VAR_TEMP_2, 0
	call_if_eq VAR_TEMP_1, 19, Smeltkroes_Gym_Plaats19
	call_if_eq VAR_TEMP_1, 21, Smeltkroes_Gym_Plaats21
	call_if_eq VAR_TEMP_1, 25, Smeltkroes_Gym_Plaats25
	call_if_eq VAR_TEMP_1, 27, Smeltkroes_Gym_Plaats27
	call_if_eq VAR_TEMP_1, 38, Smeltkroes_Gym_Plaats38
	call_if_eq VAR_TEMP_1, 40, Smeltkroes_Gym_Plaats40
	return

Smeltkroes_Gym_Plaats19:
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats19_13
	return

Smeltkroes_Gym_Plaats21:
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats21_13
	return

Smeltkroes_Gym_Plaats25:
	call_if_eq VAR_TEMP_0, 7, Smeltkroes_Gym_Plaats25_7
	return

Smeltkroes_Gym_Plaats27:
	call_if_eq VAR_TEMP_0, 7, Smeltkroes_Gym_Plaats27_7
	return

Smeltkroes_Gym_Plaats38:
	call_if_eq VAR_TEMP_0, 4, Smeltkroes_Gym_Plaats38_4
	return

Smeltkroes_Gym_Plaats40:
	call_if_eq VAR_TEMP_0, 4, Smeltkroes_Gym_Plaats40_4
	return

Smeltkroes_Gym_Plaats38_4:
	setvar VAR_TEMP_2, 3804
	return

Smeltkroes_Gym_Plaats40_4:
	setvar VAR_TEMP_2, 4004
	return

Smeltkroes_Gym_Plaats25_7:
	setvar VAR_TEMP_2, 2507
	return

Smeltkroes_Gym_Plaats27_7:
	setvar VAR_TEMP_2, 2707
	return

Smeltkroes_Gym_Plaats19_13:
	setvar VAR_TEMP_2, 1913
	return

Smeltkroes_Gym_Plaats21_13:
	setvar VAR_TEMP_2, 2113
	return

Smeltkroes_Gym_EventScript_AlOpen::
	msgbox Smeltkroes_Gym_Text_AlOpen, MSGBOX_DEFAULT
	releaseall
	end

Smeltkroes_Gym_EventScript_Bel0::
	lockall
	msgbox Smeltkroes_Gym_Text_Bel, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Smeltkroes_Gym_EventScript_Niet
	playse SE_M_HEAL_BELL
	delay 30
	clearflag FLAG_DAKRAAM_ZAAL1_LUIK2
	warp MAP_SMELTKROES_GYM, 2, 62
	waitstate
	releaseall
	end

Smeltkroes_Gym_EventScript_Bel1::
	lockall
	msgbox Smeltkroes_Gym_Text_Bel, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Smeltkroes_Gym_EventScript_Niet
	playse SE_M_HEAL_BELL
	delay 30
	clearflag FLAG_DAKRAAM_ZAAL2_LUIK2
	clearflag FLAG_DAKRAAM_ZAAL2_LUIK3
	warp MAP_SMELTKROES_GYM, 15, 49
	waitstate
	releaseall
	end

Smeltkroes_Gym_EventScript_Bel2::
	lockall
	msgbox Smeltkroes_Gym_Text_Bel, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, Smeltkroes_Gym_EventScript_Niet
	playse SE_M_HEAL_BELL
	delay 30
	clearflag FLAG_DAKRAAM_ZAAL3_LUIK2
	clearflag FLAG_DAKRAAM_ZAAL3_LUIK3
	clearflag FLAG_DAKRAAM_ZAAL3_LUIK4
	warp MAP_SMELTKROES_GYM, 2, 30
	waitstate
	releaseall
	end

Smeltkroes_Gym_EventScript_Niet::
	releaseall
	end

Smeltkroes_Gym_EventScript_WortelIn::
	lockall
	goto_if_unset FLAG_DAKRAAM_KLAAR, Smeltkroes_Gym_EventScript_Vast
	playse SE_M_DIG
	warp MAP_SMELTKROES_GYM, 14, 6
	waitstate
	releaseall
	end

Smeltkroes_Gym_EventScript_Vast::
	msgbox Smeltkroes_Gym_Text_Vast, MSGBOX_DEFAULT
	releaseall
	end

Smeltkroes_Gym_EventScript_WortelUit::
	lockall
	setflag FLAG_DAKRAAM_KLAAR
	playse SE_M_DIG
	warp MAP_SMELTKROES_GYM, 1, 60
	waitstate
	releaseall
	end

Smeltkroes_Gym_EventScript_Npc1::
	msgbox Smeltkroes_Gym_Text_Npc1, MSGBOX_NPC
	end

Smeltkroes_Gym_EventScript_Npc2::
	msgbox Smeltkroes_Gym_Text_Npc2, MSGBOX_NPC
	end

Smeltkroes_Gym_EventScript_Npc3::
	msgbox Smeltkroes_Gym_Text_Npc3, MSGBOX_NPC
	end

Smeltkroes_Gym_EventScript_Npc4::
	msgbox Smeltkroes_Gym_Text_Npc4, MSGBOX_NPC
	end

Smeltkroes_Gym_EventScript_Npc5::
	lock
	waitse
	playmoncry SPECIES_SUNFLORA, CRY_MODE_NORMAL
	msgbox Smeltkroes_Gym_Text_Npc5, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Smeltkroes_Gym_EventScript_Npc6::
	lock
	waitse
	playmoncry SPECIES_BELLOSSOM, CRY_MODE_NORMAL
	msgbox Smeltkroes_Gym_Text_Npc6, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Smeltkroes_Gym_EventScript_Bord1::
	msgbox Smeltkroes_Gym_Text_Bord1, MSGBOX_SIGN
	end

Smeltkroes_Gym_EventScript_Bord2::
	msgbox Smeltkroes_Gym_Text_Bord2, MSGBOX_SIGN
	end

Smeltkroes_Gym_EventScript_Bord3::
	msgbox Smeltkroes_Gym_Text_Bord3, MSGBOX_SIGN
	end

Smeltkroes_Gym_EventScript_Podium::
	msgbox Smeltkroes_Gym_Text_Podium, MSGBOX_SIGN
	end

Smeltkroes_Gym_Text_AlOpen:
	.string "This window is already open. The\n"
	.string "sun has nothing to add.$"

Smeltkroes_Gym_Text_Bel:
	.string "A garden bell. Ring it, and the\n"
	.string "family puts every window in this\l"
	.string "garden back the way it was, and\l"
	.string "you back at the gate.\p"
	.string "Ring it?$"

Smeltkroes_Gym_Text_Vast:
	.string "A hollow root. It is blocked from\n"
	.string "the other end by somebody's\l"
	.string "compost.$"

Smeltkroes_Gym_Text_Npc1:
	.string "Welcome! This Gym is a greenhouse,\n"
	.string "and it is always a little too dark\l"
	.string "in here.\p"
	.string "There are windows in the roof, but\n"
	.string "the budget only allows for one\l"
	.string "open at a time. Pull a rope and\l"
	.string "see what the light does.\p"
	.string "Everything grows here. Whether it\n"
	.string "grows in your way is a different\l"
	.string "matter.$"

Smeltkroes_Gym_Text_Npc2:
	.string "Oma Wies: These are my peppers.\n"
	.string "The yellow ones are small, so\l"
	.string "people think they are friendly.\p"
	.string "My family has had this garden for\n"
	.string "four generations. Nobody has ever\l"
	.string "asked for seconds of the yellow\l"
	.string "ones.$"

Smeltkroes_Gym_Text_Npc3:
	.string "Mbah Sari: My beans climb faster\n"
	.string "than my grandchildren. And they\l"
	.string "never ask for the Wi-Fi.\p"
	.string "See that big flat leaf on the\n"
	.string "ground? In the light it goes up.\l"
	.string "It does not check first if someone\l"
	.string "is standing on it.$"

Smeltkroes_Gym_Text_Npc4:
	.string "Nani Asha: I grow marigolds for\n"
	.string "everybody's weddings. This city\l"
	.string "has a lot of weddings.\p"
	.string "A plant that goes up will also\n"
	.string "come down again. My knees taught\l"
	.string "me that one.$"

Smeltkroes_Gym_Text_Npc5:
	.string "Sunflora: Flora...\p"
	.string "It is staring at the closed\n"
	.string "windows. It has all day.$"

Smeltkroes_Gym_Text_Npc6:
	.string "Bellossom: Bello!\p"
	.string "It dances whenever a window opens.\n"
	.string "It does not care which one.$"

Smeltkroes_Gym_Text_Bord1:
	.string "Garden of the Wies family.\p"
	.string "Peppers, cabbage and opinions.$"

Smeltkroes_Gym_Text_Bord2:
	.string "Garden of the Sari family.\p"
	.string "Beans. Please do not count them.$"

Smeltkroes_Gym_Text_Bord3:
	.string "Garden of the Asha family.\p"
	.string "The flowers are not for sale. The\n"
	.string "advice is free.$"

Smeltkroes_Gym_Text_Podium:
	.string "Reserved for the Gym Leader.\n"
	.string "Someone has started growing cress\l"
	.string "on it.$"

