@ Gemaakt door tools/grounded/maptools/sielo_wereld.py (teksten: sielo_inhoud.py)
Smeltkroes_Gym_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, Smeltkroes_Gym_OnLoad
	.byte 0

Smeltkroes_Gym_OnLoad:
	call_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_Laad0_1
	call_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_Laad1_1
	call_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_Laad1_2
	call_if_set FLAG_DAKRAAM_ZAAL2_LUIK4, Smeltkroes_Gym_Laad1_3
	call_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_Laad2_1
	call_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_Laad3_1
	end

Smeltkroes_Gym_Dicht0_0:
	setmetatile 9, 52, 394, TRUE
	setmetatile 3, 55, 413, FALSE
	setmetatile 4, 55, 161, FALSE
	setmetatile 5, 55, 163, FALSE
	setmetatile 6, 55, 164, FALSE
	setmetatile 7, 55, 165, FALSE
	setmetatile 8, 55, 413, FALSE
	setmetatile 3, 56, 154, FALSE
	setmetatile 4, 56, 154, FALSE
	setmetatile 5, 56, 172, FALSE
	setmetatile 6, 56, 173, FALSE
	setmetatile 7, 56, 154, FALSE
	setmetatile 8, 56, 154, FALSE
	setmetatile 3, 57, 179, TRUE
	setmetatile 4, 57, 416, TRUE
	setmetatile 5, 57, 177, TRUE
	setmetatile 6, 57, 181, TRUE
	setmetatile 7, 57, 329, TRUE
	setmetatile 8, 57, 178, TRUE
	setmetatile 3, 58, 405, TRUE
	setmetatile 4, 58, 419, TRUE
	setmetatile 5, 58, 444, TRUE
	setmetatile 6, 58, 445, TRUE
	setmetatile 7, 58, 331, TRUE
	setmetatile 8, 58, 420, TRUE
	setmetatile 15, 58, 405, TRUE
	setmetatile 3, 59, 147, TRUE
	setmetatile 4, 59, 423, FALSE
	setmetatile 5, 59, 361, TRUE
	setmetatile 6, 59, 362, TRUE
	setmetatile 7, 59, 446, FALSE
	setmetatile 8, 59, 363, TRUE
	setmetatile 3, 60, 430, FALSE
	setmetatile 4, 60, 154, FALSE
	setmetatile 5, 60, 383, TRUE
	setmetatile 6, 60, 384, TRUE
	setmetatile 7, 60, 153, FALSE
	setmetatile 8, 60, 430, FALSE
	return

Smeltkroes_Gym_Half0_0:
	setmetatile 9, 52, 134, TRUE
	setmetatile 3, 55, 219, FALSE
	setmetatile 4, 55, 167, FALSE
	setmetatile 5, 55, 488, TRUE
	setmetatile 6, 55, 489, TRUE
	setmetatile 7, 55, 170, FALSE
	setmetatile 8, 55, 223, FALSE
	setmetatile 3, 56, 174, FALSE
	setmetatile 4, 56, 175, FALSE
	setmetatile 5, 56, 481, TRUE
	setmetatile 6, 56, 482, TRUE
	setmetatile 7, 56, 174, FALSE
	setmetatile 8, 56, 175, FALSE
	setmetatile 3, 57, 183, TRUE
	setmetatile 4, 57, 473, FALSE
	setmetatile 5, 57, 230, TRUE
	setmetatile 6, 57, 231, TRUE
	setmetatile 7, 57, 474, FALSE
	setmetatile 8, 57, 188, TRUE
	setmetatile 3, 58, 371, TRUE
	setmetatile 4, 58, 475, FALSE
	setmetatile 5, 58, 372, TRUE
	setmetatile 6, 58, 373, TRUE
	setmetatile 7, 58, 476, FALSE
	setmetatile 8, 58, 240, TRUE
	setmetatile 15, 58, 191, TRUE
	setmetatile 3, 59, 374, TRUE
	setmetatile 4, 59, 477, FALSE
	setmetatile 5, 59, 375, TRUE
	setmetatile 6, 59, 376, TRUE
	setmetatile 7, 59, 490, FALSE
	setmetatile 8, 59, 250, TRUE
	setmetatile 3, 60, 256, FALSE
	setmetatile 4, 60, 175, FALSE
	setmetatile 5, 60, 379, TRUE
	setmetatile 6, 60, 380, TRUE
	setmetatile 7, 60, 325, FALSE
	setmetatile 8, 60, 259, FALSE
	return

Smeltkroes_Gym_Vol0_0:
	setmetatile 5, 55, 368, TRUE
	setmetatile 6, 55, 369, TRUE
	setmetatile 4, 56, 225, FALSE
	setmetatile 5, 56, 257, TRUE
	setmetatile 6, 56, 258, TRUE
	setmetatile 7, 56, 370, FALSE
	setmetatile 4, 57, 229, FALSE
	setmetatile 7, 57, 232, FALSE
	setmetatile 4, 58, 236, FALSE
	setmetatile 7, 58, 239, FALSE
	setmetatile 4, 59, 246, FALSE
	setmetatile 7, 59, 377, FALSE
	return

Smeltkroes_Gym_Dicht0_1:
	setmetatile 3, 52, 129, TRUE
	setmetatile 9, 55, 162, FALSE
	setmetatile 10, 55, 161, FALSE
	setmetatile 11, 55, 158, TRUE
	setmetatile 12, 55, 159, TRUE
	setmetatile 13, 55, 165, FALSE
	setmetatile 14, 55, 162, FALSE
	setmetatile 9, 56, 154, FALSE
	setmetatile 10, 56, 154, FALSE
	setmetatile 11, 56, 158, TRUE
	setmetatile 12, 56, 159, TRUE
	setmetatile 13, 56, 154, FALSE
	setmetatile 14, 56, 154, FALSE
	setmetatile 9, 57, 179, TRUE
	setmetatile 10, 57, 181, TRUE
	setmetatile 11, 57, 233, TRUE
	setmetatile 12, 57, 234, TRUE
	setmetatile 13, 57, 182, TRUE
	setmetatile 14, 57, 178, TRUE
	setmetatile 2, 58, 190, TRUE
	setmetatile 9, 58, 309, TRUE
	setmetatile 10, 58, 202, TRUE
	setmetatile 11, 58, 241, TRUE
	setmetatile 12, 58, 242, TRUE
	setmetatile 13, 58, 195, TRUE
	setmetatile 14, 58, 190, TRUE
	setmetatile 9, 59, 141, TRUE
	setmetatile 10, 59, 142, FALSE
	setmetatile 11, 59, 252, TRUE
	setmetatile 12, 59, 253, TRUE
	setmetatile 13, 59, 254, FALSE
	setmetatile 14, 59, 203, TRUE
	setmetatile 9, 60, 212, FALSE
	setmetatile 10, 60, 154, FALSE
	setmetatile 11, 60, 261, TRUE
	setmetatile 12, 60, 262, TRUE
	setmetatile 13, 60, 154, FALSE
	setmetatile 14, 60, 212, FALSE
	return

Smeltkroes_Gym_Half0_1:
	setmetatile 3, 52, 392, TRUE
	setmetatile 9, 55, 395, FALSE
	setmetatile 10, 55, 167, FALSE
	setmetatile 11, 55, 168, TRUE
	setmetatile 12, 55, 169, TRUE
	setmetatile 13, 55, 170, FALSE
	setmetatile 14, 55, 396, FALSE
	setmetatile 9, 56, 174, FALSE
	setmetatile 10, 56, 175, FALSE
	setmetatile 11, 56, 168, TRUE
	setmetatile 12, 56, 169, TRUE
	setmetatile 13, 56, 174, FALSE
	setmetatile 14, 56, 175, FALSE
	setmetatile 9, 57, 183, TRUE
	setmetatile 10, 57, 184, TRUE
	setmetatile 11, 57, 185, TRUE
	setmetatile 12, 57, 186, TRUE
	setmetatile 13, 57, 466, FALSE
	setmetatile 14, 57, 188, TRUE
	setmetatile 2, 58, 399, TRUE
	setmetatile 9, 58, 434, TRUE
	setmetatile 10, 58, 197, TRUE
	setmetatile 11, 58, 198, TRUE
	setmetatile 12, 58, 199, TRUE
	setmetatile 13, 58, 467, TRUE
	setmetatile 14, 58, 404, TRUE
	setmetatile 9, 59, 447, TRUE
	setmetatile 10, 59, 207, FALSE
	setmetatile 11, 59, 468, FALSE
	setmetatile 12, 59, 469, FALSE
	setmetatile 13, 59, 210, TRUE
	setmetatile 14, 59, 410, TRUE
	setmetatile 9, 60, 411, FALSE
	setmetatile 10, 60, 175, FALSE
	setmetatile 11, 60, 470, FALSE
	setmetatile 12, 60, 471, FALSE
	setmetatile 13, 60, 174, FALSE
	setmetatile 14, 60, 412, FALSE
	return

Smeltkroes_Gym_Vol0_1:
	setmetatile 13, 56, 176, FALSE
	setmetatile 13, 57, 187, FALSE
	setmetatile 13, 58, 200, TRUE
	setmetatile 11, 59, 208, FALSE
	setmetatile 12, 59, 209, FALSE
	setmetatile 11, 60, 216, FALSE
	setmetatile 12, 60, 217, FALSE
	return

