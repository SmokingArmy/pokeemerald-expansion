#ifndef GUARD_DIFFICULTY_H
#define GUARD_DIFFICULTY_H

#include "constants/difficulty.h"
#include "script.h"

// What the player picked (gSaveBlock2Ptr->optionsDifficulty). Works on the normal parties,
// so there are no second and third party tables in the ROM.
enum { PLAY_NORMAL, PLAY_EASY, PLAY_HARD, PLAY_COUNT };
u32 PlayDifficulty(void);
u32 PlayDifficultyTrainerLevel(u32 level);
u64 PlayDifficultyAiFlags(u64 flags);
void Script_SetPlayDifficulty(void);

enum DifficultyLevel GetCurrentDifficultyLevel(void);
void SetCurrentDifficultyLevel(enum DifficultyLevel);

enum DifficultyLevel GetBattlePartnerDifficultyLevel(u16);
enum DifficultyLevel GetTrainerDifficultyLevel(u16);
void Script_IncreaseDifficulty(void);
void Script_DecreaseDifficulty(void);
void Script_GetDifficulty(void);
void Script_SetDifficulty(struct ScriptContext *);

#endif // GUARD_DIFFICULTY_H
