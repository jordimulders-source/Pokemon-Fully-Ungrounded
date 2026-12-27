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
	setmetatile 3, 52, 410, TRUE
	setmetatile 9, 55, 402, FALSE
	setmetatile 10, 55, 158, FALSE
	setmetatile 11, 55, 167, TRUE
	setmetatile 12, 55, 168, TRUE
	setmetatile 13, 55, 166, FALSE
	setmetatile 14, 55, 402, FALSE
	setmetatile 9, 56, 149, FALSE
	setmetatile 10, 56, 149, FALSE
	setmetatile 11, 56, 167, TRUE
	setmetatile 12, 56, 168, TRUE
	setmetatile 13, 56, 149, FALSE
	setmetatile 14, 56, 149, FALSE
	setmetatile 9, 57, 171, TRUE
	setmetatile 10, 57, 174, TRUE
	setmetatile 11, 57, 175, TRUE
	setmetatile 12, 57, 176, TRUE
	setmetatile 13, 57, 281, TRUE
	setmetatile 14, 57, 174, TRUE
	setmetatile 3, 58, 387, TRUE
	setmetatile 8, 58, 404, TRUE
	setmetatile 9, 58, 179, TRUE
	setmetatile 10, 58, 182, TRUE
	setmetatile 11, 58, 183, TRUE
	setmetatile 12, 58, 184, TRUE
	setmetatile 13, 58, 283, TRUE
	setmetatile 14, 58, 182, TRUE
	setmetatile 9, 59, 340, FALSE
	setmetatile 10, 59, 136, FALSE
	setmetatile 11, 59, 194, TRUE
	setmetatile 12, 59, 195, TRUE
	setmetatile 13, 59, 442, FALSE
	setmetatile 14, 59, 136, FALSE
	setmetatile 9, 60, 409, FALSE
	setmetatile 10, 60, 149, FALSE
	setmetatile 11, 60, 201, TRUE
	setmetatile 12, 60, 202, TRUE
	setmetatile 13, 60, 149, FALSE
	setmetatile 14, 60, 409, FALSE
	return

Smeltkroes_Gym_Half0_0:
	setmetatile 3, 52, 265, TRUE
	setmetatile 9, 55, 207, FALSE
	setmetatile 10, 55, 208, FALSE
	setmetatile 11, 55, 344, TRUE
	setmetatile 12, 55, 345, TRUE
	setmetatile 13, 55, 298, FALSE
	setmetatile 14, 55, 212, FALSE
	setmetatile 9, 56, 213, FALSE
	setmetatile 10, 56, 214, FALSE
	setmetatile 11, 56, 344, TRUE
	setmetatile 12, 56, 345, TRUE
	setmetatile 13, 56, 213, FALSE
	setmetatile 14, 56, 214, FALSE
	setmetatile 9, 57, 222, TRUE
	setmetatile 10, 57, 219, TRUE
	setmetatile 11, 57, 347, TRUE
	setmetatile 12, 57, 348, TRUE
	setmetatile 13, 57, 483, FALSE
	setmetatile 14, 57, 219, TRUE
	setmetatile 3, 58, 181, TRUE
	setmetatile 8, 58, 226, TRUE
	setmetatile 9, 58, 231, TRUE
	setmetatile 10, 58, 228, TRUE
	setmetatile 11, 58, 352, TRUE
	setmetatile 12, 58, 353, TRUE
	setmetatile 13, 58, 485, FALSE
	setmetatile 14, 58, 228, TRUE
	setmetatile 9, 59, 357, FALSE
	setmetatile 10, 59, 358, FALSE
	setmetatile 11, 59, 490, FALSE
	setmetatile 12, 59, 491, FALSE
	setmetatile 13, 59, 492, FALSE
	setmetatile 14, 59, 358, FALSE
	setmetatile 9, 60, 242, FALSE
	setmetatile 10, 60, 214, FALSE
	setmetatile 11, 60, 493, FALSE
	setmetatile 12, 60, 494, FALSE
	setmetatile 13, 60, 213, FALSE
	setmetatile 14, 60, 245, FALSE
	return

Smeltkroes_Gym_Vol0_0:
	setmetatile 13, 56, 346, FALSE
	setmetatile 13, 57, 306, FALSE
	setmetatile 13, 58, 310, FALSE
	setmetatile 11, 59, 359, FALSE
	setmetatile 12, 59, 360, FALSE
	setmetatile 13, 59, 361, FALSE
	setmetatile 11, 60, 367, FALSE
	setmetatile 12, 60, 368, FALSE
	return

Smeltkroes_Gym_Dicht0_1:
	setmetatile 9, 52, 125, TRUE
	setmetatile 14, 52, 334, TRUE
	setmetatile 3, 55, 163, FALSE
	setmetatile 4, 55, 158, FALSE
	setmetatile 5, 55, 164, FALSE
	setmetatile 6, 55, 165, FALSE
	setmetatile 7, 55, 166, FALSE
	setmetatile 8, 55, 163, FALSE
	setmetatile 3, 56, 149, FALSE
	setmetatile 4, 56, 149, FALSE
	setmetatile 5, 56, 169, FALSE
	setmetatile 6, 56, 170, FALSE
	setmetatile 7, 56, 149, FALSE
	setmetatile 8, 56, 149, FALSE
	setmetatile 3, 57, 173, TRUE
	setmetatile 4, 57, 177, TRUE
	setmetatile 5, 57, 171, TRUE
	setmetatile 6, 57, 174, TRUE
	setmetatile 7, 57, 281, TRUE
	setmetatile 8, 57, 172, TRUE
	setmetatile 2, 58, 190, TRUE
	setmetatile 3, 58, 387, TRUE
	setmetatile 4, 58, 186, TRUE
	setmetatile 5, 58, 350, TRUE
	setmetatile 6, 58, 351, TRUE
	setmetatile 7, 58, 283, TRUE
	setmetatile 8, 58, 404, TRUE
	setmetatile 3, 59, 193, TRUE
	setmetatile 4, 59, 197, FALSE
	setmetatile 5, 59, 336, TRUE
	setmetatile 6, 59, 337, TRUE
	setmetatile 7, 59, 356, FALSE
	setmetatile 8, 59, 142, TRUE
	setmetatile 3, 60, 203, FALSE
	setmetatile 4, 60, 149, FALSE
	setmetatile 5, 60, 365, TRUE
	setmetatile 6, 60, 366, TRUE
	setmetatile 7, 60, 148, FALSE
	setmetatile 8, 60, 203, FALSE
	return

Smeltkroes_Gym_Half0_1:
	setmetatile 9, 52, 378, TRUE
	setmetatile 14, 52, 434, TRUE
	setmetatile 3, 55, 380, FALSE
	setmetatile 4, 55, 208, FALSE
	setmetatile 5, 55, 495, TRUE
	setmetatile 6, 55, 496, TRUE
	setmetatile 7, 55, 298, FALSE
	setmetatile 8, 55, 383, FALSE
	setmetatile 3, 56, 213, FALSE
	setmetatile 4, 56, 214, FALSE
	setmetatile 5, 56, 476, TRUE
	setmetatile 6, 56, 477, TRUE
	setmetatile 7, 56, 213, FALSE
	setmetatile 8, 56, 214, FALSE
	setmetatile 3, 57, 218, TRUE
	setmetatile 4, 57, 482, FALSE
	setmetatile 5, 57, 220, TRUE
	setmetatile 6, 57, 221, TRUE
	setmetatile 7, 57, 483, FALSE
	setmetatile 8, 57, 223, TRUE
	setmetatile 2, 58, 403, TRUE
	setmetatile 3, 58, 388, TRUE
	setmetatile 4, 58, 484, FALSE
	setmetatile 5, 58, 435, TRUE
	setmetatile 6, 58, 436, TRUE
	setmetatile 7, 58, 485, FALSE
	setmetatile 8, 58, 437, TRUE
	setmetatile 3, 59, 393, TRUE
	setmetatile 4, 59, 499, FALSE
	setmetatile 5, 59, 438, TRUE
	setmetatile 6, 59, 439, TRUE
	setmetatile 7, 59, 502, FALSE
	setmetatile 8, 59, 441, TRUE
	setmetatile 3, 60, 399, FALSE
	setmetatile 4, 60, 214, FALSE
	setmetatile 5, 60, 443, TRUE
	setmetatile 6, 60, 444, TRUE
	setmetatile 7, 60, 400, FALSE
	setmetatile 8, 60, 401, FALSE
	return