Smeltkroes_Gym_Laad0_1:
	setmetatile 3, 52, 392, TRUE
	setmetatile 9, 52, 394, TRUE
	setmetatile 3, 55, 413, FALSE
	setmetatile 4, 55, 161, FALSE
	setmetatile 5, 55, 163, FALSE
	setmetatile 6, 55, 164, FALSE
	setmetatile 7, 55, 165, FALSE
	setmetatile 8, 55, 413, FALSE
	setmetatile 9, 55, 395, FALSE
	setmetatile 10, 55, 167, FALSE
	setmetatile 11, 55, 168, TRUE
	setmetatile 12, 55, 169, TRUE
	setmetatile 13, 55, 170, FALSE
	setmetatile 14, 55, 396, FALSE
	setmetatile 3, 56, 154, FALSE
	setmetatile 4, 56, 154, FALSE
	setmetatile 5, 56, 172, FALSE
	setmetatile 6, 56, 173, FALSE
	setmetatile 7, 56, 154, FALSE
	setmetatile 8, 56, 154, FALSE
	setmetatile 9, 56, 174, FALSE
	setmetatile 10, 56, 175, FALSE
	setmetatile 11, 56, 168, TRUE
	setmetatile 12, 56, 169, TRUE
	setmetatile 13, 56, 176, FALSE
	setmetatile 14, 56, 175, FALSE
	setmetatile 3, 57, 179, TRUE
	setmetatile 4, 57, 416, TRUE
	setmetatile 5, 57, 177, TRUE
	setmetatile 6, 57, 181, TRUE
	setmetatile 7, 57, 329, TRUE
	setmetatile 8, 57, 178, TRUE
	setmetatile 9, 57, 183, TRUE
	setmetatile 10, 57, 184, TRUE
	setmetatile 11, 57, 185, TRUE
	setmetatile 12, 57, 186, TRUE
	setmetatile 13, 57, 187, FALSE
	setmetatile 14, 57, 188, TRUE
	setmetatile 2, 58, 399, TRUE
	setmetatile 3, 58, 405, TRUE
	setmetatile 4, 58, 419, TRUE
	setmetatile 5, 58, 444, TRUE
	setmetatile 6, 58, 445, TRUE
	setmetatile 7, 58, 331, TRUE
	setmetatile 8, 58, 420, TRUE
	setmetatile 9, 58, 434, TRUE
	setmetatile 10, 58, 197, TRUE
	setmetatile 11, 58, 198, TRUE
	setmetatile 12, 58, 199, TRUE
	setmetatile 13, 58, 200, TRUE
	setmetatile 14, 58, 404, TRUE
	setmetatile 15, 58, 405, TRUE
	setmetatile 3, 59, 147, TRUE
	setmetatile 4, 59, 423, FALSE
	setmetatile 5, 59, 361, TRUE
	setmetatile 6, 59, 362, TRUE
	setmetatile 7, 59, 446, FALSE
	setmetatile 8, 59, 363, TRUE
	setmetatile 9, 59, 447, TRUE
	setmetatile 10, 59, 207, FALSE
	setmetatile 11, 59, 208, FALSE
	setmetatile 12, 59, 209, FALSE
	setmetatile 13, 59, 210, TRUE
	setmetatile 14, 59, 410, TRUE
	setmetatile 3, 60, 430, FALSE
	setmetatile 4, 60, 154, FALSE
	setmetatile 5, 60, 383, TRUE
	setmetatile 6, 60, 384, TRUE
	setmetatile 7, 60, 153, FALSE
	setmetatile 8, 60, 430, FALSE
	setmetatile 9, 60, 411, FALSE
	setmetatile 10, 60, 175, FALSE
	setmetatile 11, 60, 216, FALSE
	setmetatile 12, 60, 217, FALSE
	setmetatile 13, 60, 174, FALSE
	setmetatile 14, 60, 412, FALSE
	return

Smeltkroes_Gym_Dicht1_0:
	setmetatile 15, 33, 394, TRUE
	setmetatile 9, 39, 405, TRUE
	setmetatile 9, 42, 430, FALSE
	setmetatile 10, 42, 154, FALSE
	setmetatile 11, 42, 320, TRUE
	setmetatile 12, 42, 321, TRUE
	setmetatile 13, 42, 153, FALSE
	setmetatile 14, 42, 430, FALSE
	setmetatile 9, 43, 165, FALSE
	setmetatile 10, 43, 161, FALSE
	setmetatile 11, 43, 302, TRUE
	setmetatile 12, 43, 303, TRUE
	setmetatile 13, 43, 304, FALSE
	setmetatile 14, 43, 161, FALSE
	setmetatile 9, 44, 179, TRUE
	setmetatile 10, 44, 181, TRUE
	setmetatile 11, 44, 177, TRUE
	setmetatile 12, 44, 181, TRUE
	setmetatile 13, 44, 182, TRUE
	setmetatile 14, 44, 178, TRUE
	setmetatile 8, 45, 420, TRUE
	setmetatile 9, 45, 440, TRUE
	setmetatile 10, 45, 202, TRUE
	setmetatile 11, 45, 189, TRUE
	setmetatile 12, 45, 202, TRUE
	setmetatile 13, 45, 195, TRUE
	setmetatile 14, 45, 420, TRUE
	setmetatile 9, 46, 296, TRUE
	setmetatile 10, 46, 297, FALSE
	setmetatile 11, 46, 441, FALSE
	setmetatile 12, 46, 442, FALSE
	setmetatile 13, 46, 443, FALSE
	setmetatile 14, 46, 301, TRUE
	setmetatile 9, 47, 413, FALSE
	setmetatile 10, 47, 161, FALSE
	setmetatile 11, 47, 307, FALSE
	setmetatile 12, 47, 308, FALSE
	setmetatile 13, 47, 165, FALSE
	setmetatile 14, 47, 413, FALSE
	return

Smeltkroes_Gym_Half1_0:
	setmetatile 15, 33, 134, TRUE
	setmetatile 9, 39, 191, TRUE
	setmetatile 9, 42, 256, FALSE
	setmetatile 10, 42, 175, FALSE
	setmetatile 11, 42, 323, TRUE
	setmetatile 12, 42, 324, TRUE
	setmetatile 13, 42, 325, FALSE
	setmetatile 14, 42, 259, FALSE
	setmetatile 9, 43, 170, FALSE
	setmetatile 10, 43, 167, FALSE
	setmetatile 11, 43, 326, TRUE
	setmetatile 12, 43, 327, TRUE
	setmetatile 13, 43, 483, FALSE
	setmetatile 14, 43, 167, FALSE
	setmetatile 9, 44, 183, TRUE
	setmetatile 10, 44, 184, TRUE
	setmetatile 11, 44, 230, TRUE
	setmetatile 12, 44, 231, TRUE
	setmetatile 13, 44, 466, FALSE
	setmetatile 14, 44, 188, TRUE
	setmetatile 8, 45, 332, TRUE
	setmetatile 9, 45, 333, TRUE
	setmetatile 10, 45, 197, TRUE
	setmetatile 11, 45, 237, TRUE
	setmetatile 12, 45, 238, TRUE
	setmetatile 13, 45, 467, TRUE
	setmetatile 14, 45, 240, TRUE
	setmetatile 9, 46, 336, TRUE
	setmetatile 10, 46, 337, FALSE
	setmetatile 11, 46, 484, TRUE
	setmetatile 12, 46, 485, TRUE
	setmetatile 13, 46, 340, TRUE
	setmetatile 14, 46, 341, TRUE
	setmetatile 9, 47, 219, FALSE
	setmetatile 10, 47, 167, FALSE
	setmetatile 11, 47, 486, TRUE
	setmetatile 12, 47, 487, TRUE
	setmetatile 13, 47, 170, FALSE
	setmetatile 14, 47, 223, FALSE
	return

Smeltkroes_Gym_Vol1_0:
	setmetatile 13, 43, 328, FALSE
	setmetatile 13, 44, 187, FALSE
	setmetatile 13, 45, 200, TRUE
	setmetatile 11, 46, 338, TRUE
	setmetatile 12, 46, 339, TRUE
	setmetatile 11, 47, 343, TRUE
	setmetatile 12, 47, 344, TRUE
	return

Smeltkroes_Gym_Dicht1_1:
	setmetatile 3, 36, 212, FALSE
	setmetatile 4, 36, 154, FALSE
	setmetatile 5, 36, 158, TRUE
	setmetatile 6, 36, 159, TRUE
	setmetatile 7, 36, 154, FALSE
	setmetatile 8, 36, 212, FALSE
	setmetatile 3, 37, 165, FALSE
	setmetatile 4, 37, 161, FALSE
	setmetatile 5, 37, 158, TRUE
	setmetatile 6, 37, 159, TRUE
	setmetatile 7, 37, 165, FALSE
	setmetatile 8, 37, 161, FALSE
	setmetatile 3, 38, 179, TRUE
	setmetatile 4, 38, 180, TRUE
	setmetatile 5, 38, 233, TRUE
	setmetatile 6, 38, 234, TRUE
	setmetatile 7, 38, 177, TRUE
	setmetatile 8, 38, 178, TRUE
	setmetatile 3, 39, 309, TRUE
	setmetatile 4, 39, 192, TRUE
	setmetatile 5, 39, 241, TRUE
	setmetatile 6, 39, 242, TRUE
	setmetatile 7, 39, 189, TRUE
	setmetatile 8, 39, 310, TRUE
	setmetatile 15, 39, 309, TRUE
	setmetatile 3, 40, 314, TRUE
	setmetatile 4, 40, 315, FALSE
	setmetatile 5, 40, 252, TRUE
	setmetatile 6, 40, 253, TRUE
	setmetatile 7, 40, 290, FALSE
	setmetatile 8, 40, 295, TRUE
	setmetatile 3, 41, 162, FALSE
	setmetatile 4, 41, 161, FALSE
	setmetatile 5, 41, 261, TRUE
	setmetatile 6, 41, 262, TRUE
	setmetatile 7, 41, 165, FALSE
	setmetatile 8, 41, 162, FALSE
	setmetatile 15, 45, 309, TRUE
	return

Smeltkroes_Gym_Half1_1:
	setmetatile 3, 36, 411, FALSE
	setmetatile 4, 36, 175, FALSE
	setmetatile 5, 36, 168, TRUE
	setmetatile 6, 36, 169, TRUE
	setmetatile 7, 36, 174, FALSE
	setmetatile 8, 36, 412, FALSE
	setmetatile 3, 37, 170, FALSE
	setmetatile 4, 37, 167, FALSE
	setmetatile 5, 37, 168, TRUE
	setmetatile 6, 37, 169, TRUE
	setmetatile 7, 37, 170, FALSE
	setmetatile 8, 37, 167, FALSE
	setmetatile 3, 38, 183, TRUE
	setmetatile 4, 38, 491, FALSE
	setmetatile 5, 38, 185, TRUE
	setmetatile 6, 38, 186, TRUE
	setmetatile 7, 38, 417, TRUE
	setmetatile 8, 38, 188, TRUE
	setmetatile 3, 39, 434, TRUE
	setmetatile 4, 39, 467, TRUE
	setmetatile 5, 39, 198, TRUE
	setmetatile 6, 39, 199, TRUE
	setmetatile 7, 39, 421, TRUE
	setmetatile 8, 39, 435, TRUE
	setmetatile 15, 39, 418, TRUE
	setmetatile 3, 40, 436, TRUE
	setmetatile 4, 40, 437, TRUE
	setmetatile 5, 40, 468, FALSE
	setmetatile 6, 40, 469, FALSE
	setmetatile 7, 40, 438, FALSE
	setmetatile 8, 40, 439, TRUE
	setmetatile 3, 41, 395, FALSE
	setmetatile 4, 41, 167, FALSE
	setmetatile 5, 41, 470, FALSE
	setmetatile 6, 41, 471, FALSE
	setmetatile 7, 41, 170, FALSE
	setmetatile 8, 41, 396, FALSE
	setmetatile 15, 45, 418, TRUE
	return

Smeltkroes_Gym_Vol1_1:
	setmetatile 4, 37, 433, FALSE
	setmetatile 4, 38, 398, FALSE
	setmetatile 4, 39, 401, TRUE
	setmetatile 5, 40, 208, FALSE
	setmetatile 6, 40, 209, FALSE
	setmetatile 5, 41, 216, FALSE
	setmetatile 6, 41, 217, FALSE
	return

