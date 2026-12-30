"""The professor's old hangar under the Red Door lab: the ship room with its window shut and the lab's darker steel"""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/pad']
import scene as sc
from scene import *
from pads import *
def old(I,win=True):
    a=np.array(I).astype(float);g=a[...,:3].mean(2,keepdims=True);sat=(a[...,:3].max(2)-a[...,:3].min(2))
    m=(sat<62)&(a[...,3]>0);a[m,:3]=(a[m,:3]*.7+g[m]*.3)*np.array([.80,.78,.80])
    I=Image.fromarray(a.clip(0,255).astype(np.uint8))
    if win:
        d=ImageDraw.Draw(I);d.rectangle((110,2,289,43),fill=INK);d.rectangle((111,3,288,42),fill=C('686890'))
        for y in range(5,40,7):d.rectangle((114,y,285,y+5),fill=C('505078'));d.line((114,y,285,y),fill=C('8080a8'));d.line((114,y+6,285,y+6),fill=C('282848'))
        d.rectangle((197,4,202,41),fill=INK);d.rectangle((198,4,201,41),fill=C('383860'))
        for x in range(114,286,8):d.polygon([(x,41),(x+4,41),(x+7,37),(x+3,37)],fill=C('f0c850'))
        for x in(120,274):d.rectangle((x,14,x+5,19),fill=INK);d.rectangle((x+1,15,x+4,18),fill=C('f84878'))
    return I
def sh(I):return I
b1,i1,t1=compose(True);b0,i0,t0=compose(False);SHM=None
def keepship(new,orig):
    """the ship itself keeps its bright paint"""
    n=np.array(new);o=np.array(orig);s=np.zeros(n.shape[:2],bool);S=np.array(SHIP);y=193-SHIP.height;x=CX-SHIP.width//2;s[y:193,x:x+SHIP.width]=S[...,3]>0;n[s]=o[s];return Image.fromarray(n)
I1,T1=keepship(old(i1),i1),keepship(old(t1,False),t1);I0,T0=old(i0),old(t0,False);CL=Image.new('RGBA',I1.size,(0,0,0,0))
base0=I0.copy();base0.alpha_composite(T0)
v=I1.copy();v.alpha_composite(T1);v.convert('RGB').resize((800,640),0).save('/tmp/fr/hangar.png')
if '-p' in sys.argv:sys.exit()
warp={(x,19):'MB_SOUTH_ARROW_WARP' for x in(11,12,13)}
T,pal,M,g,g0,bl,_=make([I1,CL,T1],[I0,CL,T0],60,warp);blank=bl|1<<10
FIX=[(0,0,24,2),(0,4,2,4),(22,4,24,4),(4,4,6,4),(18,4,20,4),(0,7,5,11),(21,7,23,8),(21,10,23,11),(2,15,3,16),(21,15,22,16),(8,7,8,7),(16,7,16,7),(8,15,8,15),(16,15,16,15),(0,17,10,19),(14,17,24,19)]
b=g|(3<<12);rects(b,g,FIX+SHIPBOX);bb=g0|(3<<12);rects(bb,g0,FIX)
N=('DrescoHangar','DrescoHangarShip');install(N,('primary/dresco_hangar','secondary/dresco_hangar_ship'),T,pal,M);P='DrescoHangar_'
addmap('DrescoCity_Hangar','LAYOUT_DRESCO_CITY_HANGAR','MAP_DRESCO_CITY_HANGAR',b,blank,N,'DrescoCity',map_type='MAP_TYPE_INDOOR',weather='WEATHER_NONE',music='MUS_ABANDONED_SHIP',region_map_section='MAPSEC_DRESCO_CITY',allow_running=True,allow_cycling=False,allow_escaping=False,
 coord_events=[dict(type='trigger',x=12,y=11,elevation=0,var='VAR_SHIP_LOCATION',var_value='3',script=P+'Board')],warp_events=[W_(x,19,'MAP_DRESCO_CITY_RED_DOOR_LAB',3) for x in(12,11,13)],
 bg_events=[S(x,y,P+n) for n,q in dict(Crates=[(x,4) for x in(4,5,6,18,19,20)],Tanks=[(x,4) for x in(0,1,2,22,23,24)],House=[(x,11) for x in range(6)],Doors=[(x,2) for x in range(7,18)]).items() for x,y in q],
 object_events=[O('OBJ_EVENT_GFX_SPECIES(PORYGON)',15,13,P+'Porygon',mt='MOVEMENT_TYPE_LOOK_AROUND')])
layout2('DrescoCity_Hangar_Empty','LAYOUT_DRESCO_CITY_HANGAR_EMPTY','LAYOUT_DRESCO_CITY_HANGAR',bb)
gl.bg8(base0.crop((80,32,320,248)),'pad_dresco',170)