Smeltkroes_Gym_Vol0_1:
	setmetatile 5, 55, 381, TRUE
	setmetatile 6, 55, 382, TRUE
	setmetatile 4, 56, 384, FALSE
	setmetatile 5, 56, 243, TRUE
	setmetatile 6, 56, 244, TRUE
	setmetatile 7, 56, 346, FALSE
	setmetatile 4, 57, 305, FALSE
	setmetatile 7, 57, 306, FALSE
	setmetatile 4, 58, 309, FALSE
	setmetatile 7, 58, 310, FALSE
	setmetatile 4, 59, 394, FALSE
	setmetatile 7, 59, 440, FALSE
	return

Smeltkroes_Gym_Laad0_1:
	setmetatile 3, 52, 410, TRUE
	setmetatile 9, 52, 378, TRUE
	setmetatile 14, 52, 434, TRUE
	setmetatile 3, 55, 380, FALSE
	setmetatile 4, 55, 208, FALSE
	setmetatile 5, 55, 381, TRUE
	setmetatile 6, 55, 382, TRUE
	setmetatile 7, 55, 298, FALSE
	setmetatile 8, 55, 383, FALSE
	setmetatile 9, 55, 402, FALSE
	setmetatile 10, 55, 158, FALSE
	setmetatile 11, 55, 167, TRUE
	setmetatile 12, 55, 168, TRUE
	setmetatile 13, 55, 166, FALSE
	setmetatile 14, 55, 402, FALSE
	setmetatile 3, 56, 213, FALSE
	setmetatile 4, 56, 384, FALSE
	setmetatile 5, 56, 243, TRUE
	setmetatile 6, 56, 244, TRUE
	setmetatile 7, 56, 346, FALSE
	setmetatile 8, 56, 214, FALSE
	setmetatile 9, 56, 149, FALSE
	setmetatile 10, 56, 149, FALSE
	setmetatile 11, 56, 167, TRUE
	setmetatile 12, 56, 168, TRUE
	setmetatile 13, 56, 149, FALSE
	setmetatile 14, 56, 149, FALSE
	setmetatile 3, 57, 218, TRUE
	setmetatile 4, 57, 305, FALSE
	setmetatile 5, 57, 220, TRUE
	setmetatile 6, 57, 221, TRUE
	setmetatile 7, 57, 306, FALSE
	setmetatile 8, 57, 223, TRUE
	setmetatile 9, 57, 171, TRUE
	setmetatile 10, 57, 174, TRUE
	setmetatile 11, 57, 175, TRUE
	setmetatile 12, 57, 176, TRUE
	setmetatile 13, 57, 281, TRUE
	setmetatile 14, 57, 174, TRUE
	setmetatile 2, 58, 403, TRUE
	setmetatile 3, 58, 388, TRUE
	setmetatile 4, 58, 309, FALSE
	setmetatile 5, 58, 435, TRUE
	setmetatile 6, 58, 436, TRUE
	setmetatile 7, 58, 310, FALSE
	setmetatile 8, 58, 437, TRUE
	setmetatile 9, 58, 179, TRUE
	setmetatile 10, 58, 182, TRUE
	setmetatile 11, 58, 183, TRUE
	setmetatile 12, 58, 184, TRUE
	setmetatile 13, 58, 283, TRUE
	setmetatile 14, 58, 182, TRUE
	setmetatile 3, 59, 393, TRUE
	setmetatile 4, 59, 394, FALSE
	setmetatile 5, 59, 438, TRUE
	setmetatile 6, 59, 439, TRUE
	setmetatile 7, 59, 440, FALSE
	setmetatile 8, 59, 441, TRUE
	setmetatile 9, 59, 340, FALSE
	setmetatile 10, 59, 136, FALSE
	setmetatile 11, 59, 194, TRUE
	setmetatile 12, 59, 195, TRUE
	setmetatile 13, 59, 442, FALSE
	setmetatile 14, 59, 136, FALSE
	setmetatile 3, 60, 399, FALSE
	setmetatile 4, 60, 214, FALSE
	setmetatile 5, 60, 443, TRUE
	setmetatile 6, 60, 444, TRUE
	setmetatile 7, 60, 400, FALSE
	setmetatile 8, 60, 401, FALSE
	setmetatile 9, 60, 409, FALSE
	setmetatile 10, 60, 149, FALSE
	setmetatile 11, 60, 201, TRUE
	setmetatile 12, 60, 202, TRUE
	setmetatile 13, 60, 149, FALSE
	setmetatile 14, 60, 409, FALSE
	return

Smeltkroes_Gym_Dicht1_0:
	setmetatile 15, 33, 410, TRUE
	setmetatile 9, 42, 409, FALSE
	setmetatile 10, 42, 149, FALSE
	setmetatile 11, 42, 426, FALSE
	setmetatile 12, 42, 427, FALSE
	setmetatile 13, 42, 149, FALSE
	setmetatile 14, 42, 409, FALSE
	setmetatile 9, 43, 166, FALSE
	setmetatile 10, 43, 158, FALSE
	setmetatile 11, 43, 428, FALSE
	setmetatile 12, 43, 429, FALSE
	setmetatile 13, 43, 166, FALSE
	setmetatile 14, 43, 158, FALSE
	setmetatile 9, 44, 173, TRUE
	setmetatile 10, 44, 177, TRUE
	setmetatile 11, 44, 171, TRUE
	setmetatile 12, 44, 174, TRUE
	setmetatile 13, 44, 281, TRUE
	setmetatile 14, 44, 172, TRUE
	setmetatile 8, 45, 404, TRUE
	setmetatile 9, 45, 450, TRUE
	setmetatile 10, 45, 186, TRUE
	setmetatile 11, 45, 179, TRUE
	setmetatile 12, 45, 182, TRUE
	setmetatile 13, 45, 283, TRUE
	setmetatile 14, 45, 185, TRUE
	setmetatile 9, 46, 430, TRUE
	setmetatile 10, 46, 431, FALSE
	setmetatile 11, 46, 432, FALSE
	setmetatile 12, 46, 433, FALSE
	setmetatile 13, 46, 289, FALSE
	setmetatile 14, 46, 272, TRUE
	setmetatile 9, 47, 402, FALSE
	setmetatile 10, 47, 158, FALSE
	setmetatile 11, 47, 428, FALSE
	setmetatile 12, 47, 429, FALSE
	setmetatile 13, 47, 166, FALSE
	setmetatile 14, 47, 402, FALSE
	return

Smeltkroes_Gym_Half1_0:
	setmetatile 15, 33, 265, TRUE
	setmetatile 9, 42, 242, FALSE
	setmetatile 10, 42, 214, FALSE
	setmetatile 11, 42, 478, TRUE
	setmetatile 12, 42, 479, TRUE
	setmetatile 13, 42, 213, FALSE
	setmetatile 14, 42, 245, FALSE
	setmetatile 9, 43, 298, FALSE
	setmetatile 10, 43, 208, FALSE
	setmetatile 11, 43, 480, TRUE
	setmetatile 12, 43, 481, TRUE
	setmetatile 13, 43, 298, FALSE
	setmetatile 14, 43, 208, FALSE
	setmetatile 9, 44, 218, TRUE
	setmetatile 10, 44, 482, FALSE
	setmetatile 11, 44, 220, TRUE
	setmetatile 12, 44, 221, TRUE
	setmetatile 13, 44, 483, FALSE
	setmetatile 14, 44, 223, TRUE
	setmetatile 8, 45, 226, TRUE
	setmetatile 9, 45, 227, TRUE
	setmetatile 10, 45, 484, FALSE
	setmetatile 11, 45, 229, TRUE
	setmetatile 12, 45, 230, TRUE
	setmetatile 13, 45, 485, FALSE
	setmetatile 14, 45, 232, TRUE
	setmetatile 9, 46, 313, TRUE
	setmetatile 10, 46, 486, FALSE
	setmetatile 11, 46, 487, TRUE
	setmetatile 12, 46, 488, TRUE
	setmetatile 13, 46, 489, FALSE
	setmetatile 14, 46, 318, TRUE
	setmetatile 9, 47, 207, FALSE
	setmetatile 10, 47, 208, FALSE
	setmetatile 11, 47, 480, TRUE
	setmetatile 12, 47, 481, TRUE
	setmetatile 13, 47, 298, FALSE
	setmetatile 14, 47, 212, FALSE
	return

