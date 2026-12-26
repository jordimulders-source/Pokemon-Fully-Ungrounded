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
	setmetatile 3, 52, 529, TRUE
	setmetatile 10, 54, 281, FALSE
	setmetatile 13, 54, 398, FALSE
	setmetatile 9, 55, 513, FALSE
	setmetatile 10, 55, 559, TRUE
	setmetatile 11, 55, 190, TRUE
	setmetatile 12, 55, 191, TRUE
	setmetatile 13, 55, 560, TRUE
	setmetatile 14, 55, 513, FALSE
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
	setmetatile 13, 57, 336, TRUE
	setmetatile 14, 57, 374, TRUE
	setmetatile 3, 58, 500, TRUE
	setmetatile 8, 58, 522, TRUE
	setmetatile 9, 58, 565, TRUE
	setmetatile 10, 58, 212, TRUE
	setmetatile 11, 58, 213, TRUE
	setmetatile 12, 58, 214, TRUE
	setmetatile 13, 58, 341, TRUE
	setmetatile 14, 58, 566, TRUE
	setmetatile 9, 59, 567, TRUE
	setmetatile 10, 59, 153, FALSE
	setmetatile 11, 59, 224, TRUE
	setmetatile 12, 59, 225, TRUE
	setmetatile 13, 59, 227, FALSE
	setmetatile 14, 59, 568, TRUE
	setmetatile 9, 60, 513, FALSE
	setmetatile 10, 60, 573, FALSE
	setmetatile 11, 60, 231, TRUE
	setmetatile 12, 60, 232, TRUE
	setmetatile 13, 60, 166, FALSE
	setmetatile 14, 60, 513, FALSE
	return

Smeltkroes_Gym_Half0_0:
	setmetatile 3, 51, 129, TRUE
	setmetatile 3, 52, 309, TRUE
	setmetatile 10, 54, 436, FALSE
	setmetatile 13, 54, 437, FALSE
	setmetatile 9, 55, 239, FALSE
	setmetatile 10, 55, 441, TRUE
	setmetatile 11, 55, 442, TRUE
	setmetatile 12, 55, 443, TRUE
	setmetatile 13, 55, 444, TRUE
	setmetatile 14, 55, 244, FALSE
	setmetatile 9, 56, 280, FALSE
	setmetatile 10, 56, 446, TRUE
	setmetatile 11, 56, 442, TRUE
	setmetatile 12, 56, 443, TRUE
	setmetatile 13, 56, 280, FALSE
	setmetatile 14, 56, 248, FALSE
	setmetatile 3, 57, 199, TRUE
	setmetatile 8, 57, 249, TRUE
	setmetatile 9, 57, 450, TRUE
	setmetatile 10, 57, 251, TRUE
	setmetatile 11, 57, 451, TRUE
	setmetatile 12, 57, 452, TRUE
	setmetatile 13, 57, 626, FALSE
	setmetatile 14, 57, 453, TRUE
	setmetatile 3, 58, 211, TRUE
	setmetatile 8, 58, 259, TRUE
	setmetatile 9, 58, 458, TRUE
	setmetatile 10, 58, 261, TRUE
	setmetatile 11, 58, 459, TRUE
	setmetatile 12, 58, 460, TRUE
	setmetatile 13, 58, 628, FALSE
	setmetatile 14, 58, 461, TRUE
	setmetatile 9, 59, 465, TRUE
	setmetatile 10, 59, 270, FALSE
	setmetatile 11, 59, 635, FALSE
	setmetatile 12, 59, 636, FALSE
	setmetatile 13, 59, 637, FALSE
	setmetatile 14, 59, 469, TRUE
	setmetatile 9, 60, 244, FALSE
	setmetatile 10, 60, 474, FALSE
	setmetatile 11, 60, 638, FALSE
	setmetatile 12, 60, 639, FALSE
	setmetatile 13, 60, 280, FALSE
	setmetatile 14, 60, 239, FALSE
	return

Smeltkroes_Gym_Vol0_0:
	setmetatile 13, 56, 447, FALSE
	setmetatile 13, 57, 376, FALSE
	setmetatile 13, 58, 382, FALSE
	setmetatile 11, 59, 466, FALSE
	setmetatile 12, 59, 467, FALSE
	setmetatile 13, 59, 468, FALSE
	setmetatile 11, 60, 475, FALSE
	setmetatile 12, 60, 476, FALSE
	return

Smeltkroes_Gym_Dicht0_1:
	setmetatile 9, 51, 124, TRUE
	setmetatile 14, 51, 124, TRUE
	setmetatile 9, 52, 138, TRUE
	setmetatile 14, 52, 423, TRUE
	setmetatile 5, 54, 434, TRUE
	setmetatile 6, 54, 435, TRUE
	setmetatile 3, 55, 440, FALSE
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
	setmetatile 7, 57, 336, TRUE
	setmetatile 8, 57, 198, TRUE
	setmetatile 2, 58, 221, TRUE
	setmetatile 3, 58, 500, TRUE
	setmetatile 4, 58, 217, TRUE
	setmetatile 5, 58, 456, TRUE
	setmetatile 6, 58, 457, TRUE
	setmetatile 7, 58, 341, TRUE
	setmetatile 8, 58, 522, TRUE
	setmetatile 3, 59, 154, TRUE
	setmetatile 4, 59, 227, FALSE
	setmetatile 5, 59, 427, TRUE
	setmetatile 6, 59, 428, TRUE
	setmetatile 7, 59, 227, FALSE
	setmetatile 8, 59, 159, TRUE
	setmetatile 3, 60, 440, FALSE
	setmetatile 4, 60, 281, FALSE
	setmetatile 5, 60, 472, TRUE
	setmetatile 6, 60, 473, TRUE
	setmetatile 7, 60, 166, FALSE
	setmetatile 8, 60, 184, FALSE
	return

Smeltkroes_Gym_Half0_1:
	setmetatile 9, 51, 485, TRUE
	setmetatile 14, 51, 485, TRUE
	setmetatile 9, 52, 309, TRUE
	setmetatile 14, 52, 143, TRUE
	setmetatile 3, 55, 558, FALSE
	setmetatile 4, 55, 490, FALSE
	setmetatile 5, 55, 640, TRUE
	setmetatile 6, 55, 641, TRUE
	setmetatile 7, 55, 366, FALSE
	setmetatile 8, 55, 491, FALSE
	setmetatile 3, 56, 561, TRUE
	setmetatile 4, 56, 248, FALSE
	setmetatile 5, 56, 642, TRUE
	setmetatile 6, 56, 643, TRUE
	setmetatile 7, 56, 280, FALSE
	setmetatile 8, 56, 248, FALSE
	setmetatile 2, 57, 519, TRUE
	setmetatile 3, 57, 250, TRUE
	setmetatile 4, 57, 625, FALSE
	setmetatile 5, 57, 252, TRUE
	setmetatile 6, 57, 253, TRUE
	setmetatile 7, 57, 626, FALSE
	setmetatile 8, 57, 255, TRUE
	setmetatile 2, 58, 259, TRUE
	setmetatile 3, 58, 501, TRUE
	setmetatile 4, 58, 627, FALSE
	setmetatile 5, 58, 562, TRUE
	setmetatile 6, 58, 563, TRUE
	setmetatile 7, 58, 628, FALSE
	setmetatile 8, 58, 564, TRUE
	setmetatile 3, 59, 269, TRUE
	setmetatile 4, 59, 649, FALSE
	setmetatile 5, 59, 98, TRUE
	setmetatile 6, 59, 99, TRUE
	setmetatile 7, 59, 637, FALSE
	setmetatile 8, 59, 274, TRUE
	setmetatile 3, 60, 569, FALSE
	setmetatile 4, 60, 570, FALSE
	setmetatile 5, 60, 571, TRUE
	setmetatile 6, 60, 572, TRUE
	setmetatile 7, 60, 280, FALSE
	setmetatile 8, 60, 512, FALSE
	return

