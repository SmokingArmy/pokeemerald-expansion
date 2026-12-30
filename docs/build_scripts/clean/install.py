"""Writes the cleaned maps: Evermere, Route 101, Bellin, Route 102's south shore, and joins them"""
from bellin import *
import json,town,r101
C='/home/claude/repo/'
pt_,t=town.make();pr,_=r101.make()
# trees whose roots reach over the edge between Bellin and the route
pb,tl,newpal,BM,BA,bid,H=convert()
r2=Map('LAYOUT_ROUTE102');d2=r2.d.astype(int).copy()
for x in range(r2.w):
    i=int(d2[44,x])&1023
    if i==97:d2[44,x]=105|(d2[44,x]&~1023)
    if i==98:d2[44,x]=106|(d2[44,x]&~1023)
    if i==96:d2[44,x]=104|(d2[44,x]&~1023)
save_sets()
def wr(l,d):
    l=LAY[l];np.asarray(d).astype('<u2').tofile(R+l['blockdata_filepath'])
wr('LAYOUT_LITTLEROOT_TOWN',pt_.d);wr('LAYOUT_ROUTE101',pr.d);wr('LAYOUT_ROUTE102',d2);wr('LAYOUT_OLDALE_TOWN',pb.d)
bd=np.array([pb.d[1,0],pb.d[1,1],pb.d[2,0],pb.d[2,1]])
bd=np.array([pr.d[2,2],pr.d[2,3],pr.d[3,2],pr.d[3,3]])
for l in('LAYOUT_ROUTE101','LAYOUT_OLDALE_TOWN'):bd.astype('<u2').tofile(R+LAY[l]['border_filepath'])
p=R+'data/layouts/layouts.json';j=json.load(open(p))
for l in j['layouts']:
    if l.get('id')=='LAYOUT_OLDALE_TOWN':l['height']=H;l['primary_tileset']='gTileset_EvermereOutdoors'
json.dump(j,open(p,'w'),indent=2);open(p,'a').write('\n')
# Bellin's own bank
q=R+'data/tilesets/secondary/bellin_town/';a=tl.reshape(32,16,8,8).swapaxes(1,2).reshape(256,128).astype(np.uint8);i=Image.fromarray(a,'P');i.putpalette([v for k in range(16) for v in(k*17,)*3]);i.save(q+'tiles.png',bits=4)
BM.astype('<u2').tofile(q+'metatiles.bin');BA.astype('<u2').tofile(q+'metatile_attributes.bin')
oldpal=[(B.P if k<6 else B.S).pals[k] for k in range(13)]
for k in range(16):
    c=[tuple(int(v)*8 for v in z) for z in newpal[k]] if k in newpal else [(0,0,0)]*16;open(q+f'palettes/{k:02d}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%z for z in c))
f=R+'src/field_door.c';s=open(f).read()
for n,o,old in(('house1',8,545),('house2',3,577),('glass',5,609)):
    im=Image.open(R+f'graphics/door_anims/bellin_{n}.png');x=np.array(im);src=np.array(oldpal[o]);u=[v for v in np.unique(x) if v]
    best=min(((sum((((np.array(newpal[k][1:])*8-src[v])**2)*np.array([2,4,1.5])).sum(1).min()*(x==v).sum() for v in u)),k) for k in newpal);k=best[1];y=np.zeros_like(x)
    for v in u:y[x==v]=(((np.array(newpal[k][1:])*8-src[v])**2)*np.array([2,4,1.5])).sum(1).argmin()+1
    im2=Image.fromarray(y,'P');im2.putpalette([w for z in range(16) for w in(z*17,)*3]);im2.save(R+f'graphics/door_anims/bellin_{n}.png',bits=4);N_={'house1':'House1','house2':'House2','glass':'Glass'}[n]
    s=re.sub(r'(sDoorAnimPalettes_Bellin'+N_+r'\[\] = )\{[^}]*\}',r'\1{'+', '.join([str(k)]*8)+'}',s);s=s.replace('{ .metatileNum = %d, .tileset = &gTileset_BellinTown'%old,'{ .metatileNum = %d, .tileset = &gTileset_BellinTown'%bid[old]);print('door',n,'palette',k,'error',round(best[0]),'block',bid[old])
open(f,'w').write(s)
# events
def mj(n):return json.load(open(R+f'data/maps/{n}/map.json'))
def sv(n,j):open(R+f'data/maps/{n}/map.json','w').write(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
j=mj('OldaleTown')
for k in('object_events','warp_events','bg_events'):
    for o in j[k]:o['y']+=N
j['coord_events']=[];j['connections']=[dict(map='MAP_ROUTE101',offset=0,direction='down'),dict(map='MAP_ROUTE102',offset=-27,direction='up')];sv('OldaleTown',j)
j=mj('Route101');j['coord_events']=[];j['connections']=[c for c in j['connections'] if c['direction']=='down']+[dict(map='MAP_OLDALE_TOWN',offset=0,direction='up')]
for o in j['object_events']:
    if 'Youngster' in o['script']:o['x'],o['y']=24,42
    if o['script']=='Route101_EventScript_Boy':o['x'],o['y']=26,12
j['bg_events'][0].update(x=21,y=3);j['bg_events'][1].update(x=17,y=44);sv('Route101',j)
j=mj('Route102');j['coord_events']=[c for c in j['coord_events'] if c['script']!='Multiverse102_ToOldale'];j['connections']=[dict(map='MAP_OLDALE_TOWN',offset=27,direction='down')];sv('Route102',j)
