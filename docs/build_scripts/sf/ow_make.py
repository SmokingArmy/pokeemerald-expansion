from ow_build import *
P=rp(R+'omnexion/normal.pal');SH=rp(R+'omnexion/shiny.pal')
def shift(a,dx,dy):
    o=np.zeros_like(a);h,w=a.shape[:2]
    ys=slice(max(0,dy),min(h,h+dy));xs=slice(max(0,dx),min(w,w+dx))
    o[ys,xs]=a[max(0,-dy):h-max(0,dy),max(0,-dx):w-max(0,dx)];return o
def align(b,l,r0,r1):
    best=None
    for dx in range(-2,3):
        for dy in range(-1,2):
            s=shift(l,dx,dy);d=(np.abs(s[r0:r1].astype(int)-b[r0:r1]).sum(2)>90).sum()
            if best is None or d<best[0]:best=(d,dx,dy)
    print('align',best);return shift(l,best[1],best[2])
def join(b,l,cut,win=5):
    return legs(b,align(b,l,cut-win,cut+win),cut)
def put(a,x,y,n=64):
    o=np.zeros((n,n,4),a.dtype);h,w=a.shape[:2];o[y:y+h,x:x+w]=a[:n-y,:n-x];return o
def bob(a,cut):          # chest and head sink one pixel, feet stay
    o=a.copy();o[1:cut+1]=a[:cut];o[0]=0;return o
# Omnexion ------------------------------------------------------------
dn=A('jibmdd',48);sd=A('c9fbt6',48);up=A('9997vc',48)
C=30
om_dn=[join(dn,sd,C),join(dn,A('lysyoi',48),C),join(dn,A('o9p4ei',48),C)]
om_sd=[sd,join(sd,A('fz8qri',48),C),join(sd,A('o9p4ei',48),C)]
om_up=[join(up,A('cn6r43',48),C),join(up,A('iarmbz',48),C),join(up,A('mx2pc9',48),C)]
F=[put(a,12,15) for a in om_dn]+[put(a,12,17) for a in om_up]+[put(a,14,15) for a in om_sd]
F+=[f[:,::-1] for f in F[6:9]]
F+=[bob(F[i],44) for i in(0,3,6,9)]
OM=[snap(f,P) for f in F]
# Luminex ---------------------------------------------------------------
side=A('b3ap0j',32);d=A('sqf11n',32);u=A('b53ism',32)
lx=[join(d,A('brc8f8',32),22,4),d, join(u,A('mcgfqe',32),22,4),u, join(side,A('mxzb1m',32),21,4),side]
LX=[snap(put(a,x,31),P) for a,x in zip(lx,(20,20,20,20,18,18))]
# back view: round light on the head, and the same smoke tail as from the front
t=snap(put(A('ewkt75',32),20,31),P);SM=(4,5,6,7,8,9,10,11,12)
for k in(2,3):
    a=LX[k]
    for y,x in np.argwhere(a>0):
        rx,ry=x-20-9.5,y-31-12.5
        if ry<5 and a[y,x]==2 and 1<=ry+6:
            e=((rx+2)/5.5)**2+((ry+0)/3.6)**2
            if e<1:a[y,x]=3
    old=np.zeros_like(a,bool)
    for y in range(31,31+20):
        for x in range(20+16,64):old[y,x]=a[y,x]>0 and x>=20+(18 if y<31+17 else 20)
    if k==2:keep=[r.copy() for r in LX[2:4]]
    a[old]=0
    for y in range(31,31+19):
        for x in range(20+18,64):
            if t[y,x] and not a[y,x]:a[y,x]=t[y,x]
# Nexspark --------------------------------------------------------------
nd,nu,ns=A('ny9ckj',24),A('4mzyak',24),A('6jqn0g',24)
nx=[(nd,22,35),(nd,22,34),(nu,22,35),(nu,22,34),(ns,20,35),(ns,20,34)]
NX=[snap(put(*a),P) for a in nx]
def img(ix,Q=P):
    r=np.zeros(ix.shape+(4,),np.uint8);r[...,:3]=np.array(Q,np.uint8)[ix];r[...,3]=(ix>0)*255;return Image.fromarray(r)
if __name__=='__main__':
    z=4;O=Image.new('RGBA',(8*64*z,5*52*z),(120,190,110,255))
    def row(fr,j,Q=P):
        for i,f in enumerate(fr):O.alpha_composite(img(f,Q).crop((0,12,64,64)).resize((64*z,52*z),0),(i*64*z,j*52*z))
    row(OM[:6],0);row(OM[6:9]+OM[12:16],1);row(LX,2);row(NX,3);row([OM[0],OM[3],OM[6],LX[0],LX[4],NX[0],NX[2],NX[4]],4,SH)
    O.save('/tmp/ow.png')
