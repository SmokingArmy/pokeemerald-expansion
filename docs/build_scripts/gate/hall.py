import sys;ARG=sys.argv[:];sys.argv=['x'];sys.path[:0]=['/home/claude/w/neonin']
from rooms import *
sys.argv=ARG
WW,HH=17,10
fl=pc[64:80,176:192] if 0 else pc[48:64,176:192]
def room():
    g=fl.astype(float);l=g@[.3,.55,.15];lo,hi=l.min(),l.max();t=(l-lo)/max(1,hi-lo);a0=np.array(C('b8c0cc'),float);a1=np.array(C('ccd4dc'),float);F=(a0+(a1-a0)*t[...,None]).astype(np.uint8)
    a=np.tile(F,(HH,WW,1));i=Image.fromarray(a);d=ImageDraw.Draw(i)
    for x0,x1 in((48,95),(176,223)):                    # two runners from the desk to the doors
        d.rectangle((x0,80,x1,159),fill=C('4870a8'));d.rectangle((x0,80,x0+1,159),fill=C('80a8d8'));d.rectangle((x1-1,80,x1,159),fill=C('80a8d8'))
    d.rectangle((48,80,223,111),fill=C('4870a8'));d.rectangle((48,80,223,81),fill=C('80a8d8'));d.rectangle((96,110,175,111),fill=C('80a8d8'))
    d.rectangle((48,80,49,111),fill=C('80a8d8'));d.rectangle((222,80,223,111),fill=C('80a8d8'))
    for y in range(86,160,8):
        for x in range(50 if 1 else 0,222,8):
            if (48<=x<92 or 176<=x<220 or y<106):d.point((x+((y//8)%2)*4,y),fill=C('6890c8'))
    # wall
    d.rectangle((0,0,271,47),fill=C('c8d8e0'));d.rectangle((0,0,271,4),fill=C('304048'));d.rectangle((0,5,271,7),fill=C('a8b8c8'))
    for y in range(14,40,6):d.line((0,y,271,y),fill=C('b8c8d4'))
    d.rectangle((0,38,271,39),fill=C('50a8f8'));d.rectangle((0,40,271,47),fill=C('687888'));d.line((0,40,271,40),fill=C('90a0b0'));d.line((0,47,271,47),fill=C('304048'));d.rectangle((0,48,271,51),fill=C('8890a0'))
    def win(x,city):
        d.rectangle((x,10,x+45,35),fill=C('304048'));d.rectangle((x+1,11,x+44,34),fill=C('e0e8e8'));d.rectangle((x+3,13,x+42,32),fill=C('88c8f0'))
        d.rectangle((x+3,13,x+42,17),fill=C('b0dcf8'))
        if city:
            for bx,h,w in((3,9,7),(11,14,6),(18,7,8),(27,12,7),(35,9,8)):
                d.rectangle((x+bx,33-h,x+bx+w-1,32),fill=C('687888'));d.line((x+bx,33-h,x+bx+w-1,33-h),fill=C('90a0b0'))
                for yy in range(35-h,32,3):
                    for xx in range(bx+1,bx+w-1,2):d.point((x+xx,yy),fill=C('f0e0a0'))
        else:
            d.rectangle((x+3,28,x+42,32),fill=C('90d080'))
            for tx,h in((5,11),(12,14),(20,10),(28,13),(36,11)):d.polygon([(x+tx+3,31-h),(x+tx,28),(x+tx+6,28)],fill=C('489868'));d.line((x+tx+3,31-h,x+tx+3,26),fill=C('78c890'));d.rectangle((x+tx+2,28,x+tx+4,30),fill=C('705038'))
        d.line((x+22,13,x+22,32),fill=C('e0e8e8'));d.line((x+23,13,x+23,32),fill=C('a8b8c8'))
    win(49,1);win(181,0)
    # region map on the left, timetable on the right
    d.rectangle((14,12,37,34),fill=C('304048'));d.rectangle((15,13,36,33),fill=C('88c8f0'));d.polygon([(17,30),(19,20),(25,17),(33,19),(34,27),(28,31)],fill=C('90d080'));d.line((20,27,26,22),fill=C('e0c890'));d.line((26,22,31,24),fill=C('e0c890'));d.point([(20,27),(26,22),(31,24)],fill=C('d83840'))
    d.rectangle((236,12,259,34),fill=C('304048'));d.rectangle((237,13,258,33),fill=C('203040'))
    for y in(16,20,24,28):d.line((239,y,246,y),fill=C('f0c048'));d.line((249,y,256,y),fill=C('50a8f8'))
    # desk
    d.rectangle((112,56,159,79),fill=C('304048'));d.rectangle((113,56,158,66),fill=C('e0e8e8'));d.rectangle((113,64,158,66),fill=C('a8b8c8'));d.rectangle((113,68,158,78),fill=C('5080b8'));d.line((113,68,158,68),fill=C('80a8d8'))
    for ch,x in zip('GATE',(124,130,136,142)):
        G_={'G':["01110","11000","10011","11001","01110"],'A':["01110","11011","11111","11011","11011"],'T':["11111","00100","00100","00100","00100"],'E':["11111","11000","11110","11000","11111"]}[ch]
        for yy,r in enumerate(G_):
            for xx,v in enumerate(r):
                if v=='1':d.point((x+xx,71+yy),fill=C('f0f0f8'))
    d.rectangle((116,55,125,62),fill=C('304048'));d.rectangle((117,56,124,60),fill=C('50a8f8'));d.rectangle((146,58,153,61),fill=C('f0f0f8'));d.line((147,59,151,59),fill=C('a0a0a8'));d.rectangle((96,56,111,79),fill=C('304048'));d.rectangle((160,56,175,79),fill=C('304048'));
    for x in(96,160):d.rectangle((x+1,56,x+14,66),fill=C('e0e8e8'));d.rectangle((x+1,64,x+14,66),fill=C('a8b8c8'));d.rectangle((x+1,68,x+14,78),fill=C('5080b8'));d.line((x+1,68,x+14,68),fill=C('80a8d8'))
    # benches
    def bench(x,y):
        d.rectangle((x+1,y+15,x+32,y+16),fill=C('8890a0'));d.rectangle((x,y,x+31,y+14),fill=C('483020'));d.rectangle((x+1,y+1,x+30,y+3),fill=C('d8b878'));d.rectangle((x+1,y+5,x+30,y+10),fill=C('d8b878'));d.line((x+1,y+8,x+30,y+8),fill=C('b89050'));d.rectangle((x+3,y+12,x+5,y+15),fill=C('304048'));d.rectangle((x+26,y+12,x+28,y+15),fill=C('304048'));d.rectangle((x+6,y+12,x+25,y+14),fill=C('8890a0'))
    for q in((112,120),(128,120)) if 0 else ((120,120),):bench(*q)
    bench(4,96);bench(236,112)
    # leaflet rack where the second machine would be, and a traveller's cases
    d.rectangle((161,24,176,50),fill=C('304048'));d.rectangle((162,25,175,49),fill=C('d8b878'))
    for r,cs in enumerate((('50a8f8','e0e8e8','90d080'),('f0c048','50a8f8','e0e8e8'),('90d080','f0c048','50a8f8'))):
        for c,k in enumerate(cs):d.rectangle((163+c*4,27+r*7,165+c*4,31+r*7),fill=C(k))
        d.line((162,33+r*7,175,33+r*7),fill=C('b89050'))
    d.rectangle((162,47,175,49),fill=C('b89050'));d.rectangle((163,51,177,52),fill=C('8890a0'))
    def case(x,y,w,h,c,l):
        d.rectangle((x+1,y+h,x+w,y+h+1),fill=C('8890a0'));d.rectangle((x+w//2-2,y-3,x+w//2+2,y),outline=C('304048'));d.rectangle((x,y,x+w-1,y+h-1),fill=C('304048'));d.rectangle((x+1,y+1,x+w-2,y+h-2),fill=C(c));d.line((x+1,y+1,x+w-2,y+1),fill=C(l));d.line((x+3,y+1,x+3,y+h-2),fill=C('304048'));d.line((x+w-4,y+1,x+w-4,y+h-2),fill=C('304048'))
    case(242,140,14,12,'b85048','e08878');case(257,137,10,15,'5080b8','80a8d8')
    for x in(56,184):                                   # doormats
        d.rectangle((x,150,x+31,159),fill=C('304048'));d.rectangle((x+2,152,x+29,159),fill=C('50a8f8'));d.line((x+2,152,x+29,152),fill=C('b0dcf8'))
    return np.array(i)
A=Room(WW,HH,[]);A.a=room();A.put(*PLANT,2,31);A.put(*PLANT,253,31)
A.put(VEND[...,:3],VEND[...,3]>0,100,48-VEND.shape[0]+4);
A.put(*PLANT,3,132,over=12);A.put(*PLANT,19,134,over=10)
A.top[61:64,96:176,:3]=A.a[61:64,96:176];A.top[61:64,96:176,3]=255
Image.fromarray(A.a).resize((272*4,640),0).save('/tmp/fr/hall.png')
if '-i' in ARG:
    from pads import *
    H=HH*16;W=WW*16;base=np.zeros((H,W,4),np.uint8);base[...,3]=255;base[...,:3]=A.a;Z=np.zeros((H,W,4),np.uint8)
    beh={(x,9):'MB_SOUTH_ARROW_WARP' for x in(3,4,11,12)};beh.update({(x,4):'MB_COUNTER' for x in(7,8,9)})
    im=[Image.fromarray(q) for q in(base,Z,A.top)];T,pal,M,g,_,bl,_=make(im,im,60,beh);b=g|(3<<12);rects(b,g,[(0,0,16,2),(0,3,0,3),(16,3,16,3),(6,3,6,4),(10,3,10,4),(7,4,9,4),(7,7,9,7) if 0 else (8,7,8,8) if 0 else (7,7,9,7),(0,6,2,6),(14,7,16,7),(0,9,1,9),(15,8,16,9)])
    TS=('DrescoGate','DrescoGateB');install(TS,('primary/dresco_gate','secondary/dresco_gate_b'),T,pal,M)
    F_=lambda q:'MOVEMENT_TYPE_FACE_'+q;P='DrescoGate_'
    lj=open(R+'data/layouts/layouts.json').read();order=[l.get('id') for l in json.loads(lj)['layouts']]
    addmap('DrescoCity_Gate','LAYOUT_DRESCO_CITY_GATE','MAP_DRESCO_CITY_GATE',b,bl|1<<10,TS,'NebulaneBase_HQ',music='MUS_OLDALE',map_type='MAP_TYPE_INDOOR',region_map_section='MAPSEC_DRESCO_CITY',weather='WEATHER_NONE',allow_cycling=False,allow_running=True,
      object_events=[O('OBJ_EVENT_GFX_POLICEMAN' if 0 else 'OBJ_EVENT_GFX_WOMAN_4',8,3,P+'Clerk',mt=F_('DOWN')),O('OBJ_EVENT_GFX_HIKER',12,4 if 0 else 5,P+'Hiker',mt=F_('LEFT')),O('OBJ_EVENT_GFX_GENTLEMAN',14,8,P+'Gentleman',mt=F_('LEFT')),O('OBJ_EVENT_GFX_TWIN',10,8,P+'Twin',mt='MOVEMENT_TYPE_LOOK_AROUND')],
      bg_events=[S(1,2,P+'Map'),S(2,2,P+'Map'),S(14,2,P+'Board'),S(15,2,P+'Board'),S(3,2,P+'WindowCity'),S(4,2,P+'WindowCity'),S(5,2,P+'WindowCity'),S(11,2,P+'WindowForest'),S(12,2,P+'WindowForest'),S(13,2,P+'WindowForest')],
      warp_events=[W_(3,9,'MAP_DRESCO_CITY',1),W_(4,9,'MAP_DRESCO_CITY',2),W_(11,9,'MAP_ROUTE102',1),W_(12,9,'MAP_ROUTE102',2)])
    p=R+'data/layouts/layouts.json';j=json.load(open(p));n={l.get('id'):l for l in j['layouts']};o=json.loads(lj)['layouts'];j['layouts']=[n.get(l.get('id'),l) if l.get('id') else l for l in o]+[l for l in j['layouts'] if l.get('id') and l['id'] not in order];json.dump(j,open(p,'w'),indent=2)
