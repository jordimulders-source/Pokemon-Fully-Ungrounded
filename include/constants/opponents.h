#ifndef GUARD_CONSTANTS_OPPONENTS_H
#define GUARD_CONSTANTS_OPPONENTS_H

#include "constants/battle_partner.h"
#include "constants/opponents_frlg.h"

// Fully Ungrounded: de trainers van Hoenn en Ungrounded zijn eruit (Jordi, 27 dec), behalve Keccles en Sick Blik.
// Elk nummer onder 1200 dat hier niet staat, is vrij; elk nummer heeft een eigen vlag in de save, dus een nummer
// dat in gebruik is niet wijzigen. sielo_wereld.py deelt zelf vrije nummers uit.
#define TRAINER_NONE                          0
#define TRAINER_KLUNP                       2 // Fully Ungrounded: Bleb Florp
#define TRAINER_FLOYL                       3 // Fully Ungrounded: Bleb Florp
#define TRAINER_SLUNK                       4 // Fully Ungrounded: Bleb Florp
#define TRAINER_OOUMP                       5 // Fully Ungrounded: Bleb Florp
#define TRAINER_KECCLES_FRONTIER            853 // Project Grounded: Keccles op het Battle Frontier-eiland (post-game, Marshadow; was TRAINER_BRENDAN_PLACEHOLDER)
#define TRAINER_KECCLES_1                   859 // Project Grounded: Keccles de Kecleon (strand Route 115)
#define TRAINER_KECCLES_2                   860 // Project Grounded: Keccles, onzichtbaar voor de Fortree Gym
#define TRAINER_KECCLES_3                       871 // Project Grounded: Route 136
#define TRAINER_SICKBLIK_DEV                1185 // Project Grounded: SickBlik als developer op bugjacht (dagrotatie Mauville/Fortree/Lilycove/Pacifidlog)