Smeltkroes_Gym_Vol0_1:
	setmetatile 5, 54, 556, TRUE
	setmetatile 6, 54, 557, TRUE
	setmetatile 5, 55, 271, TRUE
	setmetatile 6, 55, 272, TRUE
	setmetatile 4, 56, 493, FALSE
	setmetatile 5, 56, 494, TRUE
	setmetatile 6, 56, 495, TRUE
	setmetatile 7, 56, 447, FALSE
	setmetatile 4, 57, 375, FALSE
	setmetatile 7, 57, 376, FALSE
	setmetatile 4, 58, 381, FALSE
	setmetatile 7, 58, 382, FALSE
	setmetatile 4, 59, 506, FALSE
	setmetatile 7, 59, 468, FALSE
	return

Smeltkroes_Gym_Laad0_1:
	setmetatile 3, 51, 124, TRUE
	setmetatile 9, 51, 485, TRUE
	setmetatile 14, 51, 485, TRUE
	setmetatile 3, 52, 529, TRUE
	setmetatile 9, 52, 309, TRUE
	setmetatile 14, 52, 143, TRUE
	setmetatile 5, 54, 556, TRUE
	setmetatile 6, 54, 557, TRUE
	setmetatile 10, 54, 281, FALSE
	setmetatile 13, 54, 398, FALSE
	setmetatile 3, 55, 558, FALSE
	setmetatile 4, 55, 490, FALSE
	setmetatile 5, 55, 271, TRUE
	setmetatile 6, 55, 272, TRUE
	setmetatile 7, 55, 366, FALSE
	setmetatile 8, 55, 491, FALSE
	setmetatile 9, 55, 513, FALSE
	setmetatile 10, 55, 559, TRUE
	setmetatile 11, 55, 190, TRUE
	setmetatile 12, 55, 191, TRUE
	setmetatile 13, 55, 560, TRUE
	setmetatile 14, 55, 513, FALSE
	setmetatile 3, 56, 561, TRUE
	setmetatile 4, 56, 493, FALSE
	setmetatile 5, 56, 494, TRUE
	setmetatile 6, 56, 495, TRUE
	setmetatile 7, 56, 447, FALSE
	setmetatile 8, 56, 248, FALSE
	setmetatile 9, 56, 166, FALSE
	setmetatile 10, 56, 165, TRUE
	setmetatile 11, 56, 190, TRUE
	setmetatile 12, 56, 191, TRUE
	setmetatile 13, 56, 166, FALSE
	setmetatile 14, 56, 166, FALSE
	setmetatile 2, 57, 519, TRUE
	setmetatile 3, 57, 250, TRUE
	setmetatile 4, 57, 375, FALSE
	setmetatile 5, 57, 252, TRUE
	setmetatile 6, 57, 253, TRUE
	setmetatile 7, 57, 376, FALSE
	setmetatile 8, 57, 255, TRUE
	setmetatile 9, 57, 197, TRUE
	setmetatile 10, 57, 200, TRUE
	setmetatile 11, 57, 201, TRUE
	setmetatile 12, 57, 202, TRUE
	setmetatile 13, 57, 336, TRUE
	setmetatile 14, 57, 374, TRUE
	setmetatile 2, 58, 259, TRUE
	setmetatile 3, 58, 501, TRUE
	setmetatile 4, 58, 381, FALSE
	setmetatile 5, 58, 562, TRUE
	setmetatile 6, 58, 563, TRUE
	setmetatile 7, 58, 382, FALSE
	setmetatile 8, 58, 564, TRUE
	setmetatile 9, 58, 565, TRUE
	setmetatile 10, 58, 212, TRUE
	setmetatile 11, 58, 213, TRUE
	setmetatile 12, 58, 214, TRUE
	setmetatile 13, 58, 341, TRUE
	setmetatile 14, 58, 566, TRUE
	setmetatile 3, 59, 269, TRUE
	setmetatile 4, 59, 506, FALSE
	setmetatile 5, 59, 98, TRUE
	setmetatile 6, 59, 99, TRUE
	setmetatile 7, 59, 468, FALSE
	setmetatile 8, 59, 274, TRUE
	setmetatile 9, 59, 567, TRUE
	setmetatile 10, 59, 153, FALSE
	setmetatile 11, 59, 224, TRUE
	setmetatile 12, 59, 225, TRUE
	setmetatile 13, 59, 227, FALSE
	setmetatile 14, 59, 568, TRUE
	setmetatile 3, 60, 569, FALSE
	setmetatile 4, 60, 570, FALSE
	setmetatile 5, 60, 571, TRUE
	setmetatile 6, 60, 572, TRUE
	setmetatile 7, 60, 280, FALSE
	setmetatile 8, 60, 512, FALSE
	setmetatile 9, 60, 513, FALSE
	setmetatile 10, 60, 573, FALSE
	setmetatile 11, 60, 231, TRUE
	setmetatile 12, 60, 232, TRUE
	setmetatile 13, 60, 166, FALSE
	setmetatile 14, 60, 513, FALSE
	return

Smeltkroes_Gym_Dicht1_0:
	setmetatile 15, 32, 124, TRUE
	setmetatile 15, 33, 529, TRUE
	setmetatile 11, 41, 406, TRUE
	setmetatile 12, 41, 407, TRUE
	setmetatile 9, 42, 513, FALSE
	setmetatile 10, 42, 166, FALSE
	setmetatile 11, 42, 194, FALSE
	setmetatile 12, 42, 195, FALSE
	setmetatile 13, 42, 166, FALSE
	setmetatile 14, 42, 548, FALSE
	setmetatile 9, 43, 183, FALSE
	setmetatile 10, 43, 174, FALSE
	setmetatile 11, 43, 181, FALSE
	setmetatile 12, 43, 182, FALSE
	setmetatile 13, 43, 183, FALSE
	setmetatile 14, 43, 283, TRUE
	setmetatile 8, 44, 198, TRUE
	setmetatile 9, 44, 208, TRUE
	setmetatile 10, 44, 204, TRUE
	setmetatile 11, 44, 205, TRUE
	setmetatile 12, 44, 206, TRUE
	setmetatile 13, 44, 336, TRUE
	setmetatile 14, 44, 198, TRUE
	setmetatile 8, 45, 522, TRUE
	setmetatile 9, 45, 587, TRUE
	setmetatile 10, 45, 217, TRUE
	setmetatile 11, 45, 215, TRUE
	setmetatile 12, 45, 523, TRUE
	setmetatile 13, 45, 341, TRUE
	setmetatile 14, 45, 216, TRUE
	setmetatile 9, 46, 313, TRUE
	setmetatile 10, 46, 349, FALSE
	setmetatile 11, 46, 549, FALSE
	setmetatile 12, 46, 550, FALSE
	setmetatile 13, 46, 349, FALSE
	setmetatile 14, 46, 313, TRUE
	setmetatile 9, 47, 513, FALSE
	setmetatile 10, 47, 551, FALSE
	setmetatile 11, 47, 552, FALSE
	setmetatile 12, 47, 553, FALSE
	setmetatile 13, 47, 554, FALSE
	setmetatile 14, 47, 555, FALSE
	return