Smeltkroes_Gym_Vol1_0:
	setmetatile 11, 42, 296, TRUE
	setmetatile 12, 42, 297, TRUE
	setmetatile 10, 43, 299, FALSE
	setmetatile 11, 43, 300, TRUE
	setmetatile 12, 43, 301, TRUE
	setmetatile 13, 43, 302, FALSE
	setmetatile 10, 44, 305, FALSE
	setmetatile 13, 44, 306, FALSE
	setmetatile 10, 45, 309, FALSE
	setmetatile 13, 45, 310, FALSE
	setmetatile 10, 46, 314, FALSE
	setmetatile 11, 46, 315, TRUE
	setmetatile 12, 46, 316, TRUE
	setmetatile 13, 46, 317, FALSE
	setmetatile 11, 47, 300, TRUE
	setmetatile 12, 47, 301, TRUE
	return

Smeltkroes_Gym_Dicht1_1:
	setmetatile 3, 33, 125, TRUE
	setmetatile 9, 36, 203, FALSE
	setmetatile 10, 36, 149, FALSE
	setmetatile 11, 36, 276, FALSE
	setmetatile 12, 36, 276, FALSE
	setmetatile 13, 36, 149, FALSE
	setmetatile 14, 36, 203, FALSE
	setmetatile 9, 37, 166, FALSE
	setmetatile 10, 37, 158, FALSE
	setmetatile 11, 37, 277, TRUE
	setmetatile 12, 37, 278, TRUE
	setmetatile 13, 37, 279, FALSE
	setmetatile 14, 37, 158, FALSE
	setmetatile 9, 38, 171, TRUE
	setmetatile 10, 38, 174, TRUE
	setmetatile 11, 38, 171, TRUE
	setmetatile 12, 38, 174, TRUE
	setmetatile 13, 38, 281, TRUE
	setmetatile 14, 38, 174, TRUE
	setmetatile 2, 39, 190, TRUE
	setmetatile 8, 39, 190, TRUE
	setmetatile 9, 39, 179, TRUE
	setmetatile 10, 39, 182, TRUE
	setmetatile 11, 39, 284, TRUE
	setmetatile 12, 39, 285, TRUE
	setmetatile 13, 39, 283, TRUE
	setmetatile 14, 39, 182, TRUE
	setmetatile 9, 40, 269, FALSE
	setmetatile 10, 40, 267, FALSE
	setmetatile 11, 40, 290, TRUE
	setmetatile 12, 40, 291, TRUE
	setmetatile 13, 40, 292, FALSE
	setmetatile 14, 40, 267, FALSE
	setmetatile 9, 41, 163, FALSE
	setmetatile 10, 41, 158, FALSE
	setmetatile 11, 41, 293, TRUE
	setmetatile 12, 41, 294, TRUE
	setmetatile 13, 41, 295, FALSE
	setmetatile 14, 41, 163, FALSE
	setmetatile 9, 45, 450, TRUE
	return

Smeltkroes_Gym_Half1_1:
	setmetatile 3, 33, 378, TRUE
	setmetatile 9, 36, 399, FALSE
	setmetatile 10, 36, 214, FALSE
	setmetatile 11, 36, 411, FALSE
	setmetatile 12, 36, 412, FALSE
	setmetatile 13, 36, 213, FALSE
	setmetatile 14, 36, 401, FALSE
	setmetatile 9, 37, 298, FALSE
	setmetatile 10, 37, 208, FALSE
	setmetatile 11, 37, 413, TRUE
	setmetatile 12, 37, 414, TRUE
	setmetatile 13, 37, 500, FALSE
	setmetatile 14, 37, 208, FALSE
	setmetatile 9, 38, 222, TRUE
	setmetatile 10, 38, 219, TRUE
	setmetatile 11, 38, 220, TRUE
	setmetatile 12, 38, 221, TRUE
	setmetatile 13, 38, 483, FALSE
	setmetatile 14, 38, 219, TRUE
	setmetatile 2, 39, 403, TRUE
	setmetatile 8, 39, 403, TRUE
	setmetatile 9, 39, 231, TRUE
	setmetatile 10, 39, 228, TRUE
	setmetatile 11, 39, 416, TRUE
	setmetatile 12, 39, 417, TRUE
	setmetatile 13, 39, 485, FALSE
	setmetatile 14, 39, 228, TRUE
	setmetatile 9, 40, 418, FALSE
	setmetatile 10, 40, 419, FALSE
	setmetatile 11, 40, 420, TRUE
	setmetatile 12, 40, 421, TRUE
	setmetatile 13, 40, 501, FALSE
	setmetatile 14, 40, 419, FALSE
	setmetatile 9, 41, 380, FALSE
	setmetatile 10, 41, 208, FALSE
	setmetatile 11, 41, 423, TRUE
	setmetatile 12, 41, 424, TRUE
	setmetatile 13, 41, 425, FALSE
	setmetatile 14, 41, 383, FALSE
	setmetatile 9, 45, 405, TRUE
	return

Smeltkroes_Gym_Vol1_1:
	setmetatile 13, 37, 415, FALSE
	setmetatile 13, 38, 306, FALSE
	setmetatile 13, 39, 310, FALSE
	setmetatile 13, 40, 422, FALSE
	return

