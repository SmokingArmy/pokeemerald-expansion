import sys;ARG=sys.argv[:];sys.argv=['x'];sys.path[:0]=['/home/claude/w/neonin']
from rooms import *
sys.argv=ARG
import random
WW,HH=17,22;W,H=WW*16,HH*16;PK,CY,YE='f048a8','48d8f8','f0c048'
K=Image.new('RGB',(W,H),C('08081c'));d=ImageDraw.Draw(K);random.seed(7)
# space under a glass floor
for i in range(210):
    x,y=random.randrange(W),random.randrange(50,H);d.point((x,y),fill=C(random.choice(('282848','282848','585c7c','a4b0cc','5828a8'))))
for x,y in((14,300),(250,250),(150,130),(24,92),(180,330),(118,176)):
    d.line((x-2,y,x+2,y),fill=C('7884a4'));d.line((x,y-2,x,y+2),fill=C('7884a4'));d.point((x,y),fill=(255,255,255))
# floating slabs (tiles): name -> x0 y0 x1 y1, trim
SL=[((1,3,15,6),PK),((11,7,13,9),YE),((9,10,15,14),YE),((7,11,8,12),CY),((1,10,6,14),CY),((2,15,4,17),CY),((2,17,11,20),PK)]
def oct_(b,c=7):
    x0,y0,x1,y1=b[0]*16,b[1]*16,b[2]*16+15,b[3]*16+15;return[(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]
mask=Image.new('L',(W,H),0);md=ImageDraw.Draw(mask);own=np.full((H,W),-1)
for i,(b,c) in enumerate(SL):
    m=Image.new('L',(W,H),0);walk=b[2]-b[0]<3 or b[3]-b[1]<2
    if walk:ImageDraw.Draw(m).rectangle((b[0]*16,b[1]*16-(8 if b[3]-b[1]>1 else 0),b[2]*16+15,b[3]*16+15+(8 if b[3]-b[1]>1 else 0)),fill=255)
    else:ImageDraw.Draw(m).polygon(oct_(b),fill=255)
    m=np.array(m)>0;own[m&(own<0)]=i;md.bitmap((0,0),Image.fromarray((m*255).astype(np.uint8)),fill=255)
F=np.array(mask)>0;a=np.array(K)
for t in range(1,13):                                   # thickness of the slab, then its glow
    sh=np.roll(F,t,0);sh[:t]=0;z=sh&~F&~(np.isin(a,()).any(2) if 0 else np.zeros_like(F));a[z&(np.abs(a.astype(int)-C('282834')).sum(2)>0)&~(np.roll(F,t-1,0)&~F if t>1 else np.zeros_like(F))]=C('40405a' if t<3 else '282834' if t<9 else '181828')
low=np.roll(F,12,0);edge=low&~np.roll(F,11,0)&~F
idx=np.roll(own,12,0)
for i,(b,c) in enumerate(SL):a[edge&(idx==i)]=C(c)
fl=np.tile(DARK,(HH,WW,1))[:H,:W];lt=np.tile(LITE,(HH,WW,1))[:H,:W];a[F]=fl[F]
for (x0,y0,x1,y1) in((5,3,11,5),(3,11,5,13),(11,11,13,13),(4,18,9,19)):    # paler middles
    m=np.zeros_like(F);m[y0*16:y1*16+16,x0*16:x1*16+16]=1;m&=F;a[m]=lt[m];r=m&~nd.binary_erosion(m);a[r]=C('7884a4')
er=nd.binary_erosion(F,border_value=0);rim=F&~er
for i,(b,c) in enumerate(SL):
    a[rim&(own==i)]=C(c);z=er&~nd.binary_erosion(er)&(own==i);a[z]=(np.array(C(c))*.45+np.array([20,20,34])).astype(np.uint8)
# arrows of light along the bridges
def chev(x,y,dr,c):
    for t in range(5):
        for q in((t,-1),(-t,-1)) if 0 else ((t,0),(-t,0)):
            X,Y=(x+q[0],y+t) if dr=='U' else (x-t,y+q[0]);a[Y,X]=C(c);a[Y+(dr=='U'),X-(dr!='U')]=(np.array(C(c))*.6).astype(np.uint8)
for y in(246,262,278):chev(55,y,'U',CY)
for x in(120,134):chev(x-8,191,'R',CY)
for y in(119,152):chev(199,y,'U',YE)
# wall: dome ribs, screen, speakers, strips
w=np.array(Image.fromarray(a));I=Image.fromarray(a);d=ImageDraw.Draw(I)
d.rectangle((0,0,W,47),fill=C('302848'));d.rectangle((0,0,W,5),fill=C('181828'));d.line((0,6,W,6),fill=C('585c7c'))
for x in range(0,W,24):d.line((x+10,8,x+10,39),fill=C('282040'));d.line((x+11,8,x+11,39),fill=C('403860'))
d.line((0,22,W,22),fill=C('282040'));d.line((0,23,W,23),fill=C('403860'))
for x in(70,198):
    for t in range(4):d.rectangle((x,12+t*6,x+5,14+t*6),fill=C((PK,'9838d0',CY,'2068c0')[t]))
for x in range(0,W,48):d.rectangle((x-2,0,x+2,47),fill=C('282834'));d.line((x-2,0,x-2,47),fill=C('7884a4'));d.line((x+3,0,x+3,47),fill=C('10101a'))
d.rectangle((0,40,W,41),fill=C(PK));d.rectangle((0,42,W,42),fill=C('901860'));d.rectangle((0,47,W,47),fill=C('10101a'))
d.rounded_rectangle((82,3,189,38),3,fill=C('10101a'));d.rounded_rectangle((83,4,188,37),2,fill=C('585c7c'));d.rectangle((86,7,185,34),fill=C('100830'))
hs=(5,9,14,11,18,22,16,12,19,24,17,10,14,20,13,8,11,6)
for i,h in enumerate(hs):                               # equaliser
    for t in range(0,h,3):d.rectangle((90+i*5,32-t,93+i*5,33-t),fill=C(CY if t<9 else PK if t<18 else YE))
d.polygon([(141,9),(131,21),(136,21),(132,31),(144,18),(138,18)],fill=C('10101a'));d.polygon([(140,11),(133,20),(138,20),(134,28),(142,19),(137,19)],fill=(255,255,255))
def spk(x,y):
    d.rectangle((x,y,x+17,y+33),fill=C('10101a'));d.rectangle((x+1,y+1,x+16,y+32),fill=C('40405a'));d.line((x+1,y+1,x+1,y+32),fill=C('7884a4'))
    for cy,r in((y+8,4),(y+22,6)):d.ellipse((x+8-r,cy-r,x+9+r,cy+r),fill=C('10101a'));d.ellipse((x+10-r,cy-r+2,x+7+r,cy+r-2),fill=C('585c7c'));d.ellipse((x+8,cy-1,x+9,cy+1),fill=C(PK))
for x in(22,42):spk(x,17)
for x in(212,232):spk(x,17)
a=np.array(I);top=np.zeros((H,W,4),np.uint8)
R=Room.__new__(Room);R.a=a;R.top=top;R.w,R.h=WW,HH
# amps and plants, a rack of batteries by the walkway
R.put(*PLANT,20,48+14);R.put(*PLANT,236,48+14);R.put(*CONS,176,282,over=12) if 0 else None
def post(x,y,c):
    i=Image.fromarray(R.a);d=ImageDraw.Draw(i);d.rectangle((x,y,x+9,y+21),fill=C('10101a'));d.rectangle((x+1,y+1,x+8,y+20),fill=C('585c7c'));d.line((x+1,y+1,x+1,y+20),fill=C('a4b0cc'));d.rectangle((x+3,y+3,x+6,y+9),fill=C(c));d.rectangle((x+3,y+3,x+6,y+4),fill=(255,255,255));d.rectangle((x+2,y+14,x+7,y+15),fill=C('282834'));R.a=np.array(i)
for x,y in((20,170),(20,216),(243,170),(243,216)):post(x,y,CY if x<100 else YE)
i=Image.fromarray(R.a);d=ImageDraw.Draw(i);d.rectangle((112,326,143,335),fill=C('283058'));d.rectangle((114,328,141,335),fill=C(PK));d.line((114,328,141,328),fill=C('f8a8d8'));R.a=np.array(i)
OPEN=R.a.copy()
def beam(x0,y0,x1,y1,c,vert):
    """light gate over whole tiles"""
    a=R.a;cc=np.array(C(c),float);i=Image.fromarray(a);d=ImageDraw.Draw(i)
    if vert:                                            # blocks a walk to the right: posts above and below
        for q in(3,8,13):
            d.line((x0+q-1,y0,x0+q-1,y1),fill=tuple((cc*.55).astype(int)));d.line((x0+q+1,y0,x0+q+1,y1),fill=tuple((cc*.55).astype(int)));d.line((x0+q,y0,x0+q,y1),fill=(255,255,255) if q==8 else C(c))
        for y in(y0,y1-6):d.rectangle((x0,y,x0+15,y+6),fill=C('10101a'));d.rectangle((x0+1,y+1,x0+14,y+5),fill=C('7884a4'));d.rectangle((x0+3,y+2,x0+12,y+3),fill=C(c))
    else:
        for q in(2,7,12):
            d.line((x0,y0+q-1,x1,y0+q-1),fill=tuple((cc*.55).astype(int)));d.line((x0,y0+q+1,x1,y0+q+1),fill=tuple((cc*.55).astype(int)));d.line((x0,y0+q,x1,y0+q),fill=(255,255,255) if q==7 else C(c))
        for x in(x0,x1-6):d.rectangle((x,y0-2,x+6,y0+15),fill=C('10101a'));d.rectangle((x+1,y0-1,x+5,y0+14),fill=C('7884a4'));d.rectangle((x+2,y0+1,x+3,y0+12),fill=C(c))
    R.a=np.array(i)
beam(8*16,11*16,8*16+15,12*16+15,CY,True);beam(11*16,8*16,13*16+15,8*16+15,YE,False)
GATES=[[(8,11),(8,12)],[(11,7),(12,7),(13,7),(11,8),(12,8),(13,8)]]
Image.fromarray(R.a).resize((W*3,H*3),0).save('/tmp/fr/ngym.png')

FLOOR=F.copy();GATES_=GATES
if '-i' in ARG:
    RM,OPEN_,H_,WWpx=R,OPEN,H,W
    from pads import *
    R_=R;R=RM;OPEN=OPEN_;H=H_;W=WWpx
    TI=[(8,11),(8,12)]+[(x,y) for y in(7,8,9) for x in(11,12,13)];ex=np.zeros((16,W,4),np.uint8);ex[...,3]=255
    for i,(x,y) in enumerate(TI):ex[:,i*16:i*16+16,:3]=OPEN[y*16:y*16+16,x*16:x*16+16]
    base=np.zeros((H,W,4),np.uint8);base[...,3]=255;base[...,:3]=R.a;base=np.concatenate([base,ex]);Z=np.zeros_like(base);im=[Image.fromarray(q) for q in(base,Z,Z)]
    beh={(x,20):'MB_SOUTH_ARROW_WARP' for x in(7,8)};T,pal,M,g,_,bl,_=make(im,im,60,beh);b=g[:HH]|(3<<12)
    walk=np.zeros((HH,WW),bool)
    for y in range(HH):
        for x in range(WW):walk[y,x]=FLOOR[y*16+3:y*16+13,x*16+3:x*16+13].mean()>.8
    walk[3]&=False;walk[3,5:12]=True;walk[4,1]=walk[4,15]=False
    for x,y in((1,10),(1,11),(1,13),(1,14),(15,10),(15,11),(15,13),(15,14)):walk[y,x]=False
    for x,y in GATES_[0]+[(11,8),(12,8),(13,8)]:walk[y,x]=False
    b[~walk]|=1<<10
    TS=('NeonGym','NeonGymB');install(TS,('primary/neon_gym','secondary/neon_gym_b'),T,pal,M)
    P='NeonGym_';F_=lambda q:'MOVEMENT_TYPE_FACE_'+q;tr=lambda o,n:dict(o,trainer_type='TRAINER_TYPE_NORMAL',trainer_sight_or_berry_tree_id=str(n))
    lj=open(R_+'data/layouts/layouts.json').read() if 0 else open('/home/claude/repo/data/layouts/layouts.json').read();old=json.loads(lj)['layouts']
    addmap('NeonCity_Gym','LAYOUT_NEON_CITY_GYM','MAP_NEON_CITY_GYM',b,bl|1<<10,TS,'NebulaneBase_HQ',music='MUS_GYM',map_type='MAP_TYPE_INDOOR',region_map_section='MAPSEC_NEON_CITY',weather='WEATHER_NONE',allow_cycling=False,allow_running=True,
      object_events=[O('OBJ_EVENT_GFX_NEON_LEADER',8,4,P+'Leader',mt=F_('DOWN')),tr(O('OBJ_EVENT_GFX_MAN_3',3,11,P+'Trainer1',mt=F_('DOWN')),3),tr(O('OBJ_EVENT_GFX_PSYCHIC_M',13,12,P+'Trainer2',mt=F_('LEFT')),4),tr(O('OBJ_EVENT_GFX_BEAUTY',9,5,P+'Trainer3',mt=F_('RIGHT')),3),O('OBJ_EVENT_GFX_REPORTER_M',5,19,P+'Guide',mt=F_('RIGHT'))],
      bg_events=[S(x,2,P+'Screen') for x in range(5,12)]+[S(x,12 if x==1 else 11,P+'Battery') for x in()]+[S(8,11,P+'Gate1'),S(8,12,P+'Gate1'),S(11,8,P+'Gate2'),S(12,8,P+'Gate2'),S(13,8,P+'Gate2')],
      warp_events=[W_(7,20,'MAP_NEON_CITY',12),W_(8,20,'MAP_NEON_CITY',12)])
    p='/home/claude/repo/data/layouts/layouts.json';j=json.load(open(p));n={l.get('id'):l for l in j['layouts'] if l.get('id')};ids={l.get('id') for l in old};j['layouts']=[n.get(l.get('id'),l) if l.get('id') else l for l in old]+[l for l in j['layouts'] if l.get('id') and l['id'] not in ids];json.dump(j,open(p,'w'),indent=2)
    G={f'{x},{y}':int(g[HH,i]) for i,(x,y) in enumerate(TI)};json.dump(G,open('/home/claude/w/ngym/open.json','w'));print(G)
    print('\n'.join(''.join('.' if v else '#' for v in r) for r in walk))
