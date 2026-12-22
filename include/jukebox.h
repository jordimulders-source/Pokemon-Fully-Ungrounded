#ifndef GUARD_JUKEBOX_H
#define GUARD_JUKEBOX_H

extern u16 gJukeboxSong; // speelt door in de overworld; 0 = gewone kaartmuziek

void CB2_OpenJukebox(void);
u16 Jukebox_OverrideMusic(u16 mapMusic);
void Jukebox_RestartIfEnded(void);

#endif // GUARD_JUKEBOX_H