Smeltkroes_Gym_Half1_0:
	setmetatile 15, 32, 129, TRUE
	setmetatile 15, 33, 309, TRUE
	setmetatile 9, 42, 244, FALSE
	setmetatile 10, 42, 248, FALSE
	setmetatile 11, 42, 621, TRUE
	setmetatile 12, 42, 622, TRUE
	setmetatile 13, 42, 280, FALSE
	setmetatile 14, 42, 361, FALSE
	setmetatile 9, 43, 366, FALSE
	setmetatile 10, 43, 490, FALSE
	setmetatile 11, 43, 623, TRUE
	setmetatile 12, 43, 624, TRUE
	setmetatile 13, 43, 366, FALSE
	setmetatile 14, 43, 371, TRUE
	setmetatile 8, 44, 249, TRUE
	setmetatile 9, 44, 250, TRUE
	setmetatile 10, 44, 625, FALSE
	setmetatile 11, 44, 252, TRUE
	setmetatile 12, 44, 253, TRUE
	setmetatile 13, 44, 626, FALSE
	setmetatile 14, 44, 255, TRUE
	setmetatile 8, 45, 259, TRUE
	setmetatile 9, 45, 260, TRUE
	setmetatile 10, 45, 627, FALSE
	setmetatile 11, 45, 615, TRUE
	setmetatile 12, 45, 616, TRUE
	setmetatile 13, 45, 628, FALSE
	setmetatile 14, 45, 265, TRUE
	setmetatile 9, 46, 387, TRUE
	setmetatile 10, 46, 629, FALSE
	setmetatile 11, 46, 630, TRUE
	setmetatile 12, 46, 631, TRUE
	setmetatile 13, 46, 632, FALSE
	setmetatile 14, 46, 390, TRUE
	setmetatile 9, 47, 239, FALSE
	setmetatile 10, 47, 393, FALSE
	setmetatile 11, 47, 633, TRUE
	setmetatile 12, 47, 634, TRUE
	setmetatile 13, 47, 396, FALSE
	setmetatile 14, 47, 397, FALSE
	return

Smeltkroes_Gym_Vol1_0:
	setmetatile 11, 41, 357, TRUE
	setmetatile 12, 41, 358, TRUE
	setmetatile 11, 42, 271, TRUE
	setmetatile 12, 42, 272, TRUE
	setmetatile 10, 43, 367, FALSE
	setmetatile 11, 43, 368, TRUE
	setmetatile 12, 43, 369, TRUE
	setmetatile 13, 43, 370, FALSE
	setmetatile 10, 44, 375, FALSE
	setmetatile 13, 44, 376, FALSE
	setmetatile 10, 45, 381, FALSE
	setmetatile 11, 45, 262, TRUE
	setmetatile 12, 45, 263, TRUE
	setmetatile 13, 45, 382, FALSE
	setmetatile 10, 46, 388, FALSE
	setmetatile 11, 46, 271, TRUE
	setmetatile 12, 46, 272, TRUE
	setmetatile 13, 46, 389, FALSE
	setmetatile 11, 47, 394, TRUE
	setmetatile 12, 47, 395, TRUE
	return

Smeltkroes_Gym_Dicht1_1:
	setmetatile 3, 32, 124, TRUE
	setmetatile 3, 33, 138, TRUE
	setmetatile 9, 36, 184, FALSE
	setmetatile 10, 36, 166, FALSE
	setmetatile 11, 36, 327, FALSE
	setmetatile 12, 36, 328, FALSE
	setmetatile 13, 36, 166, FALSE
	setmetatile 14, 36, 184, FALSE
	setmetatile 9, 37, 331, TRUE
	setmetatile 10, 37, 324, TRUE
	setmetatile 11, 37, 332, TRUE
	setmetatile 12, 37, 333, TRUE
	setmetatile 13, 37, 183, FALSE
	setmetatile 14, 37, 174, FALSE
	setmetatile 2, 38, 198, TRUE
	setmetatile 8, 38, 198, TRUE
	setmetatile 9, 38, 197, TRUE
	setmetatile 10, 38, 337, TRUE
	setmetatile 11, 38, 205, TRUE
	setmetatile 12, 38, 206, TRUE
	setmetatile 13, 38, 336, TRUE
	setmetatile 14, 38, 200, TRUE
	setmetatile 2, 39, 221, TRUE
	setmetatile 8, 39, 221, TRUE
	setmetatile 9, 39, 342, TRUE
	setmetatile 10, 39, 343, TRUE
	setmetatile 11, 39, 344, TRUE
	setmetatile 12, 39, 345, TRUE
	setmetatile 13, 39, 341, TRUE
	setmetatile 14, 39, 212, TRUE
	setmetatile 9, 40, 323, TRUE
	setmetatile 10, 40, 350, TRUE
	setmetatile 11, 40, 351, TRUE
	setmetatile 12, 40, 352, TRUE
	setmetatile 13, 40, 349, FALSE
	setmetatile 14, 40, 312, FALSE
	setmetatile 9, 41, 184, FALSE
	setmetatile 10, 41, 174, FALSE
	setmetatile 11, 41, 406, TRUE
	setmetatile 12, 41, 407, TRUE
	setmetatile 13, 41, 183, FALSE
	setmetatile 14, 41, 184, FALSE
	setmetatile 9, 44, 208, TRUE
	setmetatile 9, 45, 587, TRUE
	return

Smeltkroes_Gym_Half1_1:
	setmetatile 3, 32, 485, TRUE
	setmetatile 3, 33, 309, TRUE
	setmetatile 9, 36, 491, FALSE
	setmetatile 10, 36, 248, FALSE
	setmetatile 11, 36, 530, FALSE
	setmetatile 12, 36, 531, FALSE
	setmetatile 13, 36, 280, FALSE
	setmetatile 14, 36, 512, FALSE
	setmetatile 9, 37, 532, TRUE
	setmetatile 10, 37, 533, TRUE
	setmetatile 11, 37, 534, TRUE
	setmetatile 12, 37, 535, TRUE
	setmetatile 13, 37, 366, FALSE
	setmetatile 14, 37, 490, FALSE
	setmetatile 2, 38, 519, TRUE
	setmetatile 8, 38, 519, TRUE
	setmetatile 9, 38, 450, TRUE
	setmetatile 10, 38, 536, TRUE
	setmetatile 11, 38, 252, TRUE
	setmetatile 12, 38, 253, TRUE
	setmetatile 13, 38, 626, FALSE
	setmetatile 14, 38, 251, TRUE
	setmetatile 2, 39, 259, TRUE
	setmetatile 8, 39, 259, TRUE
	setmetatile 9, 39, 537, TRUE
	setmetatile 10, 39, 538, TRUE
	setmetatile 11, 39, 539, TRUE
	setmetatile 12, 39, 540, TRUE
	setmetatile 13, 39, 628, FALSE
	setmetatile 14, 39, 261, TRUE
	setmetatile 9, 40, 541, TRUE
	setmetatile 10, 40, 542, TRUE
	setmetatile 11, 40, 543, TRUE
	setmetatile 12, 40, 544, TRUE
	setmetatile 13, 40, 632, FALSE
	setmetatile 14, 40, 545, FALSE
	setmetatile 9, 41, 512, FALSE
	setmetatile 10, 41, 490, FALSE
	setmetatile 11, 41, 546, TRUE
	setmetatile 12, 41, 547, TRUE
	setmetatile 13, 41, 366, FALSE
	setmetatile 14, 41, 491, FALSE
	setmetatile 9, 44, 520, TRUE
	setmetatile 9, 45, 211, TRUE
	return

Smeltkroes_Gym_Vol1_1:
	setmetatile 13, 37, 370, FALSE
	setmetatile 13, 38, 376, FALSE
	setmetatile 13, 39, 382, FALSE
	setmetatile 13, 40, 389, FALSE
	return

