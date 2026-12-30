import sys;sys.path.insert(0,'/home/claude/w/pad')
from verdant2 import *
from pads import *
b,o,t,blk_,beh_=build2(0,True);B0,O0,T0,blk0,_=build2(0,False)
if '-p' in sys.argv:im(b,o,t).convert('RGB').resize((VW*2,VH*2),0).save('/tmp/fr/vd.png');sys.exit()
fa=[build2(k,True)[0] for k in range(8)];h,w=CH,CW
T,pal,M,g,g0,bl,A=make([b,o,t],[B0,O0,T0],60,{(x,y):EN[beh_[y,x]] for y in range(h) for x in range(w)},fa)
blk=g|(blk_&~1023);bl0=g0|(blk0&~1023)
N=('VerdantExpanse','VerdantExpanseFlora');install(N,('primary/verdant_expanse','secondary/verdant_expanse_flora'),T,pal,M)
d=R+'data/tilesets/primary/verdant_expanse/anim';os.makedirs(d,exist_ok=True);(A[...,0::2]|(A[...,1::2]<<4)).astype(np.uint8).tofile(d+'/waterfall.bin');open('/tmp/fr/vn','w').write(str(A.shape[1]))
P='VerdantExpanse_'
addmap('VerdantExpanse','LAYOUT_VERDANT_EXPANSE','MAP_VERDANT_EXPANSE',blk,bl|1<<10,N,'NebulaneBase',map_type='MAP_TYPE_ROUTE',weather='WEATHER_NONE',music='MUS_RG_VIRIDIAN_FOREST',region_map_section='MAPSEC_VERDANT_EXPANSE',show_map_name=True,allow_running=True,allow_cycling=True,allow_escaping=False,
 coord_events=[dict(type='trigger',x=20,y=14,elevation=0,var='VAR_SHIP_LOCATION',var_value='1',script=P+'Board')],
 bg_events=[S(x,37,P+'Stone') for x in(10,11,12)]+[S(29,17,P+'Flag')]+[S(x,17,P+'Container') for x in range(31,36)]+[S(x,16,P+'Pond') for x in range(6,12)],
 object_events=[O('OBJ_EVENT_GFX_SCIENTIST_1',22,22,P+'Surveyor',mt='MOVEMENT_TYPE_FACE_DOWN'),O('OBJ_EVENT_GFX_CAMPER',20,47,P+'Ranger',mt='MOVEMENT_TYPE_FACE_UP'),
  O('OBJ_EVENT_GFX_SPECIES(PORYGON)',34,27,P+'Drone',mt='MOVEMENT_TYPE_LOOK_AROUND',f='FLAG_VERDANT_DRONE_GONE'),
  O('OBJ_EVENT_GFX_ITEM_BALL',28,44,'Common_EventScript_FindItem',mt='MOVEMENT_TYPE_LOOK_AROUND',f='FLAG_ITEM_VERDANT_EXPANSE_1',item='ITEM_MIRACLE_SEED'),O('OBJ_EVENT_GFX_ITEM_BALL',36,30,'Common_EventScript_FindItem',mt='MOVEMENT_TYPE_LOOK_AROUND',f='FLAG_ITEM_VERDANT_EXPANSE_2',item='ITEM_SUPER_POTION')])
layout2('VerdantExpanse_Empty','LAYOUT_VERDANT_EXPANSE_EMPTY','LAYOUT_VERDANT_EXPANSE',bl0)
os.system(f"cp {R}data/layouts/VerdantExpanse/border.bin /tmp/fr/bb.bin")
bd=np.array([g[46,2],g[46,3],g[47,2],g[47,3]])|(1<<10)
for n in('VerdantExpanse','VerdantExpanse_Empty'):bd.astype('<u2').tofile(R+f'data/layouts/{n}/border.bin')
# take-off picture: what the field shows when the player stands on the ramp
gl.bg8(im(B0,O0,T0).crop((208,80,448,296)),'pad_verdant',170)
im(b,o,t).convert('RGB').save('/mnt/user-data/outputs/Verdant_Expanse_map.png')
