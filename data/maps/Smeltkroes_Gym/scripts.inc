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
	setmetatile 9, 52, 392, TRUE
	setmetatile 3, 55, 411, FALSE
	setmetatile 4, 55, 159, FALSE
	setmetatile 5, 55, 161, FALSE
	setmetatile 6, 55, 162, FALSE
	setmetatile 7, 55, 163, FALSE
	setmetatile 8, 55, 411, FALSE
	setmetatile 3, 56, 152, FALSE
	setmetatile 4, 56, 152, FALSE
	setmetatile 5, 56, 170, FALSE
	setmetatile 6, 56, 171, FALSE
	setmetatile 7, 56, 152, FALSE
	setmetatile 8, 56, 152, FALSE
	setmetatile 3, 57, 177, TRUE
	setmetatile 4, 57, 414, TRUE
	setmetatile 5, 57, 175, TRUE
	setmetatile 6, 57, 179, TRUE
	setmetatile 7, 57, 327, TRUE
	setmetatile 8, 57, 176, TRUE
	setmetatile 3, 58, 403, TRUE
	setmetatile 4, 58, 417, TRUE
	setmetatile 5, 58, 442, TRUE
	setmetatile 6, 58, 443, TRUE
	setmetatile 7, 58, 329, TRUE
	setmetatile 8, 58, 418, TRUE
	setmetatile 15, 58, 403, TRUE
	setmetatile 3, 59, 145, TRUE
	setmetatile 4, 59, 421, FALSE
	setmetatile 5, 59, 359, TRUE
	setmetatile 6, 59, 360, TRUE
	setmetatile 7, 59, 444, FALSE
	setmetatile 8, 59, 361, TRUE
	setmetatile 3, 60, 428, FALSE
	setmetatile 4, 60, 152, FALSE
	setmetatile 5, 60, 381, TRUE
	setmetatile 6, 60, 382, TRUE
	setmetatile 7, 60, 151, FALSE
	setmetatile 8, 60, 428, FALSE
	return

Smeltkroes_Gym_Half0_0:
	setmetatile 9, 52, 132, TRUE
	setmetatile 3, 55, 217, FALSE
	setmetatile 4, 55, 165, FALSE
	setmetatile 5, 55, 486, TRUE
	setmetatile 6, 55, 487, TRUE
	setmetatile 7, 55, 168, FALSE
	setmetatile 8, 55, 221, FALSE
	setmetatile 3, 56, 172, FALSE
	setmetatile 4, 56, 173, FALSE
	setmetatile 5, 56, 479, TRUE
	setmetatile 6, 56, 480, TRUE
	setmetatile 7, 56, 172, FALSE
	setmetatile 8, 56, 173, FALSE
	setmetatile 3, 57, 181, TRUE
	setmetatile 4, 57, 471, FALSE
	setmetatile 5, 57, 228, TRUE
	setmetatile 6, 57, 229, TRUE
	setmetatile 7, 57, 472, FALSE
	setmetatile 8, 57, 186, TRUE
	setmetatile 3, 58, 369, TRUE
	setmetatile 4, 58, 473, FALSE
	setmetatile 5, 58, 370, TRUE
	setmetatile 6, 58, 371, TRUE
	setmetatile 7, 58, 474, FALSE
	setmetatile 8, 58, 238, TRUE
	setmetatile 15, 58, 189, TRUE
	setmetatile 3, 59, 372, TRUE
	setmetatile 4, 59, 475, FALSE
	setmetatile 5, 59, 373, TRUE
	setmetatile 6, 59, 374, TRUE
	setmetatile 7, 59, 488, FALSE
	setmetatile 8, 59, 248, TRUE
	setmetatile 3, 60, 254, FALSE
	setmetatile 4, 60, 173, FALSE
	setmetatile 5, 60, 377, TRUE
	setmetatile 6, 60, 378, TRUE
	setmetatile 7, 60, 323, FALSE
	setmetatile 8, 60, 257, FALSE
	return

Smeltkroes_Gym_Vol0_0:
	setmetatile 5, 55, 366, TRUE
	setmetatile 6, 55, 367, TRUE
	setmetatile 4, 56, 223, FALSE
	setmetatile 5, 56, 255, TRUE
	setmetatile 6, 56, 256, TRUE
	setmetatile 7, 56, 368, FALSE
	setmetatile 4, 57, 227, FALSE
	setmetatile 7, 57, 230, FALSE
	setmetatile 4, 58, 234, FALSE
	setmetatile 7, 58, 237, FALSE
	setmetatile 4, 59, 244, FALSE
	setmetatile 7, 59, 375, FALSE
	return

Smeltkroes_Gym_Dicht0_1:
	setmetatile 3, 52, 127, TRUE
	setmetatile 9, 55, 160, FALSE
	setmetatile 10, 55, 159, FALSE
	setmetatile 11, 55, 156, TRUE
	setmetatile 12, 55, 157, TRUE
	setmetatile 13, 55, 163, FALSE
	setmetatile 14, 55, 160, FALSE
	setmetatile 9, 56, 152, FALSE
	setmetatile 10, 56, 152, FALSE
	setmetatile 11, 56, 156, TRUE
	setmetatile 12, 56, 157, TRUE
	setmetatile 13, 56, 152, FALSE
	setmetatile 14, 56, 152, FALSE
	setmetatile 9, 57, 177, TRUE
	setmetatile 10, 57, 179, TRUE
	setmetatile 11, 57, 231, TRUE
	setmetatile 12, 57, 232, TRUE
	setmetatile 13, 57, 180, TRUE
	setmetatile 14, 57, 176, TRUE
	setmetatile 2, 58, 188, TRUE
	setmetatile 9, 58, 307, TRUE
	setmetatile 10, 58, 200, TRUE
	setmetatile 11, 58, 239, TRUE
	setmetatile 12, 58, 240, TRUE
	setmetatile 13, 58, 193, TRUE
	setmetatile 14, 58, 188, TRUE
	setmetatile 9, 59, 139, TRUE
	setmetatile 10, 59, 140, FALSE
	setmetatile 11, 59, 250, TRUE
	setmetatile 12, 59, 251, TRUE
	setmetatile 13, 59, 252, FALSE
	setmetatile 14, 59, 201, TRUE
	setmetatile 9, 60, 210, FALSE
	setmetatile 10, 60, 152, FALSE
	setmetatile 11, 60, 259, TRUE
	setmetatile 12, 60, 260, TRUE
	setmetatile 13, 60, 152, FALSE
	setmetatile 14, 60, 210, FALSE
	return

Smeltkroes_Gym_Half0_1:
	setmetatile 3, 52, 390, TRUE
	setmetatile 9, 55, 393, FALSE
	setmetatile 10, 55, 165, FALSE
	setmetatile 11, 55, 166, TRUE
	setmetatile 12, 55, 167, TRUE
	setmetatile 13, 55, 168, FALSE
	setmetatile 14, 55, 394, FALSE
	setmetatile 9, 56, 172, FALSE
	setmetatile 10, 56, 173, FALSE
	setmetatile 11, 56, 166, TRUE
	setmetatile 12, 56, 167, TRUE
	setmetatile 13, 56, 172, FALSE
	setmetatile 14, 56, 173, FALSE
	setmetatile 9, 57, 181, TRUE
	setmetatile 10, 57, 182, TRUE
	setmetatile 11, 57, 183, TRUE
	setmetatile 12, 57, 184, TRUE
	setmetatile 13, 57, 464, FALSE
	setmetatile 14, 57, 186, TRUE
	setmetatile 2, 58, 397, TRUE
	setmetatile 9, 58, 432, TRUE
	setmetatile 10, 58, 195, TRUE
	setmetatile 11, 58, 196, TRUE
	setmetatile 12, 58, 197, TRUE
	setmetatile 13, 58, 465, TRUE
	setmetatile 14, 58, 402, TRUE
	setmetatile 9, 59, 445, TRUE
	setmetatile 10, 59, 205, FALSE
	setmetatile 11, 59, 466, FALSE
	setmetatile 12, 59, 467, FALSE
	setmetatile 13, 59, 208, TRUE
	setmetatile 14, 59, 408, TRUE
	setmetatile 9, 60, 409, FALSE
	setmetatile 10, 60, 173, FALSE
	setmetatile 11, 60, 468, FALSE
	setmetatile 12, 60, 469, FALSE
	setmetatile 13, 60, 172, FALSE
	setmetatile 14, 60, 410, FALSE
	return