Smeltkroes_Gym_Laad1_1:
	setmetatile 3, 32, 485, TRUE
	setmetatile 15, 32, 124, TRUE
	setmetatile 3, 33, 309, TRUE
	setmetatile 15, 33, 529, TRUE
	setmetatile 9, 36, 491, FALSE
	setmetatile 10, 36, 248, FALSE
	setmetatile 11, 36, 530, FALSE
	setmetatile 12, 36, 531, FALSE
	setmetatile 13, 36, 280, FALSE
	setmetatile 14, 36, 512, FALSE
	setmetatile 9, 37, 532, TRUE
	setmetatile 10, 37, 533, TRUE
	setmetatile 11, 37, 534, TRUE
	setmetatile 12, 37, 535, TRUE
	setmetatile 13, 37, 370, FALSE
	setmetatile 14, 37, 490, FALSE
	setmetatile 2, 38, 519, TRUE
	setmetatile 8, 38, 519, TRUE
	setmetatile 9, 38, 450, TRUE
	setmetatile 10, 38, 536, TRUE
	setmetatile 11, 38, 252, TRUE
	setmetatile 12, 38, 253, TRUE
	setmetatile 13, 38, 376, FALSE
	setmetatile 14, 38, 251, TRUE
	setmetatile 2, 39, 259, TRUE
	setmetatile 8, 39, 259, TRUE
	setmetatile 9, 39, 537, TRUE
	setmetatile 10, 39, 538, TRUE
	setmetatile 11, 39, 539, TRUE
	setmetatile 12, 39, 540, TRUE
	setmetatile 13, 39, 382, FALSE
	setmetatile 14, 39, 261, TRUE
	setmetatile 9, 40, 541, TRUE
	setmetatile 10, 40, 542, TRUE
	setmetatile 11, 40, 543, TRUE
	setmetatile 12, 40, 544, TRUE
	setmetatile 13, 40, 389, FALSE
	setmetatile 14, 40, 545, FALSE
	setmetatile 9, 41, 512, FALSE
	setmetatile 10, 41, 490, FALSE
	setmetatile 11, 41, 546, TRUE
	setmetatile 12, 41, 547, TRUE
	setmetatile 13, 41, 366, FALSE
	setmetatile 14, 41, 491, FALSE
	setmetatile 9, 42, 513, FALSE
	setmetatile 10, 42, 166, FALSE
	setmetatile 11, 42, 194, FALSE
	setmetatile 12, 42, 195, FALSE
	setmetatile 13, 42, 166, FALSE
	setmetatile 14, 42, 548, FALSE
	setmetatile 9, 43, 183, FALSE
	setmetatile 10, 43, 174, FALSE
	setmetatile 11, 43, 181, FALSE
	setmetatile 12, 43, 182, FALSE
	setmetatile 13, 43, 183, FALSE
	setmetatile 14, 43, 283, TRUE
	setmetatile 8, 44, 198, TRUE
	setmetatile 9, 44, 520, TRUE
	setmetatile 10, 44, 204, TRUE
	setmetatile 11, 44, 205, TRUE
	setmetatile 12, 44, 206, TRUE
	setmetatile 13, 44, 336, TRUE
	setmetatile 14, 44, 198, TRUE
	setmetatile 8, 45, 522, TRUE
	setmetatile 9, 45, 211, TRUE
	setmetatile 10, 45, 217, TRUE
	setmetatile 11, 45, 215, TRUE
	setmetatile 12, 45, 523, TRUE
	setmetatile 13, 45, 341, TRUE
	setmetatile 14, 45, 216, TRUE
	setmetatile 9, 46, 313, TRUE
	setmetatile 10, 46, 349, FALSE
	setmetatile 11, 46, 549, FALSE
	setmetatile 12, 46, 550, FALSE
	setmetatile 13, 46, 349, FALSE
	setmetatile 14, 46, 313, TRUE
	setmetatile 9, 47, 513, FALSE
	setmetatile 10, 47, 551, FALSE
	setmetatile 11, 47, 552, FALSE
	setmetatile 12, 47, 553, FALSE
	setmetatile 13, 47, 554, FALSE
	setmetatile 14, 47, 555, FALSE
	return

Smeltkroes_Gym_Dicht1_2:
	setmetatile 9, 32, 124, TRUE
	setmetatile 9, 33, 144, TRUE
	setmetatile 3, 36, 276, FALSE
	setmetatile 4, 36, 166, FALSE
	setmetatile 5, 36, 190, TRUE
	setmetatile 6, 36, 191, TRUE
	setmetatile 7, 36, 166, FALSE
	setmetatile 8, 36, 276, FALSE
	setmetatile 3, 37, 183, FALSE
	setmetatile 4, 37, 174, FALSE
	setmetatile 5, 37, 190, TRUE
	setmetatile 6, 37, 191, TRUE
	setmetatile 7, 37, 183, FALSE
	setmetatile 8, 37, 174, FALSE
	setmetatile 3, 38, 208, TRUE
	setmetatile 4, 38, 335, TRUE
	setmetatile 5, 38, 201, TRUE
	setmetatile 6, 38, 202, TRUE
	setmetatile 7, 38, 336, TRUE
	setmetatile 8, 38, 198, TRUE
	setmetatile 3, 39, 258, TRUE
	setmetatile 4, 39, 340, TRUE
	setmetatile 5, 39, 213, TRUE
	setmetatile 6, 39, 214, TRUE
	setmetatile 7, 39, 341, TRUE
	setmetatile 8, 39, 221, TRUE
	setmetatile 3, 40, 313, TRUE
	setmetatile 4, 40, 348, FALSE
	setmetatile 5, 40, 224, TRUE
	setmetatile 6, 40, 225, TRUE
	setmetatile 7, 40, 349, FALSE
	setmetatile 8, 40, 313, TRUE
	setmetatile 3, 41, 276, FALSE
	setmetatile 4, 41, 355, FALSE
	setmetatile 5, 41, 231, TRUE
	setmetatile 6, 41, 232, TRUE
	setmetatile 7, 41, 356, FALSE
	setmetatile 8, 41, 276, FALSE
	setmetatile 14, 44, 198, TRUE
	setmetatile 14, 45, 216, TRUE
	return

Smeltkroes_Gym_Half1_2:
	setmetatile 9, 32, 574, TRUE
	setmetatile 9, 33, 575, TRUE
	setmetatile 3, 36, 590, FALSE
	setmetatile 4, 36, 248, FALSE
	setmetatile 5, 36, 442, TRUE
	setmetatile 6, 36, 443, TRUE
	setmetatile 7, 36, 280, FALSE
	setmetatile 8, 36, 592, FALSE
	setmetatile 3, 37, 366, FALSE
	setmetatile 4, 37, 490, FALSE
	setmetatile 5, 37, 442, TRUE
	setmetatile 6, 37, 443, TRUE
	setmetatile 7, 37, 366, FALSE
	setmetatile 8, 37, 490, FALSE
	setmetatile 3, 38, 583, TRUE
	setmetatile 4, 38, 652, FALSE
	setmetatile 5, 38, 451, TRUE
	setmetatile 6, 38, 452, TRUE
	setmetatile 7, 38, 626, FALSE
	setmetatile 8, 38, 255, TRUE
	setmetatile 3, 39, 653, TRUE
	setmetatile 4, 39, 654, TRUE
	setmetatile 5, 39, 655, TRUE
	setmetatile 6, 39, 460, TRUE
	setmetatile 7, 39, 628, FALSE
	setmetatile 8, 39, 598, TRUE
	setmetatile 3, 40, 387, TRUE
	setmetatile 4, 40, 599, TRUE
	setmetatile 5, 40, 635, FALSE
	setmetatile 6, 40, 636, FALSE
	setmetatile 7, 40, 632, FALSE
	setmetatile 8, 40, 390, TRUE
	setmetatile 3, 41, 592, FALSE
	setmetatile 4, 41, 600, FALSE
	setmetatile 5, 41, 638, FALSE
	setmetatile 6, 41, 639, FALSE
	setmetatile 7, 41, 601, FALSE
	setmetatile 8, 41, 590, FALSE
	setmetatile 14, 44, 576, TRUE
	setmetatile 14, 45, 577, TRUE
	return

Smeltkroes_Gym_Vol1_2:
	setmetatile 4, 37, 593, FALSE
	setmetatile 7, 37, 370, FALSE
	setmetatile 3, 38, 594, TRUE
	setmetatile 4, 38, 595, FALSE
	setmetatile 5, 38, 596, TRUE
	setmetatile 7, 38, 376, FALSE
	setmetatile 3, 39, 586, TRUE
	setmetatile 4, 39, 597, TRUE
	setmetatile 5, 39, 459, TRUE
	setmetatile 7, 39, 382, FALSE
	setmetatile 5, 40, 466, FALSE
	setmetatile 6, 40, 467, FALSE
	setmetatile 7, 40, 389, FALSE
	setmetatile 5, 41, 475, FALSE
	setmetatile 6, 41, 476, FALSE
	return

