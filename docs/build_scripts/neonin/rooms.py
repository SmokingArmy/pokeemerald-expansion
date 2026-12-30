"""Neon City interiors: Pokemon Center, Mart with the Cosmic counter, Arcade. One tileset pair for all three."""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/pad','/home/claude/w/city','/home/claude/w/clean']
import numpy as np,json
from PIL import Image,ImageDraw
from scipy import ndimage as nd
import mapr
G=lambda l:np.array(mapr.Map(l).render().convert('RGB'))
lm=mapr.Map('LAYOUT_DRESCO_CITY_RED_DOOR_LAB');lab=np.array(lm.render().convert('RGB'));hq=G('LAYOUT_NEBULANE_BASE_HQ');pc=G('LAYOUT_POKEMON_CENTER_1F');mt=G('LAYOUT_MART')
DARK,LITE=lm.metat(205),lm.metat(198);C=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4))
RAMP=np.array([C(v) for v in('10101a','282834','40405a','585c7c','7884a4','a4b0cc','d4dcf0')])
def ramp(l):return RAMP[np.clip((l*6.6).astype(int),0,6)]
def neon(a,warm='28c8f0',warm2='1880b0'):              # light wood and plastic become the city's steel, trims light up
    a=a.astype(float);mx,mn=a.max(2),a.min(2);sat=(mx-mn)/np.maximum(mx,1);l=(a@[.3,.55,.15])/255;o=a.copy();r,g,b=a[...,0],a[...,1],a[...,2]
    neutral=(sat<.42);o[neutral]=ramp(l)[neutral]*1.
    org=(~neutral)&(r>g*1.25)&(g>b*1.1)&(r>150)&(g>95)&(g>r*.55);o[org&(l>.6)]=C(warm);o[org&(l<=.6)]=C(warm2);return o.astype(np.uint8)
def cut(a,box,bg,tol=14,keep=None):                     # lift an object off its floor or wall
    x0,y0,x1,y1=box;p=a[y0:y1,x0:x1];m=np.zeros(p.shape[:2],bool)
    for c in bg:m|=np.abs(p.astype(int)-c).sum(2)<=tol
    q=np.pad(m,1,constant_values=True);lab_,n=nd.label(q);out=(lab_==lab_[0,0])[1:-1,1:-1]
    if keep:kx0,ky0,kx1,ky1=keep;out[ky0:ky1,kx0:kx1]=0
    return p,~out
cols=lambda a,box:[np.array(c) for c in {tuple(v) for v in a[box[1]:box[3],box[0]:box[2]].reshape(-1,3)}]
class Room:
    def __init__(s,w,h,lit,edge='38d8f8'):
        s.w,s.h=w,h;N,M=h*16,w*16;I=Image.fromarray(np.tile(DARK,(h,w,1)));l=Image.new('L',(M,N),0);d=ImageDraw.Draw(l)
        for q in lit:d.rectangle(q,fill=255)
        I.paste(Image.fromarray(np.tile(LITE,(h,w,1))),(0,0),l);L=np.array(l)>0;a=np.array(I);ed=L&~nd.binary_erosion(L,border_value=1);inn=L&~nd.binary_erosion(L,iterations=3,border_value=1);a[inn]=(a[inn]*.8).astype(np.uint8);a[ed]=C(edge)
        wall=np.concatenate([hq[0:14,304:320],hq[46:80,304:320]]);wall[14:16]=wall[13];
        for x in range(w):a[0:48,x*16:x*16+16]=wall
        a[48:53]=(a[48:53]*.6).astype(np.uint8);s.a=a;s.top=np.zeros((N,M,4),np.uint8)
    def put(s,p,m,x,y,shadow=True,over=0):              # over: rows of the object that hide whoever stands behind
        h,w=p.shape[:2]
        if shadow:
            sh=np.zeros(s.a.shape[:2],bool);k=nd.shift(m.astype(int),(0,0),order=0)>0;yy,xx=np.nonzero(k);yy=yy+y+3;xx=xx+x+1;ok=(yy<s.a.shape[0])&(xx<s.a.shape[1])&(yy>50);sh[yy[ok],xx[ok]]=1;s.a[sh]=(s.a[sh]*.6).astype(np.uint8)
        q=s.a[y:y+h,x:x+w];q[m]=p[m]
        if over:t=s.top[y:y+over,x:x+w];mm=m[:over];t[mm,:3]=p[:over][mm];t[mm,3]=255
    def draw(s):return ImageDraw.Draw(s.im)
    def mat(s,x):
        i=Image.fromarray(s.a);d=ImageDraw.Draw(i);y=s.h*16-10;d.rectangle((x,y,x+31,y+9),fill=C('283058'));d.rectangle((x+2,y+2,x+29,y+9),fill=C('3868b0'));d.line((x+2,y+2,x+29,y+2),fill=C('78b8f0'));s.a=np.array(i)
