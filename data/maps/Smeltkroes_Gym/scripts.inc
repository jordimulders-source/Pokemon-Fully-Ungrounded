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
	setmetatile 3, 52, 412, TRUE
	setmetatile 9, 55, 404, FALSE
	setmetatile 10, 55, 160, FALSE
	setmetatile 11, 55, 169, TRUE
	setmetatile 12, 55, 170, TRUE
	setmetatile 13, 55, 168, FALSE
	setmetatile 14, 55, 404, FALSE
	setmetatile 9, 56, 151, FALSE
	setmetatile 10, 56, 151, FALSE
	setmetatile 11, 56, 169, TRUE
	setmetatile 12, 56, 170, TRUE
	setmetatile 13, 56, 151, FALSE
	setmetatile 14, 56, 151, FALSE
	setmetatile 9, 57, 173, TRUE
	setmetatile 10, 57, 176, TRUE
	setmetatile 11, 57, 177, TRUE
	setmetatile 12, 57, 178, TRUE
	setmetatile 13, 57, 283, TRUE
	setmetatile 14, 57, 176, TRUE
	setmetatile 3, 58, 389, TRUE
	setmetatile 8, 58, 406, TRUE
	setmetatile 9, 58, 181, TRUE
	setmetatile 10, 58, 184, TRUE
	setmetatile 11, 58, 185, TRUE
	setmetatile 12, 58, 186, TRUE
	setmetatile 13, 58, 285, TRUE
	setmetatile 14, 58, 184, TRUE
	setmetatile 9, 59, 342, FALSE
	setmetatile 10, 59, 138, FALSE
	setmetatile 11, 59, 196, TRUE
	setmetatile 12, 59, 197, TRUE
	setmetatile 13, 59, 444, FALSE
	setmetatile 14, 59, 138, FALSE
	setmetatile 9, 60, 411, FALSE
	setmetatile 10, 60, 151, FALSE
	setmetatile 11, 60, 203, TRUE
	setmetatile 12, 60, 204, TRUE
	setmetatile 13, 60, 151, FALSE
	setmetatile 14, 60, 411, FALSE
	return

Smeltkroes_Gym_Half0_0:
	setmetatile 3, 52, 267, TRUE
	setmetatile 9, 55, 209, FALSE
	setmetatile 10, 55, 210, FALSE
	setmetatile 11, 55, 346, TRUE
	setmetatile 12, 55, 347, TRUE
	setmetatile 13, 55, 300, FALSE
	setmetatile 14, 55, 214, FALSE
	setmetatile 9, 56, 215, FALSE
	setmetatile 10, 56, 216, FALSE
	setmetatile 11, 56, 346, TRUE
	setmetatile 12, 56, 347, TRUE
	setmetatile 13, 56, 215, FALSE
	setmetatile 14, 56, 216, FALSE
	setmetatile 9, 57, 224, TRUE
	setmetatile 10, 57, 221, TRUE
	setmetatile 11, 57, 349, TRUE
	setmetatile 12, 57, 350, TRUE
	setmetatile 13, 57, 485, FALSE
	setmetatile 14, 57, 221, TRUE
	setmetatile 3, 58, 183, TRUE
	setmetatile 8, 58, 228, TRUE
	setmetatile 9, 58, 233, TRUE
	setmetatile 10, 58, 230, TRUE
	setmetatile 11, 58, 354, TRUE
	setmetatile 12, 58, 355, TRUE
	setmetatile 13, 58, 487, FALSE
	setmetatile 14, 58, 230, TRUE
	setmetatile 9, 59, 359, FALSE
	setmetatile 10, 59, 360, FALSE
	setmetatile 11, 59, 492, FALSE
	setmetatile 12, 59, 493, FALSE
	setmetatile 13, 59, 494, FALSE
	setmetatile 14, 59, 360, FALSE
	setmetatile 9, 60, 244, FALSE
	setmetatile 10, 60, 216, FALSE
	setmetatile 11, 60, 495, FALSE
	setmetatile 12, 60, 496, FALSE
	setmetatile 13, 60, 215, FALSE
	setmetatile 14, 60, 247, FALSE
	return

Smeltkroes_Gym_Vol0_0:
	setmetatile 13, 56, 348, FALSE
	setmetatile 13, 57, 308, FALSE
	setmetatile 13, 58, 312, FALSE
	setmetatile 11, 59, 361, FALSE
	setmetatile 12, 59, 362, FALSE
	setmetatile 13, 59, 363, FALSE
	setmetatile 11, 60, 369, FALSE
	setmetatile 12, 60, 370, FALSE
	return

Smeltkroes_Gym_Dicht0_1:
	setmetatile 9, 52, 127, TRUE
	setmetatile 14, 52, 336, TRUE
	setmetatile 3, 55, 165, FALSE
	setmetatile 4, 55, 160, FALSE
	setmetatile 5, 55, 166, FALSE
	setmetatile 6, 55, 167, FALSE
	setmetatile 7, 55, 168, FALSE
	setmetatile 8, 55, 165, FALSE
	setmetatile 3, 56, 151, FALSE
	setmetatile 4, 56, 151, FALSE
	setmetatile 5, 56, 171, FALSE
	setmetatile 6, 56, 172, FALSE
	setmetatile 7, 56, 151, FALSE
	setmetatile 8, 56, 151, FALSE
	setmetatile 3, 57, 175, TRUE
	setmetatile 4, 57, 179, TRUE
	setmetatile 5, 57, 173, TRUE
	setmetatile 6, 57, 176, TRUE
	setmetatile 7, 57, 283, TRUE
	setmetatile 8, 57, 174, TRUE
	setmetatile 2, 58, 192, TRUE
	setmetatile 3, 58, 389, TRUE
	setmetatile 4, 58, 188, TRUE
	setmetatile 5, 58, 352, TRUE
	setmetatile 6, 58, 353, TRUE
	setmetatile 7, 58, 285, TRUE
	setmetatile 8, 58, 406, TRUE
	setmetatile 3, 59, 195, TRUE
	setmetatile 4, 59, 199, FALSE
	setmetatile 5, 59, 338, TRUE
	setmetatile 6, 59, 339, TRUE
	setmetatile 7, 59, 358, FALSE
	setmetatile 8, 59, 144, TRUE
	setmetatile 3, 60, 205, FALSE
	setmetatile 4, 60, 151, FALSE
	setmetatile 5, 60, 367, TRUE
	setmetatile 6, 60, 368, TRUE
	setmetatile 7, 60, 150, FALSE
	setmetatile 8, 60, 205, FALSE
	return

Smeltkroes_Gym_Half0_1:
	setmetatile 9, 52, 380, TRUE
	setmetatile 14, 52, 436, TRUE
	setmetatile 3, 55, 382, FALSE
	setmetatile 4, 55, 210, FALSE
	setmetatile 5, 55, 497, TRUE
	setmetatile 6, 55, 498, TRUE
	setmetatile 7, 55, 300, FALSE
	setmetatile 8, 55, 385, FALSE
	setmetatile 3, 56, 215, FALSE
	setmetatile 4, 56, 216, FALSE
	setmetatile 5, 56, 478, TRUE
	setmetatile 6, 56, 479, TRUE
	setmetatile 7, 56, 215, FALSE
	setmetatile 8, 56, 216, FALSE
	setmetatile 3, 57, 220, TRUE
	setmetatile 4, 57, 484, FALSE
	setmetatile 5, 57, 222, TRUE
	setmetatile 6, 57, 223, TRUE
	setmetatile 7, 57, 485, FALSE
	setmetatile 8, 57, 225, TRUE
	setmetatile 2, 58, 405, TRUE
	setmetatile 3, 58, 390, TRUE
	setmetatile 4, 58, 486, FALSE
	setmetatile 5, 58, 437, TRUE
	setmetatile 6, 58, 438, TRUE
	setmetatile 7, 58, 487, FALSE
	setmetatile 8, 58, 439, TRUE
	setmetatile 3, 59, 395, TRUE
	setmetatile 4, 59, 501, FALSE
	setmetatile 5, 59, 440, TRUE
	setmetatile 6, 59, 441, TRUE
	setmetatile 7, 59, 504, FALSE
	setmetatile 8, 59, 443, TRUE
	setmetatile 3, 60, 401, FALSE
	setmetatile 4, 60, 216, FALSE
	setmetatile 5, 60, 445, TRUE
	setmetatile 6, 60, 446, TRUE
	setmetatile 7, 60, 402, FALSE
	setmetatile 8, 60, 403, FALSE
	return