Smeltkroes_Gym_Laad1_2:
	setmetatile 9, 32, 574, TRUE
	setmetatile 15, 32, 124, TRUE
	setmetatile 9, 33, 575, TRUE
	setmetatile 15, 33, 529, TRUE
	setmetatile 3, 36, 590, FALSE
	setmetatile 4, 36, 248, FALSE
	setmetatile 5, 36, 442, TRUE
	setmetatile 6, 36, 443, TRUE
	setmetatile 7, 36, 280, FALSE
	setmetatile 8, 36, 592, FALSE
	setmetatile 3, 37, 366, FALSE
	setmetatile 4, 37, 593, FALSE
	setmetatile 5, 37, 442, TRUE
	setmetatile 6, 37, 443, TRUE
	setmetatile 7, 37, 370, FALSE
	setmetatile 8, 37, 490, FALSE
	setmetatile 3, 38, 594, TRUE
	setmetatile 4, 38, 595, FALSE
	setmetatile 5, 38, 596, TRUE
	setmetatile 6, 38, 452, TRUE
	setmetatile 7, 38, 376, FALSE
	setmetatile 8, 38, 255, TRUE
	setmetatile 3, 39, 586, TRUE
	setmetatile 4, 39, 597, TRUE
	setmetatile 5, 39, 459, TRUE
	setmetatile 6, 39, 460, TRUE
	setmetatile 7, 39, 382, FALSE
	setmetatile 8, 39, 598, TRUE
	setmetatile 3, 40, 387, TRUE
	setmetatile 4, 40, 599, TRUE
	setmetatile 5, 40, 466, FALSE
	setmetatile 6, 40, 467, FALSE
	setmetatile 7, 40, 389, FALSE
	setmetatile 8, 40, 390, TRUE
	setmetatile 3, 41, 592, FALSE
	setmetatile 4, 41, 600, FALSE
	setmetatile 5, 41, 475, FALSE
	setmetatile 6, 41, 476, FALSE
	setmetatile 7, 41, 601, FALSE
	setmetatile 8, 41, 590, FALSE
	setmetatile 11, 41, 406, TRUE
	setmetatile 12, 41, 407, TRUE
	setmetatile 9, 42, 513, FALSE
	setmetatile 10, 42, 166, FALSE
	setmetatile 11, 42, 194, FALSE
	setmetatile 12, 42, 195, FALSE
	setmetatile 13, 42, 166, FALSE
	setmetatile 14, 42, 548, FALSE
	setmetatile 9, 43, 183, FALSE
	setmetatile 10, 43, 174, FALSE
	setmetatile 11, 43, 181, FALSE
	setmetatile 12, 43, 182, FALSE
	setmetatile 13, 43, 183, FALSE
	setmetatile 14, 43, 283, TRUE
	setmetatile 8, 44, 198, TRUE
	setmetatile 9, 44, 208, TRUE
	setmetatile 10, 44, 204, TRUE
	setmetatile 11, 44, 205, TRUE
	setmetatile 12, 44, 206, TRUE
	setmetatile 13, 44, 336, TRUE
	setmetatile 14, 44, 576, TRUE
	setmetatile 8, 45, 522, TRUE
	setmetatile 9, 45, 587, TRUE
	setmetatile 10, 45, 217, TRUE
	setmetatile 11, 45, 215, TRUE
	setmetatile 12, 45, 523, TRUE
	setmetatile 13, 45, 341, TRUE
	setmetatile 14, 45, 577, TRUE
	setmetatile 9, 46, 313, TRUE
	setmetatile 10, 46, 349, FALSE
	setmetatile 11, 46, 549, FALSE
	setmetatile 12, 46, 550, FALSE
	setmetatile 13, 46, 349, FALSE
	setmetatile 14, 46, 313, TRUE
	setmetatile 9, 47, 513, FALSE
	setmetatile 10, 47, 551, FALSE
	setmetatile 11, 47, 552, FALSE
	setmetatile 12, 47, 553, FALSE
	setmetatile 13, 47, 554, FALSE
	setmetatile 14, 47, 555, FALSE
	return

Smeltkroes_Gym_Dicht2_0:
	setmetatile 8, 13, 124, TRUE
	setmetatile 8, 14, 486, TRUE
	setmetatile 3, 19, 208, TRUE
	setmetatile 9, 19, 208, TRUE
	setmetatile 3, 20, 500, TRUE
	setmetatile 9, 20, 500, TRUE
	setmetatile 10, 22, 277, FALSE
	setmetatile 11, 22, 578, TRUE
	setmetatile 12, 22, 579, TRUE
	setmetatile 13, 22, 362, FALSE
	setmetatile 9, 23, 513, FALSE
	setmetatile 10, 23, 514, TRUE
	setmetatile 11, 23, 515, TRUE
	setmetatile 12, 23, 516, TRUE
	setmetatile 13, 23, 517, TRUE
	setmetatile 14, 23, 513, FALSE
	setmetatile 9, 24, 188, TRUE
	setmetatile 10, 24, 196, TRUE
	setmetatile 11, 24, 171, TRUE
	setmetatile 12, 24, 172, TRUE
	setmetatile 13, 24, 518, TRUE
	setmetatile 14, 24, 166, FALSE
	setmetatile 8, 25, 198, TRUE
	setmetatile 9, 25, 208, TRUE
	setmetatile 10, 25, 200, TRUE
	setmetatile 11, 25, 205, TRUE
	setmetatile 12, 25, 206, TRUE
	setmetatile 13, 25, 521, TRUE
	setmetatile 14, 25, 198, TRUE
	setmetatile 15, 25, 208, TRUE
	setmetatile 8, 26, 522, TRUE
	setmetatile 9, 26, 587, TRUE
	setmetatile 10, 26, 212, TRUE
	setmetatile 11, 26, 215, TRUE
	setmetatile 12, 26, 523, TRUE
	setmetatile 13, 26, 524, TRUE
	setmetatile 14, 26, 216, TRUE
	setmetatile 15, 26, 500, TRUE
	setmetatile 9, 27, 154, TRUE
	setmetatile 10, 27, 153, FALSE
	setmetatile 11, 27, 525, FALSE
	setmetatile 12, 27, 526, FALSE
	setmetatile 13, 27, 226, FALSE
	setmetatile 14, 27, 159, TRUE
	setmetatile 9, 28, 513, FALSE
	setmetatile 10, 28, 166, FALSE
	setmetatile 11, 28, 527, FALSE
	setmetatile 12, 28, 528, FALSE
	setmetatile 13, 28, 166, FALSE
	setmetatile 14, 28, 513, FALSE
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
	setmetatile 11, 24, 109, TRUE
	setmetatile 12, 24, 110, TRUE
	setmetatile 13, 24, 247, TRUE
	setmetatile 14, 24, 248, FALSE
	setmetatile 8, 25, 249, TRUE
	setmetatile 9, 25, 250, TRUE
	setmetatile 10, 25, 251, TRUE
	setmetatile 11, 25, 252, TRUE
	setmetatile 12, 25, 253, TRUE
	setmetatile 13, 25, 254, TRUE
	setmetatile 14, 25, 255, TRUE
	setmetatile 15, 25, 199, TRUE
	setmetatile 8, 26, 259, TRUE
	setmetatile 9, 26, 260, TRUE
	setmetatile 10, 26, 261, TRUE
	setmetatile 11, 26, 615, TRUE
	setmetatile 12, 26, 616, TRUE
	setmetatile 13, 26, 264, TRUE
	setmetatile 14, 26, 265, TRUE
	setmetatile 15, 26, 211, TRUE
	setmetatile 9, 27, 269, TRUE
	setmetatile 10, 27, 270, FALSE
	setmetatile 11, 27, 617, TRUE
	setmetatile 12, 27, 618, TRUE
	setmetatile 13, 27, 273, FALSE
	setmetatile 14, 27, 274, TRUE
	setmetatile 9, 28, 244, FALSE
	setmetatile 10, 28, 248, FALSE
	setmetatile 11, 28, 619, TRUE
	setmetatile 12, 28, 620, TRUE
	setmetatile 13, 28, 280, FALSE
	setmetatile 14, 28, 239, FALSE
	return