floorHQ=cols(hq,(288,112,304,128))+cols(hq,(336,176,352,180))+[np.array(c) for c in cols(hq,(368,256,384,270))]
def hqo(box,tol=6):                                     # HQ furniture stands on the same floor: difference from the floor pattern
    x0,y0,x1,y1=box;p=hq[y0:y1,x0:x1];f=np.zeros_like(p);T=np.tile(DARK,(20,30,1));T2=np.tile(LITE,(20,30,1));f=T[y0%16:y0%16+y1-y0,x0%16:x0%16+x1-x0];f2=T2[y0%16:y0%16+y1-y0,x0%16:x0%16+x1-x0]
    d=np.minimum(np.abs(p.astype(int)-f).sum(2),np.abs(p.astype(int)-f2).sum(2))>tol;d=nd.binary_opening(d,iterations=1)|(nd.binary_fill_holes(nd.binary_closing(d)));d=nd.binary_fill_holes(d);l,n=nd.label(d);sz=nd.sum(d,l,range(1,n+1));return p,l==1+int(np.argmax(sz))
SOFA=hqo((334,204,378,236));PLANT=hqo((272,182,287,208));TREE=hqo((303,195,333,239));CONS=hqo((270,220,306,266));CRYS=(hq[14:90,10:40],None)
solid=lambda p:(p,np.ones(p.shape[:2],bool))
# --- city vending machine and a cabinet drawn to match it
import city as ct
VEND=ct.VEND
def cab(hue,pic):
    o=Image.new('RGBA',(16,32),(0,0,0,0));d=ImageDraw.Draw(o);h=[C(v) for v in hue];K=C('10101a')
    d.rectangle((1,0,14,31),fill=K);d.rectangle((2,1,13,30),fill=C('40405a'));d.line((2,1,2,30),fill=C('7884a4'));d.line((13,1,13,30),fill=C('282834'))
    d.rectangle((2,1,13,5),fill=h[0]);d.line((2,1,13,1),fill=h[1]);d.rectangle((4,3,11,3),fill=(255,255,255))
    d.rectangle((3,7,12,16),fill=K);d.rectangle((4,8,11,15),fill=h[2])
    for (x,y,c) in pic:o.putpixel((4+x,8+y),C(c)+(255,))
    d.polygon([(1,18),(14,18),(15,22),(0,22)],fill=K);d.rectangle((2,19,13,21),fill=C('7884a4'));d.line((2,19,13,19),fill=C('d4dcf0'));d.point((4,19),fill=C('e83850'));d.point((4,20),fill=C('e83850'));d.point((9,20),fill=C('f0c048'));d.point((11,20),fill=C('48d8f8'))
    d.rectangle((5,25,10,28),fill=K);d.rectangle((6,26,7,27),fill=h[1]);a=np.array(o);return a[...,:3],a[...,3]>0