Smeltkroes_Gym_Laad1_1:
	setmetatile 15, 33, 394, TRUE
	setmetatile 3, 36, 411, FALSE
	setmetatile 4, 36, 175, FALSE
	setmetatile 5, 36, 168, TRUE
	setmetatile 6, 36, 169, TRUE
	setmetatile 7, 36, 174, FALSE
	setmetatile 8, 36, 412, FALSE
	setmetatile 3, 37, 170, FALSE
	setmetatile 4, 37, 433, FALSE
	setmetatile 5, 37, 168, TRUE
	setmetatile 6, 37, 169, TRUE
	setmetatile 7, 37, 170, FALSE
	setmetatile 8, 37, 167, FALSE
	setmetatile 3, 38, 183, TRUE
	setmetatile 4, 38, 398, FALSE
	setmetatile 5, 38, 185, TRUE
	setmetatile 6, 38, 186, TRUE
	setmetatile 7, 38, 417, TRUE
	setmetatile 8, 38, 188, TRUE
	setmetatile 3, 39, 434, TRUE
	setmetatile 4, 39, 401, TRUE
	setmetatile 5, 39, 198, TRUE
	setmetatile 6, 39, 199, TRUE
	setmetatile 7, 39, 421, TRUE
	setmetatile 8, 39, 435, TRUE
	setmetatile 9, 39, 405, TRUE
	setmetatile 15, 39, 418, TRUE
	setmetatile 3, 40, 436, TRUE
	setmetatile 4, 40, 437, TRUE
	setmetatile 5, 40, 208, FALSE
	setmetatile 6, 40, 209, FALSE
	setmetatile 7, 40, 438, FALSE
	setmetatile 8, 40, 439, TRUE
	setmetatile 3, 41, 395, FALSE
	setmetatile 4, 41, 167, FALSE
	setmetatile 5, 41, 216, FALSE
	setmetatile 6, 41, 217, FALSE
	setmetatile 7, 41, 170, FALSE
	setmetatile 8, 41, 396, FALSE
	setmetatile 9, 42, 430, FALSE
	setmetatile 10, 42, 154, FALSE
	setmetatile 11, 42, 320, TRUE
	setmetatile 12, 42, 321, TRUE
	setmetatile 13, 42, 153, FALSE
	setmetatile 14, 42, 430, FALSE
	setmetatile 9, 43, 165, FALSE
	setmetatile 10, 43, 161, FALSE
	setmetatile 11, 43, 302, TRUE
	setmetatile 12, 43, 303, TRUE
	setmetatile 13, 43, 304, FALSE
	setmetatile 14, 43, 161, FALSE
	setmetatile 9, 44, 179, TRUE
	setmetatile 10, 44, 181, TRUE
	setmetatile 11, 44, 177, TRUE
	setmetatile 12, 44, 181, TRUE
	setmetatile 13, 44, 182, TRUE
	setmetatile 14, 44, 178, TRUE
	setmetatile 8, 45, 420, TRUE
	setmetatile 9, 45, 440, TRUE
	setmetatile 10, 45, 202, TRUE
	setmetatile 11, 45, 189, TRUE
	setmetatile 12, 45, 202, TRUE
	setmetatile 13, 45, 195, TRUE
	setmetatile 14, 45, 420, TRUE
	setmetatile 15, 45, 418, TRUE
	setmetatile 9, 46, 296, TRUE
	setmetatile 10, 46, 297, FALSE
	setmetatile 11, 46, 441, FALSE
	setmetatile 12, 46, 442, FALSE
	setmetatile 13, 46, 443, FALSE
	setmetatile 14, 46, 301, TRUE
	setmetatile 9, 47, 413, FALSE
	setmetatile 10, 47, 161, FALSE
	setmetatile 11, 47, 307, FALSE
	setmetatile 12, 47, 308, FALSE
	setmetatile 13, 47, 165, FALSE
	setmetatile 14, 47, 413, FALSE
	return

Smeltkroes_Gym_Dicht1_2:
	setmetatile 8, 33, 283, TRUE
	setmetatile 8, 39, 310, TRUE
	setmetatile 3, 42, 322, FALSE
	setmetatile 4, 42, 154, FALSE
	setmetatile 5, 42, 158, TRUE
	setmetatile 6, 42, 159, TRUE
	setmetatile 7, 42, 154, FALSE
	setmetatile 8, 42, 322, FALSE
	setmetatile 3, 43, 165, FALSE
	setmetatile 4, 43, 161, FALSE
	setmetatile 5, 43, 158, TRUE
	setmetatile 6, 43, 159, TRUE
	setmetatile 7, 43, 165, FALSE
	setmetatile 8, 43, 161, FALSE
	setmetatile 3, 44, 179, TRUE
	setmetatile 4, 44, 180, TRUE
	setmetatile 5, 44, 233, TRUE
	setmetatile 6, 44, 234, TRUE
	setmetatile 7, 44, 329, TRUE
	setmetatile 8, 44, 178, TRUE
	setmetatile 3, 45, 330, TRUE
	setmetatile 4, 45, 192, TRUE
	setmetatile 5, 45, 241, TRUE
	setmetatile 6, 45, 242, TRUE
	setmetatile 7, 45, 331, TRUE
	setmetatile 8, 45, 420, TRUE
	setmetatile 3, 46, 334, TRUE
	setmetatile 4, 46, 315, FALSE
	setmetatile 5, 46, 252, TRUE
	setmetatile 6, 46, 253, TRUE
	setmetatile 7, 46, 335, FALSE
	setmetatile 8, 46, 301, TRUE
	setmetatile 3, 47, 342, FALSE
	setmetatile 4, 47, 161, FALSE
	setmetatile 5, 47, 261, TRUE
	setmetatile 6, 47, 262, TRUE
	setmetatile 7, 47, 165, FALSE
	setmetatile 8, 47, 342, FALSE
	return

Smeltkroes_Gym_Half1_2:
	setmetatile 8, 33, 128, TRUE
	setmetatile 8, 39, 448, TRUE
	setmetatile 3, 42, 215, FALSE
	setmetatile 4, 42, 175, FALSE
	setmetatile 5, 42, 168, TRUE
	setmetatile 6, 42, 169, TRUE
	setmetatile 7, 42, 174, FALSE
	setmetatile 8, 42, 218, FALSE
	setmetatile 3, 43, 170, FALSE
	setmetatile 4, 43, 167, FALSE
	setmetatile 5, 43, 168, TRUE
	setmetatile 6, 43, 169, TRUE
	setmetatile 7, 43, 170, FALSE
	setmetatile 8, 43, 167, FALSE
	setmetatile 3, 44, 183, TRUE
	setmetatile 4, 44, 491, FALSE
	setmetatile 5, 44, 185, TRUE
	setmetatile 6, 44, 186, TRUE
	setmetatile 7, 44, 474, FALSE
	setmetatile 8, 44, 188, TRUE
	setmetatile 3, 45, 196, TRUE
	setmetatile 4, 45, 467, TRUE
	setmetatile 5, 45, 198, TRUE
	setmetatile 6, 45, 199, TRUE
	setmetatile 7, 45, 476, FALSE
	setmetatile 8, 45, 450, TRUE
	setmetatile 3, 46, 451, TRUE
	setmetatile 4, 46, 437, TRUE
	setmetatile 5, 46, 468, FALSE
	setmetatile 6, 46, 469, FALSE
	setmetatile 7, 46, 492, FALSE
	setmetatile 8, 46, 341, TRUE
	setmetatile 3, 47, 166, FALSE
	setmetatile 4, 47, 167, FALSE
	setmetatile 5, 47, 470, FALSE
	setmetatile 6, 47, 471, FALSE
	setmetatile 7, 47, 170, FALSE
	setmetatile 8, 47, 171, FALSE
	return

Smeltkroes_Gym_Vol1_2:
	setmetatile 4, 43, 433, FALSE
	setmetatile 7, 43, 449, FALSE
	setmetatile 4, 44, 398, FALSE
	setmetatile 7, 44, 232, FALSE
	setmetatile 4, 45, 401, TRUE
	setmetatile 7, 45, 239, FALSE
	setmetatile 5, 46, 208, FALSE
	setmetatile 6, 46, 209, FALSE
	setmetatile 7, 46, 452, FALSE
	setmetatile 5, 47, 216, FALSE
	setmetatile 6, 47, 217, FALSE
	return

Smeltkroes_Gym_Laad1_2:
	setmetatile 8, 33, 128, TRUE
	setmetatile 15, 33, 394, TRUE
	setmetatile 8, 39, 448, TRUE
	setmetatile 9, 39, 405, TRUE
	setmetatile 3, 42, 215, FALSE
	setmetatile 4, 42, 175, FALSE
	setmetatile 5, 42, 168, TRUE
	setmetatile 6, 42, 169, TRUE
	setmetatile 7, 42, 174, FALSE
	setmetatile 8, 42, 218, FALSE
	setmetatile 9, 42, 430, FALSE
	setmetatile 10, 42, 154, FALSE
	setmetatile 11, 42, 320, TRUE
	setmetatile 12, 42, 321, TRUE
	setmetatile 13, 42, 153, FALSE
	setmetatile 14, 42, 430, FALSE
	setmetatile 3, 43, 170, FALSE
	setmetatile 4, 43, 433, FALSE
	setmetatile 5, 43, 168, TRUE
	setmetatile 6, 43, 169, TRUE
	setmetatile 7, 43, 449, FALSE
	setmetatile 8, 43, 167, FALSE
	setmetatile 9, 43, 165, FALSE
	setmetatile 10, 43, 161, FALSE
	setmetatile 11, 43, 302, TRUE
	setmetatile 12, 43, 303, TRUE
	setmetatile 13, 43, 304, FALSE
	setmetatile 14, 43, 161, FALSE
	setmetatile 3, 44, 183, TRUE
	setmetatile 4, 44, 398, FALSE
	setmetatile 5, 44, 185, TRUE
	setmetatile 6, 44, 186, TRUE
	setmetatile 7, 44, 232, FALSE
	setmetatile 8, 44, 188, TRUE
	setmetatile 9, 44, 179, TRUE
	setmetatile 10, 44, 181, TRUE
	setmetatile 11, 44, 177, TRUE
	setmetatile 12, 44, 181, TRUE
	setmetatile 13, 44, 182, TRUE
	setmetatile 14, 44, 178, TRUE
	setmetatile 3, 45, 196, TRUE
	setmetatile 4, 45, 401, TRUE
	setmetatile 5, 45, 198, TRUE
	setmetatile 6, 45, 199, TRUE
	setmetatile 7, 45, 239, FALSE
	setmetatile 8, 45, 450, TRUE
	setmetatile 9, 45, 440, TRUE
	setmetatile 10, 45, 202, TRUE
	setmetatile 11, 45, 189, TRUE
	setmetatile 12, 45, 202, TRUE
	setmetatile 13, 45, 195, TRUE
	setmetatile 14, 45, 420, TRUE
	setmetatile 3, 46, 451, TRUE
	setmetatile 4, 46, 437, TRUE
	setmetatile 5, 46, 208, FALSE
	setmetatile 6, 46, 209, FALSE
	setmetatile 7, 46, 452, FALSE
	setmetatile 8, 46, 341, TRUE
	setmetatile 9, 46, 296, TRUE
	setmetatile 10, 46, 297, FALSE
	setmetatile 11, 46, 441, FALSE
	setmetatile 12, 46, 442, FALSE
	setmetatile 13, 46, 443, FALSE
	setmetatile 14, 46, 301, TRUE
	setmetatile 3, 47, 166, FALSE
	setmetatile 4, 47, 167, FALSE
	setmetatile 5, 47, 216, FALSE
	setmetatile 6, 47, 217, FALSE
	setmetatile 7, 47, 170, FALSE
	setmetatile 8, 47, 171, FALSE
	setmetatile 9, 47, 413, FALSE
	setmetatile 10, 47, 161, FALSE
	setmetatile 11, 47, 307, FALSE
	setmetatile 12, 47, 308, FALSE
	setmetatile 13, 47, 165, FALSE
	setmetatile 14, 47, 413, FALSE
	return