Smeltkroes_Gym_Vol2_0:
	setmetatile 11, 26, 262, TRUE
	setmetatile 12, 26, 263, TRUE
	setmetatile 11, 27, 271, TRUE
	setmetatile 12, 27, 272, TRUE
	setmetatile 11, 28, 278, TRUE
	setmetatile 12, 28, 279, TRUE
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
	setmetatile 9, 20, 500, TRUE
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
	setmetatile 10, 22, 277, FALSE
	setmetatile 11, 22, 578, TRUE
	setmetatile 12, 22, 579, TRUE
	setmetatile 13, 22, 362, FALSE
	setmetatile 14, 22, 184, FALSE
	setmetatile 2, 25, 198, TRUE
	setmetatile 9, 25, 208, TRUE
	setmetatile 2, 26, 221, TRUE
	setmetatile 9, 26, 587, TRUE
	return

Smeltkroes_Gym_Half2_1:
	setmetatile 3, 13, 485, TRUE
	setmetatile 3, 14, 309, TRUE
	setmetatile 9, 17, 489, FALSE
	setmetatile 10, 17, 490, FALSE
	setmetatile 11, 17, 640, TRUE
	setmetatile 12, 17, 641, TRUE
	setmetatile 13, 17, 366, FALSE
	setmetatile 14, 17, 491, FALSE
	setmetatile 9, 18, 492, TRUE
	setmetatile 10, 18, 248, FALSE
	setmetatile 11, 18, 642, TRUE
	setmetatile 12, 18, 643, TRUE
	setmetatile 13, 18, 280, FALSE
	setmetatile 14, 18, 248, FALSE
	setmetatile 9, 19, 250, TRUE
	setmetatile 10, 19, 625, FALSE
	setmetatile 11, 19, 252, TRUE
	setmetatile 12, 19, 253, TRUE
	setmetatile 13, 19, 644, FALSE
	setmetatile 14, 19, 645, TRUE
	setmetatile 9, 20, 501, TRUE
	setmetatile 10, 20, 627, FALSE
	setmetatile 11, 20, 502, TRUE
	setmetatile 12, 20, 646, TRUE
	setmetatile 13, 20, 647, TRUE
	setmetatile 14, 20, 648, TRUE
	setmetatile 9, 21, 269, TRUE
	setmetatile 10, 21, 649, FALSE
	setmetatile 11, 21, 100, TRUE
	setmetatile 12, 21, 101, TRUE
	setmetatile 13, 21, 507, TRUE
	setmetatile 14, 21, 274, TRUE
	setmetatile 9, 22, 491, FALSE
	setmetatile 10, 22, 508, FALSE
	setmetatile 11, 22, 509, TRUE
	setmetatile 12, 22, 510, TRUE
	setmetatile 13, 22, 511, FALSE
	setmetatile 14, 22, 512, FALSE
	setmetatile 2, 25, 519, TRUE
	setmetatile 9, 25, 520, TRUE
	setmetatile 2, 26, 259, TRUE
	setmetatile 9, 26, 211, TRUE
	return

Smeltkroes_Gym_Vol2_1:
	setmetatile 11, 16, 487, TRUE
	setmetatile 12, 16, 488, TRUE
	setmetatile 11, 17, 271, TRUE
	setmetatile 12, 17, 272, TRUE
	setmetatile 10, 18, 493, FALSE
	setmetatile 11, 18, 494, TRUE
	setmetatile 12, 18, 495, TRUE
	setmetatile 13, 18, 496, FALSE
	setmetatile 10, 19, 375, FALSE
	setmetatile 12, 19, 497, TRUE
	setmetatile 13, 19, 498, FALSE
	setmetatile 14, 19, 499, TRUE
	setmetatile 10, 20, 381, FALSE
	setmetatile 12, 20, 503, TRUE
	setmetatile 13, 20, 504, TRUE
	setmetatile 14, 20, 505, TRUE
	setmetatile 10, 21, 506, FALSE
	return

Smeltkroes_Gym_Laad2_1:
	setmetatile 3, 13, 485, TRUE
	setmetatile 8, 13, 124, TRUE
	setmetatile 3, 14, 309, TRUE
	setmetatile 8, 14, 486, TRUE
	setmetatile 11, 16, 487, TRUE
	setmetatile 12, 16, 488, TRUE
	setmetatile 9, 17, 489, FALSE
	setmetatile 10, 17, 490, FALSE
	setmetatile 11, 17, 271, TRUE
	setmetatile 12, 17, 272, TRUE
	setmetatile 13, 17, 366, FALSE
	setmetatile 14, 17, 491, FALSE
	setmetatile 9, 18, 492, TRUE
	setmetatile 10, 18, 493, FALSE
	setmetatile 11, 18, 494, TRUE
	setmetatile 12, 18, 495, TRUE
	setmetatile 13, 18, 496, FALSE
	setmetatile 14, 18, 248, FALSE
	setmetatile 3, 19, 208, TRUE
	setmetatile 9, 19, 250, TRUE
	setmetatile 10, 19, 375, FALSE
	setmetatile 11, 19, 252, TRUE
	setmetatile 12, 19, 497, TRUE
	setmetatile 13, 19, 498, FALSE
	setmetatile 14, 19, 499, TRUE
	setmetatile 3, 20, 500, TRUE
	setmetatile 9, 20, 501, TRUE
	setmetatile 10, 20, 381, FALSE
	setmetatile 11, 20, 502, TRUE
	setmetatile 12, 20, 503, TRUE
	setmetatile 13, 20, 504, TRUE
	setmetatile 14, 20, 505, TRUE
	setmetatile 9, 21, 269, TRUE
	setmetatile 10, 21, 506, FALSE
	setmetatile 11, 21, 100, TRUE
	setmetatile 12, 21, 101, TRUE
	setmetatile 13, 21, 507, TRUE
	setmetatile 14, 21, 274, TRUE
	setmetatile 9, 22, 491, FALSE
	setmetatile 10, 22, 508, FALSE
	setmetatile 11, 22, 509, TRUE
	setmetatile 12, 22, 510, TRUE
	setmetatile 13, 22, 511, FALSE
	setmetatile 14, 22, 512, FALSE
	setmetatile 9, 23, 513, FALSE
	setmetatile 10, 23, 514, TRUE
	setmetatile 11, 23, 515, TRUE
	setmetatile 12, 23, 516, TRUE
	setmetatile 13, 23, 517, TRUE
	setmetatile 14, 23, 513, FALSE
	setmetatile 9, 24, 188, TRUE
	setmetatile 10, 24, 196, TRUE
	setmetatile 11, 24, 171, TRUE
	setmetatile 12, 24, 172, TRUE
	setmetatile 13, 24, 518, TRUE
	setmetatile 14, 24, 166, FALSE
	setmetatile 2, 25, 519, TRUE
	setmetatile 8, 25, 198, TRUE
	setmetatile 9, 25, 520, TRUE
	setmetatile 10, 25, 200, TRUE
	setmetatile 11, 25, 205, TRUE
	setmetatile 12, 25, 206, TRUE
	setmetatile 13, 25, 521, TRUE
	setmetatile 14, 25, 198, TRUE
	setmetatile 15, 25, 208, TRUE
	setmetatile 2, 26, 259, TRUE
	setmetatile 8, 26, 522, TRUE
	setmetatile 9, 26, 211, TRUE
	setmetatile 10, 26, 212, TRUE
	setmetatile 11, 26, 215, TRUE
	setmetatile 12, 26, 523, TRUE
	setmetatile 13, 26, 524, TRUE
	setmetatile 14, 26, 216, TRUE
	setmetatile 15, 26, 500, TRUE
	setmetatile 9, 27, 154, TRUE
	setmetatile 10, 27, 153, FALSE
	setmetatile 11, 27, 525, FALSE
	setmetatile 12, 27, 526, FALSE
	setmetatile 13, 27, 226, FALSE
	setmetatile 14, 27, 159, TRUE
	setmetatile 9, 28, 513, FALSE
	setmetatile 10, 28, 166, FALSE
	setmetatile 11, 28, 527, FALSE
	setmetatile 12, 28, 528, FALSE
	setmetatile 13, 28, 166, FALSE
	setmetatile 14, 28, 513, FALSE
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
	setmetatile 3, 26, 258, TRUE
	setmetatile 4, 26, 217, TRUE
	setmetatile 5, 26, 213, TRUE
	setmetatile 6, 26, 214, TRUE
	setmetatile 7, 26, 220, TRUE
	setmetatile 8, 26, 522, TRUE
	setmetatile 14, 26, 216, TRUE
	setmetatile 3, 27, 154, TRUE
	setmetatile 4, 27, 227, FALSE
	setmetatile 5, 27, 268, TRUE
	setmetatile 6, 27, 225, TRUE
	setmetatile 7, 27, 228, FALSE
	setmetatile 8, 27, 159, TRUE
	setmetatile 3, 28, 276, FALSE
	setmetatile 4, 28, 277, FALSE
	setmetatile 5, 28, 190, TRUE
	setmetatile 6, 28, 191, TRUE
	setmetatile 7, 28, 277, FALSE
	setmetatile 8, 28, 276, FALSE
	return

