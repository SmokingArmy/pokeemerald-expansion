"""Shared map-writing helpers"""
import json,re,os,copy
R='/home/claude/repo/'
def ed(p,*subs):
    s=open(R+p).read()
    for a,b in subs:
        if b in s:continue
        assert s.count(a)>=1,(p,a);s=s.replace(a,b,1)
    open(R+p,'w').write(s)
def T(n,*l):return f'{n}:\n'+''.join(f'\t.string "{x}"\n' for x in l)+'\n'
def O(g,x,y,s,mv='FACE_DOWN',rx=1,ry=1,flag='0',tr=0,lid=None,el=3,tid=None):
    d=dict(graphics_id='OBJ_EVENT_GFX_'+g,x=x,y=y,elevation=el,movement_type='MOVEMENT_TYPE_'+mv,movement_range_x=rx,movement_range_y=ry,trainer_type='TRAINER_TYPE_NORMAL' if tr else 'TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id=str(tid or tr),script=s,flag=flag)
    return dict(local_id=lid,**d) if lid else d
W=lambda x,y,m,i:dict(x=x,y=y,elevation=0,dest_map=m,dest_warp_id=str(i))
S=lambda x,y,s:dict(type='sign',x=x,y=y,elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_ANY',script=s)
HI=lambda x,y,i,f:dict(type='hidden_item',x=x,y=y,elevation=3,item=i,flag=f)
def mp(name,mid,lay,music,sec,typ,conn=None,obj=(),warps=(),bg=(),coord=(),show=False,weather='WEATHER_SUNNY'):
    out=typ!='MAP_TYPE_INDOOR'
    return dict(id=mid,name=name,layout=lay,music=music,region='REGION_HOENN',region_map_section=sec,requires_flash=False,weather=weather if out else 'WEATHER_NONE',map_type=typ,allow_cycling=out,allow_escaping=False,allow_running=True,show_map_name=show,battle_scene='MAP_BATTLE_SCENE_NORMAL',connections=conn,object_events=list(obj),warp_events=list(warps),coord_events=list(coord),bg_events=list(bg))
talk=lambda n,*l:f'{n}::\n\tmsgbox {n}_Text, MSGBOX_NPC\n\tend\n\n'+T(n+'_Text',*l)
sign=lambda n,*l:f'{n}::\n\tmsgbox {n}_Text, MSGBOX_SIGN\n\tend\n\n'+T(n+'_Text',*l)
def save(MAPS,after):
    for m,sc in MAPS:
        n=m['name'];os.makedirs(R+'data/maps/'+n,exist_ok=True);json.dump(m,open(R+f'data/maps/{n}/map.json','w'),indent=2,ensure_ascii=False);open(R+f'data/maps/{n}/scripts.inc','w').write(sc)
    f=R+'data/maps/map_groups.json';g=json.load(open(f));k=[k for k in g['group_order'] if after in g[k]][0]
    for m,_ in MAPS:
        if m['name'] not in g[k]:g[k].append(m['name'])
    json.dump(g,open(f,'w'),indent=2);f=R+'data/event_scripts.s';t=open(f).read()
    for m,_ in MAPS:
        q=f'\t.include "data/maps/{m["name"]}/scripts.inc"\n';a=f'\t.include "data/maps/{after}/scripts.inc"\n'
        if q not in t:assert a in t;t=t.replace(a,a+q)
    open(f,'w').write(t)