P1=[(3,1,'ffffff'),(1,2,'f0c048'),(5,1,'48d8f8'),(6,3,'ffffff'),(3,5,'d4dcf0'),(4,5,'d4dcf0'),(3,6,'48d8f8'),(4,6,'48d8f8'),(2,6,'7884a4'),(5,6,'7884a4'),(3,4,'e83850')]
P2=[(x,6,'48f098') for x in range(8)]+[(x,5,'208050') for x in range(8)]+[(2,4,'ffffff'),(2,3,'ffffff'),(5,4,'e83850'),(6,1,'f0c048')]
P3=[(1,1,'f048a8'),(2,1,'f048a8'),(2,2,'f048a8'),(4,2,'48d8f8'),(5,2,'48d8f8'),(4,3,'48d8f8'),(5,3,'48d8f8'),(1,6,'f0c048'),(2,6,'f0c048'),(3,6,'f0c048'),(4,6,'48f098'),(5,6,'48f098'),(6,6,'48f098'),(6,5,'48f098')]
P4=[(1,3,'f0c048'),(2,3,'f0c048'),(1,4,'f0c048'),(2,4,'f0c048'),(4,4,'ffffff'),(6,4,'ffffff'),(3,1,'3868f0'),(4,1,'3868f0'),(5,1,'3868f0'),(5,6,'3868f0'),(6,6,'3868f0')]
CAB=[cab(('d03080','f868b8','180830'),P1),cab(('2068c0','48c8f8','081828'),P3),cab(('b87010','f8c848','181018'),P4),cab(('188858','48f098','081c18'),P2)]
STAR=[None]
def big():                                              # the ship game, twice as wide
    o=Image.new('RGBA',(32,46),(0,0,0,0));d=ImageDraw.Draw(o);K=C('10101a')
    d.rounded_rectangle((0,0,31,45),2,fill=K);d.rectangle((1,1,30,44),fill=C('40405a'));d.line((1,1,1,44),fill=C('7884a4'));d.rectangle((2,2,29,10),fill=C('5828a8'));d.line((2,2,29,2),fill=C('b070f8'));d.line((2,10,29,10),fill=C('301060'))
    for x,y in((8,6),(23,6)):d.line((x-2,y,x+2,y),fill=C('f0c048'));d.line((x,y-2,x,y+2),fill=C('f0c048'));d.point((x,y),fill=(255,255,255))
    d.polygon([(15,3),(16,3),(19,8),(12,8)],fill=C('d4dcf0'));d.rectangle((15,5,16,6),fill=C('48d8f8'))
    d.rectangle((3,12,28,28),fill=K);d.rectangle((4,13,27,27),fill=C('100830'))
    for x,y,c in((6,15,'ffffff'),(12,17,'b070f8'),(24,14,'48d8f8'),(20,19,'ffffff'),(9,21,'f048a8'),(25,23,'b070f8'),(7,25,'48d8f8')):d.point((x,y),fill=C(c))
    d.ellipse((19,15,24,20),fill=C('f048a8'));d.arc((19,15,24,20),160,300,fill=C('f8a8d8'));d.polygon([(14,20),(15,20),(18,25),(11,25)],fill=C('d4dcf0'));d.rectangle((14,22,15,23),fill=C('48d8f8'));d.point((13,26),fill=C('f0c048'));d.point((16,26),fill=C('f0c048'))
    d.polygon([(1,30),(30,30),(31,36),(0,36)],fill=K);d.rectangle((2,31,29,35),fill=C('7884a4'));d.line((2,31,29,31),fill=C('d4dcf0'));d.rectangle((14,31,17,34),fill=K);d.rectangle((15,32,16,33),fill=C('e83850'))
    for x,c in((5,'48f098'),(8,'f0c048'),(23,'48d8f8'),(26,'f048a8')):d.rectangle((x,32,x+1,33),fill=C(c))
    d.rectangle((12,39,19,43),fill=K);d.rectangle((13,40,14,42),fill=C('f0c048'));d.rectangle((17,40,18,42),fill=C('f0c048'));a=np.array(o);return a[...,:3],a[...,3]>0
STAR=big()
# ================= Center
wallpc=[c for c in cols(pc,(50,2,62,14))+cols(pc,(136,8,142,30))+cols(pc,(138,16,144,24)) if c[0]>c[2]*1.5];flpc=cols(pc,(176,40,200,60))+cols(pc,(80,64,100,72))
A=Room(14,10,[(56,48,167,159),(16,112,207,143)])
nurse=cut(pc,(64,16,160,63),wallpc+flpc);km=nurse[1].copy();km[8:,2:15]=1;km[8:,80:94]=1;km[29:46,2:94]=1;km[:8,2:16]=0;km[:8,78:94]=0;km[:29,16:19]=nurse[1][:29,16:19];km=nd.binary_fill_holes(nd.binary_closing(np.pad(km,3),iterations=2))[3:-3,3:-3];km[:8,:18]=0;km[:8,78:]=0;km[:29,19:21]&=nurse[1][:29,19:21];A.put(neon(nurse[0]),km,64,16)
tv=cut(pc,(112,7,137,24),wallpc);tm=nd.binary_opening(nd.binary_fill_holes(tv[1]),iterations=2);A.put(neon(tv[0]),tm,112,5,shadow=False)
pcm=cut(pc,(160,8,176,40),wallpc+flpc);A.put(neon(pcm[0]),nd.binary_fill_holes(pcm[1]),160,8)
i=Image.fromarray(A.a)
em=lab[96:128,96:144];bg=np.tile(LITE,(2,3,1));mk=nd.binary_fill_holes(np.abs(em.astype(int)-bg).sum(2)>12);i.paste(Image.fromarray(em),(88,96),Image.fromarray((mk*255).astype(np.uint8)));A.a=np.array(i)
A.put(*SOFA,8,66,over=8);A.put(*SOFA,172,66,over=8);A.put(PLANT[0],PLANT[1],32-16-8,30);A.put(PLANT[0],PLANT[1],198,30)
A.put(VEND[...,:3],VEND[...,3]>0,40,48-VEND.shape[0]+8);A.put(*TREE,6,112,over=20);A.put(*TREE,188,112,over=20)
A.mat(96)
# ================= Mart
wallmt=cols(mt,(60,0,90,9))+cols(mt,(176-16,14,176,30));flmt=cols(mt,(80,96,96,112))+cols(mt,(0,84,30,110))+cols(mt,(96,40,150,60))+cols(mt,(48,40,60,60))
B=Room(13,9,[(48,48,159,143)],'f048a8')
sh=solid(mt[14:39,96:160]);B.put(neon(sh[0]),sh[1],72,24)
gl=(mt[24:80,0:48],None);glm=np.zeros((56,48),bool);glm[14:54,33:48]=1;glm[37:54,:]=1;rg=cut(mt,(32,24,48,40),wallmt+flmt);B.put(neon(gl[0]),glm,0,40)
ds=mt[65:111,96:128];dm=np.ones(ds.shape[:2],bool);B.put(neon(ds),dm,96,72,over=16)
B.put(*solid(hq[14:86,12:38]),148,2);B.put(*solid(hq[14:86,84:110]),178,2);
B.put(*PLANT,188,112);B.mat(64)
# ================= Arcade
D=Room(17,12,[(16,48,255,191)],'b070f8')
fl=D.a[54:188,20:252].astype(int);fl=(fl*np.array([.92,.80,1.12])).clip(0,255);D.a[54:188,20:252]=fl.astype(np.uint8)
import random;random.seed(3)
for y in range(4,11):
    for x in range(2,15):
        if (x*3+y*5)%7==0:
            q=(y*16+7,x*16+7);c=C(('f048a8','48d8f8','f0c048')[(x+y)%3]);D.a[q]=c
            for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):D.a[q[0]+dy,q[1]+dx]=(np.array(c)*.6).astype(np.uint8)
