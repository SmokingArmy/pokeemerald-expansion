"""Room in the ROM, and the parts of the FireRed half of the engine that the jumps into Kanto need"""
import re,sys;R='/home/claude/repo/'
rd=lambda p:open(R+p).read()
def wr(p,s):open(R+p,'w').write(s)
def sub(p,a,b):
    s=rd(p)
    if b in s:return
    assert a in s,(p,a);wr(p,s.replace(a,b,1))
# ---- room
s=rd('src/bard_music.c')
if 'NO_BARD' not in s:
    i=s.index('#include "data/bard_music/pokemon.h"');j=s.index('};\n',s.index('sBardSoundTemplatesTable[EC_NUM_GROUPS]'))+3
    s=s[:i]+'#define NO_BARD TRUE // nobody sings in this game: the 170 KB of word sounds stay out of the ROM\n#if NO_BARD\nconst enum Species gNumBardWords_Species = SPECIES_NONE;\nconst enum Move gNumBardWords_Moves = MOVE_NONE;\n#else\n'+s[i:j]+'#endif\n'+s[j:]
    a=s.index('    u32 category;\n');b=s.index('    return *ptr;\n')
    s=s[:a]+'#if NO_BARD\n    return sEmptyPhonemeTemplate;\n#else\n'+s[a:b]+'    return *ptr;\n#endif\n'+s[b+17:];wr('src/bard_music.c',s)
s=rd('src/map_preview_screen.c')
if '#if MPS_ENABLE_MAP_PREVIEWS' not in s:
    i=s.index('static const u8 sViridianForestMapPreviewPalette');h='static const struct MapPreviewScreen sMapPreviewScreenData[MPS_COUNT] = {\n';j=s.index(h);k=s.index('\n};\n',j)
    s=s[:i]+'#if MPS_ENABLE_MAP_PREVIEWS\n'+s[i:j]+'#endif\n\n'+h+'#if MPS_ENABLE_MAP_PREVIEWS\n'+s[j+len(h):k]+'\n#endif'+s[k:];wr('src/map_preview_screen.c',s)
sub('src/intro.c','''                    CpuCopy16(&gMultiBootProgram_PokemonColosseum_Start, (void *)EWRAM_START, sizeof(gMultiBootProgram_PokemonColosseum_Start));
''','''                    // Pokemon Colosseum's program is not in this ROM, it took 160 KB
''')
wr('data/multiboot_pokemon_colosseum.s','''#include "constants/global.h"
	.section .rodata

gMultiBootProgram_PokemonColosseum_Start::
.if IS_FRLG
	.incbin "data/mb_colosseum.gba"
.endif
gMultiBootProgram_PokemonColosseum_End::
''')
# ---- layouts of FireRed inside this game
s=rd('tools/mapjson/mapjson.cpp')
if 'also_emerald' not in s:
    s=s.replace('''        if ((version == "emerald" && layout_version != "emerald")
         || (version == "firered" && layout_version != "frlg"))
            continue;''','''        if (((version == "emerald" && layout_version != "emerald")
         || (version == "firered" && layout_version != "frlg")) && !layout["also_emerald"].bool_value())
            continue;''').replace('''        if ((version == "emerald" && layout_version != "emerald") || (version == "firered" && layout_version != "frlg")) {
            text << "\\t.4byte NULL''','''        if (((version == "emerald" && layout_version != "emerald") || (version == "firered" && layout_version != "frlg")) && !layout["also_emerald"].bool_value()) {
            text << "\\t.4byte NULL''');assert s.count('also_emerald')==2;wr('tools/mapjson/mapjson.cpp',s)
import json
LAY=['LAYOUT_SAFFRON_CITY','LAYOUT_SILPH_CO_1F','LAYOUT_SILPH_CO_5F','LAYOUT_SILPH_CO_7F','LAYOUT_SILPH_CO_11F','LAYOUT_POKEMON_CENTER_1F_FRLG']
f=R+'data/layouts/layouts.json';j=json.load(open(f))
for l in j['layouts']:
    if l.get('id') in LAY:l['also_emerald']=True
json.dump(j,open(f,'w'),indent=2)
# ---- tilesets
M='#if !IS_FRLG // Kanto, for the jumps into another universe\n'
def block(p,names,rx):
    s=rd(p);s=s[:s.index(M)] if M in s else s
    s=s.rstrip()+'\n';body=''
    for n in names:
        m=re.search(rx%re.escape(n),s,re.S|re.M);assert m,(p,n);body+=m.group(0)+'\n'
    wr(p,s+'\n'+M+body+'#endif\n')
G=['Building_Frlg','General_Frlg','SaffronCity','PokemonCenter_Frlg','Condominiums'];MT=G[:4]+['SilphCo']
s=rd('src/data/tilesets/graphics.h');s=s[:s.index(M)].rstrip()+'\n' if M in s else s;b=''
for n in G:
    m=re.search(r'^const u32 gTilesetTiles_%s\[\].*?;\n'%n,s,re.M|re.S);q=re.search(r'^const u16 (?:ALIGNED\(4\) )?gTilesetPalettes_%s\[\].*?^};\n'%n,s,re.M|re.S);assert m and q,n;b+=m.group(0)+q.group(0)
