import numpy as np,json,re
R='/home/claude/repo/';L=json.load(open(R+'data/layouts/layouts.json'));l=next(q for q in L['layouts'] if q.get('id')=='LAYOUT_DRESCO_CITY');assert l['width']==48
b=np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],48)
for x,y in((2,7),(22,19),(6,27),(7,27),(1,53),(3,53),(4,53)):b[y,x]=(int(b[y,x])&~0xC00)|0x400
s=lambda a:(a&~np.uint16(0xC00))|np.uint16(0x400)
big=np.hstack([s(b[:,40:]),b,s(b[:,:8])]);top=s(big[15:23]);big=np.vstack([top,big]);big.astype('<u2').tofile(R+l['blockdata_filepath']);l['width'],l['height']=64,big.shape[0]
json.dump(L,open(R+'data/layouts/layouts.json','w'),indent=2)
p=R+'data/maps/DrescoCity/map.json';m=json.load(open(p))
sg=lambda x,y,k:dict(type='sign',x=x,y=y,elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_NORTH',script=k)
m['bg_events']+=[sg(2,7,'NebulaneBase_Center'),sg(22,19,'NebulaneBase_Mart'),sg(6,27,'DrescoCity_GymClosed'),sg(7,27,'DrescoCity_GymClosed')]
for k in('object_events','warp_events','coord_events','bg_events'):
    for e in m[k]:e['x']+=8;e['y']+=8
json.dump(m,open(p,'w'),indent=2)
p=R+'data/maps/DrescoCity/scripts.inc';t=open(p).read().rstrip()+'\n\nDrescoCity_GymClosed::\n\tmsgbox DrescoCity_TextGymClosed, MSGBOX_SIGN\n\tend\nDrescoCity_TextGymClosed:\n\t.string "DRESCO CITY GYM\\n"\n\t.string "Closed until further notice.$"\n';open(p,'w').write(t)
for p,a,c in((R+'data/maps/Route102/scripts.inc','MAP_DRESCO_CITY, 46, 54','MAP_DRESCO_CITY, 54, 62'),(R+'data/scripts/debug.inc','MAP_DRESCO_CITY, 44, 32','MAP_DRESCO_CITY, 52, 40')):
    t=open(p).read();assert a in t,p;open(p,'w').write(t.replace(a,c))
for n,ds in(('LittlerootTown',[(33,35)]),('OldaleTown',[(33,10),(37,19)])):
    p=R+f'data/maps/{n}/map.json';m=json.load(open(p));lay=next(q for q in L['layouts'] if q.get('id')==m['layout']);g=np.fromfile(R+lay['blockdata_filepath'],'<u2').reshape(lay['height'],lay['width'])
    for x,y in ds:
        assert (g[y,x]>>10)&3 and not (g[y+1,x]>>10)&3,(n,x,y,g[y-1:y+3,x]>>10&3)
        if not any((q['x'],q['y'])==(x,y) for q in m['bg_events']):m['bg_events'].append(sg(x,y,'Multiverse_DoorLocked'))
    json.dump(m,open(p,'w'),indent=2)
p=R+'data/maps/OldaleTown/scripts.inc';t=open(p).read()
if 'Multiverse_DoorLocked' not in t:open(p,'w').write(t.rstrip()+'\n\nMultiverse_DoorLocked::\n\tmsgbox Multiverse_TextDoorLocked, MSGBOX_SIGN\n\tend\nMultiverse_TextDoorLocked:\n\t.string "It\'s locked. No one seems to be home.$"\n')
print('ok',big.shape)
