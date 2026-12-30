"""The landing platform of the space city: its own deck off the south gate, with the Nexus pad from the other maps"""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/pad','/home/claude/w/city']
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import verdant2 as V
from pads import *
import city as c
CW,CH=31,28;VW,VH=CW*16,CH*16;c.CW,c.CH,c.VW,c.VH=CW,CH,VW,VH
p=c.poly
c.REG[:]=[(p(2,5,29,24,cs=(4,4,4,4)),0),(p(12,-2,19,8,0),0)]
c.DECK=np.zeros((VH,VW),bool);c.HMAP=np.full((VH,VW),-1)
for m,h in c.REG:c.HMAP[m&~c.DECK]=h;c.DECK|=m
c.ROAD=(p(13,-2,18,8,0)|p(5,6,26,9,cs=(1,1,1,1))|p(5,6,8,22,cs=(1,1,1,1))|p(23,6,26,22,cs=(1,1,1,1))|p(5,19,26,22,cs=(1,1,1,1)))&c.DECK;c.LITE=np.zeros((VH,VW),bool);c.BR_H[:]=[];c.OBJ.clear();c.FLOOR.clear();c.SOL=np.zeros((CH,CW),bool)
S_=c.S;T8=c.c8
for x,y,h in((4,11,1),(26,11,1),(3,19,2),(27,19,2),(12,4,0),(18,4,0),(10,23,1),(20,23,1)):c.add(S_['lamp'],T8(x),y*16+14,h,1)
for x,y in((4,15),(26,15),(8,23),(22,23)):c.add(c.TREE1 if x%4 else c.TREE2,T8(x),y*16+14,0,1)
for x,y,h in((3,9,2),(3,10,1),(27,9,0),(27,17,3),(26,17,1),(13,23,2),(14,23,0)):c.add(c.CRATE,T8(x),y*16+15,h,1,0)
for x,y,h in((24,17,1),(6,14,2)):pass
c.add(c.CAR,18*16,23*16+12,1,1,6)
c.add(c.S['sign'],T8(20),5*16+14,1,1,0);c.add(c.BAN,T8(10),6*16-2,1,1,30);c.add(c.VEND,T8(22),6*16-2,2,1,12)
for x,y,h in((6,16,0),(24,12,0),(15,3,0),(9,20,0),(21,20,0)):c.FLOOR.append((c.VENT,x,y,h))
L,HU=c.compose()
def layers():
    o=[]
    for a,hu in zip(L,HU):
        q=a.copy();H8=np.repeat(np.repeat(hu,8,0),8,1)
        for i in range(5):
            m=(a[...,:3]==c.NEON[i].astype(np.uint8)).all(2)&(a[...,3]>0)
            for h in(1,2,3):q[m&(H8==h),:3]=c.RAMPS[h][i]
        o.append(q)
    return o
