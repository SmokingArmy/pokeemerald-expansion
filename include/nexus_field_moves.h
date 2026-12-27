#ifndef GUARD_NEXUS_FIELD_MOVES_H
#define GUARD_NEXUS_FIELD_MOVES_H
#include "field_move.h"
#include "pokemon.h"
#include "constants/moves.h"

// Read only: same move-slot order and first visible field mapping as the native party menu.
static inline u8 NexusCollectFieldMoves(struct Pokemon *mon, enum FieldMove out[MAX_MON_MOVES])
{
    u8 i, count=0;
    if (!GetMonData(mon, MON_DATA_SPECIES) || GetMonData(mon, MON_DATA_IS_EGG)
        || GetMonData(mon, MON_DATA_SANITY_IS_BAD_EGG)) return 0;
    for (i=0; i<MAX_MON_MOVES; i++)
    {
        enum Move move=GetMonData(mon, MON_DATA_MOVE1+i);
        if (move==MOVE_NONE) continue;
        for (enum FieldMove field=0; field<FIELD_MOVES_COUNT; field++)
        {
            if (FieldMove_GetMoveId(field)!=move || !FieldMove_IsVisible(field)) continue;
            if (gFieldMoveInfo[field].fieldMoveFunc != NULL)
            {
                u8 j;
                for (j=0;j<count;j++) if (out[j]==field) break;
                if (j==count) out[count++]=field;
            }
            break;
        }
    }
    return count;
}
static inline bool8 NexusFieldMoveAllowed(struct Pokemon *mon, enum FieldMove field)
{
    enum FieldMove list[MAX_MON_MOVES];
    u8 count;
    if ((u32)field>=FIELD_MOVES_COUNT) return FALSE;
    count=NexusCollectFieldMoves(mon,list);
    for (u8 i=0;i<count;i++) if(list[i]==field) return IsFieldMoveUnlocked(field);
    return FALSE;
}
// Initializes the ORIGINAL party UI and dispatches its original field-move handler.
// No script, map, badge, or effect state is written by the Nexus UI.
void NexusPartyStartFieldMove(u8 slot, enum FieldMove field, u32 personality, u32 otId);
#endif
