import sys,os,json,re
from coll import *
R='/home/claude/repo/'
T4=z['T4'];pal=z['pal']
# ---- collision by hand where art and grid disagree ----
DOORS={'center':[(2,7)],'mart':[(22,19)],'gym':[(6,27),(7,27)],'red':[(44,30)]}
# ---- metatiles ----
WATER={int(v)&1023 for y in range(118,122) for v in ent[y]}
key={};mt=[];beh=[];mp=np.zeros((HH,WW),int);door={c for v in DOORS.values() for c in v}
E_W,E_D=None,None
en=re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M)
for y in range(HH):
    for x in range(WW):
        c=[int(ent[y*2+b,x*2+a]) for b in(0,1) for a in(0,1)];w=[((v&1023)+1)|(v&0xC00)|(v&0xF000) for v in c]+[int(z['ent2'][y*2+b,x*2+a]) for b in(0,1) for a in(0,1)]
        b='MB_ANIMATED_DOOR' if (x,y)==(44,30) else 'MB_NON_ANIMATED_DOOR' if (x,y) in door else 'MB_OCEAN_WATER' if all((v&1023) in WATER for v in c) else 'MB_NORMAL'
        k=(tuple(w),b,(x,y) if (x,y) in door else 0)
        if k not in key:key[k]=len(mt);mt.append(w+[0]*4);beh.append(en.index(b))
        mp[y,x]=key[k]
