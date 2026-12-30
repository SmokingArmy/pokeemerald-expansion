from ship2 import *
import math
INK=(16,16,32)
def outline(a,m):
    lit=a.max(2)>72;e=nd.binary_dilation(m&lit,np.array([[0,1,0],[1,1,1],[0,1,0]]))&~m;b=a.copy();b[e]=INK;return b,m|e
def pad_(a,n=3):return np.pad(a,((n,n),(n,n))+((0,0),)*(a.ndim-2))
def trim(a,m):
    y,x=np.nonzero(m);return a[y.min():y.max()+1,x.min():x.max()+1],m[y.min():y.max()+1,x.min():x.max()+1]
def obj(a,m):return Image.fromarray(rgba(*trim(*outline(pad_(a),pad_(m)))),'RGBA')
SHIP=obj(A2,mA);HOVER=obj(H2,mH)
_s=np.array(SHIP);_c=_s.shape[1]//2;SHIP=Image.fromarray(np.concatenate([_s[:,:_c+1],_s[:,:_c+1][:,::-1]],1))   # EVEN width, so both halves share tiles
W,H_=400,320;CX=200
def poly_obj(P,box,pts,s=1.,k=4,mirror=None,thr=66,peel=2):
    a=res(P,*box,s);m=polym(a.shape,[(x,y) for x,y in pts],k);dark=a.max(2)<thr
    for _ in range(peel):
        e=m&~nd.binary_erosion(np.pad(m,1,mode='edge'))[1:-1,1:-1];m=m&~(e&~dark)
    if mirror=='L':a=np.concatenate([mir(a),a],1);m=np.concatenate([mir(m),m],1)      # it was cut off at its left edge
    if mirror=='R':a=np.concatenate([a,mir(a)],1);m=np.concatenate([m,mir(m)],1)
    return obj(a,m)
HOUSE=poly_obj(P1,(0,12,48,106),[(0,14),(104,14),(136,48),(136,130),(148,140),(148,216),(180,246),(180,300),(130,364),(0,364)],mirror='L')
TANK=poly_obj(P1,(38,12,78,56),[(24,8),(60,8),(74,22),(74,160),(8,160),(8,130),(14,120),(14,22)])
TANK2=poly_obj(P1,(38,12,78,56),[(98,8),(132,8),(148,22),(148,120),(154,130),(154,160),(82,160),(82,130),(88,120),(88,22)])
TREE=poly_obj(P1,(0,136,32,200),[(56,8),(80,30),(100,60),(116,110),(116,146),(98,164),(98,174),(116,178),(118,250),(4,250),(4,178),(22,174),(22,164),(4,146),(4,110),(22,60),(34,28)])
_t=np.array(TREE);_k=np.abs(np.arange(_t.shape[1])-13)<6
for _y in range(30,46):
    if _t[_y,:,2].max()<=0:continue
    r_=_t[_y];green=(r_[:,1].astype(int)>r_[:,2]+8)|((r_[:,1]>60)&(r_[:,0]<60));rim=(np.array(TREE)[_y:_y+1,:,3]>0).sum()>=26
    if not rim:_t[_y,~(_k|green),3]=0
