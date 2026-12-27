#ifndef GUARD_NEXUS_DIALOGUE_H
#define GUARD_NEXUS_DIALOGUE_H
bool32 NexusDialogue_Begin(bool32 named);
void NexusDialogue_End(void);
void NexusDialogue_Update(void);
bool32 NexusDialogue_Active(void);
bool32 NexusDialogue_Named(void);
void NexusDialogue_LoadTextPalette(void);
bool32 NexusDialogue_CinematicPrepare(void);
void NexusDialogue_CinematicVisible(bool32 visible);
void NexusDialogue_CinematicFree(void);
#endif