Smeltkroes_Gym_Laad1_1:
	setmetatile 3, 33, 378, TRUE
	setmetatile 15, 33, 410, TRUE
	setmetatile 9, 36, 399, FALSE
	setmetatile 10, 36, 214, FALSE
	setmetatile 11, 36, 411, FALSE
	setmetatile 12, 36, 412, FALSE
	setmetatile 13, 36, 213, FALSE
	setmetatile 14, 36, 401, FALSE
	setmetatile 9, 37, 298, FALSE
	setmetatile 10, 37, 208, FALSE
	setmetatile 11, 37, 413, TRUE
	setmetatile 12, 37, 414, TRUE
	setmetatile 13, 37, 415, FALSE
	setmetatile 14, 37, 208, FALSE
	setmetatile 9, 38, 222, TRUE
	setmetatile 10, 38, 219, TRUE
	setmetatile 11, 38, 220, TRUE
	setmetatile 12, 38, 221, TRUE
	setmetatile 13, 38, 306, FALSE
	setmetatile 14, 38, 219, TRUE
	setmetatile 2, 39, 403, TRUE
	setmetatile 8, 39, 403, TRUE
	setmetatile 9, 39, 231, TRUE
	setmetatile 10, 39, 228, TRUE
	setmetatile 11, 39, 416, TRUE
	setmetatile 12, 39, 417, TRUE
	setmetatile 13, 39, 310, FALSE
	setmetatile 14, 39, 228, TRUE
	setmetatile 9, 40, 418, FALSE
	setmetatile 10, 40, 419, FALSE
	setmetatile 11, 40, 420, TRUE
	setmetatile 12, 40, 421, TRUE
	setmetatile 13, 40, 422, FALSE
	setmetatile 14, 40, 419, FALSE
	setmetatile 9, 41, 380, FALSE
	setmetatile 10, 41, 208, FALSE
	setmetatile 11, 41, 423, TRUE
	setmetatile 12, 41, 424, TRUE
	setmetatile 13, 41, 425, FALSE
	setmetatile 14, 41, 383, FALSE
	setmetatile 9, 42, 409, FALSE
	setmetatile 10, 42, 149, FALSE
	setmetatile 11, 42, 426, FALSE
	setmetatile 12, 42, 427, FALSE
	setmetatile 13, 42, 149, FALSE
	setmetatile 14, 42, 409, FALSE
	setmetatile 9, 43, 166, FALSE
	setmetatile 10, 43, 158, FALSE
	setmetatile 11, 43, 428, FALSE
	setmetatile 12, 43, 429, FALSE
	setmetatile 13, 43, 166, FALSE
	setmetatile 14, 43, 158, FALSE
	setmetatile 9, 44, 173, TRUE
	setmetatile 10, 44, 177, TRUE
	setmetatile 11, 44, 171, TRUE
	setmetatile 12, 44, 174, TRUE
	setmetatile 13, 44, 281, TRUE
	setmetatile 14, 44, 172, TRUE
	setmetatile 8, 45, 404, TRUE
	setmetatile 9, 45, 405, TRUE
	setmetatile 10, 45, 186, TRUE
	setmetatile 11, 45, 179, TRUE
	setmetatile 12, 45, 182, TRUE
	setmetatile 13, 45, 283, TRUE
	setmetatile 14, 45, 185, TRUE
	setmetatile 9, 46, 430, TRUE
	setmetatile 10, 46, 431, FALSE
	setmetatile 11, 46, 432, FALSE
	setmetatile 12, 46, 433, FALSE
	setmetatile 13, 46, 289, FALSE
	setmetatile 14, 46, 272, TRUE
	setmetatile 9, 47, 402, FALSE
	setmetatile 10, 47, 158, FALSE
	setmetatile 11, 47, 428, FALSE
	setmetatile 12, 47, 429, FALSE
	setmetatile 13, 47, 166, FALSE
	setmetatile 14, 47, 402, FALSE
	return

Smeltkroes_Gym_Dicht1_2:
	setmetatile 9, 33, 131, TRUE
	setmetatile 3, 36, 241, FALSE
	setmetatile 4, 36, 149, FALSE
	setmetatile 5, 36, 167, TRUE
	setmetatile 6, 36, 168, TRUE
	setmetatile 7, 36, 149, FALSE
	setmetatile 8, 36, 241, FALSE
	setmetatile 3, 37, 166, FALSE
	setmetatile 4, 37, 158, FALSE
	setmetatile 5, 37, 167, TRUE
	setmetatile 6, 37, 168, TRUE
	setmetatile 7, 37, 166, FALSE
	setmetatile 8, 37, 158, FALSE
	setmetatile 3, 38, 173, TRUE
	setmetatile 4, 38, 280, TRUE
	setmetatile 5, 38, 175, TRUE
	setmetatile 6, 38, 176, TRUE
	setmetatile 7, 38, 281, TRUE
	setmetatile 8, 38, 172, TRUE
	setmetatile 3, 39, 225, TRUE
	setmetatile 4, 39, 282, TRUE
	setmetatile 5, 39, 183, TRUE
	setmetatile 6, 39, 184, TRUE
	setmetatile 7, 39, 283, TRUE
	setmetatile 8, 39, 190, TRUE
	setmetatile 3, 40, 287, TRUE
	setmetatile 4, 40, 288, FALSE
	setmetatile 5, 40, 194, TRUE
	setmetatile 6, 40, 195, TRUE
	setmetatile 7, 40, 289, FALSE
	setmetatile 8, 40, 268, TRUE
	setmetatile 3, 41, 206, FALSE
	setmetatile 4, 41, 158, FALSE
	setmetatile 5, 41, 201, TRUE
	setmetatile 6, 41, 202, TRUE
	setmetatile 7, 41, 166, FALSE
	setmetatile 8, 41, 206, FALSE
	setmetatile 14, 45, 185, TRUE
	return

Smeltkroes_Gym_Half1_2:
	setmetatile 9, 33, 445, TRUE
	setmetatile 3, 36, 455, FALSE
	setmetatile 4, 36, 214, FALSE
	setmetatile 5, 36, 344, TRUE
	setmetatile 6, 36, 345, TRUE
	setmetatile 7, 36, 213, FALSE
	setmetatile 8, 36, 456, FALSE
	setmetatile 3, 37, 298, FALSE
	setmetatile 4, 37, 208, FALSE
	setmetatile 5, 37, 344, TRUE
	setmetatile 6, 37, 345, TRUE
	setmetatile 7, 37, 298, FALSE
	setmetatile 8, 37, 208, FALSE
	setmetatile 3, 38, 218, TRUE
	setmetatile 4, 38, 503, FALSE
	setmetatile 5, 38, 347, TRUE
	setmetatile 6, 38, 348, TRUE
	setmetatile 7, 38, 483, FALSE
	setmetatile 8, 38, 223, TRUE
	setmetatile 3, 39, 449, TRUE
	setmetatile 4, 39, 498, TRUE
	setmetatile 5, 39, 352, TRUE
	setmetatile 6, 39, 353, TRUE
	setmetatile 7, 39, 485, FALSE
	setmetatile 8, 39, 460, TRUE
	setmetatile 3, 40, 461, TRUE
	setmetatile 4, 40, 462, TRUE
	setmetatile 5, 40, 490, FALSE
	setmetatile 6, 40, 491, FALSE
	setmetatile 7, 40, 489, FALSE
	setmetatile 8, 40, 463, TRUE
	setmetatile 3, 41, 447, FALSE
	setmetatile 4, 41, 208, FALSE
	setmetatile 5, 41, 493, FALSE
	setmetatile 6, 41, 494, FALSE
	setmetatile 7, 41, 298, FALSE
	setmetatile 8, 41, 448, FALSE
	setmetatile 14, 45, 446, TRUE
	return

Smeltkroes_Gym_Vol1_2:
	setmetatile 4, 37, 457, FALSE
	setmetatile 7, 37, 302, FALSE
	setmetatile 4, 38, 458, FALSE
	setmetatile 7, 38, 306, FALSE
	setmetatile 4, 39, 459, TRUE
	setmetatile 7, 39, 310, FALSE
	setmetatile 5, 40, 359, FALSE
	setmetatile 6, 40, 360, FALSE
	setmetatile 7, 40, 317, FALSE
	setmetatile 5, 41, 367, FALSE
	setmetatile 6, 41, 368, FALSE
	return