print('metatiles',len(mt),'tiles',len(T4)+1);assert len(mt)<=1024
mt+= [[0]*12]*(1024-len(mt));beh+=[0]*(1024-len(beh))
road=int(mp[11,2]);sea=int(mp[60,2])
def png(ts,path):
    n=len(ts);h=(n+15)//16;a=np.zeros((h*8,128),np.uint8)
    for i,t in enumerate(ts):a[i//16*8:i//16*8+8,i%16*8:i%16*8+8]=t
    im=Image.fromarray(a,'P');im.putpalette([v for i in range(16) for v in(i*17,)*3]);im.save(path,bits=4)
allT=[np.zeros((8,8),np.uint8)]+list(T4)
H=open(R+'src/data/tilesets/headers.h').read();Gf=open(R+'src/data/tilesets/graphics.h').read();M=open(R+'src/data/tilesets/metatiles.h').read()
for sec,name,d,ts,ms in((0,'DrescoCity','primary/dresco_city',allT[:512],slice(0,512)),(1,'DrescoCityBlocks','secondary/dresco_city_blocks',allT[512:],slice(512,1024))):
    p=R+'data/tilesets/'+d;os.makedirs(p+'/palettes',exist_ok=True);png(ts,p+'/tiles.png')
    np.array(mt[ms],'<u2').tofile(p+'/metatiles.bin');np.array(beh[ms],'<u2').tofile(p+'/metatile_attributes.bin')
    for k in range(16):
        q=pal[k] if k<13 else np.zeros((16,3),int)
        open(p+f'/palettes/{k:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(int(v)*8 for v in c) for c in q))
    if 'gTileset_%s '%name not in H:
        H=H.rstrip()+f'''

const struct Tileset gTileset_{name} =
{{
    .isCompressed = FALSE,
    .isSecondary = {'TRUE' if sec else 'FALSE'},
    .tiles = gTilesetTiles_{name},
    .palettes = gTilesetPalettes_{name},
    .metatiles = gMetatiles_{name},
    .metatileAttributes = gMetatileAttributes_{name},
    .callback = NULL,
}};
'''
        i=Gf.index('const u32 gTilesetTiles_EvermereTown[]')
        Gf=Gf[:i]+f'const u32 gTilesetTiles_{name}[] = INCGFX_U32("data/tilesets/{d}/tiles.png", ".4bpp");\nconst u16 ALIGNED(4) gTilesetPalettes_{name}[][16] =\n{{\n'+''.join(f'    INCGFX_U16("data/tilesets/{d}/palettes/{k:02d}.pal", ".gbapal"),\n' for k in range(16))+'};\n\n'+Gf[i:]
        i=M.index('const u16 gMetatiles_EvermereTown[]')
        M=M[:i]+f'const u16 gMetatiles_{name}[] = INCBIN_U16("data/tilesets/{d}/metatiles.bin");\nconst u16 gMetatileAttributes_{name}[] = INCBIN_U16("data/tilesets/{d}/metatile_attributes.bin");\n'+M[i:]
if 'INCGFX' in H.split('gTileset_DrescoCity ')[0][-1:]:pass
i=H.rfind('#endif');j=H.index('const struct Tileset gTileset_DrescoCity ')
if 0<=i<j and H[i:j].strip()=='#endif':H=H[:i]+H[j:].rstrip()+'\n\n'+H[i:j]
open(R+'src/data/tilesets/headers.h','w').write(H);open(R+'src/data/tilesets/graphics.h','w').write(Gf);open(R+'src/data/tilesets/metatiles.h','w').write(M)
# ---- map ----
el=np.where(walk,3<<12,1<<10)
for c in door:el[c[1],c[0]]=0
el[43,0]=el[43,0]
blk=mp|el
for d in('layouts','maps'):os.makedirs(R+f'data/{d}/DrescoCity',exist_ok=True)
blk.astype('<u2').tofile(R+'data/layouts/DrescoCity/map.bin');np.array([road|1<<10]*4,'<u2').tofile(R+'data/layouts/DrescoCity/border.bin')
p=R+'data/layouts/layouts.json';j=json.load(open(p));l=dict(next(x for x in j['layouts'] if x.get('id')=='LAYOUT_PETALBURG_CITY'))
l.update(id='LAYOUT_DRESCO_CITY',name='DrescoCity_Layout',width=WW,height=HH+7,primary_tileset='gTileset_DrescoCity',secondary_tileset='gTileset_DrescoCityBlocks',border_filepath='data/layouts/DrescoCity/border.bin',blockdata_filepath='data/layouts/DrescoCity/map.bin')
j['layouts']=[x for x in j['layouts'] if x.get('id')!=l['id']]+[l];json.dump(j,open(p,'w'),indent=2)
m=json.load(open(R+'data/maps/PetalburgCity/map.json'));m.update(id='MAP_DRESCO_CITY',name='DrescoCity',layout='LAYOUT_DRESCO_CITY',connections=None,warp_events=[],coord_events=[],bg_events=[],show_map_name=False)
P=[('MAN_3',5,9,'WANDER_LEFT_AND_RIGHT','You lost? Everybody gets lost their\\n','first day in DRESCO.$'),
('TEALA',24,9,'FACE_DOWN','They say this city never sleeps.\\n','My upstairs neighbor sure does not!$'),
('BOY_1',21,40,'WANDER_LEFT_AND_RIGHT','Next bucket wins! You want in?$',''),
('BOY_3',24,39,'FACE_LEFT','He says "next bucket wins" every\\n','single time.$'),
('EXPERT_F',42,31,'FACE_UP','Nobody has opened that red door in\\n','years. So why is a light on upstairs?$'),
('GIRL_3',9,31,'LOOK_AROUND','The GYM is always packed on\\n','weekends.$'),
('FAT_MAN',26,20,'FACE_DOWN','Best sandwich on the block, right\\n','behind me. Trust me.$'),
('FISHERMAN',19,57,'FACE_DOWN','You can catch more than old boots\\n','out here. Sometimes.$'),
('WOMAN_2',40,53,'WANDER_LEFT_AND_RIGHT','I walk to the water every evening.\\n','It clears my head.$'),
('YOUNGSTER',30,42,'LOOK_AROUND','Watch the cars! They never stop for\\n','anybody.$')]
m['object_events']=[dict(graphics_id='OBJ_EVENT_GFX_'+g,x=x,y=y,elevation=3,movement_type='MOVEMENT_TYPE_'+mv,movement_range_x=2,movement_range_y=1,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id='0',script=f'DrescoCity_Npc{i}',flag='0') for i,(g,x,y,mv,a_,b_) in enumerate(P)]
m['warp_events']=[dict(x=44,y=30,elevation=0,dest_map='MAP_DRESCO_CITY_RED_DOOR_1F',dest_warp_id='0')]
m['coord_events']=[dict(type='trigger',x=47,y=y,elevation=0,var='VAR_TEMP_7',var_value='0',script='DrescoCity_ToRoute102') for y in(54,55)]
for c in DOORS['red']:blk[c[1],c[0]]|=1<<10
blk=np.pad(blk,((0,7),(0,0)),mode='edge')
blk.astype('<u2').tofile(R+'data/layouts/DrescoCity/map.bin')
json.dump(m,open(R+'data/maps/DrescoCity/map.json','w'),indent=2)
s='DrescoCity_MapScripts::\n\t.byte 0\n\nDrescoCity_ToRoute102::\n\tlockall\n\twarp MAP_ROUTE102, 8, 33\n\twaitstate\n\treleaseall\n\tend\n'
for i,q in enumerate(P):s+=f'DrescoCity_Npc{i}::\n\tmsgbox DrescoCity_TextNpc{i}, MSGBOX_NPC\n\tend\nDrescoCity_TextNpc{i}:\n'+''.join(f'\t.string "{t_.replace(chr(34),"”") if 0 else t_.replace(chr(34),"“",1).replace(chr(34),"”",1)}"\n' for t_ in q[4:] if t_)
open(R+'data/maps/DrescoCity/scripts.inc','w').write(s)
p=R+'data/maps/map_groups.json';g=json.load(open(p));k=g['group_order'][0]
if 'DrescoCity' not in g[k]:g[k].append('DrescoCity');json.dump(g,open(p,'w'),indent=2)
p=R+'data/event_scripts.s';t=open(p).read()
if 'maps/DrescoCity/' not in t:t=t.replace('\t.include "data/maps/EvermereLakeside/scripts.inc"','\t.include "data/maps/EvermereLakeside/scripts.inc"\n\t.include "data/maps/DrescoCity/scripts.inc"');open(p,'w').write(t)
# reachability from the street
seen={(10,0)};st=[(10,0)]
while st:
    x,y=st.pop()
    for a_,b_ in((1,0),(-1,0),(0,1),(0,-1)):
        q=(x+a_,y+b_)
        if 0<=q[0]<WW and 0<=q[1]<HH and q not in seen and walk[q[1],q[0]]:seen.add(q);st.append(q)
print('in front of doors',{k:[(x,y+1) in seen for x,y in v] for k,v in DOORS.items()},'NPC ok',[(e[1],e[2]) in seen for e in P],'court',(22,40) in seen)
o=im.resize((WW*32,HH*32),0);D=ImageDraw.Draw(o,'RGBA')
for y in range(HH):
    for x in range(WW):
        if (x,y) not in seen:D.rectangle((x*32,y*32,x*32+31,y*32+31),fill=(255,0,0,90) if not walk[y,x] else (255,255,0,120))
o.resize((WW*20,HH*20)).save('c3.png')

# ---- red door opening animation ----
from PIL import Image as I2
an=np.concatenate(list(z['anim']),0);im2=I2.fromarray(an,'P');im2.putpalette([v for q in pal[int(z['ap'][0])] for v in (int(q[0])*8,int(q[1])*8,int(q[2])*8)]);im2.save(R+'graphics/door_anims/dresco_red.png',bits=4)
f=R+'src/field_door.c';t=open(f).read();mid=int(mp[30,44]);ap=', '.join(str(int(v)) for v in list(z['ap'])*2)
import re as _r
if 'DrescoRed' not in t:
    t=t.replace('static const u8 sDoorAnimTiles_General[]','static const u8 sDoorAnimTiles_DrescoRed[] = INCGFX_U8("graphics/door_anims/dresco_red.png", ".4bpp");\nstatic const u8 sDoorAnimTiles_General[]',1)
    t=t.replace('static const u8 sDoorAnimPalettes_General[]','static const u8 sDoorAnimPalettes_DrescoRed[] = {0};\nstatic const u8 sDoorAnimPalettes_General[]',1)
    t=t.replace('sDoorAnimGraphicsTable[] =\n{\n','sDoorAnimGraphicsTable[] =\n{\n    { .metatileNum = 0, .tileset = &gTileset_DrescoCity, .sound = DOOR_SOUND_NORMAL, .size = DOOR_SIZE_1x1, .tiles = sDoorAnimTiles_DrescoRed, .palettes = sDoorAnimPalettes_DrescoRed },\n',1)
t=_r.sub(r'sDoorAnimPalettes_DrescoRed\[\] = \{[^}]*\}','sDoorAnimPalettes_DrescoRed[] = {%s}'%ap,t);t=_r.sub(r'\.metatileNum = \w+, \.tileset = &gTileset_DrescoCity,','.metatileNum = %d, .tileset = &gTileset_DrescoCity,'%mid,t);open(f,'w').write(t)
print('door metatile',mid,'palettes',ap)
p=R+'data/maps/DrescoCity_RedDoor_1F/map.json';q=json.load(open(p));q['warp_events'][0]['dest_warp_id']='0';json.dump(q,open(p,'w'),indent=2)
p=R+'data/maps/Route102/scripts.inc';q=open(p).read().replace('warp MAP_PETALBURG_CITY, 28, 17','warp MAP_DRESCO_CITY, 46, 54');open(p,'w').write(q)
