import sys;sys.path[:0]=['/home/claude/w/orbit']
from rooms2 import *
from pads import *
import json,struct,shutil
R='/home/claude/repo/'
f=R+'data/layouts/layouts.json';old=json.load(open(f))['layouts']
W=30;H=11;base=np.zeros((H*16,W*16,4),np.uint8);base[...,3]=255;top=np.zeros_like(base)
for i,r in enumerate(ROOMS2):base[:,i*240:i*240+240,:3]=r.a;top[:,i*240:i*240+240]=r.top
im=[Image.fromarray(q) for q in(base,np.zeros_like(base),top)]
beh={(o+x,10):'MB_SOUTH_ARROW_WARP' for o in(0,15) for x in(7,8)}
beh.update({(x,4):'MB_COUNTER' for x in(11,12,13,14)});beh.update({(15+x,5):'MB_COUNTER' for x in(12,13,14)})
T,pal,M,g,_,bl,_=make(im,im,60,beh);b=g|(3<<12)
TS=('NeonLounge','NeonLoungeB');install(TS,('primary/neon_lounge','secondary/neon_lounge_b'),T,pal,M)
F_=lambda q:'MOVEMENT_TYPE_FACE_'+q;LA='MOVEMENT_TYPE_LOOK_AROUND'
def o(gfx,x,y,s,mt=LA,**k):return dict(O('OBJ_EVENT_GFX_'+gfx,x,y,s,mt=mt),**k)
def add(i,name,lid,mid,mus,so,oe,bg,back):
    q=np.array(b[:,i*15:i*15+15]);gg=g[:,i*15:i*15+15];rects(q,gg,so)
    addmap(name,lid,mid,q,bl|1<<10,TS,'NebulaneBase_HQ',music=mus,map_type='MAP_TYPE_INDOOR',region_map_section='MAPSEC_NEON_CITY',weather='WEATHER_NONE',allow_cycling=False,allow_running=True,object_events=oe,bg_events=bg,warp_events=[W_(7,10,'MAP_NEON_CITY',back),W_(8,10,'MAP_NEON_CITY',back)])
    v=q>>10&3
    for e in oe:assert v[e['y'],e['x']]==0,(name,e['graphics_id'])
H='OrbitHotel_';K_='Karaoke_'
add(0,'NeonCity_Hotel','LAYOUT_NEON_CITY_HOTEL','MAP_NEON_CITY_HOTEL','MUS_VERDANTURF',[(0,0,14,2),(10,3,11,3),(13,3,14,3),(10,4,14,4),(0,4,2,5),(0,7,2,8),(0,10,1,10),(11,9,14,10)],
 [o('TEALA',12,3,H+'Clerk',F_('DOWN')),o('LITTLE_BOY',6,6,H+'Kid',F_('DOWN')),o('OLD_MAN',9,7,H+'OldMan',F_('LEFT')),o('MAN_3',3,5,H+'Guest',F_('DOWN')) if 0 else o('SAILOR',3,7,H+'Guest',F_('RIGHT'))],
 [S(x,2,H+n) for x,n in((0,'Shut'),(1,'Shut'),(2,'Sleeper'),(3,'Sleeper'),(4,'Open'),(5,'Open'),(6,'Shut'),(7,'Shut'),(8,'Sleeper2'),(9,'Sleeper2'))]+[S(11,9,H+'Drinks'),S(12,9,H+'Drinks')],14)
add(1,'NeonCity_Karaoke','LAYOUT_NEON_CITY_KARAOKE','MAP_NEON_CITY_KARAOKE','MUS_GAME_CORNER',[(0,0,14,2),(3,3,3,4),(11,3,11,4),(7,3,7,3),(4,5,6,5),(8,5,10,5),(12,3,14,3),(12,5,14,5),(0,4,2,5),(1,6,1,6),(0,7,2,8),(3,10,4,10),(13,9,14,10)],
 [o('BARD',4,4,K_+'Host',F_('DOWN')) if 0 else o('MAN_4',9,4,K_+'Host',F_('DOWN'),local_id='LOCALID_KARAOKE_HOST'),o('WOMAN_2',13,4,K_+'Bar',F_('DOWN')),o('GIRL_2',5,7,K_+'Fan1',F_('UP'),local_id='LOCALID_KARAOKE_FAN1'),o('BOY_1',9,7,K_+'Fan2',F_('UP'),local_id='LOCALID_KARAOKE_FAN2'),o('YOUNGSTER',3,6,K_+'Fan3',F_('RIGHT'),local_id='LOCALID_KARAOKE_FAN3')],
 [S(7,3,K_+'Mic'),S(13,9,K_+'Jukebox'),S(14,9,K_+'Jukebox'),S(13,10,K_+'Jukebox')],15)
j=json.load(open(f));n={l['id']:l for l in j['layouts'] if l.get('id')};ids={l.get('id') for l in old};j['layouts']=[n.get(l.get('id'),l) if l.get('id') else l for l in old]+[l for l in j['layouts'] if l.get('id') and l['id'] not in ids];json.dump(j,open(f,'w'),indent=2);open(f,'a').write('\n')
# the two doors in the city
A='data/tilesets/secondary/neon_city_lights/';P='data/tilesets/primary/neon_city/'
ms,mp=[bytearray(open(R+q+'metatiles.bin','rb').read()) for q in(A,P)];at,ap=[bytearray(open(R+q+'metatile_attributes.bin','rb').read()) for q in(A,P)]
mf=R+'data/layouts/NeonCity/map.bin';d=np.fromfile(mf,'<u2').reshape(64,66)
for (x,y),new in(((21,13),1018),((9,28),1019)):
    v=int(d[y,x])
    if v&0x3ff==new:continue
    m=v&0x3ff;s,sa=(mp,ap) if m<512 else (ms,at);k=m%512;ms[(new-512)*24:(new-512)*24+24]=s[k*24:k*24+24];w=sa[k*2]|sa[k*2+1]<<8;w=(w&~0xff)|96;at[(new-512)*2]=w&255;at[(new-512)*2+1]=w>>8;d[y,x]=new|(3<<12)
d.astype('<u2').tofile(mf);open(R+A+'metatiles.bin','wb').write(ms);open(R+A+'metatile_attributes.bin','wb').write(at)
p=R+'data/maps/NeonCity/map.json';m=json.load(open(p))
for x,y,t in((21,13,'MAP_NEON_CITY_HOTEL'),(9,28,'MAP_NEON_CITY_KARAOKE')):
    if not any(q['dest_map']==t for q in m['warp_events']):m['warp_events'].append(W_(x,y,t,0))
m['bg_events']=[q for q in m['bg_events'] if q.get('script') not in('NeonCity_HotelDoor','NeonCity_KaraokeDoor')]
json.dump(m,open(p,'w'),indent=2);open(p,'a').write('\n');print([ (i,q['dest_map']) for i,q in enumerate(m['warp_events'])][-3:])
