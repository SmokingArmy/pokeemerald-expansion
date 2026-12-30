import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/rd']
from rooms import R as IM
from totile import *
import re as _re
_src=open('/home/claude/w/gx/inst.py').read();_a=_src.index('def convertL');_b=_src.index('for y in range(0,H*16,8):');import totile as TT
exec(_src[_a:_b])
_L={}
for k,v in IM.items():
    b=np.array(v.b);o=np.array(v.o);hh,ww=b.shape[:2]
    for y in range(0,hh,8):
        for x in range(0,ww,8):
            if (o[y:y+8,x:x+8,3]>0).all():b[y:y+8,x:x+8]=0
    b[b[...,3]==0]=0;_L[k,0]=b;_L[k,1]=o
T,pal,_e,_,_=convertL(_L)
ent={k:np.stack([_e[k,0],_e[k,1]],-1) for k in IM}
class Meta2(Meta):
    def add(s,e,x,y,b='MB_NORMAL',uniq=None):
        w=[int(e[y*2+j,x*2+i,l]) if e.ndim==3 else 0 for l in(0,1) for j in(0,1) for i in(0,1)];k=(tuple(w),b,uniq)
        if k not in s.k:s.k[k]=len(s.m);s.m.append(w+[0]*4);s.b.append(EN.index(b))
        return s.k[k]
M=Meta2();NAMES=('DrescoHideout','DrescoHideoutLab')
def grid(e,warps={}):
    h,w=e.shape[0]//2,e.shape[1]//2
    return np.array([[M.add(e,x,y,warps.get((x,y),'MB_NORMAL'),(x,y) if (x,y) in warps else None) for x in range(w)] for y in range(h)])
def coll(g,solid):
    b=g|(3<<12)
    for c in solid:
        x0,y0,x1,y1=c if len(c)==4 else (*c,*c);b[y0:y1+1,x0:x1+1]=g[y0:y1+1,x0:x1+1]|(1<<10)
    return b
blank=M.add(np.zeros((2,2),int),0,0)
hall=grid(ent['hall'],{(1,1):'MB_UP_RIGHT_STAIR_WARP',(1,2):'MB_UP_RIGHT_STAIR_WARP',(5,6):'MB_SOUTH_ARROW_WARP'})
H=coll(hall,[(0,0,9,1),(2,2,3,3),(4,2,6,2),(7,2,9,4),(7,5,9,6),(0,7,9,7)]);H[1,1]=hall[1,1]|3<<12
sw={(2,2):'MB_DOWN_LEFT_STAIR_WARP'};st=[grid(ent[f'study{k}'],sw) for k in range(5)]
dw={(5,1):'MB_NON_ANIMATED_DOOR',(6,1):'MB_NON_ANIMATED_DOOR'};op=grid(ent['study4'],{**dw,**sw})
S=coll(st[0],[(0,0,11,1),(0,2,1,2),(3,2,4,3),(5,2,7,2),(9,2,11,2)])
lw={(7,11):'MB_SOUTH_ARROW_WARP',(6,11):'MB_SOUTH_ARROW_WARP',(8,11):'MB_SOUTH_ARROW_WARP'}
L=[grid(ent[f'lab{k}'],lw) for k in range(3)]
B=coll(L[0],[(0,0,14,2),(0,3,6,3),(8,3,14,3),(0,4,3,4),(11,4,14,4),(0,6,4,10),(11,6,14,10),(10,8,10,10)])
install(NAMES,('primary/dresco_hideout','secondary/dresco_hideout_lab'),T,pal,M);print('metatiles',len(M.m))
def swap(label,new,old,solid,cells=None):
    o=f'{label}:\n';hh,ww=new.shape
    for y in range(hh):
        for x in range(ww):
            if new[y,x]!=old[y,x] or (cells and (x,y) in cells):o+=f'\tsetmetatile {x}, {y}, {new[y,x]}, {"TRUE" if solid(x,y) else "FALSE"}\n'
    return o+'\treturn\n'
