"""addoutfit.py CAMEL SNAKE index paltag 'Name' 'Description' : a new outfit wired like the Nexus Cape"""
import re,sys
C,S,n,tag,name,desc=sys.argv[1:];n=int(n);tag=int(tag,16);U=S.upper()
sub=lambda t:t.replace('NexusCape',C).replace('NEXUS_CAPE',U).replace('nexus_cape',S)
def rw(p,f):
    s=open(p).read();t=f(s);assert t!=s,p;open(p,'w').write(t)
def dup_lines(s,pat):
    L=s.split('\n');ix=[i for i,l in enumerate(L) if re.search(pat,l)];out=[];i=0
    groups=[];
    for j in ix:
        if groups and groups[-1][-1]==j-1:groups[-1].append(j)
        else:groups.append([j])
    for g in reversed(groups):L[g[-1]+1:g[-1]+1]=[sub(L[j]) for j in g]
    return '\n'.join(L)
def dup_blocks(s):
    b=re.findall(r'^(?:static )?const struct [^\n]*NexusCape[^\n]*\{\n.*?^\};\n\n?',s,re.S|re.M);assert len(b)==12,len(b)
    e=s.index(b[-1])+len(b[-1]);t=''.join(sub(x if x.endswith('\n\n') else x+'\n') for x in b);return s[:e]+('' if b[-1].endswith('\n\n') else '\n')+t+s[e:]
D='src/data/object_events/'
rw(D+'object_event_graphics.h',lambda s:dup_lines(s,'NexusCape'))
rw(D+'object_event_pic_tables.h',dup_blocks);rw(D+'object_event_graphics_info.h',dup_blocks)
def ev(s):
    l=re.findall(r'#define OBJ_EVENT_GFX_NEXUS_CAPE_.*\n',s);assert len(l)==12
    t=''.join(re.sub(r'START \+ (\d+)',lambda m:'START + %d'%(int(m[1])+12*n),sub(x)) for x in l)
    s=re.sub(r'#define NUM_OBJ_EVENT_GFX_OUTFITS \d+',lambda m:t+'#define NUM_OBJ_EVENT_GFX_OUTFITS %d'%(12*(n+1)),s)
    k='#define OBJ_EVENT_PAL_TAG_KANTO_RED'
    return s.replace(k,f'#define OBJ_EVENT_PAL_TAG_{U}_MALE 0x{tag:X}\n#define OBJ_EVENT_PAL_TAG_{U}_FEMALE 0x{tag+1:X}\n'+k,1)
rw('include/constants/event_objects.h',ev)
def mv(s):
    s=dup_lines(s,r'^\s+(\{gObjectEventPal_NexusCape|\[OBJ_EVENT_GFX_NEXUS_CAPE)')
    for g in('MALE','FEMALE'):s=re.sub(r'(tag == OBJ_EVENT_PAL_TAG_NEXUS_CAPE_%s)\b'%g,r'\1 || tag == OBJ_EVENT_PAL_TAG_%s_%s'%(U,g),s)
    return s
rw('src/event_object_movement.c',mv)
rw('src/field_player_avatar.c',lambda s:dup_lines(s,'case OBJ_EVENT_GFX_NEXUS_CAPE'))
rw('include/outfit_menu.h',lambda s:s.replace('    OUTFIT_COUNT,',f'    OUTFIT_{U},\n    OUTFIT_COUNT,'))
def om(s):
    b=re.search(r'static const struct OutfitGfx sNexusCapeGfx.*?\};\n\n',s,re.S);s=s[:b.end()]+sub(b[0])+s[b.end():]
    i=s.index('};\n\nstatic const u8 sText_Wearing')
    return s[:i]+f'''    [OUTFIT_{U}] =
    {{
        .name = COMPOUND_STRING("{name}"),
        .description = COMPOUND_STRING("{desc}"),
        .gfx = s{C}Gfx,
        .gfxCount = ARRAY_COUNT(s{C}Gfx),
    }},
'''+s[i:]
rw('src/outfit_menu.c',om)