Smeltkroes_Gym_Vol0_1:
	setmetatile 5, 55, 383, TRUE
	setmetatile 6, 55, 384, TRUE
	setmetatile 4, 56, 386, FALSE
	setmetatile 5, 56, 245, TRUE
	setmetatile 6, 56, 246, TRUE
	setmetatile 7, 56, 348, FALSE
	setmetatile 4, 57, 307, FALSE
	setmetatile 7, 57, 308, FALSE
	setmetatile 4, 58, 311, FALSE
	setmetatile 7, 58, 312, FALSE
	setmetatile 4, 59, 396, FALSE
	setmetatile 7, 59, 442, FALSE
	return

Smeltkroes_Gym_Laad0_1:
	setmetatile 3, 52, 412, TRUE
	setmetatile 9, 52, 380, TRUE
	setmetatile 14, 52, 436, TRUE
	setmetatile 3, 55, 382, FALSE
	setmetatile 4, 55, 210, FALSE
	setmetatile 5, 55, 383, TRUE
	setmetatile 6, 55, 384, TRUE
	setmetatile 7, 55, 300, FALSE
	setmetatile 8, 55, 385, FALSE
	setmetatile 9, 55, 404, FALSE
	setmetatile 10, 55, 160, FALSE
	setmetatile 11, 55, 169, TRUE
	setmetatile 12, 55, 170, TRUE
	setmetatile 13, 55, 168, FALSE
	setmetatile 14, 55, 404, FALSE
	setmetatile 3, 56, 215, FALSE
	setmetatile 4, 56, 386, FALSE
	setmetatile 5, 56, 245, TRUE
	setmetatile 6, 56, 246, TRUE
	setmetatile 7, 56, 348, FALSE
	setmetatile 8, 56, 216, FALSE
	setmetatile 9, 56, 151, FALSE
	setmetatile 10, 56, 151, FALSE
	setmetatile 11, 56, 169, TRUE
	setmetatile 12, 56, 170, TRUE
	setmetatile 13, 56, 151, FALSE
	setmetatile 14, 56, 151, FALSE
	setmetatile 3, 57, 220, TRUE
	setmetatile 4, 57, 307, FALSE
	setmetatile 5, 57, 222, TRUE
	setmetatile 6, 57, 223, TRUE
	setmetatile 7, 57, 308, FALSE
	setmetatile 8, 57, 225, TRUE
	setmetatile 9, 57, 173, TRUE
	setmetatile 10, 57, 176, TRUE
	setmetatile 11, 57, 177, TRUE
	setmetatile 12, 57, 178, TRUE
	setmetatile 13, 57, 283, TRUE
	setmetatile 14, 57, 176, TRUE
	setmetatile 2, 58, 405, TRUE
	setmetatile 3, 58, 390, TRUE
	setmetatile 4, 58, 311, FALSE
	setmetatile 5, 58, 437, TRUE
	setmetatile 6, 58, 438, TRUE
	setmetatile 7, 58, 312, FALSE
	setmetatile 8, 58, 439, TRUE
	setmetatile 9, 58, 181, TRUE
	setmetatile 10, 58, 184, TRUE
	setmetatile 11, 58, 185, TRUE
	setmetatile 12, 58, 186, TRUE
	setmetatile 13, 58, 285, TRUE
	setmetatile 14, 58, 184, TRUE
	setmetatile 3, 59, 395, TRUE
	setmetatile 4, 59, 396, FALSE
	setmetatile 5, 59, 440, TRUE
	setmetatile 6, 59, 441, TRUE
	setmetatile 7, 59, 442, FALSE
	setmetatile 8, 59, 443, TRUE
	setmetatile 9, 59, 342, FALSE
	setmetatile 10, 59, 138, FALSE
	setmetatile 11, 59, 196, TRUE
	setmetatile 12, 59, 197, TRUE
	setmetatile 13, 59, 444, FALSE
	setmetatile 14, 59, 138, FALSE
	setmetatile 3, 60, 401, FALSE
	setmetatile 4, 60, 216, FALSE
	setmetatile 5, 60, 445, TRUE
	setmetatile 6, 60, 446, TRUE
	setmetatile 7, 60, 402, FALSE
	setmetatile 8, 60, 403, FALSE
	setmetatile 9, 60, 411, FALSE
	setmetatile 10, 60, 151, FALSE
	setmetatile 11, 60, 203, TRUE
	setmetatile 12, 60, 204, TRUE
	setmetatile 13, 60, 151, FALSE
	setmetatile 14, 60, 411, FALSE
	return

Smeltkroes_Gym_Dicht1_0:
	setmetatile 15, 33, 412, TRUE
	setmetatile 9, 42, 411, FALSE
	setmetatile 10, 42, 151, FALSE
	setmetatile 11, 42, 428, FALSE
	setmetatile 12, 42, 429, FALSE
	setmetatile 13, 42, 151, FALSE
	setmetatile 14, 42, 411, FALSE
	setmetatile 9, 43, 168, FALSE
	setmetatile 10, 43, 160, FALSE
	setmetatile 11, 43, 430, FALSE
	setmetatile 12, 43, 431, FALSE
	setmetatile 13, 43, 168, FALSE
	setmetatile 14, 43, 160, FALSE
	setmetatile 9, 44, 175, TRUE
	setmetatile 10, 44, 179, TRUE
	setmetatile 11, 44, 173, TRUE
	setmetatile 12, 44, 176, TRUE
	setmetatile 13, 44, 283, TRUE
	setmetatile 14, 44, 174, TRUE
	setmetatile 8, 45, 406, TRUE
	setmetatile 9, 45, 452, TRUE
	setmetatile 10, 45, 188, TRUE
	setmetatile 11, 45, 181, TRUE
	setmetatile 12, 45, 184, TRUE
	setmetatile 13, 45, 285, TRUE
	setmetatile 14, 45, 187, TRUE
	setmetatile 9, 46, 432, TRUE
	setmetatile 10, 46, 433, FALSE
	setmetatile 11, 46, 434, FALSE
	setmetatile 12, 46, 435, FALSE
	setmetatile 13, 46, 291, FALSE
	setmetatile 14, 46, 274, TRUE
	setmetatile 9, 47, 404, FALSE
	setmetatile 10, 47, 160, FALSE
	setmetatile 11, 47, 430, FALSE
	setmetatile 12, 47, 431, FALSE
	setmetatile 13, 47, 168, FALSE
	setmetatile 14, 47, 404, FALSE
	return

Smeltkroes_Gym_Half1_0:
	setmetatile 15, 33, 267, TRUE
	setmetatile 9, 42, 244, FALSE
	setmetatile 10, 42, 216, FALSE
	setmetatile 11, 42, 480, TRUE
	setmetatile 12, 42, 481, TRUE
	setmetatile 13, 42, 215, FALSE
	setmetatile 14, 42, 247, FALSE
	setmetatile 9, 43, 300, FALSE
	setmetatile 10, 43, 210, FALSE
	setmetatile 11, 43, 482, TRUE
	setmetatile 12, 43, 483, TRUE
	setmetatile 13, 43, 300, FALSE
	setmetatile 14, 43, 210, FALSE
	setmetatile 9, 44, 220, TRUE
	setmetatile 10, 44, 484, FALSE
	setmetatile 11, 44, 222, TRUE
	setmetatile 12, 44, 223, TRUE
	setmetatile 13, 44, 485, FALSE
	setmetatile 14, 44, 225, TRUE
	setmetatile 8, 45, 228, TRUE
	setmetatile 9, 45, 229, TRUE
	setmetatile 10, 45, 486, FALSE
	setmetatile 11, 45, 231, TRUE
	setmetatile 12, 45, 232, TRUE
	setmetatile 13, 45, 487, FALSE
	setmetatile 14, 45, 234, TRUE
	setmetatile 9, 46, 315, TRUE
	setmetatile 10, 46, 488, FALSE
	setmetatile 11, 46, 489, TRUE
	setmetatile 12, 46, 490, TRUE
	setmetatile 13, 46, 491, FALSE
	setmetatile 14, 46, 320, TRUE
	setmetatile 9, 47, 209, FALSE
	setmetatile 10, 47, 210, FALSE
	setmetatile 11, 47, 482, TRUE
	setmetatile 12, 47, 483, TRUE
	setmetatile 13, 47, 300, FALSE
	setmetatile 14, 47, 214, FALSE
	return