wr('src/data/tilesets/graphics.h',s+'\n'+M+b+'#endif\n')
block('src/data/tilesets/metatiles.h',MT,r'^const u16 gMetatiles_%s\[\].*?;\nconst u16 gMetatileAttributes_\w+\[\].*?;\n')
block('src/data/tilesets/headers.h',['BuildingFrlg','General_Frlg','SaffronCity','PokemonCenterFrlg','SilphCo'],r'^const struct Tileset gTileset_%s =.*?^};\n')
# ---- doors
s=rd('src/field_door.c')
if 'Kanto, for the jumps' not in s:
    D=['SlidingSingle','SlidingDouble','Saffron','SilphCo'];b='';t=''
    for n in D:
        b+=re.search(r'^static const u8 sDoorAnimTiles_%s\[\].*?;\n'%n,s,re.M).group(0)
        t+=re.search(r'^static const u8 sDoorAnimPalettes_%s\[\].*?;\n'%n,s,re.M).group(0)
    e=''.join(re.search(r'    \{\n        \.metatileNum = \w+,\n(?:(?!    \},).)*?\.tiles = sDoorAnimTiles_%s,\n.*?    \},\n'%n,s,re.S).group(0) for n in D)
    assert e.count('metatileNum')==4,e
    k=s.index('#if !IS_FRLG\n#ifndef MULTIVERSE_GENERAL_PREVIEW_DOORS');s=s[:k]+M+b+t+'#endif\n\n'+s[k:]
    i=s.rindex('#endif // !IS_FRLG\n    {},\n');s=s[:i]+'#endif // !IS_FRLG\n'+M+e+'#endif\n'+s[i+len('#endif // !IS_FRLG\n'):];wr('src/field_door.c',s)
# ---- people
OB='src/data/object_events/object_event_';N=['RocketM','RocketF','Giovanni','Scientist','NurseFrlg','YoungsterFrlg','LassFrlg','Man','OldMan2']
mark='#if !IS_FRLG // the workers with the hard hats for our own world\n'
def people(p,rx,first):
    s=rd(p)
    if M in s:s=re.sub(re.escape(M)+r'.*?#endif\n\n','',s,flags=re.S)
    b='';src=s[s.index(first):]
    for n in N:
        m=re.search(rx%n,src,re.S|re.M);assert m,(p,n);b+=m.group(0)+'\n'
    wr(p,s.replace(mark,M+b+'#endif\n\n'+mark,1))
people(OB+'graphics.h',r'^const u16 gObjectEventPic_%s\[\].*?;\n','#if IS_FRLG')
people(OB+'pic_tables.h',r'^static const struct SpriteFrameImage sPicTable_%s\[\] = \{.*?^\};\n','#if IS_FRLG')
people(OB+'graphics_info.h',r'^const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s = \{.*?^\};\n','#if IS_FRLG')
s=rd(OB+'graphics_info_pointers.h')
if s.count('OBJ_EVENT_GFX_ROCKET_M]')<2:
    ID=dict(RocketM='ROCKET_M',RocketF='ROCKET_F',Giovanni='GIOVANNI',Scientist='SCIENTIST',NurseFrlg='NURSE_FRLG',YoungsterFrlg='YOUNGSTER_FRLG',LassFrlg='LASS_FRLG',Man='MAN',OldMan2='OLD_MAN_2')
    a='#else // the workers with the hard hats for our own world\n';assert a in s
    s=s.replace(a,a+''.join(f'    [OBJ_EVENT_GFX_{v}] ='.ljust(43)+f'&gObjectEventGraphicsInfo_{k},\n' for k,v in ID.items()).replace('_ROCKET_M] =     ','_ROCKET_M] =                 ',0));wr(OB+'graphics_info_pointers.h',s)
# ---- the boy in the red cap, as he really looks (the other red.png is one of our own people by now)
from PIL import Image
im=Image.open(R+'graphics/object_events/pics/people/red/red_normal.png');o=Image.new('P',(288,32),0);o.putpalette(im.getpalette())
for f in range(9):o.paste(im.crop((f*16,0,f*16+16,32)),(f*32+8,0))
o.save(R+'graphics/object_events/pics/people/multiverse_test/kanto_red.png',bits=4);p=im.getpalette()[:48]
open(R+'graphics/object_events/palettes/kanto_red.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(p[i:i+3]) for i in range(0,48,3)))
H='include/constants/event_objects.h'
if 'KANTO_RED' not in rd(H):
    assert '0x1A8F' not in rd(H)
    sub(H,'    NUM_OBJ_EVENT_GFX,\n','    OBJ_EVENT_GFX_KANTO_RED,\n    NUM_OBJ_EVENT_GFX,\n');sub(H,'#define OBJ_EVENT_PAL_TAG_STAR_LEADER 0x1A89\n','#define OBJ_EVENT_PAL_TAG_STAR_LEADER 0x1A89\n#define OBJ_EVENT_PAL_TAG_KANTO_RED 0x1A8F\n')
    for f,rx in(('src/event_object_movement.c',r'    \{gObjectEventPal_StarLeader, .*\n'),(OB+'graphics_info_pointers.h',r'extern const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_StarLeader;\n'),(OB+'graphics_info_pointers.h',r'    \[OBJ_EVENT_GFX_STAR_LEADER\].*\n'),(OB+'graphics.h',r'const u32 gObjectEventPic_StarLeader.*\n'),(OB+'graphics.h',r'const u16 gObjectEventPal_StarLeader.*\n'),(OB+'pic_tables.h',r'static const struct SpriteFrameImage sPicTable_StarLeader\[\] = \{\n.*\n\};\n'),(OB+'graphics_info.h',r'const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_StarLeader = \{.*?\n\};\n')):
        s=rd(f);m=re.search(rx,s,re.S if 'info.h' in f else 0);assert m,(f,rx)
        wr(f,s.replace(m[0],m[0]+m[0].replace('StarLeader','KantoRed').replace('STAR_LEADER','KANTO_RED').replace('star_leader','kanto_red'),1))
