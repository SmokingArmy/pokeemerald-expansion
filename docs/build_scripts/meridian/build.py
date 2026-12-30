# ---- buildings
O=(2760,2630);HA=lambda x0,y0,x1,y1:A(O[0]+x0,O[1]+y0,O[0]+x1,O[1]+y1)
SH=dict(S=dict(orange=(172,150,256,285),pink=(89,150,173,285)),B=dict(orange=(506,23,590,150),pink=(423,23,506,150),teal=(423,150,507,276)),D=dict(orange=(6,14,90,148),teal=(174,14,256,148),grey=(90,14,173,148)),T=dict(teal=(529,277,630,400),orange=(436,390,533,512)))
def mir(v):
    a,m=v;w=m.shape[1]
    if w%2:a,m=a[:,:-1],m[:,:-1];w-=1
    a=a.copy();m=m.copy();a[:,w//2:]=a[:,:w//2][:,::-1];m[:,w//2:]=m[:,:w//2][:,::-1];g=(-w%8)//2;return np.pad(a,((0,0),(g,g),(0,0))),np.pad(m,((0,0),(g,g)))
HO={(s_,c):HA(*r) for s_,d_ in SH.items() for c,r in d_.items()}
print({k_:v[1].shape for k_,v in HO.items()})
for k_ in list(HO):
    if k_[0] in 'SBT':HO[k_]=mir(HO[k_])
for k_ in list(HO):                                       # the way into the shops: a dark archway with a step instead of a hole
    if k_[0]=='B':
        a,m=HO[k_];h,w=m.shape;m2=m.copy();a=a.copy();r_=slice(h-22,h);c_=slice(w//2-11,w//2+11);hole=np.zeros_like(m);hole[r_,c_]=~m[r_,c_];a[hole]=C('404858');st_=hole.copy();st_[:h-5]=0;a[st_]=C('a8b0b8');st_[:h-1]=0;a[st_]=C('404858');HO[k_]=(a,m|hole)
PH=dict(orange=P_H1,teal=P_H2,pink=P_H3,grey=P_H4)
base=[HO['S','orange'],HO['B','orange'],HO['D','orange'],HO['T','orange']];k.colors(P_H1,base,n=15)
def recol(pairs):                                         # the same pictures in another paint: every colour becomes what the sheet has there
    acc=np.zeros((16,3));n=np.zeros(16)
    for a_,b_ in pairs:
        h=min(a_[1].shape[0],b_[1].shape[0]);w=min(a_[1].shape[1],b_[1].shape[1]);z=k.enc(a_[0],a_[1],P_H1)[-h:,:w];o=b_[0][-h:,:w].astype(float);m=b_[1][-h:,:w]&(z>0)
        for i in range(1,16):q=m&(z==i);acc[i]+=np.median(o[q],0)*q.sum() if q.any() else 0;n[i]+=q.sum()
    p=k.pal[P_H1].copy();ok=n>0;p[ok]=np.round(acc[ok]/n[ok][:,None]/8)*8;return p
k.pal[P_H2]=recol([(HO['B','orange'],HO['B','teal']),(HO['D','orange'],HO['D','teal']),(HO['T','orange'],HO['T','teal'])]);k.pal[P_H3]=recol([(HO['S','orange'],HO['S','pink']),(HO['B','orange'],HO['B','pink'])]);k.pal[P_H4]=recol([(HO['D','orange'],HO['D','grey'])])
for p in(P_H2,P_H3,P_H4):k.used[p]=15
P_WL=P_W
def tk(x0,y0,x1,y1):k.busy[max(0,y0):y1+1,max(0,x0):x1+1]=1
BL={}
def place(n,art,cx,by,p,over=None,enc_p=None):            # cx: middle in cells; by: last row it stands on
    a,m=art;h,w=m.shape;X=int(cx*16)//8*8-w//2//8*8;Y=(by+1)*16-h
    if enc_p is not None:s0=k.enc;t0=k.tile;k.enc=lambda a_,m_,p_:s0(a_,m_,enc_p);k.tile=lambda z,p_:(t0(z,enc_p)&0xfff|p_<<12)
    k.draw(1,X,Y,art,p,over=max(0,h-48) if over is None else over,solid=30,name=n)
    if enc_p is not None:k.enc=s0;k.tile=t0
    y0=max(0,(Y+(h-48 if h>64 else 0))//16);k.col[y0+1:by+1,(X+6)//16:(X+w-7)//16+1]=1;tk(X//16-1,Y//16,(X+w)//16,by+1);BL[n]=(X,Y,w,h);return X,Y
def home(s_,c,cx,by,n):k.tolc=TB;r=place(n,HO[s_,'orange'],cx,by,PH[c],enc_p=P_H1);k.tolc=0;return r
TB=float(os.environ.get('TB','17'))
ART={}
ART['mus']=mir(B(1885,2000,2066,2194));ART['obs']=mir(B(12,2058,180,2224));ART['sta']=mir(B(1296,1806,1424,1922));ART['pc']=mir(B(1278,1100,1362,1190));ART['mart']=mir(B(1376,1118,1442,1190))
ART['tree']=B(1168,64,1232,134);ART['lamp']=A(4490,566,4522,618);ART['bench']=B(1312,803,1346,830);ART['fp']=B(1408,736,1456,768);ART['fb']=B(1408,704,1456,735);ART['box']=B(1312,820,1360,850) if 0 else B(1312,738,1360,769)
ART['tower']=mir(rgba(tower())) if os.environ.get('TWM','1')=='1' else rgba(tower());ART['tower']=tuple(np.pad(v,((0,1),(4,4),(0,0))[:v.ndim],mode='edge' if 0 else 'constant') for v in ART['tower']);ART['stop']=rgba(stop());ART['t1']=rgba(table(('f8f0d8','d86050','b8a488')));ART['t2']=rgba(table(('f8f0d8','5890c0','b8a488')))
ART['stat']=A(3780+210,240+48,3780+268,240+104)
print({a:v[1].shape for a,v in ART.items()})
k.colors(P_M,[ART['mus'],ART['stat']]);k.colors(P_S,[ART['obs'],ART['sta']]);k.colors(P_C,[ART['pc'],ART['mart']]);k.colors(P_K,[ART['tower']]);k.colors(P_T,[ART['tree'],ART['fp'],ART['fb'],ART['box']]);k.colors(P_X,[ART['stop'],ART['t1'],ART['t2'],ART['lamp'],ART['bench']])
def step(t):print(t,'left',len(k.free),'over',getattr(k,'over',0))
k.tolc=TB;place('mus',ART['mus'],65.5,20,P_M);step('mus');place('obs',ART['obs'],65,46,P_S);step('obs');place('sta',ART['sta'],8,19,P_S);step('sta');place('pc',ART['pc'],15.5,19,P_C);place('mart',ART['mart'],21,19,P_C);step('pc');k.tolc=0
TXY=place('tower',ART['tower'],27,42,P_K);step('tower')
for i,(s_,c,x0,by) in enumerate((('T','teal',3,8),('S','pink',9,8),('D','grey',14,8),('T','orange',19,8),('S','teal',25,8),('B','orange',30,8),('T','teal',35,8),
  ('S','orange',30,19),('D','teal',35,19),('B','orange',51,17),('T','teal',72,17),('B','pink',2,43),('S','orange',7,43),('D','grey',12,43),('S','pink',51,43),('D','teal',73,43))):home(s_,c,x0+(3 if s_=='T' else 2.5),by,f'h{i}')
step('houses')
# the dial turns
DT=WT+16;X0,Y0=TXY[0]+16,TXY[1]+57;print('dial at',X0%8,Y0%8)
DF=[]
for f in range(8):
    a,m=rgba(tower());i=Image.fromarray(np.dstack([a,(m*255).astype(np.uint8)]),'RGBA');i.paste(dial(f),(12,57));q=np.array(i)[...,:3];oy=57-(Y0%8);ox=12-(X0%8);hh=(48+Y0%8+7)//8;ww=(48+X0%8+7)//8;DF.append([k.enc(q[oy+j*8:oy+j*8+8,ox+c*8:ox+c*8+8],np.ones((8,8),bool),P_K) for j in range(hh) for c in range(ww)])
print('dial tiles',hh*ww)
if hh*ww>36:
    extra=k.reserve(1);
DR=k.reserve(hh*ww) if hh*ww>36 else DT
for n_ in range(hh*ww):k.T[DR+n_]=DF[0][n_]
for j in range(hh):
    for c in range(ww):
        ty,tx=Y0//8+j,X0//8+c
        for l in(2,1):
            if k.L[l,ty,tx]>>12==P_K:k.L[l,ty,tx]=(DR+j*ww+c)|P_K<<12;break
step('dial')
def tree(x,y):
    a,m=ART['tree'];h,w=m.shape;X=x*16+8;Y=(y+1)*16-h+2
    if k.busy[max(0,(Y+8)//16):y+1,x:x+4].any():return 0
    k.draw(1,X,Y,ART['tree'],P_T,over=h-24,solid=60,name='tree');k.col[y,x+1:x+3]=1;tk(x,y-3,x+3,y);return 1
for x,y in [(49+4*i,3) for i in range(7)]+[(3+4*i,58) for i in range(10)]+[(50+4*i,58) for i in range(7)]:
    if tree(x,y):k.col[y,x:x+4]=1
for x,y in [(51,7),(55,7),(59,7),(63,7),(67,7),(71,7),(56,12),(48,15),(37,37),(37,41),(60,36),(66,36),(37,53),(2,52),(6,52),(10,52),(14,52) if 0 else (53,54),(61,54),(65,54),(73,54),(48,40)]:tree(x,y)
step('trees')
def put(n,x,y,p,dx=0,dy=0,over=0,solid=60):
    a,m=ART[n];h,w=m.shape;Y=(y+1)*16-h+dy
    if k.busy[y,x:x+max(1,w//16)].any():print('busy',n,x,y);return 0
    k.draw(1,x*16+dx,Y//8*8 if n in('fp','fb','box') else Y,ART[n],p,over=over,solid=solid,name=n);tk(x,y,x+(w-1)//16,y);return 1
for x,y in((12,26),(68,26)):put('stop',x,y,P_X,over=30);k.col[y,x:x+3]=1;k.col[y-1,x:x+3]=0
for i,(x,y) in enumerate(((31,49),(34,47),(20,49),(29,51),(23,51),(18,45) if 0 else (19,43),(33,43))):
    n='t1' if i%2 else 't2'
    if put(n,x,y,P_X,over=24):k.col[y,x:x+2]=1
for x,y in((4,26),(9,26),(17,26),(24,26),(31,26),(39,26),(51,26),(57,26),(63,26),(74,26),(6,33),(13,33),(24,33),(30,33),(38,33),(50,33),(62,33),(68,33),(76,33),(3,11),(12,11),(24,11),(38,11),(3,47),(14,47),(52,46),(61,50),(69,50),(75,50)):
    a,m=ART['lamp'];X=x*16+8-m.shape[1]//2;Y=(y+1)*16-m.shape[0]
    if not k.busy[y,x]:k.draw(1,X//1,Y,ART['lamp'],P_X,over=34,solid=999,name='lamp');k.col[y,x]=1;tk(x,y,x,y);LP.append((x,y)) if 'LP' in globals() else globals().__setitem__('LP',[(x,y)])
for x in(60,68):put('stat',x,23,P_M,over=24)
for n,x,y in(('fb',13,13),('fp',17,13),('fb',22,13),('fb',52,21),('fp',56,22),('fp',73,21),('fb',75,24),('fp',6,23),('fb',18,23),('fp',12,23),('fb',3,34),('fp',8,34),('fb',14,34),('fp',52,34),('fp',31,22),('fb',36,22),('fp',6,11) if 0 else ('fp',61,48),('fb',67,48)):put(n,x,y,P_T,solid=30)
for x,y in((15,23),(22,23),(5,11),(9,11),(16,11),(20,11),(32,11),(34,24),(54,50),(57,50),(73,50),(20,45),(33,45),(7,47),(10,47)):put('bench',x,y,P_X,over=12,solid=30)
step('things')
# ---- the old city wall on both sides; the trams go through under it
w_=Image.new('RGBA',(32,16),C('b8a488')+(255,));dw_=ImageDraw.Draw(w_);K_=C('605048')
dw_.rectangle((8,0,23,15),fill=C('d8c8a8'));dw_.rectangle((0,0,0,15),fill=K_);dw_.rectangle((31,0,31,15),fill=K_);dw_.rectangle((7,0,7,15),fill=K_);dw_.rectangle((24,0,24,15),fill=K_)
for x_ in(0,25):dw_.rectangle((x_,0,x_+6,9),fill=C('f0e8d0'));dw_.rectangle((x_,8,x_+6,9),fill=C('907c68'));dw_.rectangle((x_,10,x_+6,15),fill=C('907c68'));dw_.line((x_,10,x_+6,10),fill=K_);dw_.line((x_,15,x_+6,15),fill=K_);dw_.line((0 if x_==0 else 31,0,0 if x_==0 else 31,15),fill=K_)
dw_.line((8,7,23,7),fill=C('b8a488'));dw_.line((15,8,15,15),fill=C('b8a488'));dw_.line((11,0,11,6),fill=C('b8a488'));dw_.line((20,0,20,6),fill=C('b8a488'));dw_.line((8,0,8,15),fill=C('f0e8d0'))
wall=(np.array(w_)[...,:3],np.ones((16,32),bool))
for y in range(H):
    for x in(0,78):
        k.L[2,y*2:y*2+2,x*2:x*2+4]=0
        for l in(1,2):k.L[l,y*2:y*2+2,x*2:x*2+4]=0
        z_=k.enc(wall[0],wall[1],P_WL)
        for j in(0,1):
            for i in range(4):k.L[2,y*2+j,x*2+i]=k.tile(z_[j*8:j*8+8,i*8:i*8+8],P_WL)
        k.col[y,x:x+2]=1
# ---- doors
def door(x,y):k.col[y,x]=0;k.att[y,x]=EN['MB_NON_ANIMATED_DOOR']
for l in('mus','obs','sta','pc','mart','tower'):print(l,BL[l])
DOORS=json.load(open('doors.json')) if os.path.exists('doors.json') else []
for x,y in DOORS:door(x,y)
k.col[3,49]=k.col[3,77]=k.col[58,2]=k.col[58,43]=k.col[8,2]=k.col[8,41]=k.col[58,49]=1;PADX,PADY=8,6;k.col[45:47,64:66]=0;k.finish();d0=k.d;H0,W0=d0.shape;d=np.zeros((H0+2*PADY,W0+2*PADX),int);lawn_=int(d0[5,58])|1<<10
vals,cn=np.unique(d0[4:8,49:60]&1023,return_counts=True);lawn_=int(vals[cn.argmax()])|1<<10|3<<12;d[:]=lawn_
d[PADY:-PADY,PADX:-PADX]=d0
for x in list(range(41,49))+[0,1,78,79]:d[:PADY,x+PADX]=d0[0,x]|1<<10
for x in list(range(43,51))+[0,1,78,79]:d[-PADY:,x+PADX]=d0[-1,x]|1<<10
for y in range(25,34):
    c_=int(d0[y,2]);d[y+PADY,:PADX]=c_|1<<10;d[y+PADY,-PADX:]=c_|1<<10
tr=d0[0:4,57:61].copy();ty0=3
def stamp(x,y):
    for j in range(4):
        for i in range(4):
            Y_,X_=y+j,x+i
            if 0<=Y_<d.shape[0] and 0<=X_<d.shape[1] and d[Y_,X_]&1023==lawn_&1023:d[Y_,X_]=tr[j,i]|1<<10
for x,y in [(0,2),(4,5),(0,8),(4,11),(0,14),(4,17),(0,20),(4,23),(0,26),(4,42),(0,45),(4,48),(0,51),(4,54),(0,57),(4,60),(0,63),(4,66)]:stamp(x,y);stamp(x+88,y+1 if y not in(26,42) else y+(1 if y==42 else -0))
for i in range(9):stamp(10+4*i,67);stamp(58+4*i if i<7 else 58,67)
for i in range(7):stamp(58+4*i,1)
k.d=d;k.h,k.w=d.shape;k.show('/tmp/fr/mer.png',walk=int(os.environ.get('WALK','0')))
for m in('enc','tile'):k.__dict__.pop(m,None)
pickle.dump(dict(k=k,BL=BL,LP=LP,WT=WT,RUN=[np.concatenate([np.array(WFR[f]).reshape(16,64),np.array(DF[f]).reshape(36,64)]) for f in range(8)],lawn=lawn_,PADX=PADX,PADY=PADY),open('mer.pkl','wb'))