Smeltkroes_Gym_Vol1_0:
	setmetatile 11, 42, 298, TRUE
	setmetatile 12, 42, 299, TRUE
	setmetatile 10, 43, 301, FALSE
	setmetatile 11, 43, 302, TRUE
	setmetatile 12, 43, 303, TRUE
	setmetatile 13, 43, 304, FALSE
	setmetatile 10, 44, 307, FALSE
	setmetatile 13, 44, 308, FALSE
	setmetatile 10, 45, 311, FALSE
	setmetatile 13, 45, 312, FALSE
	setmetatile 10, 46, 316, FALSE
	setmetatile 11, 46, 317, TRUE
	setmetatile 12, 46, 318, TRUE
	setmetatile 13, 46, 319, FALSE
	setmetatile 11, 47, 302, TRUE
	setmetatile 12, 47, 303, TRUE
	return

Smeltkroes_Gym_Dicht1_1:
	setmetatile 3, 33, 127, TRUE
	setmetatile 9, 36, 205, FALSE
	setmetatile 10, 36, 151, FALSE
	setmetatile 11, 36, 278, FALSE
	setmetatile 12, 36, 278, FALSE
	setmetatile 13, 36, 151, FALSE
	setmetatile 14, 36, 205, FALSE
	setmetatile 9, 37, 168, FALSE
	setmetatile 10, 37, 160, FALSE
	setmetatile 11, 37, 279, TRUE
	setmetatile 12, 37, 280, TRUE
	setmetatile 13, 37, 281, FALSE
	setmetatile 14, 37, 160, FALSE
	setmetatile 9, 38, 173, TRUE
	setmetatile 10, 38, 176, TRUE
	setmetatile 11, 38, 173, TRUE
	setmetatile 12, 38, 176, TRUE
	setmetatile 13, 38, 283, TRUE
	setmetatile 14, 38, 176, TRUE
	setmetatile 2, 39, 192, TRUE
	setmetatile 8, 39, 192, TRUE
	setmetatile 9, 39, 181, TRUE
	setmetatile 10, 39, 184, TRUE
	setmetatile 11, 39, 286, TRUE
	setmetatile 12, 39, 287, TRUE
	setmetatile 13, 39, 285, TRUE
	setmetatile 14, 39, 184, TRUE
	setmetatile 9, 40, 271, FALSE
	setmetatile 10, 40, 269, FALSE
	setmetatile 11, 40, 292, TRUE
	setmetatile 12, 40, 293, TRUE
	setmetatile 13, 40, 294, FALSE
	setmetatile 14, 40, 269, FALSE
	setmetatile 9, 41, 165, FALSE
	setmetatile 10, 41, 160, FALSE
	setmetatile 11, 41, 295, TRUE
	setmetatile 12, 41, 296, TRUE
	setmetatile 13, 41, 297, FALSE
	setmetatile 14, 41, 165, FALSE
	setmetatile 9, 45, 452, TRUE
	return

Smeltkroes_Gym_Half1_1:
	setmetatile 3, 33, 380, TRUE
	setmetatile 9, 36, 401, FALSE
	setmetatile 10, 36, 216, FALSE
	setmetatile 11, 36, 413, FALSE
	setmetatile 12, 36, 414, FALSE
	setmetatile 13, 36, 215, FALSE
	setmetatile 14, 36, 403, FALSE
	setmetatile 9, 37, 300, FALSE
	setmetatile 10, 37, 210, FALSE
	setmetatile 11, 37, 415, TRUE
	setmetatile 12, 37, 416, TRUE
	setmetatile 13, 37, 502, FALSE
	setmetatile 14, 37, 210, FALSE
	setmetatile 9, 38, 224, TRUE
	setmetatile 10, 38, 221, TRUE
	setmetatile 11, 38, 222, TRUE
	setmetatile 12, 38, 223, TRUE
	setmetatile 13, 38, 485, FALSE
	setmetatile 14, 38, 221, TRUE
	setmetatile 2, 39, 405, TRUE
	setmetatile 8, 39, 405, TRUE
	setmetatile 9, 39, 233, TRUE
	setmetatile 10, 39, 230, TRUE
	setmetatile 11, 39, 418, TRUE
	setmetatile 12, 39, 419, TRUE
	setmetatile 13, 39, 487, FALSE
	setmetatile 14, 39, 230, TRUE
	setmetatile 9, 40, 420, FALSE
	setmetatile 10, 40, 421, FALSE
	setmetatile 11, 40, 422, TRUE
	setmetatile 12, 40, 423, TRUE
	setmetatile 13, 40, 503, FALSE
	setmetatile 14, 40, 421, FALSE
	setmetatile 9, 41, 382, FALSE
	setmetatile 10, 41, 210, FALSE
	setmetatile 11, 41, 425, TRUE
	setmetatile 12, 41, 426, TRUE
	setmetatile 13, 41, 427, FALSE
	setmetatile 14, 41, 385, FALSE
	setmetatile 9, 45, 407, TRUE
	return

Smeltkroes_Gym_Vol1_1:
	setmetatile 13, 37, 417, FALSE
	setmetatile 13, 38, 308, FALSE
	setmetatile 13, 39, 312, FALSE
	setmetatile 13, 40, 424, FALSE
	return