Smeltkroes_Gym_Dicht1_3:
	setmetatile 9, 33, 284, TRUE
	setmetatile 9, 36, 260, FALSE
	setmetatile 10, 36, 154, FALSE
	setmetatile 11, 36, 305, FALSE
	setmetatile 12, 36, 306, FALSE
	setmetatile 13, 36, 154, FALSE
	setmetatile 14, 36, 260, FALSE
	setmetatile 9, 37, 165, FALSE
	setmetatile 10, 37, 161, FALSE
	setmetatile 11, 37, 307, FALSE
	setmetatile 12, 37, 308, FALSE
	setmetatile 13, 37, 165, FALSE
	setmetatile 14, 37, 161, FALSE
	setmetatile 9, 38, 179, TRUE
	setmetatile 10, 38, 180, TRUE
	setmetatile 11, 38, 177, TRUE
	setmetatile 12, 38, 181, TRUE
	setmetatile 13, 38, 182, TRUE
	setmetatile 14, 38, 178, TRUE
	setmetatile 9, 39, 405, TRUE
	setmetatile 10, 39, 192, TRUE
	setmetatile 11, 39, 311, TRUE
	setmetatile 12, 39, 312, TRUE
	setmetatile 13, 39, 195, TRUE
	setmetatile 14, 39, 243, TRUE
	setmetatile 9, 40, 316, TRUE
	setmetatile 10, 40, 315, FALSE
	setmetatile 11, 40, 298, TRUE
	setmetatile 12, 40, 299, TRUE
	setmetatile 13, 40, 317, FALSE
	setmetatile 14, 40, 318, TRUE
	setmetatile 9, 41, 224, FALSE
	setmetatile 10, 41, 161, FALSE
	setmetatile 11, 41, 320, TRUE
	setmetatile 12, 41, 321, TRUE
	setmetatile 13, 41, 160, FALSE
	setmetatile 14, 41, 224, FALSE
	setmetatile 2, 45, 243, TRUE
	setmetatile 9, 45, 440, TRUE
	return

Smeltkroes_Gym_Half1_3:
	setmetatile 9, 33, 453, TRUE
	setmetatile 9, 36, 431, FALSE
	setmetatile 10, 36, 175, FALSE
	setmetatile 11, 36, 493, TRUE
	setmetatile 12, 36, 494, TRUE
	setmetatile 13, 36, 174, FALSE
	setmetatile 14, 36, 432, FALSE
	setmetatile 9, 37, 170, FALSE
	setmetatile 10, 37, 167, FALSE
	setmetatile 11, 37, 486, TRUE
	setmetatile 12, 37, 487, TRUE
	setmetatile 13, 37, 170, FALSE
	setmetatile 14, 37, 167, FALSE
	setmetatile 9, 38, 183, TRUE
	setmetatile 10, 38, 491, FALSE
	setmetatile 11, 38, 230, TRUE
	setmetatile 12, 38, 231, TRUE
	setmetatile 13, 38, 466, FALSE
	setmetatile 14, 38, 188, TRUE
	setmetatile 9, 39, 400, TRUE
	setmetatile 10, 39, 467, TRUE
	setmetatile 11, 39, 457, TRUE
	setmetatile 12, 39, 458, TRUE
	setmetatile 13, 39, 467, TRUE
	setmetatile 14, 39, 422, TRUE
	setmetatile 9, 40, 459, TRUE
	setmetatile 10, 40, 437, TRUE
	setmetatile 11, 40, 460, TRUE
	setmetatile 12, 40, 461, TRUE
	setmetatile 13, 40, 462, TRUE
	setmetatile 14, 40, 463, TRUE
	setmetatile 9, 41, 414, FALSE
	setmetatile 10, 41, 167, FALSE
	setmetatile 11, 41, 323, TRUE
	setmetatile 12, 41, 324, TRUE
	setmetatile 13, 41, 222, FALSE
	setmetatile 14, 41, 415, FALSE
	setmetatile 2, 45, 464, TRUE
	setmetatile 9, 45, 465, TRUE
	return

Smeltkroes_Gym_Vol1_3:
	setmetatile 11, 36, 454, TRUE
	setmetatile 12, 36, 455, TRUE
	setmetatile 10, 37, 433, FALSE
	setmetatile 11, 37, 343, TRUE
	setmetatile 12, 37, 344, TRUE
	setmetatile 13, 37, 456, FALSE
	setmetatile 10, 38, 398, FALSE
	setmetatile 13, 38, 187, FALSE
	setmetatile 10, 39, 401, TRUE
	setmetatile 13, 39, 200, TRUE
	return

Smeltkroes_Gym_Laad1_3:
	setmetatile 9, 33, 453, TRUE
	setmetatile 15, 33, 394, TRUE
	setmetatile 9, 36, 431, FALSE
	setmetatile 10, 36, 175, FALSE
	setmetatile 11, 36, 454, TRUE
	setmetatile 12, 36, 455, TRUE
	setmetatile 13, 36, 174, FALSE
	setmetatile 14, 36, 432, FALSE
	setmetatile 9, 37, 170, FALSE
	setmetatile 10, 37, 433, FALSE
	setmetatile 11, 37, 343, TRUE
	setmetatile 12, 37, 344, TRUE
	setmetatile 13, 37, 456, FALSE
	setmetatile 14, 37, 167, FALSE
	setmetatile 9, 38, 183, TRUE
	setmetatile 10, 38, 398, FALSE
	setmetatile 11, 38, 230, TRUE
	setmetatile 12, 38, 231, TRUE
	setmetatile 13, 38, 187, FALSE
	setmetatile 14, 38, 188, TRUE
	setmetatile 9, 39, 400, TRUE
	setmetatile 10, 39, 401, TRUE
	setmetatile 11, 39, 457, TRUE
	setmetatile 12, 39, 458, TRUE
	setmetatile 13, 39, 200, TRUE
	setmetatile 14, 39, 422, TRUE
	setmetatile 9, 40, 459, TRUE
	setmetatile 10, 40, 437, TRUE
	setmetatile 11, 40, 460, TRUE
	setmetatile 12, 40, 461, TRUE
	setmetatile 13, 40, 462, TRUE
	setmetatile 14, 40, 463, TRUE
	setmetatile 9, 41, 414, FALSE
	setmetatile 10, 41, 167, FALSE
	setmetatile 11, 41, 323, TRUE
	setmetatile 12, 41, 324, TRUE
	setmetatile 13, 41, 222, FALSE
	setmetatile 14, 41, 415, FALSE
	setmetatile 9, 42, 430, FALSE
	setmetatile 10, 42, 154, FALSE
	setmetatile 11, 42, 320, TRUE
	setmetatile 12, 42, 321, TRUE
	setmetatile 13, 42, 153, FALSE
	setmetatile 14, 42, 430, FALSE
	setmetatile 9, 43, 165, FALSE
	setmetatile 10, 43, 161, FALSE
	setmetatile 11, 43, 302, TRUE
	setmetatile 12, 43, 303, TRUE
	setmetatile 13, 43, 304, FALSE
	setmetatile 14, 43, 161, FALSE
	setmetatile 9, 44, 179, TRUE
	setmetatile 10, 44, 181, TRUE
	setmetatile 11, 44, 177, TRUE
	setmetatile 12, 44, 181, TRUE
	setmetatile 13, 44, 182, TRUE
	setmetatile 14, 44, 178, TRUE
	setmetatile 2, 45, 464, TRUE
	setmetatile 8, 45, 420, TRUE
	setmetatile 9, 45, 465, TRUE
	setmetatile 10, 45, 202, TRUE
	setmetatile 11, 45, 189, TRUE
	setmetatile 12, 45, 202, TRUE
	setmetatile 13, 45, 195, TRUE
	setmetatile 14, 45, 420, TRUE
	setmetatile 9, 46, 296, TRUE
	setmetatile 10, 46, 297, FALSE
	setmetatile 11, 46, 441, FALSE
	setmetatile 12, 46, 442, FALSE
	setmetatile 13, 46, 443, FALSE
	setmetatile 14, 46, 301, TRUE
	setmetatile 9, 47, 413, FALSE
	setmetatile 10, 47, 161, FALSE
	setmetatile 11, 47, 307, FALSE
	setmetatile 12, 47, 308, FALSE
	setmetatile 13, 47, 165, FALSE
	setmetatile 14, 47, 413, FALSE
	return

Smeltkroes_Gym_Dicht2_0:
	setmetatile 9, 14, 394, TRUE
	setmetatile 3, 20, 405, TRUE
	setmetatile 15, 20, 405, TRUE
	setmetatile 3, 23, 413, FALSE
	setmetatile 4, 23, 161, FALSE
	setmetatile 5, 23, 213, TRUE
	setmetatile 6, 23, 214, TRUE
	setmetatile 7, 23, 160, FALSE
	setmetatile 8, 23, 413, FALSE
	setmetatile 3, 24, 154, FALSE
	setmetatile 4, 24, 154, FALSE
	setmetatile 5, 24, 155, TRUE
	setmetatile 6, 24, 156, TRUE
	setmetatile 7, 24, 157, FALSE
	setmetatile 8, 24, 154, FALSE
	setmetatile 3, 25, 179, TRUE
	setmetatile 4, 25, 416, TRUE
	setmetatile 5, 25, 177, TRUE
	setmetatile 6, 25, 181, TRUE
	setmetatile 7, 25, 329, TRUE
	setmetatile 8, 25, 178, TRUE
	setmetatile 3, 26, 309, TRUE
	setmetatile 4, 26, 419, TRUE
	setmetatile 5, 26, 189, TRUE
	setmetatile 6, 26, 202, TRUE
	setmetatile 7, 26, 331, TRUE
	setmetatile 8, 26, 420, TRUE
	setmetatile 3, 27, 203, TRUE
	setmetatile 4, 27, 423, FALSE
	setmetatile 5, 27, 424, FALSE
	setmetatile 6, 27, 425, FALSE
	setmetatile 7, 27, 426, FALSE
	setmetatile 8, 27, 363, TRUE
	setmetatile 3, 28, 430, FALSE
	setmetatile 4, 28, 154, FALSE
	setmetatile 5, 28, 172, FALSE
	setmetatile 6, 28, 173, FALSE
	setmetatile 7, 28, 154, FALSE
	setmetatile 8, 28, 430, FALSE
	return