// SIELO-TESTKAARTEN BEGIN (sielo_wereld.py)
#define TRAINER_SIELO_BENITO                       1090
#define TRAINER_SIELO_INES                         1091
#define TRAINER_SIELO_MATEO                        1092
#define TRAINER_SIELO_NILO                         1194
#define TRAINER_SIELO_TOMAS                        1093
#define TRAINER_SIELO_ALMA                         1193
#define TRAINER_SIELO_BETO                         1192
#define TRAINER_SIELO_PALOMA                       1094
#define TRAINER_SIELO_ABUNDIO                      1190
#define TRAINER_SIELO_RUFINO                       1095
#define TRAINER_SIELO_ANSELMO                      1191
#define TRAINER_SIELO_BRUNO                        1097
#define TRAINER_SIELO_EMILIO                       1098
#define TRAINER_SIELO_DEMETRIO                     1189
#define TRAINER_SIELO_LORENZO                      1188
#define TRAINER_SIELO_NOEMI                        1187
#define TRAINER_SIELO_RAMON                        1099
#define TRAINER_SIELO_FAUSTO                       1107
#define TRAINER_SIELO_ELENA                        1108
#define TRAINER_SIELO_ABEL                         1109
#define TRAINER_SIELO_SEVERO                       1124
#define TRAINER_SIELO_RENATA                       1125
#define TRAINER_SIELO_NESTOR                       1126
#define TRAINER_SIELO_ISIDRO                       1127
#define TRAINER_SIELO_EVELIO                       1128
#define TRAINER_SIELO_LEANDRO                      1129
#define TRAINER_SIELO_MARISOL                      1144
#define TRAINER_SIELO_OCTAVIO                      1159
#define TRAINER_SIELO_EVARISTO                     1160
#define TRAINER_SIELO_NOELIA                       1161
#define TRAINER_SIELO_HILARIO                      1162
#define TRAINER_SIELO_BALTASAR                     1163
#define TRAINER_SIELO_ROCIO                        1164
#define TRAINER_SIELO_DAMASO                       1165
#define TRAINER_SIELO_LISANDRO                     1166
#define TRAINER_SIELO_GASPAR                       1167
#define TRAINER_SIELO_YOLANDA                      1168
#define TRAINER_SIELO_TADEO                        1169
#define TRAINER_SIELO_ANIBAL                       1180
#define TRAINER_SIELO_CATALINA                     1181
#define TRAINER_SIELO_ZERO                         1182
#define TRAINER_SIELO_EZEQUIEL                     1183
#define TRAINER_SIELO_FERMIN                       1195
#define TRAINER_SIELO_ELADIO                       1196
#define TRAINER_SIELO_GRACIELA                     1197
#define TRAINER_SIELO_ANSELM                       1198
#define TRAINER_SIELO_TEODORO                      1199
#define TRAINER_SIELO_AMPARO                       1016
#define TRAINER_SIELO_CANDIDO                      1017
#define TRAINER_SIELO_JOAQUIN                      1018
#define TRAINER_SIELO_CELESTE                      1019
#define TRAINER_SIELO_PRUDENCIO                    1026
#define TRAINER_SIELO_LEOCADIO                     1027
#define TRAINER_SIELO_WENCESLAO                    1028
#define TRAINER_SIELO_TEOFILO                      1029
#define TRAINER_SIELO_AMBROSIO                     1049
#define TRAINER_SIELO_VALERIO                      1055
#define TRAINER_SIELO_EULALIA                      1056
#define TRAINER_SIELO_PABLITO                      1057
#define TRAINER_SIELO_RAMIRO                       1058
#define TRAINER_SIELO_AURORA                       1059
#define TRAINER_SIELO_FILOMENA                     1068
#define TRAINER_SIELO_CRISPIN                      1069
#define TRAINER_SIELO_EMPERATRIZ                   1082
#define TRAINER_SIELO_PRIMITIVO                    1083
#define TRAINER_SIELO_SANTIAGO                     1084
#define TRAINER_SIELO_AURELIO                      1085
#define TRAINER_SIELO_PERPETUA                     1086
#define TRAINER_SIELO_HIPOLITO                     1087
#define TRAINER_SIELO_MAXIMO                       1088
#define TRAINER_SIELO_NUBLADO                      1123
#define TRAINER_SIELO_TORMENTA                     1122
#define TRAINER_SIELO_PLACIDO                      1186
#define TRAINER_SIELO_SALOME                       1184
#define TRAINER_SIELO_EUSEBIO                      1179
#define TRAINER_SIELO_JOAO                         1154
#define TRAINER_SIELO_BIA                          1153
#define TRAINER_SIELO_CAETANO                      1152
#define TRAINER_SIELO_IRACEMA                      1151
#define TRAINER_SIELO_ZECA                         1150
#define TRAINER_SIELO_LUANA                        1149
#define TRAINER_SIELO_OTAVIO                       1148
#define TRAINER_SIELO_DALVA                        1147
#define TRAINER_SIELO_TINO                         1146
#define TRAINER_SIELO_NINA                         1145
#define TRAINER_SIELO_RAFINHA                      1143
#define TRAINER_SIELO_CELIA                        1142
#define TRAINER_SIELO_CRISANTO                     1178
#define TRAINER_SIELO_HERMINIA                     1177
#define TRAINER_SIELO_NANDO                        1176
#define TRAINER_SIELO_HERNANDO                     1137
#define TRAINER_SIELO_CASIMIRO                     1141
#define TRAINER_SIELO_OFELIA                       1140
#define TRAINER_SIELO_TEODULO                      1136
#define TRAINER_SIELO_REMIGIO                      1139
#define TRAINER_SIELO_MARTINA                      1135
#define TRAINER_SIELO_ANACLETO                     1134
#define TRAINER_SIELO_LEOCADIA                     1138
#define TRAINER_SIELO_WILHELMINA                   1175
#define TRAINER_SIELO_SOEKI                        1174
#define TRAINER_SIELO_MAIKEL                       1173
#define TRAINER_SIELO_RADJESH                      1172
#define TRAINER_SIELO_TJON                         1171
#define TRAINER_SIELO_QUILLEN                      1170
#define TRAINER_SIELO_NOVA                         1158
#define TRAINER_SIELO_COSIMO                       1157
#define TRAINER_SIELO_LUCERO                       1156
#define TRAINER_SIELO_ESTRELLA                     1155
#define TRAINER_SIELO_NAZARIO                      1133
#define TRAINER_SIELO_EPIFANIO                     1132
#define TRAINER_SIELO_CANDELA                      1131
#define TRAINER_SIELO_FULGENCIO                    1130
// SIELO-TESTKAARTEN EIND

// Er is een vlag per trainer; MAX_TRAINERS_COUNT verhogen kost extra ruimte in de save.
#define TRAINERS_COUNT_EMERALD                      1200
#define MAX_TRAINERS_COUNT_EMERALD                  1200

#if IS_FRLG
#define TRAINERS_COUNT                      TRAINERS_COUNT_FRLG
#define MAX_TRAINERS_COUNT                  MAX_TRAINERS_COUNT_FRLG
#else
#define TRAINERS_COUNT                      TRAINERS_COUNT_EMERALD
#define MAX_TRAINERS_COUNT                  MAX_TRAINERS_COUNT_EMERALD
#endif
#define TRAINER_PARTNER(partner)           (MAX_TRAINERS_COUNT + partner)

#endif  // GUARD_CONSTANTS_OPPONENTS_H