Smeltkroes_Gym_Laad1_1:
	setmetatile 3, 33, 380, TRUE
	setmetatile 15, 33, 412, TRUE
	setmetatile 9, 36, 401, FALSE
	setmetatile 10, 36, 216, FALSE
	setmetatile 11, 36, 413, FALSE
	setmetatile 12, 36, 414, FALSE
	setmetatile 13, 36, 215, FALSE
	setmetatile 14, 36, 403, FALSE
	setmetatile 9, 37, 300, FALSE
	setmetatile 10, 37, 210, FALSE
	setmetatile 11, 37, 415, TRUE
	setmetatile 12, 37, 416, TRUE
	setmetatile 13, 37, 417, FALSE
	setmetatile 14, 37, 210, FALSE
	setmetatile 9, 38, 224, TRUE
	setmetatile 10, 38, 221, TRUE
	setmetatile 11, 38, 222, TRUE
	setmetatile 12, 38, 223, TRUE
	setmetatile 13, 38, 308, FALSE
	setmetatile 14, 38, 221, TRUE
	setmetatile 2, 39, 405, TRUE
	setmetatile 8, 39, 405, TRUE
	setmetatile 9, 39, 233, TRUE
	setmetatile 10, 39, 230, TRUE
	setmetatile 11, 39, 418, TRUE
	setmetatile 12, 39, 419, TRUE
	setmetatile 13, 39, 312, FALSE
	setmetatile 14, 39, 230, TRUE
	setmetatile 9, 40, 420, FALSE
	setmetatile 10, 40, 421, FALSE
	setmetatile 11, 40, 422, TRUE
	setmetatile 12, 40, 423, TRUE
	setmetatile 13, 40, 424, FALSE
	setmetatile 14, 40, 421, FALSE
	setmetatile 9, 41, 382, FALSE
	setmetatile 10, 41, 210, FALSE
	setmetatile 11, 41, 425, TRUE
	setmetatile 12, 41, 426, TRUE
	setmetatile 13, 41, 427, FALSE
	setmetatile 14, 41, 385, FALSE
	setmetatile 9, 42, 411, FALSE
	setmetatile 10, 42, 151, FALSE
	setmetatile 11, 42, 428, FALSE
	setmetatile 12, 42, 429, FALSE
	setmetatile 13, 42, 151, FALSE
	setmetatile 14, 42, 411, FALSE
	setmetatile 9, 43, 168, FALSE
	setmetatile 10, 43, 160, FALSE
	setmetatile 11, 43, 430, FALSE
	setmetatile 12, 43, 431, FALSE
	setmetatile 13, 43, 168, FALSE
	setmetatile 14, 43, 160, FALSE
	setmetatile 9, 44, 175, TRUE
	setmetatile 10, 44, 179, TRUE
	setmetatile 11, 44, 173, TRUE
	setmetatile 12, 44, 176, TRUE
	setmetatile 13, 44, 283, TRUE
	setmetatile 14, 44, 174, TRUE
	setmetatile 8, 45, 406, TRUE
	setmetatile 9, 45, 407, TRUE
	setmetatile 10, 45, 188, TRUE
	setmetatile 11, 45, 181, TRUE
	setmetatile 12, 45, 184, TRUE
	setmetatile 13, 45, 285, TRUE
	setmetatile 14, 45, 187, TRUE
	setmetatile 9, 46, 432, TRUE
	setmetatile 10, 46, 433, FALSE
	setmetatile 11, 46, 434, FALSE
	setmetatile 12, 46, 435, FALSE
	setmetatile 13, 46, 291, FALSE
	setmetatile 14, 46, 274, TRUE
	setmetatile 9, 47, 404, FALSE
	setmetatile 10, 47, 160, FALSE
	setmetatile 11, 47, 430, FALSE
	setmetatile 12, 47, 431, FALSE
	setmetatile 13, 47, 168, FALSE
	setmetatile 14, 47, 404, FALSE
	return

Smeltkroes_Gym_Dicht1_2:
	setmetatile 9, 33, 133, TRUE
	setmetatile 3, 36, 243, FALSE
	setmetatile 4, 36, 151, FALSE
	setmetatile 5, 36, 169, TRUE
	setmetatile 6, 36, 170, TRUE
	setmetatile 7, 36, 151, FALSE
	setmetatile 8, 36, 243, FALSE
	setmetatile 3, 37, 168, FALSE
	setmetatile 4, 37, 160, FALSE
	setmetatile 5, 37, 169, TRUE
	setmetatile 6, 37, 170, TRUE
	setmetatile 7, 37, 168, FALSE
	setmetatile 8, 37, 160, FALSE
	setmetatile 3, 38, 175, TRUE
	setmetatile 4, 38, 282, TRUE
	setmetatile 5, 38, 177, TRUE
	setmetatile 6, 38, 178, TRUE
	setmetatile 7, 38, 283, TRUE
	setmetatile 8, 38, 174, TRUE
	setmetatile 3, 39, 227, TRUE
	setmetatile 4, 39, 284, TRUE
	setmetatile 5, 39, 185, TRUE
	setmetatile 6, 39, 186, TRUE
	setmetatile 7, 39, 285, TRUE
	setmetatile 8, 39, 192, TRUE
	setmetatile 3, 40, 289, TRUE
	setmetatile 4, 40, 290, FALSE
	setmetatile 5, 40, 196, TRUE
	setmetatile 6, 40, 197, TRUE
	setmetatile 7, 40, 291, FALSE
	setmetatile 8, 40, 270, TRUE
	setmetatile 3, 41, 208, FALSE
	setmetatile 4, 41, 160, FALSE
	setmetatile 5, 41, 203, TRUE
	setmetatile 6, 41, 204, TRUE
	setmetatile 7, 41, 168, FALSE
	setmetatile 8, 41, 208, FALSE
	setmetatile 14, 45, 187, TRUE
	return

Smeltkroes_Gym_Half1_2:
	setmetatile 9, 33, 447, TRUE
	setmetatile 3, 36, 457, FALSE
	setmetatile 4, 36, 216, FALSE
	setmetatile 5, 36, 346, TRUE
	setmetatile 6, 36, 347, TRUE
	setmetatile 7, 36, 215, FALSE
	setmetatile 8, 36, 458, FALSE
	setmetatile 3, 37, 300, FALSE
	setmetatile 4, 37, 210, FALSE
	setmetatile 5, 37, 346, TRUE
	setmetatile 6, 37, 347, TRUE
	setmetatile 7, 37, 300, FALSE
	setmetatile 8, 37, 210, FALSE
	setmetatile 3, 38, 220, TRUE
	setmetatile 4, 38, 505, FALSE
	setmetatile 5, 38, 349, TRUE
	setmetatile 6, 38, 350, TRUE
	setmetatile 7, 38, 485, FALSE
	setmetatile 8, 38, 225, TRUE
	setmetatile 3, 39, 451, TRUE
	setmetatile 4, 39, 500, TRUE
	setmetatile 5, 39, 354, TRUE
	setmetatile 6, 39, 355, TRUE
	setmetatile 7, 39, 487, FALSE
	setmetatile 8, 39, 462, TRUE
	setmetatile 3, 40, 463, TRUE
	setmetatile 4, 40, 464, TRUE
	setmetatile 5, 40, 492, FALSE
	setmetatile 6, 40, 493, FALSE
	setmetatile 7, 40, 491, FALSE
	setmetatile 8, 40, 465, TRUE
	setmetatile 3, 41, 449, FALSE
	setmetatile 4, 41, 210, FALSE
	setmetatile 5, 41, 495, FALSE
	setmetatile 6, 41, 496, FALSE
	setmetatile 7, 41, 300, FALSE
	setmetatile 8, 41, 450, FALSE
	setmetatile 14, 45, 448, TRUE
	return

Smeltkroes_Gym_Vol1_2:
	setmetatile 4, 37, 459, FALSE
	setmetatile 7, 37, 304, FALSE
	setmetatile 4, 38, 460, FALSE
	setmetatile 7, 38, 308, FALSE
	setmetatile 4, 39, 461, TRUE
	setmetatile 7, 39, 312, FALSE
	setmetatile 5, 40, 361, FALSE
	setmetatile 6, 40, 362, FALSE
	setmetatile 7, 40, 319, FALSE
	setmetatile 5, 41, 369, FALSE
	setmetatile 6, 41, 370, FALSE
	return