Smeltkroes_Gym_Vol0_1:
	setmetatile 13, 56, 174, FALSE
	setmetatile 13, 57, 185, FALSE
	setmetatile 13, 58, 198, TRUE
	setmetatile 11, 59, 206, FALSE
	setmetatile 12, 59, 207, FALSE
	setmetatile 11, 60, 214, FALSE
	setmetatile 12, 60, 215, FALSE
	return

Smeltkroes_Gym_Laad0_1:
	setmetatile 3, 52, 390, TRUE
	setmetatile 9, 52, 392, TRUE
	setmetatile 3, 55, 411, FALSE
	setmetatile 4, 55, 159, FALSE
	setmetatile 5, 55, 161, FALSE
	setmetatile 6, 55, 162, FALSE
	setmetatile 7, 55, 163, FALSE
	setmetatile 8, 55, 411, FALSE
	setmetatile 9, 55, 393, FALSE
	setmetatile 10, 55, 165, FALSE
	setmetatile 11, 55, 166, TRUE
	setmetatile 12, 55, 167, TRUE
	setmetatile 13, 55, 168, FALSE
	setmetatile 14, 55, 394, FALSE
	setmetatile 3, 56, 152, FALSE
	setmetatile 4, 56, 152, FALSE
	setmetatile 5, 56, 170, FALSE
	setmetatile 6, 56, 171, FALSE
	setmetatile 7, 56, 152, FALSE
	setmetatile 8, 56, 152, FALSE
	setmetatile 9, 56, 172, FALSE
	setmetatile 10, 56, 173, FALSE
	setmetatile 11, 56, 166, TRUE
	setmetatile 12, 56, 167, TRUE
	setmetatile 13, 56, 174, FALSE
	setmetatile 14, 56, 173, FALSE
	setmetatile 3, 57, 177, TRUE
	setmetatile 4, 57, 414, TRUE
	setmetatile 5, 57, 175, TRUE
	setmetatile 6, 57, 179, TRUE
	setmetatile 7, 57, 327, TRUE
	setmetatile 8, 57, 176, TRUE
	setmetatile 9, 57, 181, TRUE
	setmetatile 10, 57, 182, TRUE
	setmetatile 11, 57, 183, TRUE
	setmetatile 12, 57, 184, TRUE
	setmetatile 13, 57, 185, FALSE
	setmetatile 14, 57, 186, TRUE
	setmetatile 2, 58, 397, TRUE
	setmetatile 3, 58, 403, TRUE
	setmetatile 4, 58, 417, TRUE
	setmetatile 5, 58, 442, TRUE
	setmetatile 6, 58, 443, TRUE
	setmetatile 7, 58, 329, TRUE
	setmetatile 8, 58, 418, TRUE
	setmetatile 9, 58, 432, TRUE
	setmetatile 10, 58, 195, TRUE
	setmetatile 11, 58, 196, TRUE
	setmetatile 12, 58, 197, TRUE
	setmetatile 13, 58, 198, TRUE
	setmetatile 14, 58, 402, TRUE
	setmetatile 15, 58, 403, TRUE
	setmetatile 3, 59, 145, TRUE
	setmetatile 4, 59, 421, FALSE
	setmetatile 5, 59, 359, TRUE
	setmetatile 6, 59, 360, TRUE
	setmetatile 7, 59, 444, FALSE
	setmetatile 8, 59, 361, TRUE
	setmetatile 9, 59, 445, TRUE
	setmetatile 10, 59, 205, FALSE
	setmetatile 11, 59, 206, FALSE
	setmetatile 12, 59, 207, FALSE
	setmetatile 13, 59, 208, TRUE
	setmetatile 14, 59, 408, TRUE
	setmetatile 3, 60, 428, FALSE
	setmetatile 4, 60, 152, FALSE
	setmetatile 5, 60, 381, TRUE
	setmetatile 6, 60, 382, TRUE
	setmetatile 7, 60, 151, FALSE
	setmetatile 8, 60, 428, FALSE
	setmetatile 9, 60, 409, FALSE
	setmetatile 10, 60, 173, FALSE
	setmetatile 11, 60, 214, FALSE
	setmetatile 12, 60, 215, FALSE
	setmetatile 13, 60, 172, FALSE
	setmetatile 14, 60, 410, FALSE
	return

Smeltkroes_Gym_Dicht1_0:
	setmetatile 15, 33, 392, TRUE
	setmetatile 9, 39, 403, TRUE
	setmetatile 9, 42, 428, FALSE
	setmetatile 10, 42, 152, FALSE
	setmetatile 11, 42, 318, TRUE
	setmetatile 12, 42, 319, TRUE
	setmetatile 13, 42, 151, FALSE
	setmetatile 14, 42, 428, FALSE
	setmetatile 9, 43, 163, FALSE
	setmetatile 10, 43, 159, FALSE
	setmetatile 11, 43, 300, TRUE
	setmetatile 12, 43, 301, TRUE
	setmetatile 13, 43, 302, FALSE
	setmetatile 14, 43, 159, FALSE
	setmetatile 9, 44, 177, TRUE
	setmetatile 10, 44, 179, TRUE
	setmetatile 11, 44, 175, TRUE
	setmetatile 12, 44, 179, TRUE
	setmetatile 13, 44, 180, TRUE
	setmetatile 14, 44, 176, TRUE
	setmetatile 8, 45, 418, TRUE
	setmetatile 9, 45, 438, TRUE
	setmetatile 10, 45, 200, TRUE
	setmetatile 11, 45, 187, TRUE
	setmetatile 12, 45, 200, TRUE
	setmetatile 13, 45, 193, TRUE
	setmetatile 14, 45, 418, TRUE
	setmetatile 9, 46, 294, TRUE
	setmetatile 10, 46, 295, FALSE
	setmetatile 11, 46, 439, FALSE
	setmetatile 12, 46, 440, FALSE
	setmetatile 13, 46, 441, FALSE
	setmetatile 14, 46, 299, TRUE
	setmetatile 9, 47, 411, FALSE
	setmetatile 10, 47, 159, FALSE
	setmetatile 11, 47, 305, FALSE
	setmetatile 12, 47, 306, FALSE
	setmetatile 13, 47, 163, FALSE
	setmetatile 14, 47, 411, FALSE
	return

Smeltkroes_Gym_Half1_0:
	setmetatile 15, 33, 132, TRUE
	setmetatile 9, 39, 189, TRUE
	setmetatile 9, 42, 254, FALSE
	setmetatile 10, 42, 173, FALSE
	setmetatile 11, 42, 321, TRUE
	setmetatile 12, 42, 322, TRUE
	setmetatile 13, 42, 323, FALSE
	setmetatile 14, 42, 257, FALSE
	setmetatile 9, 43, 168, FALSE
	setmetatile 10, 43, 165, FALSE
	setmetatile 11, 43, 324, TRUE
	setmetatile 12, 43, 325, TRUE
	setmetatile 13, 43, 481, FALSE
	setmetatile 14, 43, 165, FALSE
	setmetatile 9, 44, 181, TRUE
	setmetatile 10, 44, 182, TRUE
	setmetatile 11, 44, 228, TRUE
	setmetatile 12, 44, 229, TRUE
	setmetatile 13, 44, 464, FALSE
	setmetatile 14, 44, 186, TRUE
	setmetatile 8, 45, 330, TRUE
	setmetatile 9, 45, 331, TRUE
	setmetatile 10, 45, 195, TRUE
	setmetatile 11, 45, 235, TRUE
	setmetatile 12, 45, 236, TRUE
	setmetatile 13, 45, 465, TRUE
	setmetatile 14, 45, 238, TRUE
	setmetatile 9, 46, 334, TRUE
	setmetatile 10, 46, 335, FALSE
	setmetatile 11, 46, 482, TRUE
	setmetatile 12, 46, 483, TRUE
	setmetatile 13, 46, 338, TRUE
	setmetatile 14, 46, 339, TRUE
	setmetatile 9, 47, 217, FALSE
	setmetatile 10, 47, 165, FALSE
	setmetatile 11, 47, 484, TRUE
	setmetatile 12, 47, 485, TRUE
	setmetatile 13, 47, 168, FALSE
	setmetatile 14, 47, 221, FALSE
	return