Smeltkroes_Gym_Half2_0:
	setmetatile 9, 14, 134, TRUE
	setmetatile 3, 20, 191, TRUE
	setmetatile 15, 20, 191, TRUE
	setmetatile 3, 23, 219, FALSE
	setmetatile 4, 23, 167, FALSE
	setmetatile 5, 23, 220, TRUE
	setmetatile 6, 23, 221, TRUE
	setmetatile 7, 23, 222, FALSE
	setmetatile 8, 23, 223, FALSE
	setmetatile 3, 24, 174, FALSE
	setmetatile 4, 24, 175, FALSE
	setmetatile 5, 24, 226, TRUE
	setmetatile 6, 24, 227, TRUE
	setmetatile 7, 24, 472, FALSE
	setmetatile 8, 24, 175, FALSE
	setmetatile 3, 25, 183, TRUE
	setmetatile 4, 25, 473, FALSE
	setmetatile 5, 25, 230, TRUE
	setmetatile 6, 25, 231, TRUE
	setmetatile 7, 25, 474, FALSE
	setmetatile 8, 25, 188, TRUE
	setmetatile 3, 26, 235, TRUE
	setmetatile 4, 26, 475, FALSE
	setmetatile 5, 26, 237, TRUE
	setmetatile 6, 26, 238, TRUE
	setmetatile 7, 26, 476, FALSE
	setmetatile 8, 26, 240, TRUE
	setmetatile 3, 27, 245, TRUE
	setmetatile 4, 27, 477, FALSE
	setmetatile 5, 27, 478, TRUE
	setmetatile 6, 27, 479, TRUE
	setmetatile 7, 27, 480, FALSE
	setmetatile 8, 27, 250, TRUE
	setmetatile 3, 28, 256, FALSE
	setmetatile 4, 28, 175, FALSE
	setmetatile 5, 28, 481, TRUE
	setmetatile 6, 28, 482, TRUE
	setmetatile 7, 28, 174, FALSE
	setmetatile 8, 28, 259, FALSE
	return

Smeltkroes_Gym_Vol2_0:
	setmetatile 4, 24, 225, FALSE
	setmetatile 7, 24, 228, FALSE
	setmetatile 4, 25, 229, FALSE
	setmetatile 7, 25, 232, FALSE
	setmetatile 4, 26, 236, FALSE
	setmetatile 7, 26, 239, FALSE
	setmetatile 4, 27, 246, FALSE
	setmetatile 5, 27, 247, TRUE
	setmetatile 6, 27, 248, TRUE
	setmetatile 7, 27, 249, FALSE
	setmetatile 5, 28, 257, TRUE
	setmetatile 6, 28, 258, TRUE
	return

Smeltkroes_Gym_Dicht2_1:
	setmetatile 3, 14, 129, TRUE
	setmetatile 3, 17, 162, FALSE
	setmetatile 4, 17, 161, FALSE
	setmetatile 5, 17, 163, FALSE
	setmetatile 6, 17, 164, FALSE
	setmetatile 7, 17, 165, FALSE
	setmetatile 8, 17, 162, FALSE
	setmetatile 3, 18, 154, FALSE
	setmetatile 4, 18, 154, FALSE
	setmetatile 5, 18, 172, FALSE
	setmetatile 6, 18, 173, FALSE
	setmetatile 7, 18, 154, FALSE
	setmetatile 8, 18, 154, FALSE
	setmetatile 3, 19, 179, TRUE
	setmetatile 4, 19, 180, TRUE
	setmetatile 5, 19, 177, TRUE
	setmetatile 6, 19, 181, TRUE
	setmetatile 7, 19, 182, TRUE
	setmetatile 8, 19, 178, TRUE
	setmetatile 2, 20, 190, TRUE
	setmetatile 3, 20, 405, TRUE
	setmetatile 4, 20, 192, TRUE
	setmetatile 5, 20, 193, TRUE
	setmetatile 6, 20, 194, TRUE
	setmetatile 7, 20, 195, TRUE
	setmetatile 8, 20, 190, TRUE
	setmetatile 3, 21, 147, TRUE
	setmetatile 4, 21, 204, FALSE
	setmetatile 5, 21, 143, TRUE
	setmetatile 6, 21, 144, TRUE
	setmetatile 7, 21, 205, FALSE
	setmetatile 8, 21, 203, TRUE
	setmetatile 3, 22, 212, FALSE
	setmetatile 4, 22, 154, FALSE
	setmetatile 5, 22, 213, TRUE
	setmetatile 6, 22, 214, TRUE
	setmetatile 7, 22, 153, FALSE
	setmetatile 8, 22, 212, FALSE
	setmetatile 3, 26, 309, TRUE
	return

Smeltkroes_Gym_Half2_1:
	setmetatile 3, 14, 392, TRUE
	setmetatile 3, 17, 395, FALSE
	setmetatile 4, 17, 167, FALSE
	setmetatile 5, 17, 488, TRUE
	setmetatile 6, 17, 489, TRUE
	setmetatile 7, 17, 170, FALSE
	setmetatile 8, 17, 396, FALSE
	setmetatile 3, 18, 174, FALSE
	setmetatile 4, 18, 175, FALSE
	setmetatile 5, 18, 481, TRUE
	setmetatile 6, 18, 482, TRUE
	setmetatile 7, 18, 174, FALSE
	setmetatile 8, 18, 175, FALSE
	setmetatile 3, 19, 183, TRUE
	setmetatile 4, 19, 491, FALSE
	setmetatile 5, 19, 230, TRUE
	setmetatile 6, 19, 231, TRUE
	setmetatile 7, 19, 466, FALSE
	setmetatile 8, 19, 188, TRUE
	setmetatile 2, 20, 399, TRUE
	setmetatile 3, 20, 400, TRUE
	setmetatile 4, 20, 467, TRUE
	setmetatile 5, 20, 402, TRUE
	setmetatile 6, 20, 403, TRUE
	setmetatile 7, 20, 467, TRUE
	setmetatile 8, 20, 404, TRUE
	setmetatile 3, 21, 374, TRUE
	setmetatile 4, 21, 406, TRUE
	setmetatile 5, 21, 407, TRUE
	setmetatile 6, 21, 408, TRUE
	setmetatile 7, 21, 409, TRUE
	setmetatile 8, 21, 410, TRUE
	setmetatile 3, 22, 411, FALSE
	setmetatile 4, 22, 175, FALSE
	setmetatile 5, 22, 220, TRUE
	setmetatile 6, 22, 221, TRUE
	setmetatile 7, 22, 325, FALSE
	setmetatile 8, 22, 412, FALSE
	setmetatile 3, 26, 418, TRUE
	return

Smeltkroes_Gym_Vol2_1:
	setmetatile 5, 17, 368, TRUE
	setmetatile 6, 17, 369, TRUE
	setmetatile 4, 18, 397, FALSE
	setmetatile 5, 18, 257, TRUE
	setmetatile 6, 18, 258, TRUE
	setmetatile 7, 18, 176, FALSE
	setmetatile 4, 19, 398, FALSE
	setmetatile 7, 19, 187, FALSE
	setmetatile 4, 20, 401, TRUE
	setmetatile 7, 20, 200, TRUE
	return

Smeltkroes_Gym_Laad2_1:
	setmetatile 3, 14, 392, TRUE
	setmetatile 9, 14, 394, TRUE
	setmetatile 3, 17, 395, FALSE
	setmetatile 4, 17, 167, FALSE
	setmetatile 5, 17, 368, TRUE
	setmetatile 6, 17, 369, TRUE
	setmetatile 7, 17, 170, FALSE
	setmetatile 8, 17, 396, FALSE
	setmetatile 3, 18, 174, FALSE
	setmetatile 4, 18, 397, FALSE
	setmetatile 5, 18, 257, TRUE
	setmetatile 6, 18, 258, TRUE
	setmetatile 7, 18, 176, FALSE
	setmetatile 8, 18, 175, FALSE
	setmetatile 3, 19, 183, TRUE
	setmetatile 4, 19, 398, FALSE
	setmetatile 5, 19, 230, TRUE
	setmetatile 6, 19, 231, TRUE
	setmetatile 7, 19, 187, FALSE
	setmetatile 8, 19, 188, TRUE
	setmetatile 2, 20, 399, TRUE
	setmetatile 3, 20, 400, TRUE
	setmetatile 4, 20, 401, TRUE
	setmetatile 5, 20, 402, TRUE
	setmetatile 6, 20, 403, TRUE
	setmetatile 7, 20, 200, TRUE
	setmetatile 8, 20, 404, TRUE
	setmetatile 15, 20, 405, TRUE
	setmetatile 3, 21, 374, TRUE
	setmetatile 4, 21, 406, TRUE
	setmetatile 5, 21, 407, TRUE
	setmetatile 6, 21, 408, TRUE
	setmetatile 7, 21, 409, TRUE
	setmetatile 8, 21, 410, TRUE
	setmetatile 3, 22, 411, FALSE
	setmetatile 4, 22, 175, FALSE
	setmetatile 5, 22, 220, TRUE
	setmetatile 6, 22, 221, TRUE
	setmetatile 7, 22, 325, FALSE
	setmetatile 8, 22, 412, FALSE
	setmetatile 3, 23, 413, FALSE
	setmetatile 4, 23, 161, FALSE
	setmetatile 5, 23, 213, TRUE
	setmetatile 6, 23, 214, TRUE
	setmetatile 7, 23, 160, FALSE
	setmetatile 8, 23, 413, FALSE
	setmetatile 3, 24, 154, FALSE
	setmetatile 4, 24, 154, FALSE
	setmetatile 5, 24, 155, TRUE
	setmetatile 6, 24, 156, TRUE
	setmetatile 7, 24, 157, FALSE
	setmetatile 8, 24, 154, FALSE
	setmetatile 3, 25, 179, TRUE
	setmetatile 4, 25, 416, TRUE
	setmetatile 5, 25, 177, TRUE
	setmetatile 6, 25, 181, TRUE
	setmetatile 7, 25, 329, TRUE
	setmetatile 8, 25, 178, TRUE
	setmetatile 3, 26, 418, TRUE
	setmetatile 4, 26, 419, TRUE
	setmetatile 5, 26, 189, TRUE
	setmetatile 6, 26, 202, TRUE
	setmetatile 7, 26, 331, TRUE
	setmetatile 8, 26, 420, TRUE
	setmetatile 3, 27, 203, TRUE
	setmetatile 4, 27, 423, FALSE
	setmetatile 5, 27, 424, FALSE
	setmetatile 6, 27, 425, FALSE
	setmetatile 7, 27, 426, FALSE
	setmetatile 8, 27, 363, TRUE
	setmetatile 3, 28, 430, FALSE
	setmetatile 4, 28, 154, FALSE
	setmetatile 5, 28, 172, FALSE
	setmetatile 6, 28, 173, FALSE
	setmetatile 7, 28, 154, FALSE
	setmetatile 8, 28, 430, FALSE
	return

