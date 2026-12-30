import sys;sys.path.insert(0,'/home/claude/w/pad')
from scene import *
from pads import *
def base_b():
    global SB;SB=compose(False);return SB[1]
def base_t():return SB[2]
base,I_,T_=compose();CL=Image.new('RGBA',I_.size,(0,0,0,0));w,h=W//16,H_//16
warp={(x,19):'MB_SOUTH_ARROW_WARP' for x in(11,12,13)}
T,pal,M,g,g0,bl,_=make([I_,CL,T_],[base_b(),CL,base_t()],60,warp);blank=bl|1<<10
FIX=[(0,0,24,2),(0,4,2,4),(22,4,24,4),(4,4,6,4),(18,4,20,4),(0,7,5,11),(21,7,23,8),(21,10,23,11),(2,15,3,16),(21,15,22,16),(8,7,8,7),(16,7,16,7),(8,15,8,15),(16,15,16,15),(0,17,10,19),(14,17,24,19)]
b=g|(3<<12);rects(b,g,FIX+SHIPBOX);b0=g0|(3<<12);rects(b0,g0,FIX)
N=('NebulaneLaunchPad','NebulaneLaunchPadShip');install(N,('primary/nebulane_launch_pad','secondary/nebulane_launch_pad_ship'),T,pal,M)
P='NebulaneLaunchPad_'
addmap('NebulaneBase_LaunchPad','LAYOUT_NEBULANE_BASE_LAUNCH_PAD','MAP_NEBULANE_BASE_LAUNCH_PAD',b,blank,N,'NebulaneBase',map_type='MAP_TYPE_INDOOR',weather='WEATHER_NONE',music='MUS_ABANDONED_SHIP',allow_running=True,allow_cycling=False,allow_escaping=False,
 warp_events=[W_(x,19,'MAP_NEBULANE_BASE',6) for x in(12,11,13)],coord_events=[dict(type='trigger',x=12,y=11,elevation=0,var='VAR_SHIP_LOCATION',var_value='0',script=P+'Board')],
 bg_events=[S(x,y,P+n) for n,q in dict(Crates=[(x,4) for x in(4,5,6,18,19,20)],Tanks=[(x,4) for x in(0,1,2,22,23,24)],House=[(x,11) for x in range(6)],Fuel=[(x,y) for y in(8,11) for x in(21,22,23)],Window=[(x,2) for x in range(7,18)]).items() for x,y in q],
 object_events=[O('OBJ_EVENT_GFX_SCIENTIST_1',15,12,P+'Engineer',mt='MOVEMENT_TYPE_FACE_LEFT'),O('OBJ_EVENT_GFX_SCIENTIST_2',19,11,P+'Mechanic',mt='MOVEMENT_TYPE_FACE_RIGHT')])
layout2('NebulaneBase_LaunchPad_Empty','LAYOUT_NEBULANE_BASE_LAUNCH_PAD_EMPTY','LAYOUT_NEBULANE_BASE_LAUNCH_PAD',b0)
# ---- pictures for the take-off shot: the same room without the ship
G='/home/claude/repo/graphics/ship_flight/';
X0,Y0=80,32;pic=base.crop((X0,Y0,X0+240,Y0+216));gl.bg8(pic,'pad',160)
P_=None
def sheet(o,ox,oy):
    c=Image.new('RGBA',(160,128),(0,0,0,0));c.paste(o,(ox,oy));return np.array(c)
sh=sheet(SHIP,4,4);hv=sheet(HOVER,4,4)                      # both start 4,4 inside their 160x128 frame
px=np.concatenate([v[v[...,3]>0][:,:3] for v in(sh,hv)]);mg=px[(px[:,0]>190)&(px[:,1]<120)];px=np.concatenate([px,mg.repeat(20,0)])
q=Image.fromarray(px.reshape(1,-1,3)).quantize(15,kmeans=3);PL_=[(255,0,255)]+[tuple(q.getpalette()[i*3:i*3+3]) for i in range(15)]
def ix(v):
    d=((v[:,:,None,:3].astype(int)-np.array(PL_[1:]))**2*np.array([2,4,3])).sum(3).argmin(2)+1;d[v[...,3]==0]=0;return d
A64=[];A32=[]
for v in(sh,hv):
    z=ix(v)
    for y in(0,64):
        for x in(0,64):A64.append(z[y:y+64,x:x+64])
        A32.append(z[y:y+64,128:160])
gl.png(np.concatenate(A64),PL_,'pad_ship');gl.png(np.concatenate(A32),PL_,'pad_ship_side');gl.savepal(PL_,'pad_ship')
print('ship at',CX-SHIP.width//2,193-SHIP.height,'hover',HOVER.size)

sd=np.zeros((32,64),int);yy,xx=np.mgrid[0:32,0:64];r_=((xx-63.5)/60)**2+((yy-15.5)/13)**2;sd[(r_<.62)|((r_<1)&((xx+yy)%2==0))]=1+int(((np.array(PL_[1:])-(20,26,66))**2).sum(1).argmin());gl.png(sd,PL_,'pad_shadow')
