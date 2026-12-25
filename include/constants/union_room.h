#ifndef GUARD_CONSTANTS_UNION_ROOM_H
#define GUARD_CONSTANTS_UNION_ROOM_H

// Fully Ungrounded: de Union Room is weg. Wat blijft, gebruiken nog de virtuele objecten
// (event_object_movement.c) en de klassen voor link-tegenstanders in de gevechtsmotor.

#define UNION_ROOM_SPAWN_NONE 0
#define UNION_ROOM_SPAWN_IN   1
#define UNION_ROOM_SPAWN_OUT  2

// The number of possible trainer classes for a trainer of a given gender in the Union Room.
// This value is necessarily a power of 2 because of the way it's treated in GetUnionRoomTrainerPic / GetUnionRoomTrainerClass
#define NUM_UNION_ROOM_CLASSES (1 << 3) // 8

#endif //GUARD_CONSTANTS_UNION_ROOM_H