TREE=Image.fromarray(_t);TREE=obj(np.array(TREE)[...,:3].astype(float),np.array(TREE)[...,3]>0)
CRATE=poly_obj(P1,(188,30,240,60),[(15,17),(75,17),(75,91),(15,91)],peel=0)
BOX2=poly_obj(P1,(218,70,240,112),[(88,12),(34,12),(18,30),(18,130),(34,156),(88,156)],mirror='R')
LAMP=poly_obj(P1,(62,70,78,94),[(10,10),(44,10),(44,94),(14,94),(14,40),(10,40)],peel=1)
# ---- hand drawn on the 8 pixel grid
C=lambda s:tuple(int(s[i:i+2],16)//8*8 for i in(0,2,4))
F1,F2,F3,FL,FH=C('7c82ae'),C('8489b4'),C('747aa6'),C('6c72a2'),C('8c90b8')
P_1,P_2,PL,PD=C('5c638e'),C('545c88'),C('4c5480'),C('303860')
def floor(w,h,a=(F1,F2,F3),ln=FL,hi=FH,seed=5):
    r=np.random.default_rng(seed);v=r.choice(3,(4,8),p=(.74,.10,.16));o=np.zeros((h,w,3))
    for y in range(h):
        for x in range(w):
            k=v[y//8%4,(x//8)%8];o[y,x]=ln if y%8==7 or x%8==7 else hi if y%8==0 and k==1 and x%8<6 else a[k]
    return o
def octa(cx,y0,y1,hw,c):return [(cx-hw+c,y0),(cx+hw-c,y0),(cx+hw,y0+c),(cx+hw,y1-c),(cx+hw-c,y1),(cx-hw+c,y1),(cx-hw,y1-c),(cx-hw,y0+c)]
def pm(p):
    i=Image.new('L',(W,H_));ImageDraw.Draw(i).polygon(p,fill=255);a=np.array(i)>0;a=a|a[:,::-1] if 0 else a;return a
def symm(m):                                           # exact mirror about x=199.5
    m=m.copy();m[:,200:]=m[:,:200][:,::-1];return m
def compose(ship=True):
    b=floor(W,H_)
    # wall
    wall=np.zeros((48,W,3));wall[:]=C('8085b4')
    wall[0:3]=C('505880');wall[3]=INK;wall[4]=C('9ea3c6');wall[26]=C('6b70a1');wall[27]=C('9699c2');wall[40:47]=C('5c638e');wall[40]=INK;wall[41]=C('7c82ae');wall[47]=INK
    for x in range(0,W,32):wall[4:40,min(x+31,W-1)]=C('5c6294');wall[4:40,(x+32)%W]=C('9699c2')
    for x in range(8,W,32):
        wall[43:45,x:x+14]=C('303860');wall[43,x+1:x+13]=C('20c8d8')
    b[:48]=wall;b[48:50]=C('585e8c');b[50]=C('686ea0')
    # pad
    y0,y1=108,262;out=symm(pm(octa(CX,y0,y1,95,40)));mid=symm(pm(octa(CX,y0+3,y1-3,92,39)));inn=symm(pm(octa(CX,y0+8,y1-8,87,37)));co=symm(pm(octa(CX,y0+18,y1-18,76,33)))
    pf=floor(W,H_,(P_1,P_2,P_1),PL,C('646b96'),9)
    b[nd.binary_dilation(out)]=INK;b[out]=C('9094bc');b[mid]=C('6c739e');b[inn]=pf[inn];r=inn&~nd.binary_erosion(inn);b[r]=PD
    r=co&~nd.binary_erosion(co);b[r]=PD
    yy,xx=np.mgrid[0:H_,0:W]
    line=mid&~symm(pm(octa(CX,y0+5,y1-5,90,38)));side=(yy>y0+30)&(yy<y1-14);b[line&side]=C('28e0f0');ln2=nd.binary_dilation(line)&mid&~line&side;b[ln2]=C('1888b0')
    # hazard marks
    a1,a2=symm(pm(octa(CX,y0+38,y1-22,58,26))),symm(pm(octa(CX,y0+42,y1-26,54,24)));hz=a1&~a2
    ang=(np.where((np.abs(xx-199.5)>34),(yy),np.abs(xx-199.5)).astype(int)//7)%2==0;ax=np.abs(xx-199.5);slope=(ax>28)&(ax<53);diag=np.where(slope,(ax.astype(int)//6)%2==0,((yy+ax).astype(int)//9)%2==0)
    b[hz]=PD;b[hz&diag]=C('f0c850')
    # plate
    pw=[(CX-24,246),(CX+23,246),(CX+34,261),(CX+23,276),(CX-24,276),(CX-35,261)];o=symm(pm(pw));i1=symm(pm([(CX-22,248),(CX+21,248),(CX+31,261),(CX+21,274),(CX-22,274),(CX-32,261)]));i2=symm(pm([(CX-21,250),(CX+20,250),(CX+28,261),(CX+20,272),(CX-21,272),(CX-29,261)]))
    b[nd.binary_dilation(o)]=INK;b[o]=C('88b8c8');b[i1]=C('5098b0');b[i2]=C('505884')
    for q in range(15):
        y=254+q
        for x in list(range(191,195))+list(range(205,209))+list(range(195+q*10//15-1,195+q*10//15+3)):b[y,x]=C('28e0f0')
    # front edge: rail, ledge and the way out
    b[296:320]=C('505884')
    for x in range(0,W,24):b[298:320,x+10]=PD;b[298:320,x+11]=C('686ea0')
    b[292:296]=C('b0b4d0');b[295]=C('686ea0');b[296:298]=INK;b[291]=INK
    way=slice(168,232);b[288:320,way]=floor(W,H_,(FH,C('989cc4'),F2),C('747aa6'),C('a8acd0'))[288:320,way];b[284:320,166:168]=INK;b[284:320,232:234]=INK
    for x0,x1 in((0,166),(234,W)):
        b[277,x0:x1]=INK;b[278:281,x0:x1]=C('28d0e0');b[278,x0:x1]=C('a0f8f8');b[281,x0:x1]=C('1078a0');b[282,x0:x1]=INK
    I=Image.fromarray(b.clip(0,255).astype(np.uint8)).convert('RGBA');d=ImageDraw.Draw(I)
    def post(x):
        d.rectangle((x,270,x+7,292),fill=INK);d.rectangle((x+1,272,x+6,291),fill=C('686ea0'));d.rectangle((x+1,272,x+2,291),fill=C('9094bc'));d.rectangle((x+5,276,x+6,291),fill=C('404870'));d.rectangle((x+1,271,x+6,275),fill=C('d0d0e0'));d.point((x+1,271),fill=INK);d.point((x+6,271),fill=INK);d.line((x+1,276,x+6,276),fill=INK)
    for x in(12,44,76,108,158):post(x);post(W-8-x)
    # window
    w=Image.fromarray(res(P1,87.5,0,217.5,26.5,176/130).clip(0,255).astype(np.uint8));d.rectangle((110,2,289,42),fill=INK);d.rectangle((111,3,288,41),fill=C('9094bc'));d.rectangle((112,38,287,41),fill=C('686ea0'));I.paste(w,(112,4))
    d.line((110,43,289,43),fill=INK)
    def shadow(x,y,w,h):
        p=np.array(I).astype(int);yy,xx=np.mgrid[0:H_,0:W];m=((xx-x)/w)**2+((yy-y)/h)**2<1;p[m,:3]=p[m,:3]*np.array([.66,.68,.78]);return Image.fromarray(p.astype(np.uint8))
    T=Image.new('RGBA',(W,H_),(0,0,0,0))
    def put(o,cx,base,sh=None,top=None):
        nonlocal I,d
        if sh:I=shadow(cx,base-2,*sh);d=ImageDraw.Draw(I)
        y0_=base-o.height;k=max(0,(top or 0)-y0_)
        if k:T.alpha_composite(o.crop((0,0,o.width,k)),(cx-o.width//2,y0_))
        I.alpha_composite(o.crop((0,k,o.width,o.height)),(cx-o.width//2,y0_+k));d=ImageDraw.Draw(I)
    for x in(24,W-24):put(TANK,x-10 if x<200 else x+10,78,None,64);put(TANK2,x+11 if x<200 else x-11,78,None,64)
    put(HOUSE,48,190,(50,8),112);put(CRATE,72,78,None,64);put(CRATE,92,78,None,64);put(CRATE,W-72,78,None,64);put(CRATE,W-92,78,None,64)
    put(BOX2,W-40,142,(20,5),112);put(BOX2,W-40,190,(20,5),160);put(TREE,48,264,(16,4),240);put(TREE,W-48,264,(16,4),240)
    for x,y in((136,127),(265,127),(136,255),(265,255)):put(LAMP,x,y,None,y-15)
    base=I.copy();base.alpha_composite(T)
    if ship:
        p=np.array(I).astype(int);yy,xx=np.mgrid[0:H_,0:W];dx=np.abs(xx-199.5);m=(yy>158)&(yy<206)&(dx<66)&((yy-164)<(66-dx)*.5)&((yy-158)*3>(dx-30)*1.0);p[m,:3]=p[m,:3]*np.array([.6,.62,.76]);I=Image.fromarray(p.astype(np.uint8));q=SHIP;k=96-(193-q.height);T.alpha_composite(q.crop((0,0,q.width,k)),(CX-q.width//2,193-q.height));I.alpha_composite(q.crop((0,k,q.width,q.height)),(CX-q.width//2,96))
    return base,I,T
if __name__=='__main__':
    b,i,t=compose();i.alpha_composite(t);print(SHIP.size,HOVER.size,HOUSE.size,BOX2.size,TREE.size,TANK.size);i.convert('RGB').resize((1200,960),0).save('/tmp/fr/sc.png')
