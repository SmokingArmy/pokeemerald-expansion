import sys;ARG=sys.argv[:];sys.argv=['x'];sys.path[:0]=['/home/claude/w/neonin']
from rooms import *
sys.argv=ARG
import random;random.seed(11)
WW,HH=15,13;Wp,Hp=WW*16,HH*16;PK,CY,YE,GN=[C(v) for v in('f048a8','48d8f8','f0c048','48f098')];K=C('10101a')
a=np.tile(DARK,(HH,WW,1))[:Hp,:Wp].copy();I=Image.fromarray(a);d=ImageDraw.Draw(I)
# back wall with a gate in the middle
d.rectangle((0,0,Wp,47),fill=C('283848'));d.rectangle((0,0,Wp,4),fill=C('181828'));d.line((0,5,Wp,5),fill=C('585c7c'))
for x in range(0,Wp,24):d.line((x+10,6,x+10,14),fill=C('203040'));d.line((x+11,6,x+11,14),fill=C('385068'))
def crowd(x0,x1,y,n):                                  # rows of fans in the dark with light sticks
    for r in range(n):
        yy=y+r*9
        for x in range(x0+(r%2)*5,x1-7,10):
            c=C(('303850','383050','283858')[random.randrange(3)]);h=random.randrange(-1,2)
            d.rectangle((x,yy+6+h,x+8,yy+14),fill=c);d.ellipse((x+1,yy+h,x+7,yy+6+h),fill=c);d.arc((x+1,yy+h,x+7,yy+6+h),190,320,fill=C('7884a4'))
            if random.random()<.5:
                q=(PK,CY,YE,GN)[random.randrange(4)];sx=x+(9 if random.random()<.5 else 0);d.line((sx,yy+h-3,sx,yy+2+h),fill=q);d.point((sx,yy+h-3),fill=(255,255,255))
def rail(x0,y0,x1,c):d.rectangle((x0,y0,x1,y0+8),fill=K);d.rectangle((x0+1,y0+1,x1-1,y0+7),fill=C('40405a'));d.line((x0+1,y0+1,x1-1,y0+1),fill=c);d.line((x0+1,y0+2,x1-1,y0+2),fill=tuple(int(v*.55) for v in c))
d.rectangle((4,15,87,38),fill=C('181828'));d.rectangle((152,15,235,38),fill=C('181828'))
crowd(6,87,17,2);crowd(154,235,17,2);rail(0,38,88,GN);rail(151,38,239,GN)
# gate
d.rectangle((89,4,150,47),fill=K);d.rectangle((91,6,148,47),fill=C('585c7c'));d.rectangle((93,8,146,16),fill=C('100830'))
for i in range(11):d.rectangle((96+i*4+ (i>4)*2,11,97+i*4+(i>4)*2,13),fill=(PK,CY,YE)[i%3])
d.rectangle((99,19,140,47),fill=K);
for y in range(21,47,4):d.line((101,y,138,y),fill=C('282834'))
for x in(94,143):d.rectangle((x,20,x+2,44),fill=GN);d.line((x,20,x,44),fill=(255,255,255))
# stands left and right
for sx0,sx1 in((0,31),(208,239)):
    d.rectangle((sx0,48,sx1,143),fill=C('181828'))
crowd(1,32,52,9);crowd(209,240,52,9)
for x,e in((29,1),(206,0)):
    d.rectangle((x,48,x+5,151),fill=K);d.rectangle((x+1,48,x+4,150),fill=C('40405a'));d.line((x+(4 if e else 1),48,x+(4 if e else 1),150),fill=GN)
for x0,x1 in((0,34),(206,239)):
    d.rectangle((x0,143,x1,152),fill=K);d.rectangle((x0,144,x1,151),fill=C('40405a'));d.line((x0,144,x1,144),fill=GN)