Smeltkroes_Gym_Half2_2:
	setmetatile 9, 13, 574, TRUE
	setmetatile 9, 14, 575, TRUE
	setmetatile 8, 19, 576, TRUE
	setmetatile 8, 20, 577, TRUE
	setmetatile 3, 23, 580, FALSE
	setmetatile 4, 23, 490, FALSE
	setmetatile 5, 23, 442, TRUE
	setmetatile 6, 23, 443, TRUE
	setmetatile 7, 23, 366, FALSE
	setmetatile 8, 23, 581, FALSE
	setmetatile 3, 24, 492, TRUE
	setmetatile 4, 24, 248, FALSE
	setmetatile 5, 24, 442, TRUE
	setmetatile 6, 24, 443, TRUE
	setmetatile 7, 24, 280, FALSE
	setmetatile 8, 24, 582, TRUE
	setmetatile 3, 25, 583, TRUE
	setmetatile 4, 25, 625, FALSE
	setmetatile 5, 25, 451, TRUE
	setmetatile 6, 25, 452, TRUE
	setmetatile 7, 25, 644, FALSE
	setmetatile 8, 25, 255, TRUE
	setmetatile 14, 25, 576, TRUE
	setmetatile 3, 26, 586, TRUE
	setmetatile 4, 26, 627, FALSE
	setmetatile 5, 26, 459, TRUE
	setmetatile 6, 26, 650, TRUE
	setmetatile 7, 26, 647, TRUE
	setmetatile 8, 26, 651, TRUE
	setmetatile 14, 26, 577, TRUE
	setmetatile 3, 27, 269, TRUE
	setmetatile 4, 27, 649, FALSE
	setmetatile 5, 27, 588, TRUE
	setmetatile 6, 27, 589, TRUE
	setmetatile 7, 27, 507, TRUE
	setmetatile 8, 27, 274, TRUE
	setmetatile 3, 28, 590, FALSE
	setmetatile 4, 28, 508, FALSE
	setmetatile 5, 28, 442, TRUE
	setmetatile 6, 28, 443, TRUE
	setmetatile 7, 28, 591, FALSE
	setmetatile 8, 28, 592, FALSE
	return

Smeltkroes_Gym_Vol2_2:
	setmetatile 4, 24, 493, FALSE
	setmetatile 7, 24, 496, FALSE
	setmetatile 4, 25, 375, FALSE
	setmetatile 6, 25, 584, TRUE
	setmetatile 7, 25, 498, FALSE
	setmetatile 8, 25, 585, TRUE
	setmetatile 4, 26, 381, FALSE
	setmetatile 6, 26, 460, TRUE
	setmetatile 7, 26, 504, TRUE
	setmetatile 8, 26, 564, TRUE
	setmetatile 4, 27, 506, FALSE
	return

Smeltkroes_Gym_Laad2_2:
	setmetatile 8, 13, 124, TRUE
	setmetatile 9, 13, 574, TRUE
	setmetatile 8, 14, 486, TRUE
	setmetatile 9, 14, 575, TRUE
	setmetatile 3, 19, 208, TRUE
	setmetatile 8, 19, 576, TRUE
	setmetatile 9, 19, 208, TRUE
	setmetatile 3, 20, 500, TRUE
	setmetatile 8, 20, 577, TRUE
	setmetatile 9, 20, 500, TRUE
	setmetatile 10, 22, 277, FALSE
	setmetatile 11, 22, 578, TRUE
	setmetatile 12, 22, 579, TRUE
	setmetatile 13, 22, 362, FALSE
	setmetatile 3, 23, 580, FALSE
	setmetatile 4, 23, 490, FALSE
	setmetatile 5, 23, 442, TRUE
	setmetatile 6, 23, 443, TRUE
	setmetatile 7, 23, 366, FALSE
	setmetatile 8, 23, 581, FALSE
	setmetatile 9, 23, 513, FALSE
	setmetatile 10, 23, 514, TRUE
	setmetatile 11, 23, 515, TRUE
	setmetatile 12, 23, 516, TRUE
	setmetatile 13, 23, 517, TRUE
	setmetatile 14, 23, 513, FALSE
	setmetatile 3, 24, 492, TRUE
	setmetatile 4, 24, 493, FALSE
	setmetatile 5, 24, 442, TRUE
	setmetatile 6, 24, 443, TRUE
	setmetatile 7, 24, 496, FALSE
	setmetatile 8, 24, 582, TRUE
	setmetatile 9, 24, 188, TRUE
	setmetatile 10, 24, 196, TRUE
	setmetatile 11, 24, 171, TRUE
	setmetatile 12, 24, 172, TRUE
	setmetatile 13, 24, 518, TRUE
	setmetatile 14, 24, 166, FALSE
	setmetatile 3, 25, 583, TRUE
	setmetatile 4, 25, 375, FALSE
	setmetatile 5, 25, 451, TRUE
	setmetatile 6, 25, 584, TRUE
	setmetatile 7, 25, 498, FALSE
	setmetatile 8, 25, 585, TRUE
	setmetatile 9, 25, 208, TRUE
	setmetatile 10, 25, 200, TRUE
	setmetatile 11, 25, 205, TRUE
	setmetatile 12, 25, 206, TRUE
	setmetatile 13, 25, 521, TRUE
	setmetatile 14, 25, 576, TRUE
	setmetatile 15, 25, 208, TRUE
	setmetatile 3, 26, 586, TRUE
	setmetatile 4, 26, 381, FALSE
	setmetatile 5, 26, 459, TRUE
	setmetatile 6, 26, 460, TRUE
	setmetatile 7, 26, 504, TRUE
	setmetatile 8, 26, 564, TRUE
	setmetatile 9, 26, 587, TRUE
	setmetatile 10, 26, 212, TRUE
	setmetatile 11, 26, 215, TRUE
	setmetatile 12, 26, 523, TRUE
	setmetatile 13, 26, 524, TRUE
	setmetatile 14, 26, 577, TRUE
	setmetatile 15, 26, 500, TRUE
	setmetatile 3, 27, 269, TRUE
	setmetatile 4, 27, 506, FALSE
	setmetatile 5, 27, 588, TRUE
	setmetatile 6, 27, 589, TRUE
	setmetatile 7, 27, 507, TRUE
	setmetatile 8, 27, 274, TRUE
	setmetatile 9, 27, 154, TRUE
	setmetatile 10, 27, 153, FALSE
	setmetatile 11, 27, 525, FALSE
	setmetatile 12, 27, 526, FALSE
	setmetatile 13, 27, 226, FALSE
	setmetatile 14, 27, 159, TRUE
	setmetatile 3, 28, 590, FALSE
	setmetatile 4, 28, 508, FALSE
	setmetatile 5, 28, 442, TRUE
	setmetatile 6, 28, 443, TRUE
	setmetatile 7, 28, 591, FALSE
	setmetatile 8, 28, 592, FALSE
	setmetatile 9, 28, 513, FALSE
	setmetatile 10, 28, 166, FALSE
	setmetatile 11, 28, 527, FALSE
	setmetatile 12, 28, 528, FALSE
	setmetatile 13, 28, 166, FALSE
	setmetatile 14, 28, 513, FALSE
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
	setmetatile 3, 20, 500, TRUE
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
	setmetatile 15, 13, 602, TRUE
	setmetatile 15, 14, 309, TRUE
	setmetatile 3, 17, 603, FALSE
	setmetatile 4, 17, 604, FALSE
	setmetatile 5, 17, 605, FALSE
	setmetatile 6, 17, 605, FALSE
	setmetatile 7, 17, 606, FALSE
	setmetatile 8, 17, 607, FALSE
	setmetatile 3, 18, 245, TRUE
	setmetatile 4, 18, 608, TRUE
	setmetatile 5, 18, 442, TRUE
	setmetatile 6, 18, 443, TRUE
	setmetatile 7, 18, 245, TRUE
	setmetatile 8, 18, 609, TRUE
	setmetatile 2, 19, 610, TRUE
	setmetatile 3, 19, 250, TRUE
	setmetatile 4, 19, 251, TRUE
	setmetatile 5, 19, 451, TRUE
	setmetatile 6, 19, 452, TRUE
	setmetatile 7, 19, 611, TRUE
	setmetatile 8, 19, 255, TRUE
	setmetatile 15, 19, 612, TRUE
	setmetatile 2, 20, 259, TRUE
	setmetatile 3, 20, 501, TRUE
	setmetatile 4, 20, 261, TRUE
	setmetatile 5, 20, 459, TRUE
	setmetatile 6, 20, 460, TRUE
	setmetatile 7, 20, 613, TRUE
	setmetatile 8, 20, 265, TRUE
	setmetatile 15, 20, 211, TRUE
	setmetatile 3, 21, 269, TRUE
	setmetatile 4, 21, 270, FALSE
	setmetatile 5, 21, 635, FALSE
	setmetatile 6, 21, 636, FALSE
	setmetatile 7, 21, 273, FALSE
	setmetatile 8, 21, 274, TRUE
	setmetatile 3, 22, 614, FALSE
	setmetatile 4, 22, 248, FALSE
	setmetatile 5, 22, 638, FALSE
	setmetatile 6, 22, 639, FALSE
	setmetatile 7, 22, 280, FALSE
	setmetatile 8, 22, 603, FALSE
	return

