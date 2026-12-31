"""Nexus Cape: helmet portrait and battle pictures"""
import numpy as np,pickle
from PIL import Image,ImageDraw
import sys;sys.argv=['x'];sys.path.insert(0,'/home/claude/w/outfits')
from battle import *
from mug import poly,line
# palette of the portrait: 0 none 1 K 2 bg 3 dark 4 shell 5 light 6 violet dark 7 violet 8 violet light 9 10 11 neon 12 star 13 deep
def mugpal(g):
    n=[(24,88,112),(16,136,152),(40,208,224)] if g=='male' else [(120,24,88),(208,56,160),(248,88,200)]
    return np.array([(0,255,0),(16,16,16),(8,24,40),(32,40,48),(56,72,88),(112,128,148),(48,36,92),(72,56,136),(112,88,192)]+n+[(248,248,248),(20,24,34),(80,96,116),(0,0,0)])
def helm():
    a=np.full((64,64),2);YY,XX=np.mgrid[0:64,0:64]
    # cape and shoulders
    m=poly(a,[(2,64),(6,56),(16,50),(48,50),(58,56),(62,64)],6);a[m&(a==6)&(XX<24)]=7;a[m&(a==6)&(XX>58)]=13
    for x,y in((10,59),(16,55),(52,58),(57,61),(20,61),(46,61)):a[y,x]=12
    poly(a,[(18,48),(46,48),(52,56),(40,60),(24,60),(12,56)],7);line(a,[(14,56),(24,59),(40,59),(50,56)],10,1);line(a,[(20,50),(16,55)],8)
    # dome
    dome=[(32,8),(24,9),(16,14),(11,22),(9,32),(10,42),(15,49),(24,54),(40,54),(49,49),(54,42),(55,32),(53,22),(48,14),(40,9)]
    d=poly(a,dome,4);a[d&(a==4)&(XX>44)]=3;a[d&(a==4)&((XX-24)**2+(YY-20)**2<52)]=14;a[d&(a==14)&((XX-22)**2+(YY-18)**2<9)]=5
    # crest
    poly(a,[(29,3),(35,3),(37,10),(36,28),(28,28),(27,10)],7);line(a,[(30,5),(29,10),(30,26)],8,1);line(a,[(35,6),(35,26)],6,1)
    # face plate and visor
    poly(a,[(12,30),(20,26),(32,30),(44,26),(52,30),(50,42),(42,50),(32,52),(22,50),(14,42)],3)
    v=poly(a,[(15,32),(21,30),(32,33),(43,30),(49,32),(47,40),(40,42),(32,41),(24,42),(17,40)],10);a[v&(a==10)&(YY>38)]=9;line(a,[(18,33),(22,32),(31,35)],11,1)
    a[v&(a==10)&(YY<35)]=11;line(a,[(21,37),(25,33)],12);line(a,[(24,38),(28,34)],12)
    # ear pieces and mouth guard
    for x in(9,53):poly(a,[(x,28),(x+3,28),(x+3,42),(x,42)],7);line(a,[(x+1,31),(x+1,39)],11)
    line(a,[(27,46),(37,46)],9);line(a,[(28,48),(36,48)],13);line(a,[(17,43),(23,48)],4);line(a,[(47,43),(41,48)],4)
    return a
def cpal(g):
    n=[(24,88,112),(16,136,152),(40,208,224)] if g=='male' else [(120,24,88),(208,56,144),(248,88,184)]
    return np.array([(120,168,200),(16,8,16),(32,40,52),(56,72,92),(104,122,144),(216,48,56),(48,36,92),(74,58,140),(114,92,196)]+n+[(136,80,64),(200,136,96),(232,176,128),(240,240,248)])
SUIT={6:1,7:2,8:3}
def base(a,g,back_):
    o=a.copy();Y=np.mgrid[0:64,0:64][0];y=26 if back_ else 15
    remap(o,a,np.isin(a,(6,7,8))&(Y>=y),SUIT);o[np.isin(a,(9,10,11))&(Y>=y)&(Y<(60 if back_ else 54))]=2
    if g=='female':                                          # her ponytail stays, in the violet of the cape
        for k,v in {2:6,3:6,4:7}.items():o[(a==k)]=v
        p=np.isin(a,(9,10,11))&(Y<34)&(np.mgrid[0:64,0:64][1]<(28 if back_ else 27));o[p]=a[p]
    return o
def P_(o,pts,v,ok=None):
    m=Image.new('1',(64,64));ImageDraw.Draw(m).polygon(pts,fill=1);m=np.array(m)
    if ok is not None:m&=ok
    e=np.pad(m,1);i=e[:-2,1:-1]&e[2:,1:-1]&e[1:-1,:-2]&e[1:-1,2:];o[m]=v;o[m&~i]=1;return m&i