Smeltkroes_Gym_Laad1_2:
	setmetatile 9, 33, 447, TRUE
	setmetatile 15, 33, 412, TRUE
	setmetatile 3, 36, 457, FALSE
	setmetatile 4, 36, 216, FALSE
	setmetatile 5, 36, 346, TRUE
	setmetatile 6, 36, 347, TRUE
	setmetatile 7, 36, 215, FALSE
	setmetatile 8, 36, 458, FALSE
	setmetatile 3, 37, 300, FALSE
	setmetatile 4, 37, 459, FALSE
	setmetatile 5, 37, 346, TRUE
	setmetatile 6, 37, 347, TRUE
	setmetatile 7, 37, 304, FALSE
	setmetatile 8, 37, 210, FALSE
	setmetatile 3, 38, 220, TRUE
	setmetatile 4, 38, 460, FALSE
	setmetatile 5, 38, 349, TRUE
	setmetatile 6, 38, 350, TRUE
	setmetatile 7, 38, 308, FALSE
	setmetatile 8, 38, 225, TRUE
	setmetatile 3, 39, 451, TRUE
	setmetatile 4, 39, 461, TRUE
	setmetatile 5, 39, 354, TRUE
	setmetatile 6, 39, 355, TRUE
	setmetatile 7, 39, 312, FALSE
	setmetatile 8, 39, 462, TRUE
	setmetatile 3, 40, 463, TRUE
	setmetatile 4, 40, 464, TRUE
	setmetatile 5, 40, 361, FALSE
	setmetatile 6, 40, 362, FALSE
	setmetatile 7, 40, 319, FALSE
	setmetatile 8, 40, 465, TRUE
	setmetatile 3, 41, 449, FALSE
	setmetatile 4, 41, 210, FALSE
	setmetatile 5, 41, 369, FALSE
	setmetatile 6, 41, 370, FALSE
	setmetatile 7, 41, 300, FALSE
	setmetatile 8, 41, 450, FALSE
	setmetatile 9, 42, 411, FALSE
	setmetatile 10, 42, 151, FALSE
	setmetatile 11, 42, 428, FALSE
	setmetatile 12, 42, 429, FALSE
	setmetatile 13, 42, 151, FALSE
	setmetatile 14, 42, 411, FALSE
	setmetatile 9, 43, 168, FALSE
	setmetatile 10, 43, 160, FALSE
	setmetatile 11, 43, 430, FALSE
	setmetatile 12, 43, 431, FALSE
	setmetatile 13, 43, 168, FALSE
	setmetatile 14, 43, 160, FALSE
	setmetatile 9, 44, 175, TRUE
	setmetatile 10, 44, 179, TRUE
	setmetatile 11, 44, 173, TRUE
	setmetatile 12, 44, 176, TRUE
	setmetatile 13, 44, 283, TRUE
	setmetatile 14, 44, 174, TRUE
	setmetatile 8, 45, 406, TRUE
	setmetatile 9, 45, 452, TRUE
	setmetatile 10, 45, 188, TRUE
	setmetatile 11, 45, 181, TRUE
	setmetatile 12, 45, 184, TRUE
	setmetatile 13, 45, 285, TRUE
	setmetatile 14, 45, 448, TRUE
	setmetatile 9, 46, 432, TRUE
	setmetatile 10, 46, 433, FALSE
	setmetatile 11, 46, 434, FALSE
	setmetatile 12, 46, 435, FALSE
	setmetatile 13, 46, 291, FALSE
	setmetatile 14, 46, 274, TRUE
	setmetatile 9, 47, 404, FALSE
	setmetatile 10, 47, 160, FALSE
	setmetatile 11, 47, 430, FALSE
	setmetatile 12, 47, 431, FALSE
	setmetatile 13, 47, 168, FALSE
	setmetatile 14, 47, 404, FALSE
	return

Smeltkroes_Gym_Dicht2_0:
	setmetatile 8, 14, 381, TRUE
	setmetatile 3, 20, 389, TRUE
	setmetatile 9, 20, 389, TRUE
	setmetatile 9, 23, 404, FALSE
	setmetatile 10, 23, 160, FALSE
	setmetatile 11, 23, 206, TRUE
	setmetatile 12, 23, 207, TRUE
	setmetatile 13, 23, 159, FALSE
	setmetatile 14, 23, 404, FALSE
	setmetatile 9, 24, 151, FALSE
	setmetatile 10, 24, 151, FALSE
	setmetatile 11, 24, 156, TRUE
	setmetatile 12, 24, 157, TRUE
	setmetatile 13, 24, 158, FALSE
	setmetatile 14, 24, 151, FALSE
	setmetatile 9, 25, 175, TRUE
	setmetatile 10, 25, 176, TRUE
	setmetatile 11, 25, 173, TRUE
	setmetatile 12, 25, 176, TRUE
	setmetatile 13, 25, 173, TRUE
	setmetatile 14, 25, 174, TRUE
	setmetatile 8, 26, 406, TRUE
	setmetatile 9, 26, 452, TRUE
	setmetatile 10, 26, 184, TRUE
	setmetatile 11, 26, 181, TRUE
	setmetatile 12, 26, 184, TRUE
	setmetatile 13, 26, 181, TRUE
	setmetatile 14, 26, 187, TRUE
	setmetatile 15, 26, 389, TRUE
	setmetatile 9, 27, 408, TRUE
	setmetatile 10, 27, 140, FALSE
	setmetatile 11, 27, 409, FALSE
	setmetatile 12, 27, 410, FALSE
	setmetatile 13, 27, 143, FALSE
	setmetatile 14, 27, 198, TRUE
	setmetatile 9, 28, 411, FALSE
	setmetatile 10, 28, 151, FALSE
	setmetatile 11, 28, 171, FALSE
	setmetatile 12, 28, 172, FALSE
	setmetatile 13, 28, 151, FALSE
	setmetatile 14, 28, 411, FALSE
	return

Smeltkroes_Gym_Half2_0:
	setmetatile 8, 14, 132, TRUE
	setmetatile 3, 20, 183, TRUE
	setmetatile 9, 20, 183, TRUE
	setmetatile 9, 23, 209, FALSE
	setmetatile 10, 23, 210, FALSE
	setmetatile 11, 23, 211, TRUE
	setmetatile 12, 23, 212, TRUE
	setmetatile 13, 23, 213, FALSE
	setmetatile 14, 23, 214, FALSE
	setmetatile 9, 24, 215, FALSE
	setmetatile 10, 24, 216, FALSE
	setmetatile 11, 24, 217, TRUE
	setmetatile 12, 24, 218, TRUE
	setmetatile 13, 24, 219, FALSE
	setmetatile 14, 24, 216, FALSE
	setmetatile 9, 25, 220, TRUE
	setmetatile 10, 25, 221, TRUE
	setmetatile 11, 25, 222, TRUE
	setmetatile 12, 25, 223, TRUE
	setmetatile 13, 25, 224, TRUE
	setmetatile 14, 25, 225, TRUE
	setmetatile 8, 26, 228, TRUE
	setmetatile 9, 26, 229, TRUE
	setmetatile 10, 26, 230, TRUE
	setmetatile 11, 26, 231, TRUE
	setmetatile 12, 26, 232, TRUE
	setmetatile 13, 26, 233, TRUE
	setmetatile 14, 26, 234, TRUE
	setmetatile 15, 26, 183, TRUE
	setmetatile 9, 27, 237, TRUE
	setmetatile 10, 27, 238, FALSE
	setmetatile 11, 27, 476, TRUE
	setmetatile 12, 27, 477, TRUE
	setmetatile 13, 27, 241, FALSE
	setmetatile 14, 27, 242, TRUE
	setmetatile 9, 28, 244, FALSE
	setmetatile 10, 28, 216, FALSE
	setmetatile 11, 28, 478, TRUE
	setmetatile 12, 28, 479, TRUE
	setmetatile 13, 28, 215, FALSE
	setmetatile 14, 28, 247, FALSE
	return

Smeltkroes_Gym_Vol2_0:
	setmetatile 11, 27, 239, TRUE
	setmetatile 12, 27, 240, TRUE
	setmetatile 11, 28, 245, TRUE
	setmetatile 12, 28, 246, TRUE
	return

Smeltkroes_Gym_Dicht2_1:
	setmetatile 3, 14, 127, TRUE
	setmetatile 9, 17, 165, FALSE
	setmetatile 10, 17, 160, FALSE
	setmetatile 11, 17, 166, FALSE
	setmetatile 12, 17, 167, FALSE
	setmetatile 13, 17, 168, FALSE
	setmetatile 14, 17, 165, FALSE
	setmetatile 9, 18, 151, FALSE
	setmetatile 10, 18, 151, FALSE
	setmetatile 11, 18, 171, FALSE
	setmetatile 12, 18, 172, FALSE
	setmetatile 13, 18, 151, FALSE
	setmetatile 14, 18, 151, FALSE
	setmetatile 9, 19, 175, TRUE
	setmetatile 10, 19, 179, TRUE
	setmetatile 11, 19, 173, TRUE
	setmetatile 12, 19, 176, TRUE
	setmetatile 13, 19, 180, TRUE
	setmetatile 14, 19, 174, TRUE
	setmetatile 9, 20, 389, TRUE
	setmetatile 10, 20, 188, TRUE
	setmetatile 11, 20, 189, TRUE
	setmetatile 12, 20, 190, TRUE
	setmetatile 13, 20, 191, TRUE
	setmetatile 14, 20, 192, TRUE
	setmetatile 9, 21, 195, TRUE
	setmetatile 10, 21, 199, FALSE
	setmetatile 11, 21, 146, TRUE
	setmetatile 12, 21, 147, TRUE
	setmetatile 13, 21, 200, FALSE
	setmetatile 14, 21, 139, TRUE
	setmetatile 9, 22, 205, FALSE
	setmetatile 10, 22, 151, FALSE
	setmetatile 11, 22, 206, TRUE
	setmetatile 12, 22, 207, TRUE
	setmetatile 13, 22, 150, FALSE
	setmetatile 14, 22, 205, FALSE
	setmetatile 2, 26, 192, TRUE
	setmetatile 9, 26, 452, TRUE
	return