Smeltkroes_Gym_Dicht3_0:
	setmetatile 2, 14, 283, TRUE
	setmetatile 9, 17, 342, FALSE
	setmetatile 10, 17, 161, FALSE
	setmetatile 11, 17, 158, TRUE
	setmetatile 12, 17, 159, TRUE
	setmetatile 13, 17, 165, FALSE
	setmetatile 14, 17, 342, FALSE
	setmetatile 9, 18, 154, FALSE
	setmetatile 10, 18, 154, FALSE
	setmetatile 11, 18, 158, TRUE
	setmetatile 12, 18, 159, TRUE
	setmetatile 13, 18, 154, FALSE
	setmetatile 14, 18, 154, FALSE
	setmetatile 9, 19, 179, TRUE
	setmetatile 10, 19, 181, TRUE
	setmetatile 11, 19, 233, TRUE
	setmetatile 12, 19, 234, TRUE
	setmetatile 13, 19, 182, TRUE
	setmetatile 14, 19, 178, TRUE
	setmetatile 9, 20, 330, TRUE
	setmetatile 10, 20, 202, TRUE
	setmetatile 11, 20, 241, TRUE
	setmetatile 12, 20, 242, TRUE
	setmetatile 13, 20, 195, TRUE
	setmetatile 14, 20, 310, TRUE
	setmetatile 9, 21, 255, TRUE
	setmetatile 10, 21, 142, FALSE
	setmetatile 11, 21, 252, TRUE
	setmetatile 12, 21, 253, TRUE
	setmetatile 13, 21, 254, FALSE
	setmetatile 14, 21, 140, TRUE
	setmetatile 9, 22, 322, FALSE
	setmetatile 10, 22, 154, FALSE
	setmetatile 11, 22, 261, TRUE
	setmetatile 12, 22, 262, TRUE
	setmetatile 13, 22, 154, FALSE
	setmetatile 14, 22, 322, FALSE
	setmetatile 15, 26, 330, TRUE
	return

Smeltkroes_Gym_Half3_0:
	setmetatile 2, 14, 128, TRUE
	setmetatile 9, 17, 166, FALSE
	setmetatile 10, 17, 167, FALSE
	setmetatile 11, 17, 168, TRUE
	setmetatile 12, 17, 169, TRUE
	setmetatile 13, 17, 170, FALSE
	setmetatile 14, 17, 171, FALSE
	setmetatile 9, 18, 174, FALSE
	setmetatile 10, 18, 175, FALSE
	setmetatile 11, 18, 168, TRUE
	setmetatile 12, 18, 169, TRUE
	setmetatile 13, 18, 174, FALSE
	setmetatile 14, 18, 175, FALSE
	setmetatile 9, 19, 183, TRUE
	setmetatile 10, 19, 184, TRUE
	setmetatile 11, 19, 185, TRUE
	setmetatile 12, 19, 186, TRUE
	setmetatile 13, 19, 466, FALSE
	setmetatile 14, 19, 188, TRUE
	setmetatile 9, 20, 196, TRUE
	setmetatile 10, 20, 197, TRUE
	setmetatile 11, 20, 198, TRUE
	setmetatile 12, 20, 199, TRUE
	setmetatile 13, 20, 467, TRUE
	setmetatile 14, 20, 201, TRUE
	setmetatile 9, 21, 206, TRUE
	setmetatile 10, 21, 207, FALSE
	setmetatile 11, 21, 468, FALSE
	setmetatile 12, 21, 469, FALSE
	setmetatile 13, 21, 210, TRUE
	setmetatile 14, 21, 211, TRUE
	setmetatile 9, 22, 215, FALSE
	setmetatile 10, 22, 175, FALSE
	setmetatile 11, 22, 470, FALSE
	setmetatile 12, 22, 471, FALSE
	setmetatile 13, 22, 174, FALSE
	setmetatile 14, 22, 218, FALSE
	setmetatile 15, 26, 244, TRUE
	return

Smeltkroes_Gym_Vol3_0:
	setmetatile 13, 18, 176, FALSE
	setmetatile 13, 19, 187, FALSE
	setmetatile 13, 20, 200, TRUE
	setmetatile 11, 21, 208, FALSE
	setmetatile 12, 21, 209, FALSE
	setmetatile 11, 22, 216, FALSE
	setmetatile 12, 22, 217, FALSE
	return

Smeltkroes_Gym_Dicht3_1:
	setmetatile 8, 14, 133, TRUE
	setmetatile 9, 23, 224, FALSE
	setmetatile 10, 23, 161, FALSE
	setmetatile 11, 23, 158, TRUE
	setmetatile 12, 23, 159, TRUE
	setmetatile 13, 23, 165, FALSE
	setmetatile 14, 23, 224, FALSE
	setmetatile 9, 24, 154, FALSE
	setmetatile 10, 24, 154, FALSE
	setmetatile 11, 24, 158, TRUE
	setmetatile 12, 24, 159, TRUE
	setmetatile 13, 24, 154, FALSE
	setmetatile 14, 24, 154, FALSE
	setmetatile 9, 25, 177, TRUE
	setmetatile 10, 25, 181, TRUE
	setmetatile 11, 25, 233, TRUE
	setmetatile 12, 25, 234, TRUE
	setmetatile 13, 25, 182, TRUE
	setmetatile 14, 25, 178, TRUE
	setmetatile 9, 26, 189, TRUE
	setmetatile 10, 26, 202, TRUE
	setmetatile 11, 26, 241, TRUE
	setmetatile 12, 26, 242, TRUE
	setmetatile 13, 26, 195, TRUE
	setmetatile 14, 26, 243, TRUE
	setmetatile 9, 27, 251, FALSE
	setmetatile 10, 27, 151, FALSE
	setmetatile 11, 27, 252, TRUE
	setmetatile 12, 27, 253, TRUE
	setmetatile 13, 27, 254, FALSE
	setmetatile 14, 27, 146, TRUE
	setmetatile 9, 28, 260, FALSE
	setmetatile 10, 28, 154, FALSE
	setmetatile 11, 28, 261, TRUE
	setmetatile 12, 28, 262, TRUE
	setmetatile 13, 28, 154, FALSE
	setmetatile 14, 28, 260, FALSE
	return

Smeltkroes_Gym_Half3_1:
	setmetatile 8, 14, 393, TRUE
	setmetatile 9, 23, 414, FALSE
	setmetatile 10, 23, 167, FALSE
	setmetatile 11, 23, 168, TRUE
	setmetatile 12, 23, 169, TRUE
	setmetatile 13, 23, 170, FALSE
	setmetatile 14, 23, 415, FALSE
	setmetatile 9, 24, 174, FALSE
	setmetatile 10, 24, 175, FALSE
	setmetatile 11, 24, 168, TRUE
	setmetatile 12, 24, 169, TRUE
	setmetatile 13, 24, 174, FALSE
	setmetatile 14, 24, 175, FALSE
	setmetatile 9, 25, 417, TRUE
	setmetatile 10, 25, 184, TRUE
	setmetatile 11, 25, 185, TRUE
	setmetatile 12, 25, 186, TRUE
	setmetatile 13, 25, 466, FALSE
	setmetatile 14, 25, 188, TRUE
	setmetatile 9, 26, 421, TRUE
	setmetatile 10, 26, 197, TRUE
	setmetatile 11, 26, 198, TRUE
	setmetatile 12, 26, 199, TRUE
	setmetatile 13, 26, 467, TRUE
	setmetatile 14, 26, 422, TRUE
	setmetatile 9, 27, 427, FALSE
	setmetatile 10, 27, 428, FALSE
	setmetatile 11, 27, 468, FALSE
	setmetatile 12, 27, 469, FALSE
	setmetatile 13, 27, 210, TRUE
	setmetatile 14, 27, 429, TRUE
	setmetatile 9, 28, 431, FALSE
	setmetatile 10, 28, 175, FALSE
	setmetatile 11, 28, 470, FALSE
	setmetatile 12, 28, 471, FALSE
	setmetatile 13, 28, 174, FALSE
	setmetatile 14, 28, 432, FALSE
	return

Smeltkroes_Gym_Vol3_1:
	setmetatile 13, 24, 176, FALSE
	setmetatile 13, 25, 187, FALSE
	setmetatile 13, 26, 200, TRUE
	setmetatile 11, 27, 208, FALSE
	setmetatile 12, 27, 209, FALSE
	setmetatile 11, 28, 216, FALSE
	setmetatile 12, 28, 217, FALSE
	return

Smeltkroes_Gym_Laad3_1:
	setmetatile 2, 14, 283, TRUE
	setmetatile 8, 14, 393, TRUE
	setmetatile 9, 17, 342, FALSE
	setmetatile 10, 17, 161, FALSE
	setmetatile 11, 17, 158, TRUE
	setmetatile 12, 17, 159, TRUE
	setmetatile 13, 17, 165, FALSE
	setmetatile 14, 17, 342, FALSE
	setmetatile 9, 18, 154, FALSE
	setmetatile 10, 18, 154, FALSE
	setmetatile 11, 18, 158, TRUE
	setmetatile 12, 18, 159, TRUE
	setmetatile 13, 18, 154, FALSE
	setmetatile 14, 18, 154, FALSE
	setmetatile 9, 19, 179, TRUE
	setmetatile 10, 19, 181, TRUE
	setmetatile 11, 19, 233, TRUE
	setmetatile 12, 19, 234, TRUE
	setmetatile 13, 19, 182, TRUE
	setmetatile 14, 19, 178, TRUE
	setmetatile 9, 20, 330, TRUE
	setmetatile 10, 20, 202, TRUE
	setmetatile 11, 20, 241, TRUE
	setmetatile 12, 20, 242, TRUE
	setmetatile 13, 20, 195, TRUE
	setmetatile 14, 20, 310, TRUE
	setmetatile 9, 21, 255, TRUE
	setmetatile 10, 21, 142, FALSE
	setmetatile 11, 21, 252, TRUE
	setmetatile 12, 21, 253, TRUE
	setmetatile 13, 21, 254, FALSE
	setmetatile 14, 21, 140, TRUE
	setmetatile 9, 22, 322, FALSE
	setmetatile 10, 22, 154, FALSE
	setmetatile 11, 22, 261, TRUE
	setmetatile 12, 22, 262, TRUE
	setmetatile 13, 22, 154, FALSE
	setmetatile 14, 22, 322, FALSE
	setmetatile 9, 23, 414, FALSE
	setmetatile 10, 23, 167, FALSE
	setmetatile 11, 23, 168, TRUE
	setmetatile 12, 23, 169, TRUE
	setmetatile 13, 23, 170, FALSE
	setmetatile 14, 23, 415, FALSE
	setmetatile 9, 24, 174, FALSE
	setmetatile 10, 24, 175, FALSE
	setmetatile 11, 24, 168, TRUE
	setmetatile 12, 24, 169, TRUE
	setmetatile 13, 24, 176, FALSE
	setmetatile 14, 24, 175, FALSE
	setmetatile 9, 25, 417, TRUE
	setmetatile 10, 25, 184, TRUE
	setmetatile 11, 25, 185, TRUE
	setmetatile 12, 25, 186, TRUE
	setmetatile 13, 25, 187, FALSE
	setmetatile 14, 25, 188, TRUE
	setmetatile 9, 26, 421, TRUE
	setmetatile 10, 26, 197, TRUE
	setmetatile 11, 26, 198, TRUE
	setmetatile 12, 26, 199, TRUE
	setmetatile 13, 26, 200, TRUE
	setmetatile 14, 26, 422, TRUE
	setmetatile 15, 26, 330, TRUE
	setmetatile 9, 27, 427, FALSE
	setmetatile 10, 27, 428, FALSE
	setmetatile 11, 27, 208, FALSE
	setmetatile 12, 27, 209, FALSE
	setmetatile 13, 27, 210, TRUE
	setmetatile 14, 27, 429, TRUE
	setmetatile 9, 28, 431, FALSE
	setmetatile 10, 28, 175, FALSE
	setmetatile 11, 28, 216, FALSE
	setmetatile 12, 28, 217, FALSE
	setmetatile 13, 28, 174, FALSE
	setmetatile 14, 28, 432, FALSE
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
	call_if_eq VAR_TEMP_2, 5713, Smeltkroes_Gym_Omlaag
	delay 16
	return