D.put(*STAR,120,14)
for k,x in enumerate((24,40,56,72,184,200,216,232)):D.put(*CAB[k%4],x,24)
for x0 in(48,176):
    for k in range(3):D.put(*CAB[(k+(x0>100)*2+1)%4],x0+k*16,80,over=16)
gc=neon(gl[0]);h=gc[36:56,0:32]
D.put(*solid(gc[36:56,0:32]),208,140);D.put(*solid(gc[36:56,0:32]),240,140) if 0 else None
D.put(*CONS,16,132,over=12);D.put(*PLANT,234,160);D.put(VEND[...,:3],VEND[...,3]>0,88,48-VEND.shape[0]+8);D.put(VEND[...,:3],VEND[...,3]>0,168,48-VEND.shape[0]+8);D.mat(120)
ROOMS=[A,B,D]
if __name__=='__main__':
    W=Image.new('RGB',(A.a.shape[1]+B.a.shape[1]+D.a.shape[1]+40,200),(200,60,60));x=0
    for r in ROOMS:
        i=Image.fromarray(r.a);t=Image.fromarray(r.top);i.paste(t,(0,0),t);W.paste(i,(x,0));x+=r.a.shape[1]+20
    W.resize((W.width*2,W.height*2),0).save('/tmp/fr/rooms.png')