DX,DY=48,48;W0,H0=V.W,V.H_;SOL=c.SOL.copy()
def build(ship):
    b,o,t=layers();b=b[...,:3].astype(float);bi,ii,ti=V.PADS[ship];pad=V.PADM;xs=slice(DX,DX+W0);ys=slice(DY,DY+H0);cw=min(W0,VW-DX);ch=min(H0,VH-DY);xs=slice(DX,DX+cw);ys=slice(DY,DY+ch);pd=pad[:ch,:cw]
    # the deck itself goes under the pad
    full=o[...,3]>0;f=full&np.pad(np.zeros((0,0),bool),((0,VH),(0,VW)))
    for a in(o,t):q=a[ys,xs];q[pd]=0
    sub=b[ys,xs];pic=np.array(ii if ship else bi)[...,:3][:ch,:cw];sub[pd]=pic[pd];e=nd.binary_dilation(pd,iterations=2)&~nd.binary_dilation(pd);dk=c.DECK[ys,xs];sub[e&dk]=sub[e&dk]*.7
    O,T_=Image.fromarray(o),Image.fromarray(t);S=V.SHIP;sol=SOL.copy()
    if ship:
        k=96-(193-S.height);x=V.CX-S.width//2+DX;T_.alpha_composite(S.crop((0,0,S.width,k)),(x,193-S.height+DY));sm=np.zeros((ch,cw),bool);y0=193-S.height;x0=V.CX-S.width//2;sm[y0:193,x0:x0+S.width]=np.array(S)[...,3]>0;sm[:96]=0;sm&=~pd
        oo=np.array(O);q=oo[ys,xs];q[sm,:3]=np.array(ii)[...,:3][:ch,:cw][sm];q[sm,3]=255;O=Image.fromarray(oo)
        for a0,b0,a1,b1 in SHIPBOX:
            for y in range(b0,b1+1):
                for x in range(a0,a1+1):sol[y+3,x+3]=1
    for x,y in((136,127),(265,127),(136,255),(265,255)):
        l=V.LAMP;px,py=x+DX,y+DY;k=l.height-15;T_.alpha_composite(l.crop((0,0,l.width,k)),(px-l.width//2,py-l.height));O.alpha_composite(l.crop((0,k,l.width,l.height)),(px-l.width//2,py-15));sol[(py-1)//16,px//16]=1
    return b,np.array(O),np.array(T_),sol
im=lambda a,b_,d:(lambda i:(i.alpha_composite(Image.fromarray(b_)),i.alpha_composite(Image.fromarray(d)),i)[2])(Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA'))
if __name__=='__main__':
    A=build(True);E=build(False);I=im(*A[:3]).convert('RGB');I.resize((VW*2,VH*2),0).save('/tmp/fr/port.png')
    if '-p' in sys.argv:sys.exit()
    walk=lambda s:np.array([[c.DECK[y*16:y*16+16,x*16:x*16+16].mean()>.93 and not s[y,x] for x in range(CW)] for y in range(CH)])
    wa,we=walk(A[3]),walk(E[3]);sky=np.array([[not c.DECK[y*16:y*16+16,x*16:x*16+16].any() for x in range(CW)] for y in range(CH)])
    beh={(x,y):'MB_SPACE_SKY' for y in range(CH) for x in range(CW) if sky[y,x]};beh.update({(x,0):'MB_NORTH_ARROW_WARP' for x in range(12,19)})
    T,pal,M,g,g0,bl,_=make(A[:3],E[:3],60,beh);blk=g|(3<<12)|((~wa).astype(int)<<10);b0=g0|(3<<12)|((~we).astype(int)<<10)
    N=('NeonCityPort','NeonCityPortShip');install(N,('primary/neon_city_port','secondary/neon_city_port_ship'),T,pal,M);P='NeonPort_'
    addmap('NeonCity_Port','LAYOUT_NEON_CITY_PORT','MAP_NEON_CITY_PORT',blk,bl|1<<10,N,'NebulaneBase',map_type='MAP_TYPE_CITY',weather='WEATHER_NONE',music='MUS_LILYCOVE',region_map_section='MAPSEC_NEON_CITY',show_map_name=True,allow_running=True,allow_cycling=True,allow_escaping=False,
     warp_events=[W_(x,0,'MAP_NEON_CITY',max(0,min(4,x-13))) for x in(13,14,15,16,17,12,18)],coord_events=[dict(type='trigger',x=15,y=14,elevation=0,var='VAR_SHIP_LOCATION',var_value='2',script=P+'Board')],
     bg_events=[S(20,5,P+'Sign'),S(22,5,'NeonCity_Vending')],
     object_events=[O('OBJ_EVENT_GFX_SCIENTIST_1',18,17,P+'Engineer',mt='MOVEMENT_TYPE_FACE_LEFT'),O('OBJ_EVENT_GFX_SAILOR',13,6,P+'Guard',mt='MOVEMENT_TYPE_FACE_RIGHT'),O('OBJ_EVENT_GFX_GIRL_2',9,20,P+'Traveler1',mt='MOVEMENT_TYPE_WALK_LEFT_AND_RIGHT'),O('OBJ_EVENT_GFX_BOY_1',24,8,P+'Traveler2',mt='MOVEMENT_TYPE_LOOK_AROUND')])
    layout2('NeonCity_Port_Empty','LAYOUT_NEON_CITY_PORT_EMPTY','LAYOUT_NEON_CITY_PORT',b0)
    sk=[g[y,x]|1<<10 for y,x in((1,1),(2,6),(1,20),(3,25))]
    for n in('NeonCity_Port','NeonCity_Port_Empty'):np.array(sk,'<u2').tofile(R+f'data/layouts/{n}/border.bin')
    gl.bg8(im(*E[:3]).crop((128,80,368,296)),'pad_neon',170)