Smeltkroes_Gym_Vol1_0:
	setmetatile 13, 43, 326, FALSE
	setmetatile 13, 44, 185, FALSE
	setmetatile 13, 45, 198, TRUE
	setmetatile 11, 46, 336, TRUE
	setmetatile 12, 46, 337, TRUE
	setmetatile 11, 47, 341, TRUE
	setmetatile 12, 47, 342, TRUE
	return

Smeltkroes_Gym_Dicht1_1:
	setmetatile 3, 36, 210, FALSE
	setmetatile 4, 36, 152, FALSE
	setmetatile 5, 36, 156, TRUE
	setmetatile 6, 36, 157, TRUE
	setmetatile 7, 36, 152, FALSE
	setmetatile 8, 36, 210, FALSE
	setmetatile 3, 37, 163, FALSE
	setmetatile 4, 37, 159, FALSE
	setmetatile 5, 37, 156, TRUE
	setmetatile 6, 37, 157, TRUE
	setmetatile 7, 37, 163, FALSE
	setmetatile 8, 37, 159, FALSE
	setmetatile 3, 38, 177, TRUE
	setmetatile 4, 38, 178, TRUE
	setmetatile 5, 38, 231, TRUE
	setmetatile 6, 38, 232, TRUE
	setmetatile 7, 38, 175, TRUE
	setmetatile 8, 38, 176, TRUE
	setmetatile 3, 39, 307, TRUE
	setmetatile 4, 39, 190, TRUE
	setmetatile 5, 39, 239, TRUE
	setmetatile 6, 39, 240, TRUE
	setmetatile 7, 39, 187, TRUE
	setmetatile 8, 39, 308, TRUE
	setmetatile 15, 39, 307, TRUE
	setmetatile 3, 40, 312, TRUE
	setmetatile 4, 40, 313, FALSE
	setmetatile 5, 40, 250, TRUE
	setmetatile 6, 40, 251, TRUE
	setmetatile 7, 40, 288, FALSE
	setmetatile 8, 40, 293, TRUE
	setmetatile 3, 41, 160, FALSE
	setmetatile 4, 41, 159, FALSE
	setmetatile 5, 41, 259, TRUE
	setmetatile 6, 41, 260, TRUE
	setmetatile 7, 41, 163, FALSE
	setmetatile 8, 41, 160, FALSE
	setmetatile 15, 45, 307, TRUE
	return

Smeltkroes_Gym_Half1_1:
	setmetatile 3, 36, 409, FALSE
	setmetatile 4, 36, 173, FALSE
	setmetatile 5, 36, 166, TRUE
	setmetatile 6, 36, 167, TRUE
	setmetatile 7, 36, 172, FALSE
	setmetatile 8, 36, 410, FALSE
	setmetatile 3, 37, 168, FALSE
	setmetatile 4, 37, 165, FALSE
	setmetatile 5, 37, 166, TRUE
	setmetatile 6, 37, 167, TRUE
	setmetatile 7, 37, 168, FALSE
	setmetatile 8, 37, 165, FALSE
	setmetatile 3, 38, 181, TRUE
	setmetatile 4, 38, 489, FALSE
	setmetatile 5, 38, 183, TRUE
	setmetatile 6, 38, 184, TRUE
	setmetatile 7, 38, 415, TRUE
	setmetatile 8, 38, 186, TRUE
	setmetatile 3, 39, 432, TRUE
	setmetatile 4, 39, 465, TRUE
	setmetatile 5, 39, 196, TRUE
	setmetatile 6, 39, 197, TRUE
	setmetatile 7, 39, 419, TRUE
	setmetatile 8, 39, 433, TRUE
	setmetatile 15, 39, 416, TRUE
	setmetatile 3, 40, 434, TRUE
	setmetatile 4, 40, 435, TRUE
	setmetatile 5, 40, 466, FALSE
	setmetatile 6, 40, 467, FALSE
	setmetatile 7, 40, 436, FALSE
	setmetatile 8, 40, 437, TRUE
	setmetatile 3, 41, 393, FALSE
	setmetatile 4, 41, 165, FALSE
	setmetatile 5, 41, 468, FALSE
	setmetatile 6, 41, 469, FALSE
	setmetatile 7, 41, 168, FALSE
	setmetatile 8, 41, 394, FALSE
	setmetatile 15, 45, 416, TRUE
	return

Smeltkroes_Gym_Vol1_1:
	setmetatile 4, 37, 431, FALSE
	setmetatile 4, 38, 396, FALSE
	setmetatile 4, 39, 399, TRUE
	setmetatile 5, 40, 206, FALSE
	setmetatile 6, 40, 207, FALSE
	setmetatile 5, 41, 214, FALSE
	setmetatile 6, 41, 215, FALSE
	return

Smeltkroes_Gym_Laad1_1:
	setmetatile 15, 33, 392, TRUE
	setmetatile 3, 36, 409, FALSE
	setmetatile 4, 36, 173, FALSE
	setmetatile 5, 36, 166, TRUE
	setmetatile 6, 36, 167, TRUE
	setmetatile 7, 36, 172, FALSE
	setmetatile 8, 36, 410, FALSE
	setmetatile 3, 37, 168, FALSE
	setmetatile 4, 37, 431, FALSE
	setmetatile 5, 37, 166, TRUE
	setmetatile 6, 37, 167, TRUE
	setmetatile 7, 37, 168, FALSE
	setmetatile 8, 37, 165, FALSE
	setmetatile 3, 38, 181, TRUE
	setmetatile 4, 38, 396, FALSE
	setmetatile 5, 38, 183, TRUE
	setmetatile 6, 38, 184, TRUE
	setmetatile 7, 38, 415, TRUE
	setmetatile 8, 38, 186, TRUE
	setmetatile 3, 39, 432, TRUE
	setmetatile 4, 39, 399, TRUE
	setmetatile 5, 39, 196, TRUE
	setmetatile 6, 39, 197, TRUE
	setmetatile 7, 39, 419, TRUE
	setmetatile 8, 39, 433, TRUE
	setmetatile 9, 39, 403, TRUE
	setmetatile 15, 39, 416, TRUE
	setmetatile 3, 40, 434, TRUE
	setmetatile 4, 40, 435, TRUE
	setmetatile 5, 40, 206, FALSE
	setmetatile 6, 40, 207, FALSE
	setmetatile 7, 40, 436, FALSE
	setmetatile 8, 40, 437, TRUE
	setmetatile 3, 41, 393, FALSE
	setmetatile 4, 41, 165, FALSE
	setmetatile 5, 41, 214, FALSE
	setmetatile 6, 41, 215, FALSE
	setmetatile 7, 41, 168, FALSE
	setmetatile 8, 41, 394, FALSE
	setmetatile 9, 42, 428, FALSE
	setmetatile 10, 42, 152, FALSE
	setmetatile 11, 42, 318, TRUE
	setmetatile 12, 42, 319, TRUE
	setmetatile 13, 42, 151, FALSE
	setmetatile 14, 42, 428, FALSE
	setmetatile 9, 43, 163, FALSE
	setmetatile 10, 43, 159, FALSE
	setmetatile 11, 43, 300, TRUE
	setmetatile 12, 43, 301, TRUE
	setmetatile 13, 43, 302, FALSE
	setmetatile 14, 43, 159, FALSE
	setmetatile 9, 44, 177, TRUE
	setmetatile 10, 44, 179, TRUE
	setmetatile 11, 44, 175, TRUE
	setmetatile 12, 44, 179, TRUE
	setmetatile 13, 44, 180, TRUE
	setmetatile 14, 44, 176, TRUE
	setmetatile 8, 45, 418, TRUE
	setmetatile 9, 45, 438, TRUE
	setmetatile 10, 45, 200, TRUE
	setmetatile 11, 45, 187, TRUE
	setmetatile 12, 45, 200, TRUE
	setmetatile 13, 45, 193, TRUE
	setmetatile 14, 45, 418, TRUE
	setmetatile 15, 45, 416, TRUE
	setmetatile 9, 46, 294, TRUE
	setmetatile 10, 46, 295, FALSE
	setmetatile 11, 46, 439, FALSE
	setmetatile 12, 46, 440, FALSE
	setmetatile 13, 46, 441, FALSE
	setmetatile 14, 46, 299, TRUE
	setmetatile 9, 47, 411, FALSE
	setmetatile 10, 47, 159, FALSE
	setmetatile 11, 47, 305, FALSE
	setmetatile 12, 47, 306, FALSE
	setmetatile 13, 47, 163, FALSE
	setmetatile 14, 47, 411, FALSE
	return

