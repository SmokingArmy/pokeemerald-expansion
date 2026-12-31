#ifndef GUARD_LUMINEX_H
#define GUARD_LUMINEX_H

struct BoxPokemon *GetKeptLuminex(void);
void Luminex_Find(void);
void Luminex_Take(void);
void Luminex_FieldOn(void);
void Luminex_FieldOff(void);
void Luminex_KeepField(u32 localId);
void Luminex_GiveBack(void);
void Luminex_MakeRoom(void);
void Debug_StoryTeam(void);
void Debug_StoryLuminex(void);
void House_DrawPieces(void);

#endif // GUARD_LUMINEX_H
