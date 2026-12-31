"""Closes the ways around story gates: lake road, coast ranger, River Road, the friend's two camps."""
import json,re
R='data/maps/'
def L(m):return json.load(open(R+m+'/map.json'))
def S(m,j):open(R+m+'/map.json','w').write(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
def ev(x,y,var,val,s):return dict(type='trigger',x=x,y=y,elevation=0,var=var,var_value=val,script=s)
def add(j,e):
    if not any(o.get('x')==e['x'] and o.get('y')==e['y'] and o.get('script')==e['script'] for o in j['coord_events']):j['coord_events'].append(e)
def put(m,t):
    f=R+m+'/scripts.inc';s=open(f).read()
    if t.split(':')[0]+':' not in s:open(f,'w').write(s.rstrip('\n')+'\n\n'+t)
j=L('EvermereLakeside');add(j,ev(20,36,'VAR_TEMP_7','0','EvermereLakeside_SouthClosed'));S('EvermereLakeside',j)
j=L('Route103Coast')
for y in range(20,24):add(j,ev(46,y,'VAR_RIVER_STATE','0','CoastRoute_RiverGate'))
for y in list(range(12,19))+list(range(20,58)):add(j,ev(58,y,'VAR_RIVER_STATE','0','CoastRoute_RiverEdge'))
t='''CoastRoute_RiverEdge::
	lockall
	goto_if_ge VAR_SIGNAL_STATE, 6, CoastRoute_RiverEdgeOpen
	msgbox CoastRoute_RiverEdge_Text, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, CoastRoute_StepBack
	waitmovement 0
	releaseall
	end

CoastRoute_RiverEdgeOpen:
	setvar VAR_RIVER_STATE, 1
	releaseall
	end

CoastRoute_RiverEdge_Text:
	.string "The bridge up ahead is still being\\n"
	.string "repaired, and the river runs wild.$"

'''
def runs(ds):return ''.join('\t%s\n'%d for d in ds)+'\tstep_end\n\n'
for x in [22,23,24,25,26,27]+list(range(35,46)):
    add(j,ev(x,21,'VAR_FRIEND_STATE','0','CoastRoute_Friend%d'%x))
    d=['walk_fast_left' if x<31 else 'walk_fast_right']*abs(x-31)+['walk_fast_up']*2
    if x==27:d=['walk_fast_left']*3+['walk_fast_up']*3+['face_left']
    t+=f'''CoastRoute_Friend{x}::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_ROUTE103_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_ROUTE103_FRIEND, CoastRoute_FriendWalk{x}
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	goto CoastRoute_FriendTalk

CoastRoute_FriendWalk{x}:
'''+runs(d)
S('Route103Coast',j);put('Route103Coast',t)
j=L('RiverRoad');t=''
for y in range(18,38):
    add(j,ev(50,y,'VAR_RIVER_STATE','1','RiverRoad_Camp%d'%y))
    t+=f'''RiverRoad_Camp{y}::
	lockall
	applymovement LOCALID_PLAYER, RiverRoad_CampRun{y}
	waitmovement 0
	goto RiverRoad_CampCalled

RiverRoad_CampRun{y}:
'''+runs(['walk_fast_up']*(y-17)).lstrip('\n')
for y in (9,10):
    add(j,ev(50,y,'VAR_RIVER_STATE','1','RiverRoad_Camp%d'%y))
    t+=f'''RiverRoad_Camp{y}::
	lockall
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampRun{y}
	waitmovement 0
	goto RiverRoad_CampTalk

RiverRoad_CampRun{y}:
'''+runs(['walk_down']*(11-y)+['walk_right']*2)
t+='''RiverRoad_CampCalled:
	playbgm MUS_ENCOUNTER_MAY, FALSE
	playse SE_PIN
	applymovement LOCALID_RIVER_FRIEND, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYER, RiverRoad_CampWalk17
	waitmovement 0
	goto RiverRoad_CampTalk

'''
S('RiverRoad',j);put('RiverRoad',t)

# Willowmere's road guard could be passed on the grass above him: a bush closes the row
import struct
f='data/layouts/Willowmere/map.bin';d=bytearray(open(f,'rb').read())
d[2*(21*75+66):2*(21*75+66)+2]=d[2*(20*75+66):2*(20*75+66)+2];open(f,'wb').write(d)