Smeltkroes_Gym_Sluit1:
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_Sluit1_1
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_Sluit1_2
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK4, Smeltkroes_Gym_Sluit1_3
	goto Smeltkroes_Gym_Sluit1_0

Smeltkroes_Gym_Sluit1_0:
	call Smeltkroes_Gym_Dicht1_0
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	call_if_eq VAR_TEMP_2, 4413, Smeltkroes_Gym_Omlaag
	delay 16
	return

Smeltkroes_Gym_Sluit1_1:
	clearflag FLAG_DAKRAAM_ZAAL2_LUIK2
	call Smeltkroes_Gym_Dicht1_1
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	call_if_eq VAR_TEMP_2, 3804, Smeltkroes_Gym_Omlaag
	delay 16
	return

Smeltkroes_Gym_Sluit1_2:
	clearflag FLAG_DAKRAAM_ZAAL2_LUIK3
	call Smeltkroes_Gym_Dicht1_2
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	call_if_eq VAR_TEMP_2, 4404, Smeltkroes_Gym_Omlaag
	delay 16
	return

Smeltkroes_Gym_Sluit1_3:
	clearflag FLAG_DAKRAAM_ZAAL2_LUIK4
	call Smeltkroes_Gym_Dicht1_3
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	call_if_eq VAR_TEMP_2, 3810, Smeltkroes_Gym_Omlaag
	call_if_eq VAR_TEMP_2, 3813, Smeltkroes_Gym_Omlaag
	delay 16
	return

Smeltkroes_Gym_Sluit2:
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_Sluit2_1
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
	call_if_eq VAR_TEMP_2, 1904, Smeltkroes_Gym_Omlaag
	call_if_eq VAR_TEMP_2, 1907, Smeltkroes_Gym_Omlaag
	delay 16
	return

Smeltkroes_Gym_Sluit3:
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_Sluit3_1
	goto Smeltkroes_Gym_Sluit3_0

Smeltkroes_Gym_Sluit3_0:
	call Smeltkroes_Gym_Dicht3_0
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	call_if_eq VAR_TEMP_2, 1913, Smeltkroes_Gym_Omlaag
	delay 16
	return

Smeltkroes_Gym_Sluit3_1:
	clearflag FLAG_DAKRAAM_ZAAL3_LUIK4
	call Smeltkroes_Gym_Dicht3_1
	playse SE_M_ABSORB_2
	special DrawWholeMapView
	call_if_eq VAR_TEMP_2, 2513, Smeltkroes_Gym_Omlaag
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
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw0Terug:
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
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw1Terug:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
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
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw2Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw3::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw3Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw3Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL1_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw3Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw3Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw4::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	goto_if_eq VAR_TEMP_2, 5913, Smeltkroes_Gym_EventScript_Touw4Mee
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

Smeltkroes_Gym_EventScript_Touw4Mee:
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_1
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_1
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	setflag FLAG_DAKRAAM_ZAAL1_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw4Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw4Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw5::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_Touw5Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw5Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw5Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw5Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw5Kijk:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw5Terug:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw6::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw6Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw6Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL1_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw6Kijk:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw6Terug:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw7::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL1_LUIK2, Smeltkroes_Gym_EventScript_Touw7Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw7Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit0
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw7Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half0_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol0_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw7Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw7Kijk:
	walk_faster_left
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw7Terug:
	walk_faster_right
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw8::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	goto_if_eq VAR_TEMP_2, 4604, Smeltkroes_Gym_EventScript_Touw8Mee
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

Smeltkroes_Gym_EventScript_Touw8Mee:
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

Smeltkroes_Gym_EventScript_Touw8Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw8Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw9::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK4, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw9Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_3
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_3
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw9Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw9Kijk:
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

Smeltkroes_Gym_EventScript_Touw9Terug:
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

Smeltkroes_Gym_EventScript_Touw10::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_Touw10Trek
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_Touw10Trek
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK4, Smeltkroes_Gym_EventScript_Touw10Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw10Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw10Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw10Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw10Kijk:
	walk_faster_right
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw10Terug:
	walk_faster_left
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw11::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK4, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw11Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_3
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_3
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw11Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw11Kijk:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw11Terug:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw12::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_Touw12Trek
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_Touw12Trek
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK4, Smeltkroes_Gym_EventScript_Touw12Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw12Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	goto_if_eq VAR_TEMP_2, 4613, Smeltkroes_Gym_EventScript_Touw12Mee
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw12Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw12Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw12Mee:
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_0
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_0
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw12Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw12Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw13::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw13Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw13Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw13Kijk:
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
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw13Terug:
	walk_faster_right
	walk_faster_right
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

Smeltkroes_Gym_EventScript_Touw14::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	goto_if_eq VAR_TEMP_2, 4004, Smeltkroes_Gym_EventScript_Touw14Mee
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw14Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw14Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw14Mee:
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_1
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_1
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	setflag FLAG_DAKRAAM_ZAAL2_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw14Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw14Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw15::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_Touw15Trek
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_Touw15Trek
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK4, Smeltkroes_Gym_EventScript_Touw15Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw15Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw15Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw15Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw15Kijk:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw15Terug:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw16::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw16Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_2
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_2
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw16Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK3
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw16Kijk:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw16Terug:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw17::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK4, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	goto_if_eq VAR_TEMP_2, 4013, Smeltkroes_Gym_EventScript_Touw17Mee
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw17Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_3
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_3
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw17Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw17Mee:
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_3
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_3
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	setflag FLAG_DAKRAAM_ZAAL2_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw17Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw17Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw18::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw18Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw18Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw18Kijk:
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_left
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw18Terug:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw19::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK4, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw19Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_3
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_3
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw19Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw19Kijk:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw19Terug:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw20::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw20Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_2
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_2
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw20Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL2_LUIK3
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw20Kijk:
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

Smeltkroes_Gym_EventScript_Touw20Terug:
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

Smeltkroes_Gym_EventScript_Touw21::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK2, Smeltkroes_Gym_EventScript_Touw21Trek
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK3, Smeltkroes_Gym_EventScript_Touw21Trek
	goto_if_set FLAG_DAKRAAM_ZAAL2_LUIK4, Smeltkroes_Gym_EventScript_Touw21Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw21Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit1
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw21Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half1_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol1_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw21Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw21Kijk:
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

Smeltkroes_Gym_EventScript_Touw21Terug:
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

Smeltkroes_Gym_EventScript_Touw22::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw22Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw22Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw22Kijk:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw22Terug:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw23::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_Touw23Trek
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
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw23Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw24::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit3
	goto_if_eq VAR_TEMP_2, 2713, Smeltkroes_Gym_EventScript_Touw24Mee
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw24Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half3_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol3_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw24Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw24Mee:
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half3_1
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol3_1
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	setflag FLAG_DAKRAAM_ZAAL3_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw24Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw24Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw25::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_Touw25Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw25Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit3
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw25Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half3_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol3_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw25Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw25Kijk:
	walk_faster_left
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw25Terug:
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw26::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_Touw26Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw26Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw26Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw26Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw26Kijk:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw26Terug:
	walk_faster_up
	walk_faster_up
	walk_faster_up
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
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw27Terug:
	walk_faster_left
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw28::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	goto_if_eq VAR_TEMP_2, 2107, Smeltkroes_Gym_EventScript_Touw28Mee
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw28Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw28Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw28Mee:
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

Smeltkroes_Gym_EventScript_Touw28Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw28Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw29::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_Touw29Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw29Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit3
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw29Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half3_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol3_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw29Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw29Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw29Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw30::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_Touw30Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw30Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit3
	goto_if_eq VAR_TEMP_2, 2113, Smeltkroes_Gym_EventScript_Touw30Mee
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw30Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half3_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol3_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw30Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw30Mee:
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half3_0
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol3_0
	special DrawWholeMapView
	applymovement LOCALID_PLAYER, Smeltkroes_Gym_Movement_Omhoog
	waitmovement 0
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw30Kijk:
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw30Terug:
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw31::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_Touw31Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw31Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw31Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw31Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw31Kijk:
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

Smeltkroes_Gym_EventScript_Touw31Terug:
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

Smeltkroes_Gym_EventScript_Touw32::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw32Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw32Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK2
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw32Kijk:
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw32Terug:
	walk_faster_up
	walk_faster_up
	walk_faster_up
	step_end

Smeltkroes_Gym_EventScript_Touw33::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_Touw33Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw33Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit3
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw33Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half3_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol3_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw33Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw33Kijk:
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_right
	walk_faster_down
	walk_faster_down
	walk_faster_down
	step_end

Smeltkroes_Gym_EventScript_Touw33Terug:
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
	step_end

Smeltkroes_Gym_EventScript_Touw34::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK2, Smeltkroes_Gym_EventScript_Touw34Trek
	goto Smeltkroes_Gym_EventScript_AlOpen
Smeltkroes_Gym_EventScript_Touw34Trek:
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit2
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw34Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half2_0
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol2_0
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw34Terug
	waitmovement 0
	special RemoveCameraObject
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw34Kijk:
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

Smeltkroes_Gym_EventScript_Touw34Terug:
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

Smeltkroes_Gym_EventScript_Touw35::
	lockall
	goto_if_set FLAG_DAKRAAM_ZAAL3_LUIK4, Smeltkroes_Gym_EventScript_AlOpen
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call Smeltkroes_Gym_Plaats
	playse SE_SWITCH
	delay 12
	call Smeltkroes_Gym_Sluit3
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw35Kijk
	waitmovement 0
	playse SE_M_MORNING_SUN
	call Smeltkroes_Gym_Half3_1
	special DrawWholeMapView
	delay 14
	playse SE_M_PETAL_DANCE
	call Smeltkroes_Gym_Vol3_1
	special DrawWholeMapView
	delay 26
	applymovement LOCALID_CAMERA, Smeltkroes_Gym_EventScript_Touw35Terug
	waitmovement 0
	special RemoveCameraObject
	setflag FLAG_DAKRAAM_ZAAL3_LUIK4
	releaseall
	end

Smeltkroes_Gym_EventScript_Touw35Kijk:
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

Smeltkroes_Gym_EventScript_Touw35Terug:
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