Smeltkroes_Gym_Dicht1_2:
	setmetatile 8, 33, 281, TRUE
	setmetatile 8, 39, 308, TRUE
	setmetatile 3, 42, 320, FALSE
	setmetatile 4, 42, 152, FALSE
	setmetatile 5, 42, 156, TRUE
	setmetatile 6, 42, 157, TRUE
	setmetatile 7, 42, 152, FALSE
	setmetatile 8, 42, 320, FALSE
	setmetatile 3, 43, 163, FALSE
	setmetatile 4, 43, 159, FALSE
	setmetatile 5, 43, 156, TRUE
	setmetatile 6, 43, 157, TRUE
	setmetatile 7, 43, 163, FALSE
	setmetatile 8, 43, 159, FALSE
	setmetatile 3, 44, 177, TRUE
	setmetatile 4, 44, 178, TRUE
	setmetatile 5, 44, 231, TRUE
	setmetatile 6, 44, 232, TRUE
	setmetatile 7, 44, 327, TRUE
	setmetatile 8, 44, 176, TRUE
	setmetatile 3, 45, 328, TRUE
	setmetatile 4, 45, 190, TRUE
	setmetatile 5, 45, 239, TRUE
	setmetatile 6, 45, 240, TRUE
	setmetatile 7, 45, 329, TRUE
	setmetatile 8, 45, 418, TRUE
	setmetatile 3, 46, 332, TRUE
	setmetatile 4, 46, 313, FALSE
	setmetatile 5, 46, 250, TRUE
	setmetatile 6, 46, 251, TRUE
	setmetatile 7, 46, 333, FALSE
	setmetatile 8, 46, 299, TRUE
	setmetatile 3, 47, 340, FALSE
	setmetatile 4, 47, 159, FALSE
	setmetatile 5, 47, 259, TRUE
	setmetatile 6, 47, 260, TRUE
	setmetatile 7, 47, 163, FALSE
	setmetatile 8, 47, 340, FALSE
	return

Smeltkroes_Gym_Half1_2:
	setmetatile 8, 33, 126, TRUE
	setmetatile 8, 39, 446, TRUE
	setmetatile 3, 42, 213, FALSE
	setmetatile 4, 42, 173, FALSE
	setmetatile 5, 42, 166, TRUE
	setmetatile 6, 42, 167, TRUE
	setmetatile 7, 42, 172, FALSE
	setmetatile 8, 42, 216, FALSE
	setmetatile 3, 43, 168, FALSE
	setmetatile 4, 43, 165, FALSE
	setmetatile 5, 43, 166, TRUE
	setmetatile 6, 43, 167, TRUE
	setmetatile 7, 43, 168, FALSE
	setmetatile 8, 43, 165, FALSE
	setmetatile 3, 44, 181, TRUE
	setmetatile 4, 44, 489, FALSE
	setmetatile 5, 44, 183, TRUE
	setmetatile 6, 44, 184, TRUE
	setmetatile 7, 44, 472, FALSE
	setmetatile 8, 44, 186, TRUE
	setmetatile 3, 45, 194, TRUE
	setmetatile 4, 45, 465, TRUE
	setmetatile 5, 45, 196, TRUE
	setmetatile 6, 45, 197, TRUE
	setmetatile 7, 45, 474, FALSE
	setmetatile 8, 45, 448, TRUE
	setmetatile 3, 46, 449, TRUE
	setmetatile 4, 46, 435, TRUE
	setmetatile 5, 46, 466, FALSE
	setmetatile 6, 46, 467, FALSE
	setmetatile 7, 46, 490, FALSE
	setmetatile 8, 46, 339, TRUE
	setmetatile 3, 47, 164, FALSE
	setmetatile 4, 47, 165, FALSE
	setmetatile 5, 47, 468, FALSE
	setmetatile 6, 47, 469, FALSE
	setmetatile 7, 47, 168, FALSE
	setmetatile 8, 47, 169, FALSE
	return

Smeltkroes_Gym_Vol1_2:
	setmetatile 4, 43, 431, FALSE
	setmetatile 7, 43, 447, FALSE
	setmetatile 4, 44, 396, FALSE
	setmetatile 7, 44, 230, FALSE
	setmetatile 4, 45, 399, TRUE
	setmetatile 7, 45, 237, FALSE
	setmetatile 5, 46, 206, FALSE
	setmetatile 6, 46, 207, FALSE
	setmetatile 7, 46, 450, FALSE
	setmetatile 5, 47, 214, FALSE
	setmetatile 6, 47, 215, FALSE
	return

Smeltkroes_Gym_Laad1_2:
	setmetatile 8, 33, 126, TRUE
	setmetatile 15, 33, 392, TRUE
	setmetatile 8, 39, 446, TRUE
	setmetatile 9, 39, 403, TRUE
	setmetatile 3, 42, 213, FALSE
	setmetatile 4, 42, 173, FALSE
	setmetatile 5, 42, 166, TRUE
	setmetatile 6, 42, 167, TRUE
	setmetatile 7, 42, 172, FALSE
	setmetatile 8, 42, 216, FALSE
	setmetatile 9, 42, 428, FALSE
	setmetatile 10, 42, 152, FALSE
	setmetatile 11, 42, 318, TRUE
	setmetatile 12, 42, 319, TRUE
	setmetatile 13, 42, 151, FALSE
	setmetatile 14, 42, 428, FALSE
	setmetatile 3, 43, 168, FALSE
	setmetatile 4, 43, 431, FALSE
	setmetatile 5, 43, 166, TRUE
	setmetatile 6, 43, 167, TRUE
	setmetatile 7, 43, 447, FALSE
	setmetatile 8, 43, 165, FALSE
	setmetatile 9, 43, 163, FALSE
	setmetatile 10, 43, 159, FALSE
	setmetatile 11, 43, 300, TRUE
	setmetatile 12, 43, 301, TRUE
	setmetatile 13, 43, 302, FALSE
	setmetatile 14, 43, 159, FALSE
	setmetatile 3, 44, 181, TRUE
	setmetatile 4, 44, 396, FALSE
	setmetatile 5, 44, 183, TRUE
	setmetatile 6, 44, 184, TRUE
	setmetatile 7, 44, 230, FALSE
	setmetatile 8, 44, 186, TRUE
	setmetatile 9, 44, 177, TRUE
	setmetatile 10, 44, 179, TRUE
	setmetatile 11, 44, 175, TRUE
	setmetatile 12, 44, 179, TRUE
	setmetatile 13, 44, 180, TRUE
	setmetatile 14, 44, 176, TRUE
	setmetatile 3, 45, 194, TRUE
	setmetatile 4, 45, 399, TRUE
	setmetatile 5, 45, 196, TRUE
	setmetatile 6, 45, 197, TRUE
	setmetatile 7, 45, 237, FALSE
	setmetatile 8, 45, 448, TRUE
	setmetatile 9, 45, 438, TRUE
	setmetatile 10, 45, 200, TRUE
	setmetatile 11, 45, 187, TRUE
	setmetatile 12, 45, 200, TRUE
	setmetatile 13, 45, 193, TRUE
	setmetatile 14, 45, 418, TRUE
	setmetatile 3, 46, 449, TRUE
	setmetatile 4, 46, 435, TRUE
	setmetatile 5, 46, 206, FALSE
	setmetatile 6, 46, 207, FALSE
	setmetatile 7, 46, 450, FALSE
	setmetatile 8, 46, 339, TRUE
	setmetatile 9, 46, 294, TRUE
	setmetatile 10, 46, 295, FALSE
	setmetatile 11, 46, 439, FALSE
	setmetatile 12, 46, 440, FALSE
	setmetatile 13, 46, 441, FALSE
	setmetatile 14, 46, 299, TRUE
	setmetatile 3, 47, 164, FALSE
	setmetatile 4, 47, 165, FALSE
	setmetatile 5, 47, 214, FALSE
	setmetatile 6, 47, 215, FALSE
	setmetatile 7, 47, 168, FALSE
	setmetatile 8, 47, 169, FALSE
	setmetatile 9, 47, 411, FALSE
	setmetatile 10, 47, 159, FALSE
	setmetatile 11, 47, 305, FALSE
	setmetatile 12, 47, 306, FALSE
	setmetatile 13, 47, 163, FALSE
	setmetatile 14, 47, 411, FALSE
	return

