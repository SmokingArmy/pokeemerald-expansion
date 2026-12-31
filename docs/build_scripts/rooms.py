"""Four rooms of their own, put together from the furniture blocks of the house tilesets"""
import json,numpy as np,os,shutil
R=__file__.split('docs/')[0] or './'
J=json.load(open(R+'data/layouts/layouts.json'));LJ={l.get('id'):l for l in J['layouts'] if l}
def bl(c):
    l=LJ['LAYOUT_'+c];return np.fromfile(R+l['blockdata_filepath'],'<u2').reshape(l['height'],l['width']).copy()
tun,bri,flat,f1,f2,cut=[bl(c) for c in('ROUTE116_TUNNELERS_REST_HOUSE','ROUTE104_MR_BRINEYS_HOUSE','RUSTBORO_CITY_FLAT1_1F','FORTREE_CITY_HOUSE1','FORTREE_CITY_HOUSE2','RUSTBORO_CITY_CUTTERS_HOUSE')]
G=0x3229
# sailor's widow: jars on the left, one table by the window
a=tun.copy();a[3:7,1:]=G;a[:3,1:3]=tun[:3,3:5];a[:3,5:7]=tun[:3,1:3];a[3,0:2]=bri[3,0:2];a[4,0]=bri[4,0];a[5,0]=0x3221
a[3:5,4:6]=tun[4:6,1:3];a[4,3]=0x3244;a[4,6]=0x3244
# bright kitchen
b=flat[:,3:].copy();b[:3,0]=flat[:3,5];b[2,0]=0x332b;b[3:6,0]=0x332b;b[6,0]=0x3346;b[7,0]=0x374e;b[6,1]=0x3347;b[7,1]=0x374f
# tree house of a family that never throws anything away
c=f2.copy();c[0:3,5:7]=f1[0:3,5:7];c[1,6]=0x7e0;c[2,6]=0x33e8;c[1,5]=f1[1,5]
# pagoda: pillars, two low tables, scrolls
d=bri.copy();d[3:7,1:]=G;d[3:7,0]=0x3221;d[:3,1:3]=bri[:3,5:7];d[:3,9:11]=bri[:3,1:3];d[:3,8]=bri[:3,3]
for x in(2,8):d[4:6,x:x+2]=bri[4:6,7:9];d[5,x-1]=0x3244;d[5,x+2]=0x3244
for m,g,door in(('Tidehaven_House1',a,(4,5)),('Tidehaven_House2',b,(3,4)),('Aerie_House',c,(3,4)),('Crownreach_Pagoda',d,(5,6))):
    p=f'data/layouts/{m}';os.makedirs(R+p,exist_ok=True);g.astype('<u2').tofile(R+p+'/map.bin')
    shutil.copy(R+LJ['LAYOUT_HOUSE1']['border_filepath'],R+p+'/border.bin')
    i='LAYOUT_'+{'Tidehaven_House1':'TIDEHAVEN_HOUSE1','Tidehaven_House2':'TIDEHAVEN_HOUSE2','Aerie_House':'AERIE_HOUSE','Crownreach_Pagoda':'CROWNREACH_PAGODA'}[m]
    e=dict(LJ['LAYOUT_HOUSE1'],id=i,name=m+'_Layout',width=g.shape[1],height=g.shape[0],border_filepath=p+'/border.bin',blockdata_filepath=p+'/map.bin')
    if i not in LJ:J['layouts'].append(e);LJ[i]=e
    f=R+f'data/maps/{m}/map.json';j=json.load(open(f));j['layout']=i
    for w,x in zip(j['warp_events'],door):w['x']=x;w['y']=g.shape[0]-1
    pos={'Tidehaven_House1':[(6,5)],'Tidehaven_House2':[(4,4),(3,5)],'Aerie_House':[(2,3),(5,4)],'Crownreach_Pagoda':[(5,4)]}[m]
    for o,(x,y) in zip(j['object_events'],pos):o['x']=x;o['y']=y
    if m=='Crownreach_Pagoda':j['object_events'][0]['movement_type']='MOVEMENT_TYPE_FACE_DOWN'
    json.dump(j,open(f,'w'),indent=2,ensure_ascii=False);open(f,'a').write('\n')
json.dump(J,open(R+'data/layouts/layouts.json','w'),indent=2);open(R+'data/layouts/layouts.json','a').write('\n')