Smeltkroes_Gym_Laad1_2:
	setmetatile 9, 33, 445, TRUE
	setmetatile 15, 33, 410, TRUE
	setmetatile 3, 36, 455, FALSE
	setmetatile 4, 36, 214, FALSE
	setmetatile 5, 36, 344, TRUE
	setmetatile 6, 36, 345, TRUE
	setmetatile 7, 36, 213, FALSE
	setmetatile 8, 36, 456, FALSE
	setmetatile 3, 37, 298, FALSE
	setmetatile 4, 37, 457, FALSE
	setmetatile 5, 37, 344, TRUE
	setmetatile 6, 37, 345, TRUE
	setmetatile 7, 37, 302, FALSE
	setmetatile 8, 37, 208, FALSE
	setmetatile 3, 38, 218, TRUE
	setmetatile 4, 38, 458, FALSE
	setmetatile 5, 38, 347, TRUE
	setmetatile 6, 38, 348, TRUE
	setmetatile 7, 38, 306, FALSE
	setmetatile 8, 38, 223, TRUE
	setmetatile 3, 39, 449, TRUE
	setmetatile 4, 39, 459, TRUE
	setmetatile 5, 39, 352, TRUE
	setmetatile 6, 39, 353, TRUE
	setmetatile 7, 39, 310, FALSE
	setmetatile 8, 39, 460, TRUE
	setmetatile 3, 40, 461, TRUE
	setmetatile 4, 40, 462, TRUE
	setmetatile 5, 40, 359, FALSE
	setmetatile 6, 40, 360, FALSE
	setmetatile 7, 40, 317, FALSE
	setmetatile 8, 40, 463, TRUE
	setmetatile 3, 41, 447, FALSE
	setmetatile 4, 41, 208, FALSE
	setmetatile 5, 41, 367, FALSE
	setmetatile 6, 41, 368, FALSE
	setmetatile 7, 41, 298, FALSE
	setmetatile 8, 41, 448, FALSE
	setmetatile 9, 42, 409, FALSE
	setmetatile 10, 42, 149, FALSE
	setmetatile 11, 42, 426, FALSE
	setmetatile 12, 42, 427, FALSE
	setmetatile 13, 42, 149, FALSE
	setmetatile 14, 42, 409, FALSE
	setmetatile 9, 43, 166, FALSE
	setmetatile 10, 43, 158, FALSE
	setmetatile 11, 43, 428, FALSE
	setmetatile 12, 43, 429, FALSE
	setmetatile 13, 43, 166, FALSE
	setmetatile 14, 43, 158, FALSE
	setmetatile 9, 44, 173, TRUE
	setmetatile 10, 44, 177, TRUE
	setmetatile 11, 44, 171, TRUE
	setmetatile 12, 44, 174, TRUE
	setmetatile 13, 44, 281, TRUE
	setmetatile 14, 44, 172, TRUE
	setmetatile 8, 45, 404, TRUE
	setmetatile 9, 45, 450, TRUE
	setmetatile 10, 45, 186, TRUE
	setmetatile 11, 45, 179, TRUE
	setmetatile 12, 45, 182, TRUE
	setmetatile 13, 45, 283, TRUE
	setmetatile 14, 45, 446, TRUE
	setmetatile 9, 46, 430, TRUE
	setmetatile 10, 46, 431, FALSE
	setmetatile 11, 46, 432, FALSE
	setmetatile 12, 46, 433, FALSE
	setmetatile 13, 46, 289, FALSE
	setmetatile 14, 46, 272, TRUE
	setmetatile 9, 47, 402, FALSE
	setmetatile 10, 47, 158, FALSE
	setmetatile 11, 47, 428, FALSE
	setmetatile 12, 47, 429, FALSE
	setmetatile 13, 47, 166, FALSE
	setmetatile 14, 47, 402, FALSE
	return

Smeltkroes_Gym_Dicht2_0:
	setmetatile 8, 14, 379, TRUE
	setmetatile 3, 20, 387, TRUE
	setmetatile 9, 20, 387, TRUE
	setmetatile 9, 23, 402, FALSE
	setmetatile 10, 23, 158, FALSE
	setmetatile 11, 23, 204, TRUE
	setmetatile 12, 23, 205, TRUE
	setmetatile 13, 23, 157, FALSE
	setmetatile 14, 23, 402, FALSE
	setmetatile 9, 24, 149, FALSE
	setmetatile 10, 24, 149, FALSE
	setmetatile 11, 24, 154, TRUE
	setmetatile 12, 24, 155, TRUE
	setmetatile 13, 24, 156, FALSE
	setmetatile 14, 24, 149, FALSE
	setmetatile 9, 25, 173, TRUE
	setmetatile 10, 25, 174, TRUE
	setmetatile 11, 25, 171, TRUE
	setmetatile 12, 25, 174, TRUE
	setmetatile 13, 25, 171, TRUE
	setmetatile 14, 25, 172, TRUE
	setmetatile 8, 26, 404, TRUE
	setmetatile 9, 26, 450, TRUE
	setmetatile 10, 26, 182, TRUE
	setmetatile 11, 26, 179, TRUE
	setmetatile 12, 26, 182, TRUE
	setmetatile 13, 26, 179, TRUE
	setmetatile 14, 26, 185, TRUE
	setmetatile 15, 26, 387, TRUE
	setmetatile 9, 27, 406, TRUE
	setmetatile 10, 27, 138, FALSE
	setmetatile 11, 27, 407, FALSE
	setmetatile 12, 27, 408, FALSE
	setmetatile 13, 27, 141, FALSE
	setmetatile 14, 27, 196, TRUE
	setmetatile 9, 28, 409, FALSE
	setmetatile 10, 28, 149, FALSE
	setmetatile 11, 28, 169, FALSE
	setmetatile 12, 28, 170, FALSE
	setmetatile 13, 28, 149, FALSE
	setmetatile 14, 28, 409, FALSE
	return

Smeltkroes_Gym_Half2_0:
	setmetatile 8, 14, 130, TRUE
	setmetatile 3, 20, 181, TRUE
	setmetatile 9, 20, 181, TRUE
	setmetatile 9, 23, 207, FALSE
	setmetatile 10, 23, 208, FALSE
	setmetatile 11, 23, 209, TRUE
	setmetatile 12, 23, 210, TRUE
	setmetatile 13, 23, 211, FALSE
	setmetatile 14, 23, 212, FALSE
	setmetatile 9, 24, 213, FALSE
	setmetatile 10, 24, 214, FALSE
	setmetatile 11, 24, 215, TRUE
	setmetatile 12, 24, 216, TRUE
	setmetatile 13, 24, 217, FALSE
	setmetatile 14, 24, 214, FALSE
	setmetatile 9, 25, 218, TRUE
	setmetatile 10, 25, 219, TRUE
	setmetatile 11, 25, 220, TRUE
	setmetatile 12, 25, 221, TRUE
	setmetatile 13, 25, 222, TRUE
	setmetatile 14, 25, 223, TRUE
	setmetatile 8, 26, 226, TRUE
	setmetatile 9, 26, 227, TRUE
	setmetatile 10, 26, 228, TRUE
	setmetatile 11, 26, 229, TRUE
	setmetatile 12, 26, 230, TRUE
	setmetatile 13, 26, 231, TRUE
	setmetatile 14, 26, 232, TRUE
	setmetatile 15, 26, 181, TRUE
	setmetatile 9, 27, 235, TRUE
	setmetatile 10, 27, 236, FALSE
	setmetatile 11, 27, 474, TRUE
	setmetatile 12, 27, 475, TRUE
	setmetatile 13, 27, 239, FALSE
	setmetatile 14, 27, 240, TRUE
	setmetatile 9, 28, 242, FALSE
	setmetatile 10, 28, 214, FALSE
	setmetatile 11, 28, 476, TRUE
	setmetatile 12, 28, 477, TRUE
	setmetatile 13, 28, 213, FALSE
	setmetatile 14, 28, 245, FALSE
	return

Smeltkroes_Gym_Vol2_0:
	setmetatile 11, 27, 237, TRUE
	setmetatile 12, 27, 238, TRUE
	setmetatile 11, 28, 243, TRUE
	setmetatile 12, 28, 244, TRUE
	return

Smeltkroes_Gym_Dicht2_1:
	setmetatile 3, 14, 125, TRUE
	setmetatile 9, 17, 163, FALSE
	setmetatile 10, 17, 158, FALSE
	setmetatile 11, 17, 164, FALSE
	setmetatile 12, 17, 165, FALSE
	setmetatile 13, 17, 166, FALSE
	setmetatile 14, 17, 163, FALSE
	setmetatile 9, 18, 149, FALSE
	setmetatile 10, 18, 149, FALSE
	setmetatile 11, 18, 169, FALSE
	setmetatile 12, 18, 170, FALSE
	setmetatile 13, 18, 149, FALSE
	setmetatile 14, 18, 149, FALSE
	setmetatile 9, 19, 173, TRUE
	setmetatile 10, 19, 177, TRUE
	setmetatile 11, 19, 171, TRUE
	setmetatile 12, 19, 174, TRUE
	setmetatile 13, 19, 178, TRUE
	setmetatile 14, 19, 172, TRUE
	setmetatile 9, 20, 387, TRUE
	setmetatile 10, 20, 186, TRUE
	setmetatile 11, 20, 187, TRUE
	setmetatile 12, 20, 188, TRUE
	setmetatile 13, 20, 189, TRUE
	setmetatile 14, 20, 190, TRUE
	setmetatile 9, 21, 193, TRUE
	setmetatile 10, 21, 197, FALSE
	setmetatile 11, 21, 144, TRUE
	setmetatile 12, 21, 145, TRUE
	setmetatile 13, 21, 198, FALSE
	setmetatile 14, 21, 137, TRUE
	setmetatile 9, 22, 203, FALSE
	setmetatile 10, 22, 149, FALSE
	setmetatile 11, 22, 204, TRUE
	setmetatile 12, 22, 205, TRUE
	setmetatile 13, 22, 148, FALSE
	setmetatile 14, 22, 203, FALSE
	setmetatile 2, 26, 190, TRUE
	setmetatile 9, 26, 450, TRUE
	return