if '-i' in sys.argv:
    from pads import *
    H=192;GAP=1;xs=[];x=0;W=sum(r.w for r in ROOMS)*16;base=np.zeros((H,W,4),np.uint8);top=np.zeros((H,W,4),np.uint8);base[...,3]=255
    for r in ROOMS:
        h,w=r.a.shape[:2];base[:h,x*16:x*16+w,:3]=r.a;top[:h,x*16:x*16+w]=r.top;xs.append(x);x+=r.w
    CL=np.zeros((H,W,4),np.uint8);im=[Image.fromarray(q) for q in(base,CL,top)]
    ox,mx,dx=xs;beh={}
    for q in(6,7):beh[(ox+q,9)]='MB_SOUTH_ARROW_WARP'
    for q in(4,5):beh[(mx+q,8)]='MB_SOUTH_ARROW_WARP'
    for q in(7,8):beh[(dx+q,11)]='MB_SOUTH_ARROW_WARP'
    for q in(5,6,7,8):beh[(ox+q,3)]='MB_COUNTER'
    beh[(ox+10,2)]='MB_PC';beh[(mx+2,4)]='MB_COUNTER';beh[(dx+13,9)]=beh[(dx+14,9)]='MB_COUNTER'
    T,pal,M,g,_,bl,_=make(im,im,60,beh);b=g|(3<<12)
    SO=([(0,0,13,2),(4,3,9,3),(1,3,1,3),(2,3,2,3),(12,3,12,3),(0,4,2,5),(11,4,13,5),(0,8,1,9),(12,8,13,9)],
        [(0,0,12,2),(0,6,2,6),(2,3,2,6),(9,3,12,4),(6,6,7,7),(11,7,12,8)],
        [(0,0,16,3),(3,6,5,6),(11,6,13,6),(13,9,14,9),(1,9,3,10),(14,10,15,11)])
    NM=[('NeonCity_PokemonCenter','LAYOUT_NEON_CITY_POKEMON_CENTER','MAP_NEON_CITY_POKEMON_CENTER','CENTER',(6,9),'MUS_POKE_CENTER'),('NeonCity_Mart','LAYOUT_NEON_CITY_MART','MAP_NEON_CITY_MART','MART',(4,8),'MUS_POKE_MART'),('NeonCity_Arcade','LAYOUT_NEON_CITY_ARCADE','MAP_NEON_CITY_ARCADE','ARCADE',(7,11),'MUS_GAME_CORNER')]
    TS=('NeonRooms','NeonRoomsB');install(TS,('primary/neon_rooms','secondary/neon_rooms_b'),T,pal,M)
    P_='NeonCity_';FD,FU,FL,FR=['MOVEMENT_TYPE_FACE_'+q for q in('DOWN','UP','LEFT','RIGHT')];LA='MOVEMENT_TYPE_LOOK_AROUND'
    def o(gfx,x,y,s,mt=LA,lid=None):
        q=O('OBJ_EVENT_GFX_'+gfx,x,y,s,mt=mt)
        return dict(local_id=lid,**q) if lid else q
    OE=([o('NURSE',7,2,'NeonCenter_Nurse',FD,'LOCALID_NEON_CITY_NURSE'),o('WOMAN_4',3,6,'NeonCenter_Woman',FL),o('POKEFAN_M',10,7,'NeonCenter_Man'),o('MULTIVERSE_RACER',9,5,'NeonCenter_Racer',FL)],
        [o('MART_EMPLOYEE',1,4,'NeonMart_Clerk',FR),o('SCIENTIST_1',10,5,'NeonMart_Cosmic',FD),o('GIRL_2',8,6,'NeonMart_Girl',FL),o('MANIAC',5,4,'NeonMart_Maniac',FU)],
        [o('REPORTER_M',13,8,'NeonArcade_Prizes',FD),o('YOUNGSTER',3,4,'NeonArcade_Kid',FU),o('MAN_3',12,4,'NeonArcade_Man',FU),o('LASS',4,7,'NeonArcade_Lass',FU),o('OLD_MAN',10,8,'NeonArcade_OldMan'),o('BOY_1',8,6,'NeonArcade_Fan',FU)])
    BG=([],[S(6,3,'NeonMart_Shelf'),S(5,3,'NeonMart_Shelf'),S(7,3,'NeonMart_Shelf'),S(8,3,'NeonMart_Shelf'),S(9,4,'NeonMart_Tubes'),S(11,4,'NeonMart_Tubes'),S(6,7,'NeonMart_Shelf'),S(7,7,'NeonMart_Shelf')],
        [S(7,3,'NeonArcade_StarPilot'),S(8,3,'NeonArcade_StarPilot')]+[S(q,3,'NeonArcade_Cabinet') for q in(1,2,3,4,11,12,13,14)]+[S(q,6,'NeonArcade_Cabinet') for q in(3,4,5,11,12,13)]+[S(q,10,'NeonArcade_Big') for q in(1,2,3)])
    import re
    for r,x,so,(n,lid,mid,dr,wp,mu),oe,bg in zip(ROOMS,xs,SO,NM,OE,BG):
        q=np.array(b[:r.h,x:x+r.w]);gg=g[:r.h,x:x+r.w];rects(q,gg,so)
        d=ct.DOORS[dr];wid=['CENTER','MART','ARCADE'].index(dr)
        addmap(n,lid,mid,q,bl|1<<10,TS,'NebulaneBase_HQ',music=mu,map_type='MAP_TYPE_INDOOR',region_map_section='MAPSEC_NEON_CITY',weather='WEATHER_NONE',allow_cycling=False,allow_running=True,object_events=oe,bg_events=bg,warp_events=[W_(wp[0],wp[1],'MAP_NEON_CITY',9+wid),W_(wp[0]+1,wp[1],'MAP_NEON_CITY',9+wid)])
        v=q>>10&3;fr={(a_,b_) for b_ in range(r.h) for a_ in range(r.w) if v[b_,a_]==0}
        for e in oe:assert (e['x'],e['y']) in fr or e['graphics_id'][14:] in('NURSE',),(n,e['graphics_id'],e['x'],e['y'])