# the ring
def poly(x0,y0,x1,y1,c):return[(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]
d.polygon(poly(48,60,191,143,20),fill=K);d.polygon(poly(49,61,190,141,20),fill=C('303048'))
R0=Image.fromarray(np.tile(LITE,(HH,WW,1))[:Hp,:Wp]);m=Image.new('L',(Wp,Hp),0);ImageDraw.Draw(m).polygon(poly(50,56,189,136,20),fill=255);I.paste(R0,(0,0),m);d=ImageDraw.Draw(I)
d.polygon(poly(50,56,189,136,20),outline=GN);d.polygon(poly(51,57,188,135,20),outline=C('2c8860'));d.polygon(poly(58,63,181,129,17),outline=C('585c7c'))
d.line((68,96,171,96),fill=GN);d.line((68,97,171,97),fill=C('2c8860'))
d.ellipse((102,79,137,114),fill=K);d.ellipse((103,80,136,113),fill=GN);d.ellipse((106,83,133,110),fill=C('40405a'));d.rectangle((103,95,136,98),fill=K);d.rectangle((104,96,135,97),fill=GN);d.ellipse((113,90,126,103),fill=K);d.ellipse((114,91,125,102),fill=C('d4dcf0'));d.ellipse((117,94,122,99),fill=GN)
for x,y in((76,73),(163,73),(76,119),(163,119)):d.rectangle((x-1,y-1,x+1,y+1),fill=CY);d.point((x,y),fill=(255,255,255))
# reception
d.rectangle((62,154,83,179),fill=K);d.rectangle((63,155,82,165),fill=C('d4dcf0'));d.rectangle((63,163,82,165),fill=C('a4b0cc'));d.rectangle((63,167,82,178),fill=C('40405a'));d.line((63,167,82,167),fill=GN);d.rectangle((68,157,77,161),fill=C('100830'));d.rectangle((69,158,72,159),fill=CY)
d.rectangle((112,198,143,207),fill=C('183828'));d.rectangle((114,200,141,207),fill=GN);d.line((114,200,141,200),fill=(255,255,255))
a=np.array(I);R1=Room.__new__(Room);R1.a=a;R1.top=np.zeros((Hp,Wp,4),np.uint8);R1.w,R1.h=WW,HH
R1.put(*PLANT,4,172);R1.put(*PLANT,220,172);R1.put(VEND[...,:3],VEND[...,3]>0,196,156);R1.put(VEND[...,:3],VEND[...,3]>0,180,156)
RM=R1
Image.fromarray(RM.a).resize((Wp*4,Hp*4),0).save('/tmp/fr/arena.png')
if '-i' in ARG:
    from pads import *
    base=np.zeros((Hp,Wp,4),np.uint8);base[...,3]=255;base[...,:3]=RM.a;Z=np.zeros_like(base);im=[Image.fromarray(q) for q in(base,Z,Z)]
    beh={(x,12):'MB_SOUTH_ARROW_WARP' for x in(7,8)};beh[(4,10)]='MB_COUNTER';T,pal,M,g,_,bl,_=make(im,im,60,beh);b=g|(3<<12)
    rects(b,g,[(0,0,5,2),(6,0,6,2),(8,0,14,2),(0,3,1,9),(13,3,14,9),(4,9,4,11),(2,9,3,9),(0,10,1,11) if 0 else (0,11,0,12),(14,11,14,12),(11,10,12,11),(2,11,3,11)])
    P='NeonArena_';F_=lambda q:'MOVEMENT_TYPE_FACE_'+q;TS=('NeonArena','NeonArenaB');install(TS,('primary/neon_arena','secondary/neon_arena_b'),T,pal,M)
    f='/home/claude/repo/data/layouts/layouts.json';old=json.load(open(f))['layouts']
    op=dict(local_id='LOCALID_ARENA_RIVAL',**O('OBJ_EVENT_GFX_VAR_0',7,2,'0x0',mt=F_('DOWN'),f='FLAG_TEMP_11'))
    addmap('NeonCity_Arena','LAYOUT_NEON_CITY_ARENA','MAP_NEON_CITY_ARENA',b,bl|1<<10,TS,'NebulaneBase_HQ',music='MUS_B_ARENA',map_type='MAP_TYPE_INDOOR',region_map_section='MAPSEC_NEON_CITY',weather='WEATHER_NONE',allow_cycling=False,allow_running=True,
      object_events=[op,O('OBJ_EVENT_GFX_TEALA',3,10,P+'Desk',mt=F_('RIGHT')),O('OBJ_EVENT_GFX_EXPERT_M',10,10,P+'Veteran',mt=F_('UP')),O('OBJ_EVENT_GFX_LITTLE_BOY',3,12,P+'Kid',mt=F_('UP'))],
      bg_events=[S(11,11,P+'Drinks'),S(12,11,P+'Drinks')],warp_events=[W_(7,12,'MAP_NEON_CITY',13),W_(8,12,'MAP_NEON_CITY',13)])
    j=json.load(open(f));n={l['id']:l for l in j['layouts'] if l.get('id')};ids={l.get('id') for l in old};j['layouts']=[n.get(l.get('id'),l) if l.get('id') else l for l in old]+[l for l in j['layouts'] if l.get('id') and l['id'] not in ids];json.dump(j,open(f,'w'),indent=2)
