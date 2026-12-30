import json,re
R='/home/claude/repo/data/maps/'
def w(d,x,y,i):return{'x':x,'y':y,'elevation':0,'dest_map':'MAP_DRESCO_CITY_GATE','dest_warp_id':str(i)}
def sv(m,j):json.dump(j,open(R+m+'/map.json','w'),indent=2,ensure_ascii=False);open(R+m+'/map.json','a').write('\n')
j=json.load(open(R+'DrescoCity/map.json'));j['warp_events']+=[w(0,51,60,0),w(0,52,60,1)]
for c in j['coord_events']:c['script']='DrescoCity_RoadClosed'
sv('DrescoCity',j)
j=json.load(open(R+'Route102/map.json'));j['warp_events']+=[w(0,19,31,2),w(0,20,31,3)]
for c in j['coord_events']:c['script']='Route102_RoadClosed';c['x']=11 if 0 else 7
o=j['object_events'][8];o['x'],o['y']=15,33
b=j['bg_events'][0];b['x'],b['y']=17,31
sv('Route102',j)
p=R+'Route102/scripts.inc';s=open(p).read()
s=re.sub(r'Multiverse102_ToPetalburg::.*?\tend\n','''Route102_RoadClosed::
	lockall
	msgbox Route102_Text_RoadClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, Route102_Movement_StepBack
	waitmovement 0
	releaseall
	end

Route102_Movement_StepBack:
	walk_right
	step_end

Route102_Text_RoadClosed:
	.string "The road to DRESCO CITY is being\\n"
	.string "rebuilt. Everyone is using the GATE.$"
''',s,1,re.S)
s=s.replace('.string "{LEFT_ARROW} DRESCO CITY$"','.string "{RIGHT_ARROW} GATE to DRESCO CITY$"',1);open(p,'w').write(s)
p=R+'DrescoCity/scripts.inc';s=open(p).read()
s=re.sub(r'DrescoCity_ToRoute102::.*?\tend\n','''DrescoCity_RoadClosed::
	lockall
	msgbox DrescoCity_Text_RoadClosed, MSGBOX_DEFAULT
	closemessage
	applymovement LOCALID_PLAYER, DrescoCity_Movement_StepBack
	waitmovement 0
	releaseall
	end
DrescoCity_Movement_StepBack:
	walk_left
	step_end
DrescoCity_Text_RoadClosed:
	.string "The road is closed for repairs.\\n"
	.string "ROUTE 102 is through the GATE.$"
''',s,1,re.S);open(p,'w').write(s)
T={'Clerk':["Welcome to the DRESCO GATE!\\n","Left door for the city, right door\\l"if 0 else"The left door goes to the city.\\p","The right door goes to ROUTE 102.\\n","Have a safe trip!"],
'Hiker':["I walked all of ROUTE 102 to get here.\\p","Now I hear the whole city is uphill.\\n","My knees want a word with me."],
'Gentleman':["I come to DRESCO on business twice\\n","a month. It never looks the same.\\p","Always a new tower going up."],
'Twin':["Mom said stay where she can see me.\\p","So I'm going around the bench and\\n","around the bench and around…"],
'Map':["A map of the region. A red dot marks\\n","DRESCO, right beside ROUTE 102."],
'Board':["CITY BUS   Every 10 minutes\\n","ROUTE 102   On foot only"],
'WindowCity':["DRESCO CITY. All those lit windows…"],'WindowForest':["ROUTE 102. You can almost smell the\\n","grass from here."],
'Drinks':["It's a drinks machine. Every last\\n","button says SOLD OUT."],'Leaflets':["Leaflets for things to do in the city.\\p","“See DRESCO from the rooftops!”"]}
o='DrescoCity_Gate_MapScripts::\n\t.byte 0\n\n'
for k,v in T.items():
    n='NPC' if k in('Clerk','Hiker','Gentleman','Twin') else 'SIGN';o+=f'DrescoGate_{k}::\n\tmsgbox DrescoGate_Text_{k}, MSGBOX_{n}\n\tend\n\nDrescoGate_Text_{k}:\n'+''.join(f'\t.string "{t}{"$" if i==len(v)-1 else ""}"\n' for i,t in enumerate(v))+'\n'
open(R+'DrescoCity_Gate/scripts.inc','w').write(o)
j=json.load(open(R+'DrescoCity_Gate/map.json'))
for x,k in((6,'Drinks'),(7,'Drinks'),(10,'Leaflets')):j['bg_events'].append(dict(j['bg_events'][0],x=x,y=2,script='DrescoGate_'+k))
sv('DrescoCity_Gate',j)
