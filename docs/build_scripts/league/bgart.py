"""battle backgrounds: the old halls under the mountain, and the square of the LEAGUE in the evening"""
import sys;sys.path[:0]=['/home/claude/w/bg','/home/claude/w']
import numpy as np
from PIL import Image
import arenas,env
C=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
WW,HH=512,112;Y,X=np.mgrid[0:HH,0:WW];x=X%256
def pads(a,cs):
    for cx,cy,rx,ry in((176,73,62,11),(62,108,72,15)):
        for o in(-WW,0,WW):
            for k,c in((0,3),(1,0),(3,1)):a[np.hypot((X-cx-o)/(rx-k*1.8),(Y-cy)/(ry-k*.8))<1]=cs[c]
            q=np.hypot((X-cx-o)/(rx-5),(Y-cy)/(ry-2.4))<1;a[q&((Y-cy)%5==0)]=cs[2];a[q&((X+((Y-cy)//5%2)*8)%16==0)]=cs[2]
def halls():
    S=[C(c) for c in('e8d0a0','c8a878','a88058','886040','604030','382420','201418')];A=[C(c) for c in('fff0a8','f0c048','c08828','704010')];a=np.zeros((HH,WW,3),np.uint8);a[:]=S[5]
    for y in(10,22,34,46,58):a[Y==y]=S[6];
    a[(Y<64)&(((X+(Y+2)//12%2*16)%32)==0)]=S[6];l=np.zeros((HH,WW))
    for cx in(64,192):l=np.maximum(l,1-np.hypot((x-cx)/74.,(Y-30)/56.))
    w=(Y<64);a[w&(l>.18)&((a==S[5]).all(2))]=S[4];a[w&(l>.42)&((a==S[4]).all(2))]=S[3];a[w&(l>.18)&(l<.24)&((X+Y)%2==0)]=S[5];a[w&(l>.42)&(l<.48)&((X+Y)%2==0)]=S[4]
    fr=(Y>=2)&(Y<9);a[fr]=S[4];a[(Y==2)|(Y==8)]=A[3];k=X%8;a[fr&(k<4)&(Y==4)]=A[1];a[fr&(k>=4)&(Y==6)]=A[1];a[fr&((k==0)|(k==4))&(Y>=4)&(Y<=6)]=A[2]
    for cx in(0,128,256):                                  # columns
        d=np.abs((x-cx+128)%256-128);q=(d<13)&(Y>8)&(Y<62);a[q]=S[2];a[q&(((x-cx+128)%256-128)<-5)]=S[1];a[q&(((x-cx+128)%256-128)>6)]=S[3];a[q&(((x-cx+13)%5)==0)]=S[3];a[(d>=12)&(d<14)&(Y>8)&(Y<62)]=S[6]
        for y0,y1,r in((9,14,18),(55,64,19)):q=(d<r)&(Y>=y0)&(Y<y1);a[q]=S[1];a[q&(Y==y0)]=S[0];a[q&(Y==y1-1)]=S[4];a[(d>=r-1)&(d<r)&(Y>=y0)&(Y<y1)]=S[6]
    F=[C(c) for c in('a82818','e85020','f89030','f8d048','fff8c0')]
    for cx in(64,192):                                     # fires on the wall
        d=np.abs(x-cx);q=(d<3)&(Y>=36)&(Y<54);a[q]=S[3];a[q&(d>1.6)]=S[5];q=(d<9-(Y-31)*1.1)&(Y>=31)&(Y<38);a[q]=A[2];a[q&(Y<33)]=A[0]
        for k,s in enumerate((1,.84,.64,.42,.2)):
            t=(32-Y)/20.;q=(t>0)&(t<1-.12*k)&(np.abs(x-cx-np.sin(t*4+cx)*2)<np.clip(1-t,0,1)**.8*8*s);a[q]=F[k]
    a[Y>=64]=S[3];a[(Y>=64)&(Y<66)]=S[5]
    for y in(68,73,80,89,101):a[Y==y]=S[4]
    z=(x-128)/(1+(Y-60)*.04);a[(Y>=66)&(np.abs((z+240)%20)<.6)&(np.abs(z)<62)]=S[4];g=(Y>66)&(np.minimum(np.abs(x-64),np.abs(x-192))<34-(Y-66)*.5);a[g&((X+Y)%2==0)]=S[2]
    pads(a,[S[0],S[1],S[2],S[4]]);arenas.save(a,'champion_halls',extra={})
def square():
    SK=[C(c) for c in('c86868','d88868','e8a078','f0b488','f8c898','f8dcb0','fff8e8')];a=np.zeros((HH,WW,3),np.uint8);a[:]=SK[0]
    for i,y0 in enumerate((0,12,24,36,47)):a[Y>=y0]=SK[i];a[(Y>=y0-3)&(Y<y0)&((X+Y)%2==0)]=SK[i]
    q=np.random.RandomState(5)
    for cx,cy,s in((30,14,1),(110,26,1.3),(205,10,.9),(250,32,1.1),(160,40,.8)):
        for o in(-256,0,256,512):
            for dx,dy,r in((-14,2,5),(-5,-1,8),(6,-2,9),(16,2,6)):m=(np.hypot(X-cx-o-dx*s,(Y-cy-dy*s)*1.4)<r*s)&(Y<cy+4*s);a[m]=SK[6] if r>7 else SK[5]
    M=[C(c) for c in('f8f0e0','e8dcc8','d0c0a8','a89880','685848')];K=C('382838')
    R=[[C(c) for c in p] for p in(('f07040','d04828','902820'),('f8b048','e08028','a85020'))]
    for k in range(-1,10):                                  # maples behind the stands
        cx=k*58+20;p=R[k%2]
        L=((-15,46,11),(15,46,11),(0,38,13),(-9,42,11),(9,41,11),(0,48,14))
        for g,c in((2,None),(0,2),(-2.2,1)):
            for dx,cy,r in L:a[np.hypot(X-cx-dx+(1.2 if c==1 else 0),Y-cy+(1.4 if c==1 else 0))<r+g*.6]=C('582028') if c is None else p[c]
        for dx,cy,r in L:                                   # light on every bough, leaf by leaf
            m=np.hypot(X-cx-dx+3,Y-cy+4)<r*.55;a[m&((X*2+Y*3)%7<5)]=p[0];m=np.hypot(X-cx-dx,Y-cy)<r-2;a[m&((X*5+Y*3)%13==0)&(Y>cy)]=p[2]
    a[(Y>=50)&(Y<64)]=M[2];a[(Y==50)|(Y==51)]=M[0];a[Y==52]=M[4]                                  # the stands, full of people
    pc=[C(c) for c in('d04838','3878c8','e0a830','38a060','8858b0','f0f0f0','584038')]
    for r_,y0 in enumerate((55,60)):
        for k in range(86):
            cx=k*6+(r_*3)+q.randint(0,2);c=pc[(k*5+r_*3)%7];m=(np.abs(X-cx)<2)&(Y>=y0)&(Y<y0+4);a[m]=c;a[(np.abs(X-cx)<1.6)&(Y>=y0-2)&(Y<y0)]=C('f0c098') if (k+r_)%3 else C('a87050')
    for k in range(4):                                      # flags
        cx=k*128+64;m=(np.abs(X-cx)<1)&(Y>14)&(Y<54);a[m]=C('c08828');c=pc[k%2];m=(X>=cx+1)&(X<cx+11)&(Y>=16)&(Y<34);a[m]=c;a[m&(np.hypot(X-cx-6,Y-25)<2.6)]=C('f8d060')
    a[Y>=64]=M[1];a[(Y>=64)&(Y<65)]=M[4]
    for y in(68,74,82,92,104):a[Y==y]=M[2]
    z=(x-128)/(1+(Y-60)*.04);a[(Y>=66)&(np.abs((z+240)%20)<.6)&(np.abs(z)<62)]=M[2]
    pads(a,[C('f0d070'),C('d8b050'),C('b88838'),C('886028')]);arenas.save(a,'league_square',extra={})
halls();square();o=Image.new('RGB',(960,896))
for i,n in enumerate(('champion_halls','league_square')):o.paste(Image.fromarray(env.rd(n)[:112,:240]).resize((960,448),0),(0,i*448))
o.save('/tmp/fr/c.png')