Smeltkroes_Gym_Plaats:
	setvar VAR_TEMP_2, 0
	call_if_eq VAR_TEMP_1, 19, Smeltkroes_Gym_Plaats19
	call_if_eq VAR_TEMP_1, 21, Smeltkroes_Gym_Plaats21
	call_if_eq VAR_TEMP_1, 25, Smeltkroes_Gym_Plaats25
	call_if_eq VAR_TEMP_1, 27, Smeltkroes_Gym_Plaats27
	call_if_eq VAR_TEMP_1, 38, Smeltkroes_Gym_Plaats38
	call_if_eq VAR_TEMP_1, 40, Smeltkroes_Gym_Plaats40
	call_if_eq VAR_TEMP_1, 44, Smeltkroes_Gym_Plaats44
	call_if_eq VAR_TEMP_1, 46, Smeltkroes_Gym_Plaats46
	call_if_eq VAR_TEMP_1, 57, Smeltkroes_Gym_Plaats57
	call_if_eq VAR_TEMP_1, 59, Smeltkroes_Gym_Plaats59
	return

Smeltkroes_Gym_Plaats19:
	call_if_eq VAR_TEMP_0, 4, Smeltkroes_Gym_Plaats19_4
	call_if_eq VAR_TEMP_0, 7, Smeltkroes_Gym_Plaats19_7
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats19_13
	return

Smeltkroes_Gym_Plaats21:
	call_if_eq VAR_TEMP_0, 4, Smeltkroes_Gym_Plaats21_4
	call_if_eq VAR_TEMP_0, 7, Smeltkroes_Gym_Plaats21_7
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats21_13
	return

Smeltkroes_Gym_Plaats25:
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats25_13
	return

Smeltkroes_Gym_Plaats27:
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats27_13
	return

Smeltkroes_Gym_Plaats38:
	call_if_eq VAR_TEMP_0, 4, Smeltkroes_Gym_Plaats38_4
	call_if_eq VAR_TEMP_0, 10, Smeltkroes_Gym_Plaats38_10
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats38_13
	return

Smeltkroes_Gym_Plaats40:
	call_if_eq VAR_TEMP_0, 4, Smeltkroes_Gym_Plaats40_4
	call_if_eq VAR_TEMP_0, 10, Smeltkroes_Gym_Plaats40_10
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats40_13
	return

Smeltkroes_Gym_Plaats44:
	call_if_eq VAR_TEMP_0, 4, Smeltkroes_Gym_Plaats44_4
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats44_13
	return

Smeltkroes_Gym_Plaats46:
	call_if_eq VAR_TEMP_0, 4, Smeltkroes_Gym_Plaats46_4
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats46_13
	return

Smeltkroes_Gym_Plaats57:
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats57_13
	return

Smeltkroes_Gym_Plaats59:
	call_if_eq VAR_TEMP_0, 13, Smeltkroes_Gym_Plaats59_13
	return

Smeltkroes_Gym_Plaats19_4:
	setvar VAR_TEMP_2, 1904
	return

Smeltkroes_Gym_Plaats21_4:
	setvar VAR_TEMP_2, 2104
	return

Smeltkroes_Gym_Plaats38_4:
	setvar VAR_TEMP_2, 3804
	return

Smeltkroes_Gym_Plaats40_4:
	setvar VAR_TEMP_2, 4004
	return

Smeltkroes_Gym_Plaats44_4:
	setvar VAR_TEMP_2, 4404
	return

Smeltkroes_Gym_Plaats46_4:
	setvar VAR_TEMP_2, 4604
	return

Smeltkroes_Gym_Plaats19_7:
	setvar VAR_TEMP_2, 1907
	return

Smeltkroes_Gym_Plaats21_7:
	setvar VAR_TEMP_2, 2107
	return

Smeltkroes_Gym_Plaats38_10:
	setvar VAR_TEMP_2, 3810
	return

Smeltkroes_Gym_Plaats40_10:
	setvar VAR_TEMP_2, 4010
	return

Smeltkroes_Gym_Plaats19_13:
	setvar VAR_TEMP_2, 1913
	return

Smeltkroes_Gym_Plaats21_13:
	setvar VAR_TEMP_2, 2113
	return

Smeltkroes_Gym_Plaats25_13:
	setvar VAR_TEMP_2, 2513
	return

Smeltkroes_Gym_Plaats27_13:
	setvar VAR_TEMP_2, 2713
	return

Smeltkroes_Gym_Plaats38_13:
	setvar VAR_TEMP_2, 3813
	return

Smeltkroes_Gym_Plaats40_13:
	setvar VAR_TEMP_2, 4013
	return

Smeltkroes_Gym_Plaats44_13:
	setvar VAR_TEMP_2, 4413
	return

Smeltkroes_Gym_Plaats46_13:
	setvar VAR_TEMP_2, 4613
	return

Smeltkroes_Gym_Plaats57_13:
	setvar VAR_TEMP_2, 5713
	return

Smeltkroes_Gym_Plaats59_13:
	setvar VAR_TEMP_2, 5913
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
	clearflag FLAG_DAKRAAM_ZAAL2_LUIK4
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
	lock
	waitse
	playmoncry SPECIES_SUNFLORA, CRY_MODE_NORMAL
	msgbox Smeltkroes_Gym_Text_Npc2, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Smeltkroes_Gym_EventScript_Npc3::
	lock
	waitse
	playmoncry SPECIES_BELLOSSOM, CRY_MODE_NORMAL
	msgbox Smeltkroes_Gym_Text_Npc3, MSGBOX_DEFAULT
	waitmoncry
	release
	end

Smeltkroes_Gym_EventScript_Wilhelmina::
	trainerbattle_single TRAINER_SIELO_WILHELMINA, Smeltkroes_Gym_Text_WilhelminaIntro, Smeltkroes_Gym_Text_WilhelminaDefeat
	msgbox Smeltkroes_Gym_Text_WilhelminaPost, MSGBOX_AUTOCLOSE
	end

Smeltkroes_Gym_EventScript_Soeki::
	trainerbattle_single TRAINER_SIELO_SOEKI, Smeltkroes_Gym_Text_SoekiIntro, Smeltkroes_Gym_Text_SoekiDefeat
	msgbox Smeltkroes_Gym_Text_SoekiPost, MSGBOX_AUTOCLOSE
	end

Smeltkroes_Gym_EventScript_Maikel::
	trainerbattle_single TRAINER_SIELO_MAIKEL, Smeltkroes_Gym_Text_MaikelIntro, Smeltkroes_Gym_Text_MaikelDefeat
	msgbox Smeltkroes_Gym_Text_MaikelPost, MSGBOX_AUTOCLOSE
	end

Smeltkroes_Gym_EventScript_Radjesh::
	trainerbattle_single TRAINER_SIELO_RADJESH, Smeltkroes_Gym_Text_RadjeshIntro, Smeltkroes_Gym_Text_RadjeshDefeat
	msgbox Smeltkroes_Gym_Text_RadjeshPost, MSGBOX_AUTOCLOSE
	end

Smeltkroes_Gym_EventScript_Tjon::
	trainerbattle_single TRAINER_SIELO_TJON, Smeltkroes_Gym_Text_TjonIntro, Smeltkroes_Gym_Text_TjonDefeat
	msgbox Smeltkroes_Gym_Text_TjonPost, MSGBOX_AUTOCLOSE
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
	.string "Sunflora: Flora...\p"
	.string "It is staring at the closed\n"
	.string "windows. It has all day.$"

Smeltkroes_Gym_Text_Npc3:
	.string "Bellossom: Bello!\p"
	.string "It dances whenever a window opens.\n"
	.string "It does not care which one.$"

Smeltkroes_Gym_Text_WilhelminaDefeat:
	.string "Hm. You have a strong stomach.$"

Smeltkroes_Gym_Text_WilhelminaIntro:
	.string "Mind the peppers. The yellow ones\n"
	.string "are small, so people think they\l"
	.string "are friendly.$"

Smeltkroes_Gym_Text_WilhelminaPost:
	.string "My family has had this garden for\n"
	.string "four generations. Nobody has ever\l"
	.string "asked for seconds of the yellow\l"
	.string "ones.\p"
	.string "The same light that grows the\n"
	.string "ladder grows the hedge. So think\l"
	.string "before you climb.$"

Smeltkroes_Gym_Text_SoekiDefeat:
	.string "Somebody pulled the rug. Or the\n"
	.string "rope.$"

Smeltkroes_Gym_Text_SoekiIntro:
	.string "The parasol? I sit under a roof\n"
	.string "full of windows. One of them is\l"
	.string "always open above me.$"

Smeltkroes_Gym_Text_SoekiPost:
	.string "My beans climb faster than my\n"
	.string "grandchildren.\p"
	.string "A leaf that took you up will also\n"
	.string "take you down. Sometimes down is\l"
	.string "the way.$"

Smeltkroes_Gym_Text_MaikelDefeat:
	.string "That is the biggest thing I caught\n"
	.string "all day. A loss.$"

Smeltkroes_Gym_Text_MaikelIntro:
	.string "I have been fishing here since\n"
	.string "this morning. Turns out it is an\l"
	.string "irrigation canal.$"

Smeltkroes_Gym_Text_MaikelPost:
	.string "I am not moving. If I leave now,\n"
	.string "the fish win.\p"
	.string "The next garden has a roof on two\n"
	.string "rails. Left side and right side\l"
	.string "each keep a window open.$"

Smeltkroes_Gym_Text_RadjeshDefeat:
	.string "They will hear about this at the\n"
	.string "next wedding.$"

Smeltkroes_Gym_Text_RadjeshIntro:
	.string "My marigolds are at every wedding\n"
	.string "in this city. I am at most of them\l"
	.string "too.$"

Smeltkroes_Gym_Text_RadjeshPost:
	.string "The bridge at the very bottom gets\n"
	.string "its light from the far side. Its\l"
	.string "other rope is not down there, I\l"
	.string "can tell you that much.$"

Smeltkroes_Gym_Text_TjonDefeat:
	.string "And I only go down once.$"

Smeltkroes_Gym_Text_TjonIntro:
	.string "You came up twice. I counted.\n"
	.string "Everybody comes up twice.$"

Smeltkroes_Gym_Text_TjonPost:
	.string "The first time you come for the\n"
	.string "rope. The second time you come for\l"
	.string "the door.$"

Smeltkroes_Gym_Text_Bord1:
	.string "Garden of Wilhelmina's family.\p"
	.string "Peppers, cabbage and opinions.$"

Smeltkroes_Gym_Text_Bord2:
	.string "Garden of Soeki's family.\p"
	.string "Beans. Please do not count them.$"

Smeltkroes_Gym_Text_Bord3:
	.string "Garden of Radjesh's family.\p"
	.string "The roof has two rails, left and\n"
	.string "right. Each side always has one\l"
	.string "window open.$"

Smeltkroes_Gym_Text_Podium:
	.string "Reserved for the Gym Leader.\n"
	.string "Someone has started growing cress\l"
	.string "on it.$"