Smeltkroes_Gym_Half2_1:
	setmetatile 3, 14, 380, TRUE
	setmetatile 9, 17, 382, FALSE
	setmetatile 10, 17, 210, FALSE
	setmetatile 11, 17, 497, TRUE
	setmetatile 12, 17, 498, TRUE
	setmetatile 13, 17, 300, FALSE
	setmetatile 14, 17, 385, FALSE
	setmetatile 9, 18, 215, FALSE
	setmetatile 10, 18, 216, FALSE
	setmetatile 11, 18, 478, TRUE
	setmetatile 12, 18, 479, TRUE
	setmetatile 13, 18, 215, FALSE
	setmetatile 14, 18, 216, FALSE
	setmetatile 9, 19, 220, TRUE
	setmetatile 10, 19, 484, FALSE
	setmetatile 11, 19, 222, TRUE
	setmetatile 12, 19, 223, TRUE
	setmetatile 13, 19, 499, FALSE
	setmetatile 14, 19, 225, TRUE
	setmetatile 9, 20, 390, TRUE
	setmetatile 10, 20, 486, FALSE
	setmetatile 11, 20, 391, TRUE
	setmetatile 12, 20, 392, TRUE
	setmetatile 13, 20, 500, TRUE
	setmetatile 14, 20, 394, TRUE
	setmetatile 9, 21, 395, TRUE
	setmetatile 10, 21, 501, FALSE
	setmetatile 11, 21, 397, TRUE
	setmetatile 12, 21, 398, TRUE
	setmetatile 13, 21, 399, TRUE
	setmetatile 14, 21, 400, TRUE
	setmetatile 9, 22, 401, FALSE
	setmetatile 10, 22, 216, FALSE
	setmetatile 11, 22, 211, TRUE
	setmetatile 12, 22, 212, TRUE
	setmetatile 13, 22, 402, FALSE
	setmetatile 14, 22, 403, FALSE
	setmetatile 2, 26, 405, TRUE
	setmetatile 9, 26, 407, TRUE
	return

Smeltkroes_Gym_Vol2_1:
	setmetatile 11, 17, 383, TRUE
	setmetatile 12, 17, 384, TRUE
	setmetatile 10, 18, 386, FALSE
	setmetatile 11, 18, 245, TRUE
	setmetatile 12, 18, 246, TRUE
	setmetatile 13, 18, 387, FALSE
	setmetatile 10, 19, 307, FALSE
	setmetatile 13, 19, 388, FALSE
	setmetatile 10, 20, 311, FALSE
	setmetatile 13, 20, 393, TRUE
	setmetatile 10, 21, 396, FALSE
	return

Smeltkroes_Gym_Laad2_1:
	setmetatile 3, 14, 380, TRUE
	setmetatile 8, 14, 381, TRUE
	setmetatile 9, 17, 382, FALSE
	setmetatile 10, 17, 210, FALSE
	setmetatile 11, 17, 383, TRUE
	setmetatile 12, 17, 384, TRUE
	setmetatile 13, 17, 300, FALSE
	setmetatile 14, 17, 385, FALSE
	setmetatile 9, 18, 215, FALSE
	setmetatile 10, 18, 386, FALSE
	setmetatile 11, 18, 245, TRUE
	setmetatile 12, 18, 246, TRUE
	setmetatile 13, 18, 387, FALSE
	setmetatile 14, 18, 216, FALSE
	setmetatile 9, 19, 220, TRUE
	setmetatile 10, 19, 307, FALSE
	setmetatile 11, 19, 222, TRUE
	setmetatile 12, 19, 223, TRUE
	setmetatile 13, 19, 388, FALSE
	setmetatile 14, 19, 225, TRUE
	setmetatile 3, 20, 389, TRUE
	setmetatile 9, 20, 390, TRUE
	setmetatile 10, 20, 311, FALSE
	setmetatile 11, 20, 391, TRUE
	setmetatile 12, 20, 392, TRUE
	setmetatile 13, 20, 393, TRUE
	setmetatile 14, 20, 394, TRUE
	setmetatile 9, 21, 395, TRUE
	setmetatile 10, 21, 396, FALSE
	setmetatile 11, 21, 397, TRUE
	setmetatile 12, 21, 398, TRUE
	setmetatile 13, 21, 399, TRUE
	setmetatile 14, 21, 400, TRUE
	setmetatile 9, 22, 401, FALSE
	setmetatile 10, 22, 216, FALSE
	setmetatile 11, 22, 211, TRUE
	setmetatile 12, 22, 212, TRUE
	setmetatile 13, 22, 402, FALSE
	setmetatile 14, 22, 403, FALSE
	setmetatile 9, 23, 404, FALSE
	setmetatile 10, 23, 160, FALSE
	setmetatile 11, 23, 206, TRUE
	setmetatile 12, 23, 207, TRUE
	setmetatile 13, 23, 159, FALSE
	setmetatile 14, 23, 404, FALSE
	setmetatile 9, 24, 151, FALSE
	setmetatile 10, 24, 151, FALSE
	setmetatile 11, 24, 156, TRUE
	setmetatile 12, 24, 157, TRUE
	setmetatile 13, 24, 158, FALSE
	setmetatile 14, 24, 151, FALSE
	setmetatile 9, 25, 175, TRUE
	setmetatile 10, 25, 176, TRUE
	setmetatile 11, 25, 173, TRUE
	setmetatile 12, 25, 176, TRUE
	setmetatile 13, 25, 173, TRUE
	setmetatile 14, 25, 174, TRUE
	setmetatile 2, 26, 405, TRUE
	setmetatile 8, 26, 406, TRUE
	setmetatile 9, 26, 407, TRUE
	setmetatile 10, 26, 184, TRUE
	setmetatile 11, 26, 181, TRUE
	setmetatile 12, 26, 184, TRUE
	setmetatile 13, 26, 181, TRUE
	setmetatile 14, 26, 187, TRUE
	setmetatile 15, 26, 389, TRUE
	setmetatile 9, 27, 408, TRUE
	setmetatile 10, 27, 140, FALSE
	setmetatile 11, 27, 409, FALSE
	setmetatile 12, 27, 410, FALSE
	setmetatile 13, 27, 143, FALSE
	setmetatile 14, 27, 198, TRUE
	setmetatile 9, 28, 411, FALSE
	setmetatile 10, 28, 151, FALSE
	setmetatile 11, 28, 171, FALSE
	setmetatile 12, 28, 172, FALSE
	setmetatile 13, 28, 151, FALSE
	setmetatile 14, 28, 411, FALSE
	return

