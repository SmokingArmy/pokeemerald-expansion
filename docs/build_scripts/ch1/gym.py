"""Dresco Gym: a steel arena with a training bay on each side"""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/pad','/home/claude/w/city']
import numpy as np,json
from PIL import Image,ImageDraw
import mapr
m=mapr.Map('LAYOUT_DRESCO_CITY_RED_DOOR_LAB');lab=np.array(m.render().convert('RGB'));N=17*16
met=lambda i:m.metat(i)
DARK,LITE=met(205),met(198);W0=[met(i) for i in(139,153,167)]
cv=np.zeros((N,N,3),np.uint8)
for y in range(17):
    for x in range(17):cv[y*16:y*16+16,x*16:x*16+16]=DARK
I=Image.fromarray(cv);d=ImageDraw.Draw(I);C=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
lit=Image.fromarray(np.tile(LITE,(17,17,1)))
# lit floor: the arena in the middle, a bay to each side, the way in
lm=Image.new('L',(N,N),0);l=ImageDraw.Draw(lm)
l.rectangle((80,40,191,271),fill=255);l.rectangle((24,136,247,199),fill=255)
I.paste(lit,(0,0),lm);L=np.array(lm)>0;a=np.array(I)
from scipy import ndimage as nd
ed=L&~nd.binary_erosion(L);ed[-1]=0;sh=nd.shift(L.astype(int),(3,0),order=0)>0
inn=L&~nd.binary_erosion(L,iterations=3);a[inn]=(a[inn]*.8).astype(np.uint8);a[ed]=C('38d8f8')
I=Image.fromarray(a);d=ImageDraw.Draw(I)
# court markings
W=C('c8d8f0');G=C('f0c048')
d.rounded_rectangle((96,104,175,247),6,outline=W);d.line((96,176,175,176),fill=W)
for x0 in(32,192):d.rounded_rectangle((x0,144,x0+47,191),5,outline=G);d.line((x0+24,145,x0+24,190),fill=G)
em=Image.fromarray(lab[96:128,96:144]);E=np.array(em);bg=np.tile(LITE,(2,3,1));mk=nd.binary_fill_holes((np.abs(E.astype(int)-bg).sum(2)>12));mk=nd.binary_opening(mk) | mk
I.paste(em,(112,161),Image.fromarray((mk*255).astype(np.uint8)))
# back wall
for x in range(0,N,16):
    for k in range(3):I.paste(Image.fromarray(W0[k]),(x,k*16))
a=np.array(I);a[48:54]=(a[48:54]*.62).astype(np.uint8);I=Image.fromarray(a)
def obj(box,at,shadow=True):
    o=lab[box[1]:box[3],box[0]:box[2]];p=np.array(I);x,y=at;h,w=o.shape[:2]
    if shadow:p[y+h:y+h+3,x+1:x+w-1]=(p[y+h:y+h+3,x+1:x+w-1]*.55).astype(np.uint8)
    p[y:y+h,x:x+w]=o;I.paste(Image.fromarray(p))
obj((2,0,65,82),(105,0))                       # the League terminal
obj((175,0,238,82),(8,0));obj((175,0,238,82),(201,0))   # readouts
# pressure rigs, one against each side wall
obj((4,98,72,178),(3,0+88)) if 0 else None
r=lab[97:178,4:72];M=np.ones(r.shape[:2],bool);M[:14,:22]=0;M[:14,45:]=0
def rig(x,y):
    p=np.array(I);h,w=r.shape[:2];p[y+h:y+h+3,x+1:x+w-1]=(p[y+h:y+h+3,x+1:x+w-1]*.55).astype(np.uint8);q=p[y:y+h,x:x+w];q[M]=r[M];I.paste(Image.fromarray(p))
# bumpers around the bays, weights in the corners
d=ImageDraw.Draw(I)
def crate(x,y):obj((165,128,186,152) if 0 else (166,128,186,151),(x,y))
def weights(x,y):
    d=ImageDraw.Draw(I)
    for k in range(3):
        X=x+k*15;d.ellipse((X,y+4,X+13,y+17),fill=C('181830'));d.ellipse((X+1,y+4,X+12,y+15),fill=C(('6878a0','8890b8','6878a0')[k]));d.ellipse((X+4,y+7,X+9,y+12),fill=C('282848'));d.arc((X+1,y+4,X+12,y+15),180,280,fill=C('d0d8f0'))
    d.rectangle((x-2,y+15,x+44,y+20),fill=C('181830'));d.rectangle((x-1,y+16,x+43,y+18),fill=C('485078'));d.line((x-1,y+16,x+43,y+16),fill=C('8890b8'))