bd=blank|1<<10
w=lambda x,y,d,i:dict(x=x,y=y,elevation=0,dest_map=d,dest_warp_id=str(i))
D=lambda **k:dict(type='sign',elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_NORTH',**k)
kw=dict(map_type='MAP_TYPE_INDOOR',weather='WEATHER_NONE',music='MUS_ABANDONED_SHIP',allow_running=True,allow_cycling=False,allow_escaping=False)
addmap('DrescoCity_RedDoor_1F','LAYOUT_DRESCO_CITY_RED_DOOR_1F','MAP_DRESCO_CITY_RED_DOOR_1F',H,bd,NAMES,'PetalburgCity',warp_events=[w(5,6,'MAP_DRESCO_CITY',0),w(1,1,'MAP_DRESCO_CITY_RED_DOOR_2F',0),w(1,2,'MAP_DRESCO_CITY_RED_DOOR_2F',0)],bg_events=[D(x=x,y=2,script='RedDoor1F_Shelf') for x in(4,5,6)],**kw)
addmap('DrescoCity_RedDoor_2F','LAYOUT_DRESCO_CITY_RED_DOOR_2F','MAP_DRESCO_CITY_RED_DOOR_2F',S,bd,NAMES,'PetalburgCity',warp_events=[w(2,2,'MAP_DRESCO_CITY_RED_DOOR_1F',1),w(5,1,'MAP_DRESCO_CITY_RED_DOOR_LAB',0),w(6,1,'MAP_DRESCO_CITY_RED_DOOR_LAB',0)],bg_events=[D(x=x,y=2,script='RedDoor2F_Bookcase') for x in(5,6,7)]+[D(x=x,y=2,script='RedDoor1F_Shelf') for x in(9,10,11)],**kw)
addmap('DrescoCity_RedDoor_Lab','LAYOUT_DRESCO_CITY_RED_DOOR_LAB','MAP_DRESCO_CITY_RED_DOOR_LAB',B,bd,NAMES,'PetalburgCity',warp_events=[w(x,11,'MAP_DRESCO_CITY_RED_DOOR_2F',1) for x in(7,6,8)],coord_events=[dict(type='trigger',x=x,y=8,elevation=0,var='VAR_DRESCO_LAB_STATE',var_value='1',script='RedDoorLab_Scene') for x in range(3,15)]+[dict(type='trigger',x=7,y=3,elevation=0,var='VAR_DRESCO_LAB_STATE',var_value='2',script='RedDoorLab_Portal')],**kw)
p=R+'include/constants/vars.h';t=open(p).read()
t=re.sub(r'#define VAR_UNUSED_0x40F9 .*','#define VAR_DRESCO_LAB_STATE                             0x40F9 // Red door in Dresco: 0 untouched, 1 bookcase open, 2 hologram seen, portal awake',t);open(p,'w').write(t)
sc=R+'data/maps/DrescoCity_RedDoor_'
open(sc+'1F/scripts.inc','w').write('''DrescoCity_RedDoor_1F_MapScripts::
	.byte 0

RedDoor1F_Shelf::
	msgbox RedDoor1F_TextShelf, MSGBOX_SIGN
	end
RedDoor1F_TextShelf:
	.string "Old notebooks, thick with dust.$"
''')
isdoor=lambda x,y:(x,y) in dw
o='''DrescoCity_RedDoor_2F_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, RedDoor2F_OnLoad
	.byte 0

RedDoor2F_OnLoad:
	call_if_ge VAR_DRESCO_LAB_STATE, 1, RedDoor2F_SetOpen
	end

RedDoor2F_Bookcase::
	lockall
	goto_if_ge VAR_DRESCO_LAB_STATE, 1, RedDoor2F_BookcaseOpen
	msgbox RedDoor2F_TextBook, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, RedDoor2F_End
	closemessage
	playse SE_PIN
	delay 30
	playse SE_SLIDING_DOOR
'''
for k in(1,2,3):o+=f'\tcall RedDoor2F_Slide{k}\n\tspecial DrawWholeMapView\n\tdelay 10\n'
o+='''	call RedDoor2F_SetOpen
	special DrawWholeMapView
	playse SE_TRUCK_DOOR
	delay 20
	setvar VAR_DRESCO_LAB_STATE, 1
	msgbox RedDoor2F_TextOpen, MSGBOX_DEFAULT
RedDoor2F_End:
	releaseall
	end
RedDoor2F_BookcaseOpen:
	releaseall
	end
RedDoor2F_TextBook:
	.string "One book has no dust on it.\\n"
	.string "Pull it?$"
RedDoor2F_TextOpen:
	.string "The bookcase slid aside!$"

'''
solid2=lambda x,y:y<=1 or (3<=x<=4 and y<=3) or (7<=x<=11 and y==2)
for k in(1,2,3):o+=swap(f'RedDoor2F_Slide{k}',st[k],st[k-1],lambda x,y:y<=2)+'\n'
o+=swap('RedDoor2F_SetOpen',op,st[0],lambda x,y:solid2(x,y) and not isdoor(x,y),{(x,y) for x in range(5,10) for y in(1,2)})
open(sc+'2F/scripts.inc','w').write(o)
base_solid=lambda x,y:bool((int(B[y,x])>>10)&3)
o='''DrescoCity_RedDoor_Lab_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, RedDoorLab_OnLoad
	.byte 0

RedDoorLab_OnLoad:
	call_if_ge VAR_DRESCO_LAB_STATE, 2, RedDoorLab_PortalOn
	end

RedDoorLab_Scene::
	lockall
	applymovement LOCALID_PLAYER, RedDoorLab_FaceUp
	waitmovement LOCALID_PLAYER
	playse SE_PC_ON
	delay 20
	call RedDoorLab_HoloOn
	special DrawWholeMapView
	delay 4
	call RedDoorLab_HoloOff
	special DrawWholeMapView
	delay 12
	call RedDoorLab_HoloOn
	special DrawWholeMapView
	delay 6
	call RedDoorLab_HoloOff
	special DrawWholeMapView
	delay 6
	call RedDoorLab_HoloOn
	special DrawWholeMapView
	delay 30
	msgbox RedDoorLab_TextHolo, MSGBOX_DEFAULT
	closemessage
	special SpawnCameraObject
	applymovement LOCALID_CAMERA, RedDoorLab_CameraUp
	waitmovement LOCALID_CAMERA
	delay 16
	playse SE_WARP_IN
	call RedDoorLab_PortalOn
	special DrawWholeMapView
	delay 8
	call RedDoorLab_PortalOff
	special DrawWholeMapView
	delay 8
	call RedDoorLab_PortalOn
	special DrawWholeMapView
	delay 50
	msgbox RedDoorLab_TextGo, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_CAMERA, RedDoorLab_CameraDown
	waitmovement LOCALID_CAMERA
	special RemoveCameraObject
	closemessage
	playse SE_PC_OFF
	call RedDoorLab_HoloOff
	special DrawWholeMapView
	setvar VAR_DRESCO_LAB_STATE, 2
	releaseall
	end
RedDoorLab_CameraUp:
	walk_up
	walk_up
	walk_up
	step_end
RedDoorLab_CameraDown:
	walk_down
	walk_down
	walk_down
	step_end
RedDoorLab_FaceUp:
	face_up
	step_end

RedDoorLab_Portal::
	lockall
	playse SE_WARP_IN
	msgbox RedDoorLab_TextPortal, MSGBOX_DEFAULT
	releaseall
	end

RedDoorLab_TextHolo:
	.string "PROFESSOR: So you found it.\\n"
	.string "I hoped it would be you.\\p"
	.string "This was my first laboratory. From\\n"
	.string "here, I watched the walls between\\l"
	.string "dimensions.\\p"
	.string "Those walls are wearing thin.\\p"
	.string "You have seen it, haven't you?\\n"
	.string "In your dream.\\p"
	.string "I cannot say more over a recording.\\n"
	.string "Someone may be listening.$"
RedDoorLab_TextGo:
	.string "PROFESSOR: This portal leads to the\\n"
	.string "GALAXY ROUTE. Follow it to my base.\\p"
	.string "Bring your partner.\\n"
	.string "I will be waiting.$"
RedDoorLab_TextPortal:
	.string "Starlight pours through the portal…$"

'''
o+=swap('RedDoorLab_HoloOn',L[1],L[0],lambda x,y:base_solid(x,y) or (x==7 and y in(5,6)))+'\n'+swap('RedDoorLab_HoloOff',L[0],L[1],base_solid)+'\n'+swap('RedDoorLab_PortalOn',L[2],L[0],base_solid)+'\n'+swap('RedDoorLab_PortalOff',L[0],L[2],base_solid)
open(sc+'Lab/scripts.inc','w').write(o)