Smeltkroes_Gym_Dicht1_3:
	setmetatile 9, 33, 282, TRUE
	setmetatile 9, 36, 258, FALSE
	setmetatile 10, 36, 152, FALSE
	setmetatile 11, 36, 303, FALSE
	setmetatile 12, 36, 304, FALSE
	setmetatile 13, 36, 152, FALSE
	setmetatile 14, 36, 258, FALSE
	setmetatile 9, 37, 163, FALSE
	setmetatile 10, 37, 159, FALSE
	setmetatile 11, 37, 305, FALSE
	setmetatile 12, 37, 306, FALSE
	setmetatile 13, 37, 163, FALSE
	setmetatile 14, 37, 159, FALSE
	setmetatile 9, 38, 177, TRUE
	setmetatile 10, 38, 178, TRUE
	setmetatile 11, 38, 175, TRUE
	setmetatile 12, 38, 179, TRUE
	setmetatile 13, 38, 180, TRUE
	setmetatile 14, 38, 176, TRUE
	setmetatile 9, 39, 403, TRUE
	setmetatile 10, 39, 190, TRUE
	setmetatile 11, 39, 309, TRUE
	setmetatile 12, 39, 310, TRUE
	setmetatile 13, 39, 193, TRUE
	setmetatile 14, 39, 241, TRUE
	setmetatile 9, 40, 314, TRUE
	setmetatile 10, 40, 313, FALSE
	setmetatile 11, 40, 296, TRUE
	setmetatile 12, 40, 297, TRUE
	setmetatile 13, 40, 315, FALSE
	setmetatile 14, 40, 316, TRUE
	setmetatile 9, 41, 222, FALSE
	setmetatile 10, 41, 159, FALSE
	setmetatile 11, 41, 318, TRUE
	setmetatile 12, 41, 319, TRUE
	setmetatile 13, 41, 158, FALSE
	setmetatile 14, 41, 222, FALSE
	setmetatile 2, 45, 241, TRUE
	setmetatile 9, 45, 438, TRUE
	return

Smeltkroes_Gym_Half1_3:
	setmetatile 9, 33, 451, TRUE
	setmetatile 9, 36, 429, FALSE
	setmetatile 10, 36, 173, FALSE
	setmetatile 11, 36, 491, TRUE
	setmetatile 12, 36, 492, TRUE
	setmetatile 13, 36, 172, FALSE
	setmetatile 14, 36, 430, FALSE
	setmetatile 9, 37, 168, FALSE
	setmetatile 10, 37, 165, FALSE
	setmetatile 11, 37, 484, TRUE
	setmetatile 12, 37, 485, TRUE
	setmetatile 13, 37, 168, FALSE
	setmetatile 14, 37, 165, FALSE
	setmetatile 9, 38, 181, TRUE
	setmetatile 10, 38, 489, FALSE
	setmetatile 11, 38, 228, TRUE
	setmetatile 12, 38, 229, TRUE
	setmetatile 13, 38, 464, FALSE
	setmetatile 14, 38, 186, TRUE
	setmetatile 9, 39, 398, TRUE
	setmetatile 10, 39, 465, TRUE
	setmetatile 11, 39, 455, TRUE
	setmetatile 12, 39, 456, TRUE
	setmetatile 13, 39, 465, TRUE
	setmetatile 14, 39, 420, TRUE
	setmetatile 9, 40, 457, TRUE
	setmetatile 10, 40, 435, TRUE
	setmetatile 11, 40, 458, TRUE
	setmetatile 12, 40, 459, TRUE
	setmetatile 13, 40, 460, TRUE
	setmetatile 14, 40, 461, TRUE
	setmetatile 9, 41, 412, FALSE
	setmetatile 10, 41, 165, FALSE
	setmetatile 11, 41, 321, TRUE
	setmetatile 12, 41, 322, TRUE
	setmetatile 13, 41, 220, FALSE
	setmetatile 14, 41, 413, FALSE
	setmetatile 2, 45, 462, TRUE
	setmetatile 9, 45, 463, TRUE
	return

Smeltkroes_Gym_Vol1_3:
	setmetatile 11, 36, 452, TRUE
	setmetatile 12, 36, 453, TRUE
	setmetatile 10, 37, 431, FALSE
	setmetatile 11, 37, 341, TRUE
	setmetatile 12, 37, 342, TRUE
	setmetatile 13, 37, 454, FALSE
	setmetatile 10, 38, 396, FALSE
	setmetatile 13, 38, 185, FALSE
	setmetatile 10, 39, 399, TRUE
	setmetatile 13, 39, 198, TRUE
	return

Smeltkroes_Gym_Laad1_3:
	setmetatile 9, 33, 451, TRUE
	setmetatile 15, 33, 392, TRUE
	setmetatile 9, 36, 429, FALSE
	setmetatile 10, 36, 173, FALSE
	setmetatile 11, 36, 452, TRUE
	setmetatile 12, 36, 453, TRUE
	setmetatile 13, 36, 172, FALSE
	setmetatile 14, 36, 430, FALSE
	setmetatile 9, 37, 168, FALSE
	setmetatile 10, 37, 431, FALSE
	setmetatile 11, 37, 341, TRUE
	setmetatile 12, 37, 342, TRUE
	setmetatile 13, 37, 454, FALSE
	setmetatile 14, 37, 165, FALSE
	setmetatile 9, 38, 181, TRUE
	setmetatile 10, 38, 396, FALSE
	setmetatile 11, 38, 228, TRUE
	setmetatile 12, 38, 229, TRUE
	setmetatile 13, 38, 185, FALSE
	setmetatile 14, 38, 186, TRUE
	setmetatile 9, 39, 398, TRUE
	setmetatile 10, 39, 399, TRUE
	setmetatile 11, 39, 455, TRUE
	setmetatile 12, 39, 456, TRUE
	setmetatile 13, 39, 198, TRUE
	setmetatile 14, 39, 420, TRUE
	setmetatile 9, 40, 457, TRUE
	setmetatile 10, 40, 435, TRUE
	setmetatile 11, 40, 458, TRUE
	setmetatile 12, 40, 459, TRUE
	setmetatile 13, 40, 460, TRUE
	setmetatile 14, 40, 461, TRUE
	setmetatile 9, 41, 412, FALSE
	setmetatile 10, 41, 165, FALSE
	setmetatile 11, 41, 321, TRUE
	setmetatile 12, 41, 322, TRUE
	setmetatile 13, 41, 220, FALSE
	setmetatile 14, 41, 413, FALSE
	setmetatile 9, 42, 428, FALSE
	setmetatile 10, 42, 152, FALSE
	setmetatile 11, 42, 318, TRUE
	setmetatile 12, 42, 319, TRUE
	setmetatile 13, 42, 151, FALSE
	setmetatile 14, 42, 428, FALSE
	setmetatile 9, 43, 163, FALSE
	setmetatile 10, 43, 159, FALSE
	setmetatile 11, 43, 300, TRUE
	setmetatile 12, 43, 301, TRUE
	setmetatile 13, 43, 302, FALSE
	setmetatile 14, 43, 159, FALSE
	setmetatile 9, 44, 177, TRUE
	setmetatile 10, 44, 179, TRUE
	setmetatile 11, 44, 175, TRUE
	setmetatile 12, 44, 179, TRUE
	setmetatile 13, 44, 180, TRUE
	setmetatile 14, 44, 176, TRUE
	setmetatile 2, 45, 462, TRUE
	setmetatile 8, 45, 418, TRUE
	setmetatile 9, 45, 463, TRUE
	setmetatile 10, 45, 200, TRUE
	setmetatile 11, 45, 187, TRUE
	setmetatile 12, 45, 200, TRUE
	setmetatile 13, 45, 193, TRUE
	setmetatile 14, 45, 418, TRUE
	setmetatile 9, 46, 294, TRUE
	setmetatile 10, 46, 295, FALSE
	setmetatile 11, 46, 439, FALSE
	setmetatile 12, 46, 440, FALSE
	setmetatile 13, 46, 441, FALSE
	setmetatile 14, 46, 299, TRUE
	setmetatile 9, 47, 411, FALSE
	setmetatile 10, 47, 159, FALSE
	setmetatile 11, 47, 305, FALSE
	setmetatile 12, 47, 306, FALSE
	setmetatile 13, 47, 163, FALSE
	setmetatile 14, 47, 411, FALSE
	return