Smeltkroes_Gym_Half2_1:
	setmetatile 3, 14, 378, TRUE
	setmetatile 9, 17, 380, FALSE
	setmetatile 10, 17, 208, FALSE
	setmetatile 11, 17, 495, TRUE
	setmetatile 12, 17, 496, TRUE
	setmetatile 13, 17, 298, FALSE
	setmetatile 14, 17, 383, FALSE
	setmetatile 9, 18, 213, FALSE
	setmetatile 10, 18, 214, FALSE
	setmetatile 11, 18, 476, TRUE
	setmetatile 12, 18, 477, TRUE
	setmetatile 13, 18, 213, FALSE
	setmetatile 14, 18, 214, FALSE
	setmetatile 9, 19, 218, TRUE
	setmetatile 10, 19, 482, FALSE
	setmetatile 11, 19, 220, TRUE
	setmetatile 12, 19, 221, TRUE
	setmetatile 13, 19, 497, FALSE
	setmetatile 14, 19, 223, TRUE
	setmetatile 9, 20, 388, TRUE
	setmetatile 10, 20, 484, FALSE
	setmetatile 11, 20, 389, TRUE
	setmetatile 12, 20, 390, TRUE
	setmetatile 13, 20, 498, TRUE
	setmetatile 14, 20, 392, TRUE
	setmetatile 9, 21, 393, TRUE
	setmetatile 10, 21, 499, FALSE
	setmetatile 11, 21, 395, TRUE
	setmetatile 12, 21, 396, TRUE
	setmetatile 13, 21, 397, TRUE
	setmetatile 14, 21, 398, TRUE
	setmetatile 9, 22, 399, FALSE
	setmetatile 10, 22, 214, FALSE
	setmetatile 11, 22, 209, TRUE
	setmetatile 12, 22, 210, TRUE
	setmetatile 13, 22, 400, FALSE
	setmetatile 14, 22, 401, FALSE
	setmetatile 2, 26, 403, TRUE
	setmetatile 9, 26, 405, TRUE
	return

Smeltkroes_Gym_Vol2_1:
	setmetatile 11, 17, 381, TRUE
	setmetatile 12, 17, 382, TRUE
	setmetatile 10, 18, 384, FALSE
	setmetatile 11, 18, 243, TRUE
	setmetatile 12, 18, 244, TRUE
	setmetatile 13, 18, 385, FALSE
	setmetatile 10, 19, 305, FALSE
	setmetatile 13, 19, 386, FALSE
	setmetatile 10, 20, 309, FALSE
	setmetatile 13, 20, 391, TRUE
	setmetatile 10, 21, 394, FALSE
	return

Smeltkroes_Gym_Laad2_1:
	setmetatile 3, 14, 378, TRUE
	setmetatile 8, 14, 379, TRUE
	setmetatile 9, 17, 380, FALSE
	setmetatile 10, 17, 208, FALSE
	setmetatile 11, 17, 381, TRUE
	setmetatile 12, 17, 382, TRUE
	setmetatile 13, 17, 298, FALSE
	setmetatile 14, 17, 383, FALSE
	setmetatile 9, 18, 213, FALSE
	setmetatile 10, 18, 384, FALSE
	setmetatile 11, 18, 243, TRUE
	setmetatile 12, 18, 244, TRUE
	setmetatile 13, 18, 385, FALSE
	setmetatile 14, 18, 214, FALSE
	setmetatile 9, 19, 218, TRUE
	setmetatile 10, 19, 305, FALSE
	setmetatile 11, 19, 220, TRUE
	setmetatile 12, 19, 221, TRUE
	setmetatile 13, 19, 386, FALSE
	setmetatile 14, 19, 223, TRUE
	setmetatile 3, 20, 387, TRUE
	setmetatile 9, 20, 388, TRUE
	setmetatile 10, 20, 309, FALSE
	setmetatile 11, 20, 389, TRUE
	setmetatile 12, 20, 390, TRUE
	setmetatile 13, 20, 391, TRUE
	setmetatile 14, 20, 392, TRUE
	setmetatile 9, 21, 393, TRUE
	setmetatile 10, 21, 394, FALSE
	setmetatile 11, 21, 395, TRUE
	setmetatile 12, 21, 396, TRUE
	setmetatile 13, 21, 397, TRUE
	setmetatile 14, 21, 398, TRUE
	setmetatile 9, 22, 399, FALSE
	setmetatile 10, 22, 214, FALSE
	setmetatile 11, 22, 209, TRUE
	setmetatile 12, 22, 210, TRUE
	setmetatile 13, 22, 400, FALSE
	setmetatile 14, 22, 401, FALSE
	setmetatile 9, 23, 402, FALSE
	setmetatile 10, 23, 158, FALSE
	setmetatile 11, 23, 204, TRUE
	setmetatile 12, 23, 205, TRUE
	setmetatile 13, 23, 157, FALSE
	setmetatile 14, 23, 402, FALSE
	setmetatile 9, 24, 149, FALSE
	setmetatile 10, 24, 149, FALSE
	setmetatile 11, 24, 154, TRUE
	setmetatile 12, 24, 155, TRUE
	setmetatile 13, 24, 156, FALSE
	setmetatile 14, 24, 149, FALSE
	setmetatile 9, 25, 173, TRUE
	setmetatile 10, 25, 174, TRUE
	setmetatile 11, 25, 171, TRUE
	setmetatile 12, 25, 174, TRUE
	setmetatile 13, 25, 171, TRUE
	setmetatile 14, 25, 172, TRUE
	setmetatile 2, 26, 403, TRUE
	setmetatile 8, 26, 404, TRUE
	setmetatile 9, 26, 405, TRUE
	setmetatile 10, 26, 182, TRUE
	setmetatile 11, 26, 179, TRUE
	setmetatile 12, 26, 182, TRUE
	setmetatile 13, 26, 179, TRUE
	setmetatile 14, 26, 185, TRUE
	setmetatile 15, 26, 387, TRUE
	setmetatile 9, 27, 406, TRUE
	setmetatile 10, 27, 138, FALSE
	setmetatile 11, 27, 407, FALSE
	setmetatile 12, 27, 408, FALSE
	setmetatile 13, 27, 141, FALSE
	setmetatile 14, 27, 196, TRUE
	setmetatile 9, 28, 409, FALSE
	setmetatile 10, 28, 149, FALSE
	setmetatile 11, 28, 169, FALSE
	setmetatile 12, 28, 170, FALSE
	setmetatile 13, 28, 149, FALSE
	setmetatile 14, 28, 409, FALSE
	return