Smeltkroes_Gym_Dicht2_2:
	setmetatile 9, 14, 133, TRUE
	setmetatile 8, 20, 187, TRUE
	setmetatile 3, 23, 208, FALSE
	setmetatile 4, 23, 160, FALSE
	setmetatile 5, 23, 169, TRUE
	setmetatile 6, 23, 170, TRUE
	setmetatile 7, 23, 168, FALSE
	setmetatile 8, 23, 208, FALSE
	setmetatile 3, 24, 151, FALSE
	setmetatile 4, 24, 151, FALSE
	setmetatile 5, 24, 169, TRUE
	setmetatile 6, 24, 170, TRUE
	setmetatile 7, 24, 151, FALSE
	setmetatile 8, 24, 151, FALSE
	setmetatile 3, 25, 175, TRUE
	setmetatile 4, 25, 179, TRUE
	setmetatile 5, 25, 177, TRUE
	setmetatile 6, 25, 178, TRUE
	setmetatile 7, 25, 180, TRUE
	setmetatile 8, 25, 174, TRUE
	setmetatile 3, 26, 227, TRUE
	setmetatile 4, 26, 188, TRUE
	setmetatile 5, 26, 185, TRUE
	setmetatile 6, 26, 186, TRUE
	setmetatile 7, 26, 191, TRUE
	setmetatile 8, 26, 406, TRUE
	setmetatile 14, 26, 187, TRUE
	setmetatile 3, 27, 145, TRUE
	setmetatile 4, 27, 199, FALSE
	setmetatile 5, 27, 235, TRUE
	setmetatile 6, 27, 197, TRUE
	setmetatile 7, 27, 236, FALSE
	setmetatile 8, 27, 144, TRUE
	setmetatile 3, 28, 243, FALSE
	setmetatile 4, 28, 151, FALSE
	setmetatile 5, 28, 169, TRUE
	setmetatile 6, 28, 170, TRUE
	setmetatile 7, 28, 151, FALSE
	setmetatile 8, 28, 243, FALSE
	return

Smeltkroes_Gym_Half2_2:
	setmetatile 9, 14, 447, TRUE
	setmetatile 8, 20, 448, TRUE
	setmetatile 3, 23, 449, FALSE
	setmetatile 4, 23, 210, FALSE
	setmetatile 5, 23, 346, TRUE
	setmetatile 6, 23, 347, TRUE
	setmetatile 7, 23, 300, FALSE
	setmetatile 8, 23, 450, FALSE
	setmetatile 3, 24, 215, FALSE
	setmetatile 4, 24, 216, FALSE
	setmetatile 5, 24, 346, TRUE
	setmetatile 6, 24, 347, TRUE
	setmetatile 7, 24, 215, FALSE
	setmetatile 8, 24, 216, FALSE
	setmetatile 3, 25, 220, TRUE
	setmetatile 4, 25, 484, FALSE
	setmetatile 5, 25, 349, TRUE
	setmetatile 6, 25, 350, TRUE
	setmetatile 7, 25, 499, FALSE
	setmetatile 8, 25, 225, TRUE
	setmetatile 3, 26, 451, TRUE
	setmetatile 4, 26, 486, FALSE
	setmetatile 5, 26, 354, TRUE
	setmetatile 6, 26, 355, TRUE
	setmetatile 7, 26, 500, TRUE
	setmetatile 8, 26, 439, TRUE
	setmetatile 14, 26, 448, TRUE
	setmetatile 3, 27, 453, TRUE
	setmetatile 4, 27, 501, FALSE
	setmetatile 5, 27, 454, TRUE
	setmetatile 6, 27, 455, TRUE
	setmetatile 7, 27, 456, TRUE
	setmetatile 8, 27, 443, TRUE
	setmetatile 3, 28, 457, FALSE
	setmetatile 4, 28, 216, FALSE
	setmetatile 5, 28, 346, TRUE
	setmetatile 6, 28, 347, TRUE
	setmetatile 7, 28, 215, FALSE
	setmetatile 8, 28, 458, FALSE
	return

Smeltkroes_Gym_Vol2_2:
	setmetatile 4, 24, 386, FALSE
	setmetatile 7, 24, 387, FALSE
	setmetatile 4, 25, 307, FALSE
	setmetatile 7, 25, 388, FALSE
	setmetatile 4, 26, 311, FALSE
	setmetatile 7, 26, 393, TRUE
	setmetatile 4, 27, 396, FALSE
	return

Smeltkroes_Gym_Laad2_2:
	setmetatile 8, 14, 381, TRUE
	setmetatile 9, 14, 447, TRUE
	setmetatile 3, 20, 389, TRUE
	setmetatile 8, 20, 448, TRUE
	setmetatile 9, 20, 389, TRUE
	setmetatile 3, 23, 449, FALSE
	setmetatile 4, 23, 210, FALSE
	setmetatile 5, 23, 346, TRUE
	setmetatile 6, 23, 347, TRUE
	setmetatile 7, 23, 300, FALSE
	setmetatile 8, 23, 450, FALSE
	setmetatile 9, 23, 404, FALSE
	setmetatile 10, 23, 160, FALSE
	setmetatile 11, 23, 206, TRUE
	setmetatile 12, 23, 207, TRUE
	setmetatile 13, 23, 159, FALSE
	setmetatile 14, 23, 404, FALSE
	setmetatile 3, 24, 215, FALSE
	setmetatile 4, 24, 386, FALSE
	setmetatile 5, 24, 346, TRUE
	setmetatile 6, 24, 347, TRUE
	setmetatile 7, 24, 387, FALSE
	setmetatile 8, 24, 216, FALSE
	setmetatile 9, 24, 151, FALSE
	setmetatile 10, 24, 151, FALSE
	setmetatile 11, 24, 156, TRUE
	setmetatile 12, 24, 157, TRUE
	setmetatile 13, 24, 158, FALSE
	setmetatile 14, 24, 151, FALSE
	setmetatile 3, 25, 220, TRUE
	setmetatile 4, 25, 307, FALSE
	setmetatile 5, 25, 349, TRUE
	setmetatile 6, 25, 350, TRUE
	setmetatile 7, 25, 388, FALSE
	setmetatile 8, 25, 225, TRUE
	setmetatile 9, 25, 175, TRUE
	setmetatile 10, 25, 176, TRUE
	setmetatile 11, 25, 173, TRUE
	setmetatile 12, 25, 176, TRUE
	setmetatile 13, 25, 173, TRUE
	setmetatile 14, 25, 174, TRUE
	setmetatile 3, 26, 451, TRUE
	setmetatile 4, 26, 311, FALSE
	setmetatile 5, 26, 354, TRUE
	setmetatile 6, 26, 355, TRUE
	setmetatile 7, 26, 393, TRUE
	setmetatile 8, 26, 439, TRUE
	setmetatile 9, 26, 452, TRUE
	setmetatile 10, 26, 184, TRUE
	setmetatile 11, 26, 181, TRUE
	setmetatile 12, 26, 184, TRUE
	setmetatile 13, 26, 181, TRUE
	setmetatile 14, 26, 448, TRUE
	setmetatile 15, 26, 389, TRUE
	setmetatile 3, 27, 453, TRUE
	setmetatile 4, 27, 396, FALSE
	setmetatile 5, 27, 454, TRUE
	setmetatile 6, 27, 455, TRUE
	setmetatile 7, 27, 456, TRUE
	setmetatile 8, 27, 443, TRUE
	setmetatile 9, 27, 408, TRUE
	setmetatile 10, 27, 140, FALSE
	setmetatile 11, 27, 409, FALSE
	setmetatile 12, 27, 410, FALSE
	setmetatile 13, 27, 143, FALSE
	setmetatile 14, 27, 198, TRUE
	setmetatile 3, 28, 457, FALSE
	setmetatile 4, 28, 216, FALSE
	setmetatile 5, 28, 346, TRUE
	setmetatile 6, 28, 347, TRUE
	setmetatile 7, 28, 215, FALSE
	setmetatile 8, 28, 458, FALSE
	setmetatile 9, 28, 411, FALSE
	setmetatile 10, 28, 151, FALSE
	setmetatile 11, 28, 171, FALSE
	setmetatile 12, 28, 172, FALSE
	setmetatile 13, 28, 151, FALSE
	setmetatile 14, 28, 411, FALSE
	return