Smeltkroes_Gym_Dicht2_0:
	setmetatile 9, 14, 392, TRUE
	setmetatile 3, 20, 403, TRUE
	setmetatile 15, 20, 403, TRUE
	setmetatile 3, 23, 411, FALSE
	setmetatile 4, 23, 159, FALSE
	setmetatile 5, 23, 211, TRUE
	setmetatile 6, 23, 212, TRUE
	setmetatile 7, 23, 158, FALSE
	setmetatile 8, 23, 411, FALSE
	setmetatile 3, 24, 152, FALSE
	setmetatile 4, 24, 152, FALSE
	setmetatile 5, 24, 153, TRUE
	setmetatile 6, 24, 154, TRUE
	setmetatile 7, 24, 155, FALSE
	setmetatile 8, 24, 152, FALSE
	setmetatile 3, 25, 177, TRUE
	setmetatile 4, 25, 414, TRUE
	setmetatile 5, 25, 175, TRUE
	setmetatile 6, 25, 179, TRUE
	setmetatile 7, 25, 327, TRUE
	setmetatile 8, 25, 176, TRUE
	setmetatile 3, 26, 307, TRUE
	setmetatile 4, 26, 417, TRUE
	setmetatile 5, 26, 187, TRUE
	setmetatile 6, 26, 200, TRUE
	setmetatile 7, 26, 329, TRUE
	setmetatile 8, 26, 418, TRUE
	setmetatile 3, 27, 201, TRUE
	setmetatile 4, 27, 421, FALSE
	setmetatile 5, 27, 422, FALSE
	setmetatile 6, 27, 423, FALSE
	setmetatile 7, 27, 424, FALSE
	setmetatile 8, 27, 361, TRUE
	setmetatile 3, 28, 428, FALSE
	setmetatile 4, 28, 152, FALSE
	setmetatile 5, 28, 170, FALSE
	setmetatile 6, 28, 171, FALSE
	setmetatile 7, 28, 152, FALSE
	setmetatile 8, 28, 428, FALSE
	return

Smeltkroes_Gym_Half2_0:
	setmetatile 9, 14, 132, TRUE
	setmetatile 3, 20, 189, TRUE
	setmetatile 15, 20, 189, TRUE
	setmetatile 3, 23, 217, FALSE
	setmetatile 4, 23, 165, FALSE
	setmetatile 5, 23, 218, TRUE
	setmetatile 6, 23, 219, TRUE
	setmetatile 7, 23, 220, FALSE
	setmetatile 8, 23, 221, FALSE
	setmetatile 3, 24, 172, FALSE
	setmetatile 4, 24, 173, FALSE
	setmetatile 5, 24, 224, TRUE
	setmetatile 6, 24, 225, TRUE
	setmetatile 7, 24, 470, FALSE
	setmetatile 8, 24, 173, FALSE
	setmetatile 3, 25, 181, TRUE
	setmetatile 4, 25, 471, FALSE
	setmetatile 5, 25, 228, TRUE
	setmetatile 6, 25, 229, TRUE
	setmetatile 7, 25, 472, FALSE
	setmetatile 8, 25, 186, TRUE
	setmetatile 3, 26, 233, TRUE
	setmetatile 4, 26, 473, FALSE
	setmetatile 5, 26, 235, TRUE
	setmetatile 6, 26, 236, TRUE
	setmetatile 7, 26, 474, FALSE
	setmetatile 8, 26, 238, TRUE
	setmetatile 3, 27, 243, TRUE
	setmetatile 4, 27, 475, FALSE
	setmetatile 5, 27, 476, TRUE
	setmetatile 6, 27, 477, TRUE
	setmetatile 7, 27, 478, FALSE
	setmetatile 8, 27, 248, TRUE
	setmetatile 3, 28, 254, FALSE
	setmetatile 4, 28, 173, FALSE
	setmetatile 5, 28, 479, TRUE
	setmetatile 6, 28, 480, TRUE
	setmetatile 7, 28, 172, FALSE
	setmetatile 8, 28, 257, FALSE
	return

Smeltkroes_Gym_Vol2_0:
	setmetatile 4, 24, 223, FALSE
	setmetatile 7, 24, 226, FALSE
	setmetatile 4, 25, 227, FALSE
	setmetatile 7, 25, 230, FALSE
	setmetatile 4, 26, 234, FALSE
	setmetatile 7, 26, 237, FALSE
	setmetatile 4, 27, 244, FALSE
	setmetatile 5, 27, 245, TRUE
	setmetatile 6, 27, 246, TRUE
	setmetatile 7, 27, 247, FALSE
	setmetatile 5, 28, 255, TRUE
	setmetatile 6, 28, 256, TRUE
	return

Smeltkroes_Gym_Dicht2_1:
	setmetatile 3, 14, 127, TRUE
	setmetatile 3, 17, 160, FALSE
	setmetatile 4, 17, 159, FALSE
	setmetatile 5, 17, 161, FALSE
	setmetatile 6, 17, 162, FALSE
	setmetatile 7, 17, 163, FALSE
	setmetatile 8, 17, 160, FALSE
	setmetatile 3, 18, 152, FALSE
	setmetatile 4, 18, 152, FALSE
	setmetatile 5, 18, 170, FALSE
	setmetatile 6, 18, 171, FALSE
	setmetatile 7, 18, 152, FALSE
	setmetatile 8, 18, 152, FALSE
	setmetatile 3, 19, 177, TRUE
	setmetatile 4, 19, 178, TRUE
	setmetatile 5, 19, 175, TRUE
	setmetatile 6, 19, 179, TRUE
	setmetatile 7, 19, 180, TRUE
	setmetatile 8, 19, 176, TRUE
	setmetatile 2, 20, 188, TRUE
	setmetatile 3, 20, 403, TRUE
	setmetatile 4, 20, 190, TRUE
	setmetatile 5, 20, 191, TRUE
	setmetatile 6, 20, 192, TRUE
	setmetatile 7, 20, 193, TRUE
	setmetatile 8, 20, 188, TRUE
	setmetatile 3, 21, 145, TRUE
	setmetatile 4, 21, 202, FALSE
	setmetatile 5, 21, 141, TRUE
	setmetatile 6, 21, 142, TRUE
	setmetatile 7, 21, 203, FALSE
	setmetatile 8, 21, 201, TRUE
	setmetatile 3, 22, 210, FALSE
	setmetatile 4, 22, 152, FALSE
	setmetatile 5, 22, 211, TRUE
	setmetatile 6, 22, 212, TRUE
	setmetatile 7, 22, 151, FALSE
	setmetatile 8, 22, 210, FALSE
	setmetatile 3, 26, 307, TRUE
	return

Smeltkroes_Gym_Half2_1:
	setmetatile 3, 14, 390, TRUE
	setmetatile 3, 17, 393, FALSE
	setmetatile 4, 17, 165, FALSE
	setmetatile 5, 17, 486, TRUE
	setmetatile 6, 17, 487, TRUE
	setmetatile 7, 17, 168, FALSE
	setmetatile 8, 17, 394, FALSE
	setmetatile 3, 18, 172, FALSE
	setmetatile 4, 18, 173, FALSE
	setmetatile 5, 18, 479, TRUE
	setmetatile 6, 18, 480, TRUE
	setmetatile 7, 18, 172, FALSE
	setmetatile 8, 18, 173, FALSE
	setmetatile 3, 19, 181, TRUE
	setmetatile 4, 19, 489, FALSE
	setmetatile 5, 19, 228, TRUE
	setmetatile 6, 19, 229, TRUE
	setmetatile 7, 19, 464, FALSE
	setmetatile 8, 19, 186, TRUE
	setmetatile 2, 20, 397, TRUE
	setmetatile 3, 20, 398, TRUE
	setmetatile 4, 20, 465, TRUE
	setmetatile 5, 20, 400, TRUE
	setmetatile 6, 20, 401, TRUE
	setmetatile 7, 20, 465, TRUE
	setmetatile 8, 20, 402, TRUE
	setmetatile 3, 21, 372, TRUE
	setmetatile 4, 21, 404, TRUE
	setmetatile 5, 21, 405, TRUE
	setmetatile 6, 21, 406, TRUE
	setmetatile 7, 21, 407, TRUE
	setmetatile 8, 21, 408, TRUE
	setmetatile 3, 22, 409, FALSE
	setmetatile 4, 22, 173, FALSE
	setmetatile 5, 22, 218, TRUE
	setmetatile 6, 22, 219, TRUE
	setmetatile 7, 22, 323, FALSE
	setmetatile 8, 22, 410, FALSE
	setmetatile 3, 26, 416, TRUE
	return