Smeltkroes_Gym_Dicht2_2:
	setmetatile 9, 14, 131, TRUE
	setmetatile 8, 20, 185, TRUE
	setmetatile 3, 23, 206, FALSE
	setmetatile 4, 23, 158, FALSE
	setmetatile 5, 23, 167, TRUE
	setmetatile 6, 23, 168, TRUE
	setmetatile 7, 23, 166, FALSE
	setmetatile 8, 23, 206, FALSE
	setmetatile 3, 24, 149, FALSE
	setmetatile 4, 24, 149, FALSE
	setmetatile 5, 24, 167, TRUE
	setmetatile 6, 24, 168, TRUE
	setmetatile 7, 24, 149, FALSE
	setmetatile 8, 24, 149, FALSE
	setmetatile 3, 25, 173, TRUE
	setmetatile 4, 25, 177, TRUE
	setmetatile 5, 25, 175, TRUE
	setmetatile 6, 25, 176, TRUE
	setmetatile 7, 25, 178, TRUE
	setmetatile 8, 25, 172, TRUE
	setmetatile 3, 26, 225, TRUE
	setmetatile 4, 26, 186, TRUE
	setmetatile 5, 26, 183, TRUE
	setmetatile 6, 26, 184, TRUE
	setmetatile 7, 26, 189, TRUE
	setmetatile 8, 26, 404, TRUE
	setmetatile 14, 26, 185, TRUE
	setmetatile 3, 27, 143, TRUE
	setmetatile 4, 27, 197, FALSE
	setmetatile 5, 27, 233, TRUE
	setmetatile 6, 27, 195, TRUE
	setmetatile 7, 27, 234, FALSE
	setmetatile 8, 27, 142, TRUE
	setmetatile 3, 28, 241, FALSE
	setmetatile 4, 28, 149, FALSE
	setmetatile 5, 28, 167, TRUE
	setmetatile 6, 28, 168, TRUE
	setmetatile 7, 28, 149, FALSE
	setmetatile 8, 28, 241, FALSE
	return

Smeltkroes_Gym_Half2_2:
	setmetatile 9, 14, 445, TRUE
	setmetatile 8, 20, 446, TRUE
	setmetatile 3, 23, 447, FALSE
	setmetatile 4, 23, 208, FALSE
	setmetatile 5, 23, 344, TRUE
	setmetatile 6, 23, 345, TRUE
	setmetatile 7, 23, 298, FALSE
	setmetatile 8, 23, 448, FALSE
	setmetatile 3, 24, 213, FALSE
	setmetatile 4, 24, 214, FALSE
	setmetatile 5, 24, 344, TRUE
	setmetatile 6, 24, 345, TRUE
	setmetatile 7, 24, 213, FALSE
	setmetatile 8, 24, 214, FALSE
	setmetatile 3, 25, 218, TRUE
	setmetatile 4, 25, 482, FALSE
	setmetatile 5, 25, 347, TRUE
	setmetatile 6, 25, 348, TRUE
	setmetatile 7, 25, 497, FALSE
	setmetatile 8, 25, 223, TRUE
	setmetatile 3, 26, 449, TRUE
	setmetatile 4, 26, 484, FALSE
	setmetatile 5, 26, 352, TRUE
	setmetatile 6, 26, 353, TRUE
	setmetatile 7, 26, 498, TRUE
	setmetatile 8, 26, 437, TRUE
	setmetatile 14, 26, 446, TRUE
	setmetatile 3, 27, 451, TRUE
	setmetatile 4, 27, 499, FALSE
	setmetatile 5, 27, 452, TRUE
	setmetatile 6, 27, 453, TRUE
	setmetatile 7, 27, 454, TRUE
	setmetatile 8, 27, 441, TRUE
	setmetatile 3, 28, 455, FALSE
	setmetatile 4, 28, 214, FALSE
	setmetatile 5, 28, 344, TRUE
	setmetatile 6, 28, 345, TRUE
	setmetatile 7, 28, 213, FALSE
	setmetatile 8, 28, 456, FALSE
	return

Smeltkroes_Gym_Vol2_2:
	setmetatile 4, 24, 384, FALSE
	setmetatile 7, 24, 385, FALSE
	setmetatile 4, 25, 305, FALSE
	setmetatile 7, 25, 386, FALSE
	setmetatile 4, 26, 309, FALSE
	setmetatile 7, 26, 391, TRUE
	setmetatile 4, 27, 394, FALSE
	return

Smeltkroes_Gym_Laad2_2:
	setmetatile 8, 14, 379, TRUE
	setmetatile 9, 14, 445, TRUE
	setmetatile 3, 20, 387, TRUE
	setmetatile 8, 20, 446, TRUE
	setmetatile 9, 20, 387, TRUE
	setmetatile 3, 23, 447, FALSE
	setmetatile 4, 23, 208, FALSE
	setmetatile 5, 23, 344, TRUE
	setmetatile 6, 23, 345, TRUE
	setmetatile 7, 23, 298, FALSE
	setmetatile 8, 23, 448, FALSE
	setmetatile 9, 23, 402, FALSE
	setmetatile 10, 23, 158, FALSE
	setmetatile 11, 23, 204, TRUE
	setmetatile 12, 23, 205, TRUE
	setmetatile 13, 23, 157, FALSE
	setmetatile 14, 23, 402, FALSE
	setmetatile 3, 24, 213, FALSE
	setmetatile 4, 24, 384, FALSE
	setmetatile 5, 24, 344, TRUE
	setmetatile 6, 24, 345, TRUE
	setmetatile 7, 24, 385, FALSE
	setmetatile 8, 24, 214, FALSE
	setmetatile 9, 24, 149, FALSE
	setmetatile 10, 24, 149, FALSE
	setmetatile 11, 24, 154, TRUE
	setmetatile 12, 24, 155, TRUE
	setmetatile 13, 24, 156, FALSE
	setmetatile 14, 24, 149, FALSE
	setmetatile 3, 25, 218, TRUE
	setmetatile 4, 25, 305, FALSE
	setmetatile 5, 25, 347, TRUE
	setmetatile 6, 25, 348, TRUE
	setmetatile 7, 25, 386, FALSE
	setmetatile 8, 25, 223, TRUE
	setmetatile 9, 25, 173, TRUE
	setmetatile 10, 25, 174, TRUE
	setmetatile 11, 25, 171, TRUE
	setmetatile 12, 25, 174, TRUE
	setmetatile 13, 25, 171, TRUE
	setmetatile 14, 25, 172, TRUE
	setmetatile 3, 26, 449, TRUE
	setmetatile 4, 26, 309, FALSE
	setmetatile 5, 26, 352, TRUE
	setmetatile 6, 26, 353, TRUE
	setmetatile 7, 26, 391, TRUE
	setmetatile 8, 26, 437, TRUE
	setmetatile 9, 26, 450, TRUE
	setmetatile 10, 26, 182, TRUE
	setmetatile 11, 26, 179, TRUE
	setmetatile 12, 26, 182, TRUE
	setmetatile 13, 26, 179, TRUE
	setmetatile 14, 26, 446, TRUE
	setmetatile 15, 26, 387, TRUE
	setmetatile 3, 27, 451, TRUE
	setmetatile 4, 27, 394, FALSE
	setmetatile 5, 27, 452, TRUE
	setmetatile 6, 27, 453, TRUE
	setmetatile 7, 27, 454, TRUE
	setmetatile 8, 27, 441, TRUE
	setmetatile 9, 27, 406, TRUE
	setmetatile 10, 27, 138, FALSE
	setmetatile 11, 27, 407, FALSE
	setmetatile 12, 27, 408, FALSE
	setmetatile 13, 27, 141, FALSE
	setmetatile 14, 27, 196, TRUE
	setmetatile 3, 28, 455, FALSE
	setmetatile 4, 28, 214, FALSE
	setmetatile 5, 28, 344, TRUE
	setmetatile 6, 28, 345, TRUE
	setmetatile 7, 28, 213, FALSE
	setmetatile 8, 28, 456, FALSE
	setmetatile 9, 28, 409, FALSE
	setmetatile 10, 28, 149, FALSE
	setmetatile 11, 28, 169, FALSE
	setmetatile 12, 28, 170, FALSE
	setmetatile 13, 28, 149, FALSE
	setmetatile 14, 28, 409, FALSE
	return