def statue(x,y):                               # gym pillars by the door
    d=ImageDraw.Draw(I);O=C('181830');d.rectangle((x,y+18,x+15,y+31),fill=O);d.rectangle((x+1,y+19,x+14,y+30),fill=C('586088'));d.line((x+1,y+19,x+14,y+19),fill=C('a8b0d0'));d.rectangle((x+3,y+22,x+12,y+27),fill=C('283058'));d.rectangle((x+4,y+23,x+11,y+24),fill=C('38d8f8'))
    d.ellipse((x+1,y+3,x+14,y+17),fill=O);d.ellipse((x+2,y+4,x+13,y+16),fill=C('8890b8'));d.arc((x+2,y+4,x+13,y+16),170,290,fill=C('e0e8f8'));d.rectangle((x+2,y+9,x+13,y+11),fill=O);d.ellipse((x+5,y+7,x+10,y+13),fill=O);d.ellipse((x+6,y+8,x+9,y+12),fill=C('f0c048'))
weights(17,212);weights(211,212);statue(64,224);statue(192,224)
crate(6,244);crate(26,247);crate(246,244)
def rail(x0,x1,y):
    d=ImageDraw.Draw(I);d.rectangle((x0,y,x1,y+9),fill=C('181830'));d.rectangle((x0+1,y+1,x1-1,y+4),fill=C('8890b8'));d.line((x0+1,y+1,x1-1,y+1),fill=C('d0d8f0'));d.rectangle((x0+1,y+5,x1-1,y+8),fill=C('485078'))
    for x in range(x0+5,x1-5,10):d.rectangle((x,y+5,x+4,y+6),fill=C('f0c048'))
rail(16,79,119);rail(192,255,119)
for x in(136-24,136+8):pass
d=ImageDraw.Draw(I);d.rectangle((112,262,159,271),fill=C('283058'));d.rectangle((114,264,157,271),fill=C('3868b0'));d.line((114,264,157,264),fill=C('78b8f0'))
I.resize((N*3,N*3),0).save('/tmp/fr/gym.png')
if '-i' in sys.argv:
    from pads import *
    im=I.convert('RGBA');CL=Image.new('RGBA',im.size,(0,0,0,0));T,pal,M,g,_,bl,_=make([im,CL,CL],[im,CL,CL],40,{});b=g|(3<<12)
    rects(b,g,[(0,0,16,2),(0,3,3,5),(12,3,16,5),(6,3,9,4),(10,3,10,4),(1,7,4,7),(12,7,15,7),(1,13,3,14),(13,13,15,14),(4,14,4,15),(12,14,12,15),(0,15,2,16),(15,15,16,16),(0,16,6,16),(10,16,16,16)])
    install(('DrescoGym','DrescoGymB'),('primary/dresco_gym','secondary/dresco_gym_b'),T,pal,M)
    b.astype('<u2').tofile(R+'data/layouts/DrescoCity_Gym/map.bin');np.array([bl|1<<10]*4,'<u2').tofile(R+'data/layouts/DrescoCity_Gym/border.bin')
    p=R+'data/layouts/layouts.json';j=json.load(open(p))
    for q in j['layouts']:
        if q.get('id')=='LAYOUT_DRESCO_CITY_GYM':q.update(primary_tileset='gTileset_DrescoGym',secondary_tileset='gTileset_DrescoGymB')
    json.dump(j,open(p,'w'),indent=2)
    p=R+'data/maps/DrescoCity_Gym/map.json';j=json.load(open(p))
    for o in j['object_events']:
        if o['script']=='DrescoGym_Leader':o['y']=6
        if o['script']=='DrescoGym_Trainee1':o['x'],o['y']=3,10
        if o['script']=='DrescoGym_Trainee2':o['x'],o['y']=13,10
        if o['script']=='DrescoGym_Guide':o['x'],o['y']=6,14
    for o in j['bg_events']:
        if o['script']=='DrescoGym_Anchor':o['x'],o['y']=8,4
        if o['script']=='DrescoGym_Machine':o['y']=5
    k=[o for o in j['bg_events'] if o['script']=='DrescoGym_Anchor'][0];j['bg_events']+=[dict(k,x=7)] if not any(o['script']=='DrescoGym_Anchor' and o['x']==7 for o in j['bg_events']) else []
    json.dump(j,open(p,'w'),indent=2);open(p,'a').write('\n')