Smeltkroes_Gym_Vol2_1:
	setmetatile 5, 17, 366, TRUE
	setmetatile 6, 17, 367, TRUE
	setmetatile 4, 18, 395, FALSE
	setmetatile 5, 18, 255, TRUE
	setmetatile 6, 18, 256, TRUE
	setmetatile 7, 18, 174, FALSE
	setmetatile 4, 19, 396, FALSE
	setmetatile 7, 19, 185, FALSE
	setmetatile 4, 20, 399, TRUE
	setmetatile 7, 20, 198, TRUE
	return

Smeltkroes_Gym_Laad2_1:
	setmetatile 3, 14, 390, TRUE
	setmetatile 9, 14, 392, TRUE
	setmetatile 3, 17, 393, FALSE
	setmetatile 4, 17, 165, FALSE
	setmetatile 5, 17, 366, TRUE
	setmetatile 6, 17, 367, TRUE
	setmetatile 7, 17, 168, FALSE
	setmetatile 8, 17, 394, FALSE
	setmetatile 3, 18, 172, FALSE
	setmetatile 4, 18, 395, FALSE
	setmetatile 5, 18, 255, TRUE
	setmetatile 6, 18, 256, TRUE
	setmetatile 7, 18, 174, FALSE
	setmetatile 8, 18, 173, FALSE
	setmetatile 3, 19, 181, TRUE
	setmetatile 4, 19, 396, FALSE
	setmetatile 5, 19, 228, TRUE
	setmetatile 6, 19, 229, TRUE
	setmetatile 7, 19, 185, FALSE
	setmetatile 8, 19, 186, TRUE
	setmetatile 2, 20, 397, TRUE
	setmetatile 3, 20, 398, TRUE
	setmetatile 4, 20, 399, TRUE
	setmetatile 5, 20, 400, TRUE
	setmetatile 6, 20, 401, TRUE
	setmetatile 7, 20, 198, TRUE
	setmetatile 8, 20, 402, TRUE
	setmetatile 15, 20, 403, TRUE
	setmetatile 3, 21, 372, TRUE
	setmetatile 4, 21, 404, TRUE
	setmetatile 5, 21, 405, TRUE
	setmetatile 6, 21, 406, TRUE
	setmetatile 7, 21, 407, TRUE
	setmetatile 8, 21, 408, TRUE
	setmetatile 3, 22, 409, FALSE
	setmetatile 4, 22, 173, FALSE
	setmetatile 5, 22, 218, TRUE
	setmetatile 6, 22, 219, TRUE
	setmetatile 7, 22, 323, FALSE
	setmetatile 8, 22, 410, FALSE
	setmetatile 3, 23, 411, FALSE
	setmetatile 4, 23, 159, FALSE
	setmetatile 5, 23, 211, TRUE
	setmetatile 6, 23, 212, TRUE
	setmetatile 7, 23, 158, FALSE
	setmetatile 8, 23, 411, FALSE
	setmetatile 3, 24, 152, FALSE
	setmetatile 4, 24, 152, FALSE
	setmetatile 5, 24, 153, TRUE
	setmetatile 6, 24, 154, TRUE
	setmetatile 7, 24, 155, FALSE
	setmetatile 8, 24, 152, FALSE
	setmetatile 3, 25, 177, TRUE
	setmetatile 4, 25, 414, TRUE
	setmetatile 5, 25, 175, TRUE
	setmetatile 6, 25, 179, TRUE
	setmetatile 7, 25, 327, TRUE
	setmetatile 8, 25, 176, TRUE
	setmetatile 3, 26, 416, TRUE
	setmetatile 4, 26, 417, TRUE
	setmetatile 5, 26, 187, TRUE
	setmetatile 6, 26, 200, TRUE
	setmetatile 7, 26, 329, TRUE
	setmetatile 8, 26, 418, TRUE
	setmetatile 3, 27, 201, TRUE
	setmetatile 4, 27, 421, FALSE
	setmetatile 5, 27, 422, FALSE
	setmetatile 6, 27, 423, FALSE
	setmetatile 7, 27, 424, FALSE
	setmetatile 8, 27, 361, TRUE
	setmetatile 3, 28, 428, FALSE
	setmetatile 4, 28, 152, FALSE
	setmetatile 5, 28, 170, FALSE
	setmetatile 6, 28, 171, FALSE
	setmetatile 7, 28, 152, FALSE
	setmetatile 8, 28, 428, FALSE
	return

Smeltkroes_Gym_Dicht3_0:
	setmetatile 2, 14, 281, TRUE
	setmetatile 9, 17, 340, FALSE
	setmetatile 10, 17, 159, FALSE
	setmetatile 11, 17, 156, TRUE
	setmetatile 12, 17, 157, TRUE
	setmetatile 13, 17, 163, FALSE
	setmetatile 14, 17, 340, FALSE
	setmetatile 9, 18, 152, FALSE
	setmetatile 10, 18, 152, FALSE
	setmetatile 11, 18, 156, TRUE
	setmetatile 12, 18, 157, TRUE
	setmetatile 13, 18, 152, FALSE
	setmetatile 14, 18, 152, FALSE
	setmetatile 9, 19, 177, TRUE
	setmetatile 10, 19, 179, TRUE
	setmetatile 11, 19, 231, TRUE
	setmetatile 12, 19, 232, TRUE
	setmetatile 13, 19, 180, TRUE
	setmetatile 14, 19, 176, TRUE
	setmetatile 9, 20, 328, TRUE
	setmetatile 10, 20, 200, TRUE
	setmetatile 11, 20, 239, TRUE
	setmetatile 12, 20, 240, TRUE
	setmetatile 13, 20, 193, TRUE
	setmetatile 14, 20, 308, TRUE
	setmetatile 9, 21, 253, TRUE
	setmetatile 10, 21, 140, FALSE
	setmetatile 11, 21, 250, TRUE
	setmetatile 12, 21, 251, TRUE
	setmetatile 13, 21, 252, FALSE
	setmetatile 14, 21, 138, TRUE
	setmetatile 9, 22, 320, FALSE
	setmetatile 10, 22, 152, FALSE
	setmetatile 11, 22, 259, TRUE
	setmetatile 12, 22, 260, TRUE
	setmetatile 13, 22, 152, FALSE
	setmetatile 14, 22, 320, FALSE
	setmetatile 15, 26, 328, TRUE
	return

Smeltkroes_Gym_Half3_0:
	setmetatile 2, 14, 126, TRUE
	setmetatile 9, 17, 164, FALSE
	setmetatile 10, 17, 165, FALSE
	setmetatile 11, 17, 166, TRUE
	setmetatile 12, 17, 167, TRUE
	setmetatile 13, 17, 168, FALSE
	setmetatile 14, 17, 169, FALSE
	setmetatile 9, 18, 172, FALSE
	setmetatile 10, 18, 173, FALSE
	setmetatile 11, 18, 166, TRUE
	setmetatile 12, 18, 167, TRUE
	setmetatile 13, 18, 172, FALSE
	setmetatile 14, 18, 173, FALSE
	setmetatile 9, 19, 181, TRUE
	setmetatile 10, 19, 182, TRUE
	setmetatile 11, 19, 183, TRUE
	setmetatile 12, 19, 184, TRUE
	setmetatile 13, 19, 464, FALSE
	setmetatile 14, 19, 186, TRUE
	setmetatile 9, 20, 194, TRUE
	setmetatile 10, 20, 195, TRUE
	setmetatile 11, 20, 196, TRUE
	setmetatile 12, 20, 197, TRUE
	setmetatile 13, 20, 465, TRUE
	setmetatile 14, 20, 199, TRUE
	setmetatile 9, 21, 204, TRUE
	setmetatile 10, 21, 205, FALSE
	setmetatile 11, 21, 466, FALSE
	setmetatile 12, 21, 467, FALSE
	setmetatile 13, 21, 208, TRUE
	setmetatile 14, 21, 209, TRUE
	setmetatile 9, 22, 213, FALSE
	setmetatile 10, 22, 173, FALSE
	setmetatile 11, 22, 468, FALSE
	setmetatile 12, 22, 469, FALSE
	setmetatile 13, 22, 172, FALSE
	setmetatile 14, 22, 216, FALSE
	setmetatile 15, 26, 242, TRUE
	return

