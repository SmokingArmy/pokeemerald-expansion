"""Convert overworld NPCs to Unbound 32x32 art. usage: convert.py <repo>. Idempotence guard: refuses if already applied."""
import sys,os,re,json
sys.path.insert(0,'/home/claude/w')
from map import M; from view import O
import numpy as np
from PIL import Image
R=sys.argv[1]; J=lambda *a:os.path.join(R,*a)
lib=json.load(open('/home/claude/w/lib.json'));ks=list(lib)
S='src/data/object_events/object_event_'
files={k:J(p) for k,p in dict(g=S+'graphics.h',t=S+'pic_tables.h',i=S+'graphics_info.h',m='src/event_object_movement.c',c='include/constants/event_objects.h').items()}
T={k:open(p,newline='').read() for k,p in files.items()}
assert 'OBJ_EVENT_PAL_TAG_UNBOUND' not in T['c'],'already applied'
assert not any('\r' in v for v in T.values())
used={}
for i in M.values(): used.setdefault(lib[ks[i]]['tag'],{}).update({int(a):b for a,b in lib[ks[i]]['pal'].items()})
tags=sorted(used)
def pal16(t):
    p=[(120,170,120)]+[(0,0,0)]*15
    for a,b in used[t].items(): p[a]=(b>>16&255,b>>8&255,b&255)
    return p
for t in tags:
    with open(J(f'graphics/object_events/palettes/unbound_npc_{t.lower()}.pal'),'w',newline='') as f:
        f.write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%c for c in pal16(t)))
P='graphics/object_events/pics/people/'
inv={}
for n,i in M.items():
    d=ks[i];cnt=10 if n.startswith('nurse') else 1 if n=='old_man_lying_down' else 9
    sh=np.zeros((32,32*cnt),np.uint8)
    for s in range(cnt):
        a=np.array(Image.open(f'{O}{d}_slot_{s:03d}.png'));x=(32-a.shape[1])//2
        assert a.max()<16 and a.shape[0]==32; sh[:,32*s+x:32*s+x+a.shape[1]]=a
    im=Image.fromarray(sh,'P');im.putpalette(sum(map(list,pal16(lib[d]['tag'])),[]))
    im.save(J(P+n+'.png'),bits=4); inv[n]=lib[d]['tag']
sym={}
def g(mm):
    n=mm.group(2)
    if n not in inv: return mm.group(0)
    sym[mm.group(1)]=n
    return re.sub(r'-mwidth \d -mheight \d','-mwidth 4 -mheight 4',mm.group(0))
T['g']=re.sub(r'const u\d+ (gObjectEventPic_\w+)\[\] = INCGFX_U\d+\("'+P+r'([\w/]+)\.png"[^\n]*',g,T['g'])
print('unreferenced png:',sorted(set(inv)-set(sym.values())))
a='const u16 gObjectEventPal_Npc1[] '
assert T['g'].count(a)==1
T['g']=T['g'].replace(a,'// Unbound-style NPC palettes (shared where the originals share them)\n'+''.join(f'const u16 gObjectEventPal_UnboundNpc{t}[] = INCGFX_U16("graphics/object_events/palettes/unbound_npc_{t.lower()}.pal", ".gbapal");\n' for t in tags)+a)
tab={}
def tb(mm):
    pics=set(re.findall(r'gObjectEventPic_\w+',mm.group(2)))
    hit=pics&set(sym)
    if not hit: return mm.group(0)
    if len(pics)>1:
        print('mixed table',mm.group(1),pics); pics={x for x in pics if x.split('_')[1]==mm.group(1).split('_')[1]}
    assert len(pics)==1,(mm.group(1),pics)
    p=pics.pop();tab[mm.group(1)]=sym[p]
    b=mm.group(2) if sym[p]=='old_man_lying_down' else f'\n    overworld_ascending_frames({p}, 4, 4),\n'
    return f'static const struct SpriteFrameImage {mm.group(1)}[] = {{{b}}};'
T['t']=re.sub(r'static const struct SpriteFrameImage (\w+)\[\] = \{(.*?)\};',tb,T['t'],flags=re.S)
n=0;done=[]
def inf(mm):
    global n
    b=mm.group(0);im=re.search(r'\.images = (\w+)',b)
    if not im or im.group(1) not in tab: return b
    t=inv[tab[im.group(1)]]
    for k,v in dict(paletteTag='OBJ_EVENT_PAL_TAG_UNBOUND_'+t,size='512',width='32',height='32',oam='&gObjectEventBaseOam_32x32',subspriteTables='sOamTables_32x32').items():
        b,c=re.subn(rf'\.{k} = [^,]+,',f'.{k} = {v},',b);assert c==1,(mm.group(1),k)
    n+=1;done.append(mm.group(1));return b
T['i']=re.sub(r'const struct ObjectEventGraphicsInfo (\w+) = \{.*?\n\};',inf,T['i'],flags=re.S)
a='    {sVanillaReactionPalette, '
assert T['m'].count(a)==1
T['m']=T['m'].replace(a,''.join(f'    {{gObjectEventPal_UnboundNpc{t}, OBJ_EVENT_PAL_TAG_UNBOUND_{t}}},\n' for t in tags)+a)
a='#define OBJ_EVENT_PAL_TAG_WHITE '
assert T['c'].count(a)==1
T['c']=T['c'].replace(a,'// Unbound-style NPC palettes\n'+''.join(f'#define OBJ_EVENT_PAL_TAG_UNBOUND_{t} 0x{0x1A00+k:04X}\n' for k,t in enumerate(tags))+a)
for k,p in files.items(): open(p,'w',newline='').write(T[k])
print(len(inv),'pngs',len(sym),'symbols',len(tab),'tables',n,'infos',len(tags),'palettes')
print('symbols w/o table',set(sym)-{x for x in re.findall(r'gObjectEventPic_\w+',T['t'])})
json.dump(done,open('/home/claude/w/done.json','w'))