Smeltkroes_Gym_Vol2_3:
	setmetatile 5, 21, 466, FALSE
	setmetatile 6, 21, 467, FALSE
	setmetatile 5, 22, 475, FALSE
	setmetatile 6, 22, 476, FALSE
	return

Smeltkroes_Gym_Laad2_3:
	setmetatile 8, 13, 124, TRUE
	setmetatile 15, 13, 602, TRUE
	setmetatile 8, 14, 486, TRUE
	setmetatile 15, 14, 309, TRUE
	setmetatile 3, 17, 603, FALSE
	setmetatile 4, 17, 604, FALSE
	setmetatile 5, 17, 605, FALSE
	setmetatile 6, 17, 605, FALSE
	setmetatile 7, 17, 606, FALSE
	setmetatile 8, 17, 607, FALSE
	setmetatile 3, 18, 245, TRUE
	setmetatile 4, 18, 608, TRUE
	setmetatile 5, 18, 442, TRUE
	setmetatile 6, 18, 443, TRUE
	setmetatile 7, 18, 245, TRUE
	setmetatile 8, 18, 609, TRUE
	setmetatile 2, 19, 610, TRUE
	setmetatile 3, 19, 250, TRUE
	setmetatile 4, 19, 251, TRUE
	setmetatile 5, 19, 451, TRUE
	setmetatile 6, 19, 452, TRUE
	setmetatile 7, 19, 611, TRUE
	setmetatile 8, 19, 255, TRUE
	setmetatile 9, 19, 208, TRUE
	setmetatile 15, 19, 612, TRUE
	setmetatile 2, 20, 259, TRUE
	setmetatile 3, 20, 501, TRUE
	setmetatile 4, 20, 261, TRUE
	setmetatile 5, 20, 459, TRUE
	setmetatile 6, 20, 460, TRUE
	setmetatile 7, 20, 613, TRUE
	setmetatile 8, 20, 265, TRUE
	setmetatile 9, 20, 500, TRUE
	setmetatile 15, 20, 211, TRUE
	setmetatile 3, 21, 269, TRUE
	setmetatile 4, 21, 270, FALSE
	setmetatile 5, 21, 466, FALSE
	setmetatile 6, 21, 467, FALSE
	setmetatile 7, 21, 273, FALSE
	setmetatile 8, 21, 274, TRUE
	setmetatile 3, 22, 614, FALSE
	setmetatile 4, 22, 248, FALSE
	setmetatile 5, 22, 475, FALSE
	setmetatile 6, 22, 476, FALSE
	setmetatile 7, 22, 280, FALSE
	setmetatile 8, 22, 603, FALSE
	setmetatile 10, 22, 277, FALSE
	setmetatile 11, 22, 578, TRUE
	setmetatile 12, 22, 579, TRUE
	setmetatile 13, 22, 362, FALSE
	setmetatile 9, 23, 513, FALSE
	setmetatile 10, 23, 514, TRUE
	setmetatile 11, 23, 515, TRUE
	setmetatile 12, 23, 516, TRUE
	setmetatile 13, 23, 517, TRUE
	setmetatile 14, 23, 513, FALSE
	setmetatile 9, 24, 188, TRUE
	setmetatile 10, 24, 196, TRUE
	setmetatile 11, 24, 171, TRUE
	setmetatile 12, 24, 172, TRUE
	setmetatile 13, 24, 518, TRUE
	setmetatile 14, 24, 166, FALSE
	setmetatile 8, 25, 198, TRUE
	setmetatile 9, 25, 208, TRUE
	setmetatile 10, 25, 200, TRUE
	setmetatile 11, 25, 205, TRUE
	setmetatile 12, 25, 206, TRUE
	setmetatile 13, 25, 521, TRUE
	setmetatile 14, 25, 198, TRUE
	setmetatile 15, 25, 208, TRUE
	setmetatile 8, 26, 522, TRUE
	setmetatile 9, 26, 587, TRUE
	setmetatile 10, 26, 212, TRUE
	setmetatile 11, 26, 215, TRUE
	setmetatile 12, 26, 523, TRUE
	setmetatile 13, 26, 524, TRUE
	setmetatile 14, 26, 216, TRUE
	setmetatile 15, 26, 500, TRUE
	setmetatile 9, 27, 154, TRUE
	setmetatile 10, 27, 153, FALSE
	setmetatile 11, 27, 525, FALSE
	setmetatile 12, 27, 526, FALSE
	setmetatile 13, 27, 226, FALSE
	setmetatile 14, 27, 159, TRUE
	setmetatile 9, 28, 513, FALSE
	setmetatile 10, 28, 166, FALSE
	setmetatile 11, 28, 527, FALSE
	setmetatile 12, 28, 528, FALSE
	setmetatile 13, 28, 166, FALSE
	setmetatile 14, 28, 513, FALSE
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