Smeltkroes_Gym_Vol3_0:
	setmetatile 13, 18, 174, FALSE
	setmetatile 13, 19, 185, FALSE
	setmetatile 13, 20, 198, TRUE
	setmetatile 11, 21, 206, FALSE
	setmetatile 12, 21, 207, FALSE
	setmetatile 11, 22, 214, FALSE
	setmetatile 12, 22, 215, FALSE
	return

Smeltkroes_Gym_Dicht3_1:
	setmetatile 8, 14, 131, TRUE
	setmetatile 9, 23, 222, FALSE
	setmetatile 10, 23, 159, FALSE
	setmetatile 11, 23, 156, TRUE
	setmetatile 12, 23, 157, TRUE
	setmetatile 13, 23, 163, FALSE
	setmetatile 14, 23, 222, FALSE
	setmetatile 9, 24, 152, FALSE
	setmetatile 10, 24, 152, FALSE
	setmetatile 11, 24, 156, TRUE
	setmetatile 12, 24, 157, TRUE
	setmetatile 13, 24, 152, FALSE
	setmetatile 14, 24, 152, FALSE
	setmetatile 9, 25, 175, TRUE
	setmetatile 10, 25, 179, TRUE
	setmetatile 11, 25, 231, TRUE
	setmetatile 12, 25, 232, TRUE
	setmetatile 13, 25, 180, TRUE
	setmetatile 14, 25, 176, TRUE
	setmetatile 9, 26, 187, TRUE
	setmetatile 10, 26, 200, TRUE
	setmetatile 11, 26, 239, TRUE
	setmetatile 12, 26, 240, TRUE
	setmetatile 13, 26, 193, TRUE
	setmetatile 14, 26, 241, TRUE
	setmetatile 9, 27, 249, FALSE
	setmetatile 10, 27, 149, FALSE
	setmetatile 11, 27, 250, TRUE
	setmetatile 12, 27, 251, TRUE
	setmetatile 13, 27, 252, FALSE
	setmetatile 14, 27, 144, TRUE
	setmetatile 9, 28, 258, FALSE
	setmetatile 10, 28, 152, FALSE
	setmetatile 11, 28, 259, TRUE
	setmetatile 12, 28, 260, TRUE
	setmetatile 13, 28, 152, FALSE
	setmetatile 14, 28, 258, FALSE
	return

Smeltkroes_Gym_Half3_1:
	setmetatile 8, 14, 391, TRUE
	setmetatile 9, 23, 412, FALSE
	setmetatile 10, 23, 165, FALSE
	setmetatile 11, 23, 166, TRUE
	setmetatile 12, 23, 167, TRUE
	setmetatile 13, 23, 168, FALSE
	setmetatile 14, 23, 413, FALSE
	setmetatile 9, 24, 172, FALSE
	setmetatile 10, 24, 173, FALSE
	setmetatile 11, 24, 166, TRUE
	setmetatile 12, 24, 167, TRUE
	setmetatile 13, 24, 172, FALSE
	setmetatile 14, 24, 173, FALSE
	setmetatile 9, 25, 415, TRUE
	setmetatile 10, 25, 182, TRUE
	setmetatile 11, 25, 183, TRUE
	setmetatile 12, 25, 184, TRUE
	setmetatile 13, 25, 464, FALSE
	setmetatile 14, 25, 186, TRUE
	setmetatile 9, 26, 419, TRUE
	setmetatile 10, 26, 195, TRUE
	setmetatile 11, 26, 196, TRUE
	setmetatile 12, 26, 197, TRUE
	setmetatile 13, 26, 465, TRUE
	setmetatile 14, 26, 420, TRUE
	setmetatile 9, 27, 425, FALSE
	setmetatile 10, 27, 426, FALSE
	setmetatile 11, 27, 466, FALSE
	setmetatile 12, 27, 467, FALSE
	setmetatile 13, 27, 208, TRUE
	setmetatile 14, 27, 427, TRUE
	setmetatile 9, 28, 429, FALSE
	setmetatile 10, 28, 173, FALSE
	setmetatile 11, 28, 468, FALSE
	setmetatile 12, 28, 469, FALSE
	setmetatile 13, 28, 172, FALSE
	setmetatile 14, 28, 430, FALSE
	return

Smeltkroes_Gym_Vol3_1:
	setmetatile 13, 24, 174, FALSE
	setmetatile 13, 25, 185, FALSE
	setmetatile 13, 26, 198, TRUE
	setmetatile 11, 27, 206, FALSE
	setmetatile 12, 27, 207, FALSE
	setmetatile 11, 28, 214, FALSE
	setmetatile 12, 28, 215, FALSE
	return

Smeltkroes_Gym_Laad3_1:
	setmetatile 2, 14, 281, TRUE
	setmetatile 8, 14, 391, TRUE
	setmetatile 9, 17, 340, FALSE
	setmetatile 10, 17, 159, FALSE
	setmetatile 11, 17, 156, TRUE
	setmetatile 12, 17, 157, TRUE
	setmetatile 13, 17, 163, FALSE
	setmetatile 14, 17, 340, FALSE
	setmetatile 9, 18, 152, FALSE
	setmetatile 10, 18, 152, FALSE
	setmetatile 11, 18, 156, TRUE
	setmetatile 12, 18, 157, TRUE
	setmetatile 13, 18, 152, FALSE
	setmetatile 14, 18, 152, FALSE
	setmetatile 9, 19, 177, TRUE
	setmetatile 10, 19, 179, TRUE
	setmetatile 11, 19, 231, TRUE
	setmetatile 12, 19, 232, TRUE
	setmetatile 13, 19, 180, TRUE
	setmetatile 14, 19, 176, TRUE
	setmetatile 9, 20, 328, TRUE
	setmetatile 10, 20, 200, TRUE
	setmetatile 11, 20, 239, TRUE
	setmetatile 12, 20, 240, TRUE
	setmetatile 13, 20, 193, TRUE
	setmetatile 14, 20, 308, TRUE
	setmetatile 9, 21, 253, TRUE
	setmetatile 10, 21, 140, FALSE
	setmetatile 11, 21, 250, TRUE
	setmetatile 12, 21, 251, TRUE
	setmetatile 13, 21, 252, FALSE
	setmetatile 14, 21, 138, TRUE
	setmetatile 9, 22, 320, FALSE
	setmetatile 10, 22, 152, FALSE
	setmetatile 11, 22, 259, TRUE
	setmetatile 12, 22, 260, TRUE
	setmetatile 13, 22, 152, FALSE
	setmetatile 14, 22, 320, FALSE
	setmetatile 9, 23, 412, FALSE
	setmetatile 10, 23, 165, FALSE
	setmetatile 11, 23, 166, TRUE
	setmetatile 12, 23, 167, TRUE
	setmetatile 13, 23, 168, FALSE
	setmetatile 14, 23, 413, FALSE
	setmetatile 9, 24, 172, FALSE
	setmetatile 10, 24, 173, FALSE
	setmetatile 11, 24, 166, TRUE
	setmetatile 12, 24, 167, TRUE
	setmetatile 13, 24, 174, FALSE
	setmetatile 14, 24, 173, FALSE
	setmetatile 9, 25, 415, TRUE
	setmetatile 10, 25, 182, TRUE
	setmetatile 11, 25, 183, TRUE
	setmetatile 12, 25, 184, TRUE
	setmetatile 13, 25, 185, FALSE
	setmetatile 14, 25, 186, TRUE
	setmetatile 9, 26, 419, TRUE
	setmetatile 10, 26, 195, TRUE
	setmetatile 11, 26, 196, TRUE
	setmetatile 12, 26, 197, TRUE
	setmetatile 13, 26, 198, TRUE
	setmetatile 14, 26, 420, TRUE
	setmetatile 15, 26, 328, TRUE
	setmetatile 9, 27, 425, FALSE
	setmetatile 10, 27, 426, FALSE
	setmetatile 11, 27, 206, FALSE
	setmetatile 12, 27, 207, FALSE
	setmetatile 13, 27, 208, TRUE
	setmetatile 14, 27, 427, TRUE
	setmetatile 9, 28, 429, FALSE
	setmetatile 10, 28, 173, FALSE
	setmetatile 11, 28, 214, FALSE
	setmetatile 12, 28, 215, FALSE
	setmetatile 13, 28, 172, FALSE
	setmetatile 14, 28, 430, FALSE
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

