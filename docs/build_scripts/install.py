import sys;sys.path.insert(0,'/home/claude/w')
from lake import *
import json,shutil,os
im=T.render(out.astype('<u2'));im.resize((im.width*2,im.height*2),0).save('/home/claude/w/lk.png')
os.makedirs(R+'data/layouts/EvermereLakeside',exist_ok=True);os.makedirs(R+'data/maps/EvermereLakeside',exist_ok=True)
blk.astype('<u2').tofile(R+'data/layouts/EvermereLakeside/map.bin');None
p=R+'data/layouts/layouts.json';j=json.load(open(p));l=dict(RT.l);l.update(id='LAYOUT_EVERMERE_LAKESIDE',name='EvermereLakeside_Layout',width=W,height=H,border_filepath='data/layouts/EvermereLakeside/border.bin',blockdata_filepath='data/layouts/EvermereLakeside/map.bin')
j['layouts']=[x for x in j['layouts'] if x.get('id')!=l['id']]+[l];json.dump(j,open(p,'w'),indent=2)
m=json.load(open(R+'data/maps/LittlerootTown/map.json'))
m.update(id='MAP_EVERMERE_LAKESIDE',name='EvermereLakeside',layout='LAYOUT_EVERMERE_LAKESIDE',connections=None,warp_events=[],coord_events=[],bg_events=[]);m.pop('shared_events_map',None);m.pop('shared_scripts_map',None)
N=lambda g,x,y,mv,rx=1,ry=1:dict(graphics_id='OBJ_EVENT_GFX_'+g,x=x,y=y,elevation=3,movement_type='MOVEMENT_TYPE_'+mv,movement_range_x=rx,movement_range_y=ry,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id='0',script='0x0',flag='0')
m['object_events']=[N('FISHERMAN',16,20,'FACE_LEFT'),N('GIRL_3',17,16,'WANDER_AROUND',2,1),N('EXPERT_F',14,14,'FACE_DOWN'),N('BOY_1',31,20,'LOOK_AROUND'),N('HEX_MANIAC',29,8,'FACE_UP'),N('CAMPER',16,32,'WANDER_AROUND',2,2),N('TWIN',35,20,'LOOK_AROUND')]
json.dump(m,open(R+'data/maps/EvermereLakeside/map.json','w'),indent=2)
open(R+'data/maps/EvermereLakeside/scripts.inc','w').write('EvermereLakeside_MapScripts::\n\t.byte 0\n')
p=R+'data/maps/map_groups.json';g=json.load(open(p));k=g['group_order'][0]
if 'EvermereLakeside' not in g[k]:g[k].append('EvermereLakeside')
json.dump(g,open(p,'w'),indent=2)
# reachability from the south entrance
seen={(19,37)};st=[(19,37)]
while st:
    x,y=st.pop()
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        q=(x+a,y+b)
        if 0<=q[0]<W and 0<=q[1]<H and q not in seen and not (blk[q[1],q[0]]>>10)&3:seen.add(q);st.append(q)
print('reach house1',(11,13) in seen,'house2',(34,18) in seen,'portal',(31,7) in seen,(30,7) in seen,'NPCs',[(e['graphics_id'][14:],(e['x'],e['y']) in seen) for e in m['object_events']])
print('open cells cut off:',[(x,y) for y in range(H) for x in range(W) if not (blk[y,x]>>10)&3 and (x,y) not in seen and 5<x<37 and 4<y<34][:40])