Smeltkroes_Gym_Dicht2_3:
	setmetatile 15, 14, 134, TRUE
	setmetatile 3, 17, 159, FALSE
	setmetatile 4, 17, 160, FALSE
	setmetatile 5, 17, 161, FALSE
	setmetatile 6, 17, 161, FALSE
	setmetatile 7, 17, 162, FALSE
	setmetatile 8, 17, 159, FALSE
	setmetatile 3, 18, 149, FALSE
	setmetatile 4, 18, 149, FALSE
	setmetatile 5, 18, 167, TRUE
	setmetatile 6, 18, 168, TRUE
	setmetatile 7, 18, 149, FALSE
	setmetatile 8, 18, 149, FALSE
	setmetatile 3, 19, 173, TRUE
	setmetatile 4, 19, 174, TRUE
	setmetatile 5, 19, 175, TRUE
	setmetatile 6, 19, 176, TRUE
	setmetatile 7, 19, 171, TRUE
	setmetatile 8, 19, 172, TRUE
	setmetatile 2, 20, 180, TRUE
	setmetatile 3, 20, 387, TRUE
	setmetatile 4, 20, 182, TRUE
	setmetatile 5, 20, 183, TRUE
	setmetatile 6, 20, 184, TRUE
	setmetatile 7, 20, 179, TRUE
	setmetatile 8, 20, 185, TRUE
	setmetatile 15, 20, 191, TRUE
	setmetatile 3, 21, 193, TRUE
	setmetatile 4, 21, 138, FALSE
	setmetatile 5, 21, 194, TRUE
	setmetatile 6, 21, 195, TRUE
	setmetatile 7, 21, 141, FALSE
	setmetatile 8, 21, 196, TRUE
	setmetatile 3, 22, 200, FALSE
	setmetatile 4, 22, 149, FALSE
	setmetatile 5, 22, 201, TRUE
	setmetatile 6, 22, 202, TRUE
	setmetatile 7, 22, 149, FALSE
	setmetatile 8, 22, 200, FALSE
	return

Smeltkroes_Gym_Half2_3:
	setmetatile 15, 14, 464, TRUE
	setmetatile 3, 17, 465, FALSE
	setmetatile 4, 17, 466, FALSE
	setmetatile 5, 17, 467, FALSE
	setmetatile 6, 17, 467, FALSE
	setmetatile 7, 17, 468, FALSE
	setmetatile 8, 17, 469, FALSE
	setmetatile 3, 18, 213, FALSE
	setmetatile 4, 18, 214, FALSE
	setmetatile 5, 18, 344, TRUE
	setmetatile 6, 18, 345, TRUE
	setmetatile 7, 18, 213, FALSE
	setmetatile 8, 18, 214, FALSE
	setmetatile 3, 19, 218, TRUE
	setmetatile 4, 19, 219, TRUE
	setmetatile 5, 19, 347, TRUE
	setmetatile 6, 19, 348, TRUE
	setmetatile 7, 19, 222, TRUE
	setmetatile 8, 19, 223, TRUE
	setmetatile 2, 20, 470, TRUE
	setmetatile 3, 20, 388, TRUE
	setmetatile 4, 20, 228, TRUE
	setmetatile 5, 20, 352, TRUE
	setmetatile 6, 20, 353, TRUE
	setmetatile 7, 20, 231, TRUE
	setmetatile 8, 20, 232, TRUE
	setmetatile 15, 20, 471, TRUE
	setmetatile 3, 21, 393, TRUE
	setmetatile 4, 21, 236, FALSE
	setmetatile 5, 21, 490, FALSE
	setmetatile 6, 21, 491, FALSE
	setmetatile 7, 21, 239, FALSE
	setmetatile 8, 21, 240, TRUE
	setmetatile 3, 22, 472, FALSE
	setmetatile 4, 22, 214, FALSE
	setmetatile 5, 22, 493, FALSE
	setmetatile 6, 22, 494, FALSE
	setmetatile 7, 22, 213, FALSE
	setmetatile 8, 22, 473, FALSE
	return

Smeltkroes_Gym_Vol2_3:
	setmetatile 5, 21, 359, FALSE
	setmetatile 6, 21, 360, FALSE
	setmetatile 5, 22, 367, FALSE
	setmetatile 6, 22, 368, FALSE
	return

Smeltkroes_Gym_Laad2_3:
	setmetatile 8, 14, 379, TRUE
	setmetatile 15, 14, 464, TRUE
	setmetatile 3, 17, 465, FALSE
	setmetatile 4, 17, 466, FALSE
	setmetatile 5, 17, 467, FALSE
	setmetatile 6, 17, 467, FALSE
	setmetatile 7, 17, 468, FALSE
	setmetatile 8, 17, 469, FALSE
	setmetatile 3, 18, 213, FALSE
	setmetatile 4, 18, 214, FALSE
	setmetatile 5, 18, 344, TRUE
	setmetatile 6, 18, 345, TRUE
	setmetatile 7, 18, 213, FALSE
	setmetatile 8, 18, 214, FALSE
	setmetatile 3, 19, 218, TRUE
	setmetatile 4, 19, 219, TRUE
	setmetatile 5, 19, 347, TRUE
	setmetatile 6, 19, 348, TRUE
	setmetatile 7, 19, 222, TRUE
	setmetatile 8, 19, 223, TRUE
	setmetatile 2, 20, 470, TRUE
	setmetatile 3, 20, 388, TRUE
	setmetatile 4, 20, 228, TRUE
	setmetatile 5, 20, 352, TRUE
	setmetatile 6, 20, 353, TRUE
	setmetatile 7, 20, 231, TRUE
	setmetatile 8, 20, 232, TRUE
	setmetatile 9, 20, 387, TRUE
	setmetatile 15, 20, 471, TRUE
	setmetatile 3, 21, 393, TRUE
	setmetatile 4, 21, 236, FALSE
	setmetatile 5, 21, 359, FALSE
	setmetatile 6, 21, 360, FALSE
	setmetatile 7, 21, 239, FALSE
	setmetatile 8, 21, 240, TRUE
	setmetatile 3, 22, 472, FALSE
	setmetatile 4, 22, 214, FALSE
	setmetatile 5, 22, 367, FALSE
	setmetatile 6, 22, 368, FALSE
	setmetatile 7, 22, 213, FALSE
	setmetatile 8, 22, 473, FALSE
	setmetatile 9, 23, 402, FALSE
	setmetatile 10, 23, 158, FALSE
	setmetatile 11, 23, 204, TRUE
	setmetatile 12, 23, 205, TRUE
	setmetatile 13, 23, 157, FALSE
	setmetatile 14, 23, 402, FALSE
	setmetatile 9, 24, 149, FALSE
	setmetatile 10, 24, 149, FALSE
	setmetatile 11, 24, 154, TRUE
	setmetatile 12, 24, 155, TRUE
	setmetatile 13, 24, 156, FALSE
	setmetatile 14, 24, 149, FALSE
	setmetatile 9, 25, 173, TRUE
	setmetatile 10, 25, 174, TRUE
	setmetatile 11, 25, 171, TRUE
	setmetatile 12, 25, 174, TRUE
	setmetatile 13, 25, 171, TRUE
	setmetatile 14, 25, 172, TRUE
	setmetatile 8, 26, 404, TRUE
	setmetatile 9, 26, 450, TRUE
	setmetatile 10, 26, 182, TRUE
	setmetatile 11, 26, 179, TRUE
	setmetatile 12, 26, 182, TRUE
	setmetatile 13, 26, 179, TRUE
	setmetatile 14, 26, 185, TRUE
	setmetatile 15, 26, 387, TRUE
	setmetatile 9, 27, 406, TRUE
	setmetatile 10, 27, 138, FALSE
	setmetatile 11, 27, 407, FALSE
	setmetatile 12, 27, 408, FALSE
	setmetatile 13, 27, 141, FALSE
	setmetatile 14, 27, 196, TRUE
	setmetatile 9, 28, 409, FALSE
	setmetatile 10, 28, 149, FALSE
	setmetatile 11, 28, 169, FALSE
	setmetatile 12, 28, 170, FALSE
	setmetatile 13, 28, 149, FALSE
	setmetatile 14, 28, 409, FALSE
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
	warp MAP_SMELTKROES_GYM, 1, 62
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

