"""The black house of Stillworld, engine side: pieces of worlds that fly home, LUMINEX comes back, the man with the hat"""
import sys,json,re,os,pickle;sys.path[:0]=['/home/claude/w/house','/home/claude/w/tunnel','/home/claude/w']
import numpy as np,picmap,sev
from PIL import Image
from coast_helpers import *
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def need(s,a,b,n=1):assert a in s,a;return s if b in s else s.replace(a,b,n)
ZH=pickle.load(open('/home/claude/w/house/house.pkl','rb'));ZC=pickle.load(open('/home/claude/w/house/control.pkl','rb'))
picmap.write(ZH,'StillHouse','still_house','LAYOUT_STILL_HOUSE');picmap.write(ZC,'StillControl','still_control','LAYOUT_STILL_CONTROL')
raw=lambda z,x,y:int(z['g'][y,x]);low=lambda z,x,y:raw(z,x,y)&0x3FF
# ---- his pictures
a,p=sev.small();P=sev.save(a,p,R+'graphics/object_events/pics/people/multiverse_test/sevrin.png');open(R+'graphics/object_events/palettes/sevrin.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in P))
a,p=sev.big();sev.save(a,p,R+'graphics/trainers/front_pics/sevrin.png')
s=rd('src/data/graphics/trainers.h')
if 'Sevrin' not in s:
    b='\n'.join(l for l in s.split('\n') if '_DragonLeader[]' in l);s=need(s,b,b+'\n'+b.replace('DragonLeader','Sevrin').replace('dragon_leader','sevrin'));i=s.index('    [TRAINER_PIC_DRAGON_LEADER] =');j=s.index('    },\n',i)+7;s=s[:j]+s[i:j].replace('DRAGON_LEADER','SEVRIN').replace('DragonLeader','Sevrin')+s[j:];wr('src/data/graphics/trainers.h',s)
ed('include/constants/trainers.h',('    TRAINER_PIC_COUNT,\n','    TRAINER_PIC_SEVRIN,\n    TRAINER_PIC_COUNT,\n'))
ed('include/constants/event_objects.h',('    OBJ_EVENT_GFX_MIRROR_DAD,\n','    OBJ_EVENT_GFX_MIRROR_DAD,\n    OBJ_EVENT_GFX_SEVRIN,\n'),('#define OBJ_EVENT_PAL_TAG_MIRROR_FEATHER 0x1abb\n','#define OBJ_EVENT_PAL_TAG_MIRROR_FEATHER 0x1abb\n#define OBJ_EVENT_PAL_TAG_SEVRIN 0x1abc\n'))
D='src/data/object_events/'
s=rd(D+'object_event_graphics.h')
if 'Sevrin' not in s:wr(D+'object_event_graphics.h',s.rstrip()+'\n\nconst u32 gObjectEventPic_Sevrin[] = INCGFX_U32("graphics/object_events/pics/people/multiverse_test/sevrin.png", ".4bpp", "-mwidth 4 -mheight 4");\nconst u16 gObjectEventPal_Sevrin[] = INCGFX_U16("graphics/object_events/palettes/sevrin.pal", ".gbapal");\n')
s=rd(D+'object_event_pic_tables.h')
if 'Sevrin' not in s:a='static const struct SpriteFrameImage sPicTable_DragonLeader[] = {\n    overworld_ascending_frames(gObjectEventPic_DragonLeader, 4, 4),\n};\n';wr(D+'object_event_pic_tables.h',need(s,a,a+a.replace('DragonLeader','Sevrin')))
s=rd(D+'object_event_graphics_info.h')
if 'Sevrin' not in s:i=s.index('const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_DragonLeader');j=s.index('};\n',i)+3;wr(D+'object_event_graphics_info.h',s[:j]+s[i:j].replace('DragonLeader','Sevrin').replace('DRAGON_LEADER','SEVRIN')+s[j:])
ed(D+'object_event_graphics_info_pointers.h',('extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_MirrorDad;\n','extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_MirrorDad;\nextern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_Sevrin;\n'),('    [OBJ_EVENT_GFX_MIRROR_DAD] = &gObjectEventGraphicsInfo_MirrorDad,\n','    [OBJ_EVENT_GFX_MIRROR_DAD] = &gObjectEventGraphicsInfo_MirrorDad,\n    [OBJ_EVENT_GFX_SEVRIN] = &gObjectEventGraphicsInfo_Sevrin,\n'))
ed('src/event_object_movement.c',('    {gObjectEventPal_MirrorDad, OBJ_EVENT_PAL_TAG_MIRROR_DAD},\n','    {gObjectEventPal_MirrorDad, OBJ_EVENT_PAL_TAG_MIRROR_DAD},\n    {gObjectEventPal_Sevrin, OBJ_EVENT_PAL_TAG_SEVRIN},\n'))
# ---- the pieces
import importlib.util
PC=[('SNOW',3,18),('NEON',3,30),('BEACH',22,30),('EVER',22,18)]      # the newest first
wr('src/data/still_house.h','// Written by docs/build_scripts/house: the pieces of other worlds, in the order in which they can be let go\n#define PIECE_WIDTH  8\n#define PIECE_HEIGHT 7\n#define PIECE_FLOOR  0x%X\n\nstatic const u8 sPieces[][2] = {%s};\n'%(raw(ZH,3,46),', '.join('{%d, %d}'%(x,y) for _,x,y in PC)))
s=rd('src/luminex.c')
if 'Luminex_GiveBack' not in s:
    s=need(s,'#include "event_object_movement.h"\n','#include "event_object_movement.h"\n#include "fieldmap.h"\n');s=need(s,'#include "pokemon_storage_system.h"\n','#include "pokemon_storage_system.h"\n#include "script_pokemon_util.h"\n')
    s=need(s,'// ---- the field that closes around it\n','''#define RETURN_LEVEL 60 // all the light that was fed to it has made it strong

// callnative. VAR_RESULT: TRUE it is back in the party, FALSE there is no room for it
void Luminex_GiveBack(void)
{
    struct BoxPokemon *kept = GetKeptLuminex();
    struct Pokemon *mon;
    u32 species;

    CalculatePlayerPartyCount();
    gSpecialVar_Result = FALSE;
    if (gPartiesCount[B_TRAINER_PLAYER] >= PARTY_SIZE)
        return;
    gSpecialVar_Result = TRUE;
    if (!IsOne(kept, SPECIES_LUMINEX)) // the one from the lab
    {
        ScriptGiveMon(SPECIES_LUMINEX, RETURN_LEVEL, ITEM_NONE);
        gSpecialVar_Result = TRUE;
        return;
    }
    mon = &gParties[B_TRAINER_PLAYER][gPartiesCount[B_TRAINER_PLAYER]];
    BoxMonToMon(kept, mon);
    if (GetMonData(mon, MON_DATA_LEVEL) < RETURN_LEVEL)
    {
        species = GetMonData(mon, MON_DATA_SPECIES);
        SetMonData(mon, MON_DATA_EXP, &gExperienceTables[gSpeciesInfo[species].growthRate][RETURN_LEVEL]);
        CalculateMonStats(mon);
    }
    CpuFill32(0, kept, sizeof(*kept));
    CalculatePlayerPartyCount();
}

// callnative. The POKeMON in slot VAR_0x8004 goes to the PC. VAR_RESULT: did that work?
void Luminex_MakeRoom(void)
{
    struct Pokemon *mon = &gParties[B_TRAINER_PLAYER][gSpecialVar_0x8004];

    gSpecialVar_Result = FALSE;
    if (gSpecialVar_0x8004 >= PARTY_SIZE || CopyMonToPC(mon) != MON_GIVEN_TO_PC)
        return;
    ZeroMonData(mon);
    CompactPartySlots();
    CalculatePlayerPartyCount();
    gSpecialVar_Result = TRUE;
}

// ---- the black house: pieces of other worlds

#include "data/still_house.h"

// callnative. The first VAR_HOUSE_PIECES pieces have gone home: only the bare floor is left where they were
void House_DrawPieces(void)
{
    for (u32 i = 0; i < ARRAY_COUNT(sPieces); i++)
    {
        for (u32 y = sPieces[i][1]; y < sPieces[i][1] + PIECE_HEIGHT; y++)
        {
            for (u32 x = sPieces[i][0]; x < sPieces[i][0] + PIECE_WIDTH; x++)
            {
                u16 block = i < VarGet(VAR_HOUSE_PIECES) ? PIECE_FLOOR : gMapHeader.mapLayout->map[y * gMapHeader.mapLayout->width + x];

                gBackupMapLayout.map[(y + MAP_OFFSET) * gBackupMapLayout.width + x + MAP_OFFSET] = block;
            }
        }
    }
}

// ---- the field that closes around it
''')
    s=s.rstrip()+'''

// Every now and then in the black house: LUMINEX is held there until VAR_CROWN_STATE is 12
void Luminex_KeepField(u32 localId)
{
    u32 i, var = gSpecialVar_0x8004;
    u8 object;

    if (TryGetObjectEventIdByLocalIdAndMap(localId, gSaveBlock1Ptr->location.mapNum, gSaveBlock1Ptr->location.mapGroup, &object))
    {
        Luminex_FieldOff();
        return;
    }
    for (i = 0; i < MAX_SPRITES; i++)
        if (gSprites[i].inUse && gSprites[i].callback == SpriteCB_Field)
            return;
    gSpecialVar_0x8004 = localId;
    Luminex_FieldOn();
    gSpecialVar_0x8004 = var;
}
'''
    wr('src/luminex.c',s)
ed('include/luminex.h',('void Luminex_FieldOff(void);\n','void Luminex_FieldOff(void);\nvoid Luminex_KeepField(u32 localId);\nvoid Luminex_GiveBack(void);\nvoid Luminex_MakeRoom(void);\nvoid House_DrawPieces(void);\n'))
s=rd('src/multiverse_ambient.c')
if 'LAYOUT_STILL_HOUSE' not in s:
    s=need(s,'#include "jet_pads.h"\n','#include "jet_pads.h"\n#include "luminex.h"\n') if '#include "luminex.h"' not in s and '#include "jet_pads.h"\n' in s else s
    if '#include "luminex.h"' not in s:s=s.replace('#include "global.h"\n','#include "global.h"\n#include "luminex.h"\n',1)
    s=need(s,'    if (InMirrorWorld())\n        UpdateMirror();\n','    if (sAmbientClock % 16 == 1 && gMapHeader.mapLayoutId == LAYOUT_STILL_HOUSE && VarGet(VAR_CROWN_STATE) < 12)\n        Luminex_KeepField(1);\n    if (InMirrorWorld())\n        UpdateMirror();\n')
    s=need(s,'    if (sAmbientClock % 8 != 5 || !GetMapSpot(COLLECTOR_X,','    if (VarGet(VAR_CROWN_STATE) >= 15) // the machine has given it back\n        return;\n    if (sAmbientClock % 8 != 5 || !GetMapSpot(COLLECTOR_X,')
    s=need(s,'    case MAPSEC_STILLWORLD: // nothing flies here any more\n        return;\n','    case MAPSEC_STILLWORLD: // nothing flies here until the planet turns again\n        if (VarGet(VAR_CROWN_STATE) < 15)\n            return;\n        break;\n')
    s=need(s,'        GetMapSpot(136, 10, &x, &y, 0);\n','        if (gMapHeader.mapLayoutId == LAYOUT_STILL_CONTROL)\n            GetMapSpot(56, 16, &x, &y, 0);\n        else\n            GetMapSpot(136, 10, &x, &y, 0);\n')
    wr('src/multiverse_ambient.c',s)
s=rd('src/tileset_anims.c')
if 'sValleyDrift' not in s:
    s=need(s,'static void AnimateValley(const u32 *tiles)\n','static EWRAM_DATA u16 sValleyDrift = 0; // the sea of Stillworld, when it moves again\n\nstatic void AnimateValley(const u32 *tiles)\n');s=need(s,'    u32 x = ((s16)gTotalCameraPixelOffsetX >> 1) & (SKY_WIDTH * 8 - 1);\n    u32 y = ((s16)gTotalCameraPixelOffsetY >> 1) & (SKY_HEIGHT * 8 - 1);\n    u32 seen = 1 + x + y * 256;\n\n    if (seen == sMirrorSeen)\n        return;\n    sMirrorSeen = seen;\n    ShiftMirror(tiles','    u32 x = (((s16)gTotalCameraPixelOffsetX >> 1) + sValleyDrift) & (SKY_WIDTH * 8 - 1);\n    u32 y = ((s16)gTotalCameraPixelOffsetY >> 1) & (SKY_HEIGHT * 8 - 1);\n    u32 seen = 1 + x + y * 256;\n\n    if (seen == sMirrorSeen)\n        return;\n    sMirrorSeen = seen;\n    ShiftMirror(tiles')
    s=need(s,'static void TilesetAnim_Stillworld(u16 timer)\n{\n','static void TilesetAnim_Stillworld(u16 timer)\n{\n    if (VarGet(VAR_CROWN_STATE) >= 15 && timer % 8 == 0)\n        sValleyDrift++;\n')
    if '#include "event_data.h"' not in s:s=s.replace('#include "global.h"\n','#include "global.h"\n#include "event_data.h"\n',1)
    wr('src/tileset_anims.c',s)
ed('src/battle_setup.c',('    if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n        return BATTLE_ENVIRONMENT_STILLWORLD;\n','    if (gMapHeader.mapLayoutId == LAYOUT_STILLWORLD)\n        return BATTLE_ENVIRONMENT_STILLWORLD;\n    if (gMapHeader.mapLayoutId == LAYOUT_STILL_HOUSE)\n        return BATTLE_ENVIRONMENT_SERVICE_TUNNEL;\n    if (gMapHeader.mapLayoutId == LAYOUT_STILL_CONTROL)\n        return BATTLE_ENVIRONMENT_STILL_CONTROL;\n'))
ed('src/pokemon.c',('            trainerClass = GetTrainerClassFromId(TRAINER_BATTLE_PARAM.opponentA);\n\n        switch (trainerClass)\n        {\n        case TRAINER_CLASS_AQUA_LEADER:\n','            trainerClass = GetTrainerClassFromId(TRAINER_BATTLE_PARAM.opponentA);\n\n        if (TRAINER_BATTLE_PARAM.opponentA == TRAINER_SEVRIN)\n            return MUS_VS_RAYQUAZA;\n        switch (trainerClass)\n        {\n        case TRAINER_CLASS_AQUA_LEADER:\n'))
s=rd('include/constants/vars.h')
s=s.replace('10 stood in front of the round door\n','10 stood in front of the round door, 11 is in the black house, 12 LUMINEX is back, 13 it became OMNEXION, 14 beat SEVRIN, 15 the planet turns, 16 back at HQ, 17 was sent home, 18 has seen MOM\n');s=re.sub(r'#define VAR_ROUTE126_STATE( +)(0x\w+).*',r'#define VAR_HOUSE_PIECES                                 \2 // how many pieces of the black house have gone home (4: all)',s);assert 'VAR_HOUSE_PIECES' in s and '18 has seen' in s;wr('include/constants/vars.h',s)
free=open('/home/claude/w/free_flags.txt').read().split()[31:]
s=rd('include/constants/flags.h')
if 'FLAG_ITEM_HOUSE_1' not in s:i=s.rindex('#endif');wr('include/constants/flags.h',s[:i]+'// The black house\n'+''.join(f'#define FLAG_{k:<24}{v}\n' for k,v in zip(('ITEM_HOUSE_1','ITEM_HOUSE_2','MISSION_HOME_ACTIVE','MISSION_HOME_DONE'),free))+'\n'+s[i:])

# ---- his battle background
s=rd('src/data/battle_environment.h');m=re.search(r'    \[BATTLE_ENVIRONMENT_STILLWORLD\] =.*?\n    \},\n',s,re.S)[0]
if 'ENVIRONMENT_STILL_CONTROL]' not in s:
    t=m.replace('ENVIRONMENT_STILLWORLD]','ENVIRONMENT_STILL_CONTROL]').replace('(Stillworld)','(StillControl)').replace('Palette_Stillworld','Palette_StillControl').replace('_("Stillworld")','_("StillControl")').replace('MOVE_POWER_GEM','MOVE_PSYCHIC').replace('TYPE_ROCK','TYPE_PSYCHIC');wr('src/data/battle_environment.h',s.replace(m,m+t))
    for f in('src/data/graphics/battle_environment.h','include/graphics.h'):
        s=rd(f);b='\n'.join(l for l in s.split('\n') if '_Stillworld[' in l);assert b in s,f;wr(f,s.replace(b,b+'\n'+b.replace('_Stillworld[','_StillControl[').replace('/stillworld/','/still_control/')))
ed('include/constants/battle.h',('    BATTLE_ENVIRONMENT_STILLWORLD,\n','    BATTLE_ENVIRONMENT_STILLWORLD,\n    BATTLE_ENVIRONMENT_STILL_CONTROL,\n'))