Smeltkroes_Gym_Dicht2_3:
	setmetatile 15, 14, 136, TRUE
	setmetatile 3, 17, 161, FALSE
	setmetatile 4, 17, 162, FALSE
	setmetatile 5, 17, 163, FALSE
	setmetatile 6, 17, 163, FALSE
	setmetatile 7, 17, 164, FALSE
	setmetatile 8, 17, 161, FALSE
	setmetatile 3, 18, 151, FALSE
	setmetatile 4, 18, 151, FALSE
	setmetatile 5, 18, 169, TRUE
	setmetatile 6, 18, 170, TRUE
	setmetatile 7, 18, 151, FALSE
	setmetatile 8, 18, 151, FALSE
	setmetatile 3, 19, 175, TRUE
	setmetatile 4, 19, 176, TRUE
	setmetatile 5, 19, 177, TRUE
	setmetatile 6, 19, 178, TRUE
	setmetatile 7, 19, 173, TRUE
	setmetatile 8, 19, 174, TRUE
	setmetatile 2, 20, 182, TRUE
	setmetatile 3, 20, 389, TRUE
	setmetatile 4, 20, 184, TRUE
	setmetatile 5, 20, 185, TRUE
	setmetatile 6, 20, 186, TRUE
	setmetatile 7, 20, 181, TRUE
	setmetatile 8, 20, 187, TRUE
	setmetatile 15, 20, 193, TRUE
	setmetatile 3, 21, 195, TRUE
	setmetatile 4, 21, 140, FALSE
	setmetatile 5, 21, 196, TRUE
	setmetatile 6, 21, 197, TRUE
	setmetatile 7, 21, 143, FALSE
	setmetatile 8, 21, 198, TRUE
	setmetatile 3, 22, 202, FALSE
	setmetatile 4, 22, 151, FALSE
	setmetatile 5, 22, 203, TRUE
	setmetatile 6, 22, 204, TRUE
	setmetatile 7, 22, 151, FALSE
	setmetatile 8, 22, 202, FALSE
	return

Smeltkroes_Gym_Half2_3:
	setmetatile 15, 14, 466, TRUE
	setmetatile 3, 17, 467, FALSE
	setmetatile 4, 17, 468, FALSE
	setmetatile 5, 17, 469, FALSE
	setmetatile 6, 17, 469, FALSE
	setmetatile 7, 17, 470, FALSE
	setmetatile 8, 17, 471, FALSE
	setmetatile 3, 18, 215, FALSE
	setmetatile 4, 18, 216, FALSE
	setmetatile 5, 18, 346, TRUE
	setmetatile 6, 18, 347, TRUE
	setmetatile 7, 18, 215, FALSE
	setmetatile 8, 18, 216, FALSE
	setmetatile 3, 19, 220, TRUE
	setmetatile 4, 19, 221, TRUE
	setmetatile 5, 19, 349, TRUE
	setmetatile 6, 19, 350, TRUE
	setmetatile 7, 19, 224, TRUE
	setmetatile 8, 19, 225, TRUE
	setmetatile 2, 20, 472, TRUE
	setmetatile 3, 20, 390, TRUE
	setmetatile 4, 20, 230, TRUE
	setmetatile 5, 20, 354, TRUE
	setmetatile 6, 20, 355, TRUE
	setmetatile 7, 20, 233, TRUE
	setmetatile 8, 20, 234, TRUE
	setmetatile 15, 20, 473, TRUE
	setmetatile 3, 21, 395, TRUE
	setmetatile 4, 21, 238, FALSE
	setmetatile 5, 21, 492, FALSE
	setmetatile 6, 21, 493, FALSE
	setmetatile 7, 21, 241, FALSE
	setmetatile 8, 21, 242, TRUE
	setmetatile 3, 22, 474, FALSE
	setmetatile 4, 22, 216, FALSE
	setmetatile 5, 22, 495, FALSE
	setmetatile 6, 22, 496, FALSE
	setmetatile 7, 22, 215, FALSE
	setmetatile 8, 22, 475, FALSE
	return

Smeltkroes_Gym_Vol2_3:
	setmetatile 5, 21, 361, FALSE
	setmetatile 6, 21, 362, FALSE
	setmetatile 5, 22, 369, FALSE
	setmetatile 6, 22, 370, FALSE
	return

Smeltkroes_Gym_Laad2_3:
	setmetatile 8, 14, 381, TRUE
	setmetatile 15, 14, 466, TRUE
	setmetatile 3, 17, 467, FALSE
	setmetatile 4, 17, 468, FALSE
	setmetatile 5, 17, 469, FALSE
	setmetatile 6, 17, 469, FALSE
	setmetatile 7, 17, 470, FALSE
	setmetatile 8, 17, 471, FALSE
	setmetatile 3, 18, 215, FALSE
	setmetatile 4, 18, 216, FALSE
	setmetatile 5, 18, 346, TRUE
	setmetatile 6, 18, 347, TRUE
	setmetatile 7, 18, 215, FALSE
	setmetatile 8, 18, 216, FALSE
	setmetatile 3, 19, 220, TRUE
	setmetatile 4, 19, 221, TRUE
	setmetatile 5, 19, 349, TRUE
	setmetatile 6, 19, 350, TRUE
	setmetatile 7, 19, 224, TRUE
	setmetatile 8, 19, 225, TRUE
	setmetatile 2, 20, 472, TRUE
	setmetatile 3, 20, 390, TRUE
	setmetatile 4, 20, 230, TRUE
	setmetatile 5, 20, 354, TRUE
	setmetatile 6, 20, 355, TRUE
	setmetatile 7, 20, 233, TRUE
	setmetatile 8, 20, 234, TRUE
	setmetatile 9, 20, 389, TRUE
	setmetatile 15, 20, 473, TRUE
	setmetatile 3, 21, 395, TRUE
	setmetatile 4, 21, 238, FALSE
	setmetatile 5, 21, 361, FALSE
	setmetatile 6, 21, 362, FALSE
	setmetatile 7, 21, 241, FALSE
	setmetatile 8, 21, 242, TRUE
	setmetatile 3, 22, 474, FALSE
	setmetatile 4, 22, 216, FALSE
	setmetatile 5, 22, 369, FALSE
	setmetatile 6, 22, 370, FALSE
	setmetatile 7, 22, 215, FALSE
	setmetatile 8, 22, 475, FALSE
	setmetatile 9, 23, 404, FALSE
	setmetatile 10, 23, 160, FALSE
	setmetatile 11, 23, 206, TRUE
	setmetatile 12, 23, 207, TRUE
	setmetatile 13, 23, 159, FALSE
	setmetatile 14, 23, 404, FALSE
	setmetatile 9, 24, 151, FALSE
	setmetatile 10, 24, 151, FALSE
	setmetatile 11, 24, 156, TRUE
	setmetatile 12, 24, 157, TRUE
	setmetatile 13, 24, 158, FALSE
	setmetatile 14, 24, 151, FALSE
	setmetatile 9, 25, 175, TRUE
	setmetatile 10, 25, 176, TRUE
	setmetatile 11, 25, 173, TRUE
	setmetatile 12, 25, 176, TRUE
	setmetatile 13, 25, 173, TRUE
	setmetatile 14, 25, 174, TRUE
	setmetatile 8, 26, 406, TRUE
	setmetatile 9, 26, 452, TRUE
	setmetatile 10, 26, 184, TRUE
	setmetatile 11, 26, 181, TRUE
	setmetatile 12, 26, 184, TRUE
	setmetatile 13, 26, 181, TRUE
	setmetatile 14, 26, 187, TRUE
	setmetatile 15, 26, 389, TRUE
	setmetatile 9, 27, 408, TRUE
	setmetatile 10, 27, 140, FALSE
	setmetatile 11, 27, 409, FALSE
	setmetatile 12, 27, 410, FALSE
	setmetatile 13, 27, 143, FALSE
	setmetatile 14, 27, 198, TRUE
	setmetatile 9, 28, 411, FALSE
	setmetatile 10, 28, 151, FALSE
	setmetatile 11, 28, 171, FALSE
	setmetatile 12, 28, 172, FALSE
	setmetatile 13, 28, 151, FALSE
	setmetatile 14, 28, 411, FALSE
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