def L_(o,pts,v,m=None,w=1):ln(o,pts,v,m,w)
def cfront(g):
    a,_=rd('/home/claude/repo/docs/build_scripts/outfits/brendan_base.png' if g=='male' else P+f'front_pics/{F[g]}.png');a=ball(a);o=base(a,g,0);YY,XX=np.mgrid[0:64,0:64];cx=34 if g=='male' else 37
    free=(a==0)|(o==0)
    m=P_(o,[(cx-7,18),(cx+8,18),(cx+13,36),(cx+15,56),(cx+7,58),(cx,54),(cx-8,58),(cx-15,56),(cx-12,36)],7,free)
    o[m&(XX>cx+9)]=6;o[m&(XX<cx-10)]=8;o[m&(YY>=54)]=10
    for x,y in((cx-11,40),(cx+11,33),(cx+12,45),(cx-13,50),(cx+9,51),(cx,50)):
        if m[y,x]:o[y,x]=15
    # mantle
    m=P_(o,[(cx-9,18),(cx+9,18),(cx+12,23),(cx+5,27),(cx-1,24),(cx-7,27),(cx-12,23)],7,~np.isin(a,SKIN)|(YY<20));L_(o,[(cx-10,23),(cx-6,25),(cx-1,22),(cx+5,25),(cx+10,23)],10,m);L_(o,[(cx-8,20),(cx-10,22)],8,m)
    y=0 if g=='male' else 2;yy=[max(0,v+y-1) for v in range(40)]
    d=P_(o,[(cx-4,yy[1]),(cx+4,yy[1]),(cx+8,yy[5]),(cx+9,yy[11]),(cx+7,yy[17]),(cx+3,yy[19]),(cx-3,yy[19]),(cx-7,yy[17]),(cx-9,yy[11]),(cx-8,yy[5])],3)
    o[d&(XX>cx+5)]=2;o[d&(XX<cx-3)&(YY<yy[8])&(YY>yy[3])]=4
    L_(o,[(cx,yy[1]),(cx,yy[9])],7,None,3);L_(o,[(cx-1,yy[1]),(cx-1,yy[9])],8)
    m=P_(o,[(cx-7,yy[10]),(cx-2,yy[9]),(cx,yy[11]),(cx+2,yy[9]),(cx+7,yy[10]),(cx+6,yy[14]),(cx,yy[14]),(cx-6,yy[14])],10);o[m&(YY<yy[12])]=11;o[yy[12],cx-4]=15;o[yy[11],cx-3]=15
    L_(o,[(cx-2,yy[17]),(cx+2,yy[17])],9)
    return o
def cback(g):
    A,_=rd(P+f'back_pics/{F[g]}.png');out=[];YY,XX=np.mgrid[0:64,0:64]
    for k in range(4):
        a=ball(A[k*64:k*64+64]);o=base(a,g,1);dx=(0,8,8,-4)[k] if g=='male' else (4,10,10,0)[k]
        s=lambda c:[(x+dx,y) for x,y in c];sk=np.isin(a,SKIN)|np.isin(a,(5,15))
        # the cape down the back, behind the throwing arm
        bk=[(20,31),(36,31),(40,38),(34,46),(35,63),(12,63),(13,48)]
        if k==1 or k==2:bk=[(20,31),(36,31),(39,37),(33,44),(34,63),(15,63),(16,46)]
        if k==3:bk=[(20,31),(34,32),(35,37),(29,44),(31,63),(4,63),(9,48)]
        m=P_(o,s(bk),7,~(sk&(YY>33)))
        o[m&((XX-dx)<19)]=6;L_(o,s([(26,37),(23,48),(22,62)]),6,m);L_(o,s([(31,38),(30,50),(31,62)]),6,m);L_(o,s([(28,40),(26,52),(26,62)]),8,m)
        for x,y in((17,50),(24,44),(28,56),(20,58),(33,43),(29,47)):
            if 0<=x+dx<64 and m[y,x+dx]:o[y,x+dx]=15
        c=P_(o,s([(18,30),(37,30),(40,35),(33,39),(22,39),(16,35)]),7,~(sk&(YY>32)));L_(o,s([(18,36),(23,37),(33,37),(38,34)]),10,c);L_(o,s([(20,32),(30,32)]),8,c)
        # helm from the side, looking right
        if g=='male':o[(YY<31)&(a!=0)&~((k==2)&(XX<16))&~((k==3)&(XX>42))]=0
        else:o[(YY<31)&(XX>24+dx)&(a!=0)&~((k==3)&(XX>42))]=0
        d=P_(o,s([(24,3),(33,3),(40,8),(43,15),(43,24),(40,30),(33,32),(24,32),(18,26),(16,18),(18,9)]),3)
        o[d&((XX-dx)<21)]=2;o[d&(YY>27)]=2;o[d&(((XX-dx-30)**2+(YY-9)**2)<14)]=4
        m=P_(o,s([(18,4),(26,0),(36,1),(42,7),(43,13),(38,8),(32,5),(24,5),(19,9)]),7);L_(o,s([(24,2),(35,3),(40,8)]),8,m)
        m=P_(o,s([(33,16),(45,15),(45,22),(40,24),(33,22)]),10);o[m&(YY<18)]=11;L_(o,s([(39,20),(41,17)]),15,m)
        m=P_(o,s([(25,16),(31,16),(32,22),(29,26),(24,23)]),7);L_(o,s([(28,18),(28,22)]),11,m)
        L_(o,s([(37,28),(41,28)]),9)
        if k==3:o[(XX>=28+(0 if g=='male' else 2))&(XX<=35)&(YY>=40)&(YY<=47)&~np.isin(o,(6,7,8))]=0
        out.append(o)
    return out
if __name__=='__main__':
    res=pickle.load(open('battle.pkl','rb')) if 0 else None
    import subprocess
    res=pickle.load(open('/home/claude/w/outfits/battle.pkl','rb'));z=5;W=Image.new('RGB',(5*64*z,3*64*z))
    for r,g in enumerate(F):
        res['cape',g]=(cfront(g),cback(g),cpal(g));f,b,q=res['cape',g]
        for c,x in enumerate([f]+b):W.paste(Image.fromarray(q[x].astype(np.uint8)).resize((64*z,64*z),0),(c*64*z,r*64*z))
        W.paste(Image.fromarray(mugpal(g)[helm()].astype(np.uint8)).resize((320,320),0),(r*330,640))
    pickle.dump(res,open('/home/claude/w/outfits/battle.pkl','wb'));pickle.dump((helm(),{g:mugpal(g) for g in F}),open('/home/claude/w/outfits/helm.pkl','wb'));W.save('/tmp/fr/d.png')
