import a1,a2,a3
from draw import *
from a3 import body,face,arc
import pickle
B={};O={};bk=lambda n:np.array(Image.open(G+n+'/back.png')).astype(int);owf=lambda n:np.array(Image.open(G+n+'/overworld.png')).astype(int)
FL=('...1...','..171..','..17a1.','.17aa1.','17aaa91','1aaa991','.19981.','..111..');SF=('.1.','171','1a1','1a1','.1.')
def stamp(c,X,Y,T,f=1):
    for j,r in enumerate(T):
        for i,v in enumerate(r[::f]):
            if v!='.' and 0<=Y+j<64 and 0<=X+i<64:c.z[Y+j,X+i]=int(v,16)
def star(c,X,Y,r=4.3,ln=3):
    o=np.zeros((64,64),int)
    for a in range(8):
        q=a*math.pi/4;l=r+(ln if a%2==0 else ln-1)
        for t in np.arange(0,l,.4):
            x,y=round(X+t*math.cos(q)),round(Y+t*math.sin(q))
            if 0<=x<64 and 0<=y<64:o[y,x]=9
    c.lay(o,1);c.orb(X,Y,r,(9,10,7),0)
def moon(c,x,y,R,dx,dy,r2,flip=1,w=(16.2/18.3,17.3/18.3)):
    d1=np.hypot(xx-x,yy-y);d2=np.hypot(xx-x-dx,yy-y-dy);o=np.zeros((64,64),int);k=(d1<R)&(d2>r2);o[k]=9;o[k&(d1>R*w[0])]=10;o[k&(d1>R*w[1])&((xx-x)+(yy-y)<R*.1)]=7;o[k&(d2<r2+max(.8,R*.06))]=8;c.lay(o,1,True)
def galaxy(c,sgn,s=1,cx0=32,cy0=0,back=False):         # Galarel's wing, any size
    S=lambda *p:[(cx0+sgn*x*s,cy0+y*s) for x,y in p];bz=lambda a,b,e,d:[tuple(a[k]*(1-t)**3+3*b[k]*t*(1-t)**2+3*e[k]*t*t*(1-t)+d[k]*t**3 for k in(0,1)) for t in np.linspace(0,1,24)]
    m=c.mask(bz(*S((8,39),(8,27),(18,22),(29,13)))+bz(*S((29,13),(34,29),(27,42),(8,39))));o=np.zeros((64,64),int);cx,cy=cx0+sgn*20*s,cy0+30*s
    dx,dy=(xx-cx)*sgn/s,(yy-cy)/s;u=dx*.72-dy*.69;v=dx*.69+dy*.72;r=np.hypot(u/1.5,v);th=np.arctan2(v,u/1.5);sp=np.cos(2*th-r*1.15);o[m]=6
    if s>.7:o[m&(sp>.1)&(r<8.5)]=8
    o[m&(sp>(.6 if s>.7 else .1))&(r<8)]=9;o[m&(r<2.7)]=10;o[m&(r<1.4)]=7;e=m&~nd.binary_erosion(m,N4);o[e]=12;o[e&(yy<cy0+27*s)]=13;o[e&(yy>cy0+34*s)]=11;c.lay(o,1,back)
# ================= backs
a=bk('kindrake');c=C(a,{1:1,2:3,3:0,4:0,7:4,8:2,9:0,10:0,11:0,12:0,13:0,14:5});
keep=(yy<48)&(xx<25)&np.isin(a,(3,4,9,10,11,12,13));c.z[keep]=0
c.shard((45,26),(39,7),8);c.shard((37,24),(30,11),6)
c.crack([(38,47),(36,51),(39,54),(37,58),(40,62)],9,[(36,51),(37,58)])
c.z[40:48,27:48][c.z[40:48,27:48]==0]=2;c.crack([(28,46),(32,43),(37,41)],9);c.crack([(42,41),(46,44)],9)
for p,q,w in(((36,45),(8,20),9),((35,48),(5,33),7),((41,44),(60,16),8),((43,46),(63,33),7)):c.shard(p,q,w,(6,2,3),1,False,.36,9)
c.px(7,(17,29),(24,37),(14,37),(52,27),(55,37));star(c,15,42+4,4.3)
B['kindrake']=c.z
a=bk('murklume');c=C(a,{2:1,3:3,4:12,5:11,6:3,9:4,10:2,13:11});c.z[(a==6)&(yy>=55)]=10
moon(c,36,36.5,18.3,-4,3.5,17.6);stamp(c,20,46,FL);stamp(c,44,46,FL,-1)
for x,y,q in((15,42,('.11.','1431','1321','.11.')),(12,48,('.1.','141','131','.1.')),(11,54,('.1.','131','.1.'))):stamp(c,x,y,q)
c.px(7,(33,34),(37,37),(30,40));B['murklume']=c.z
MM={1:1,2:1,3:4,4:3,6:10,7:2,13:3,14:1}
a=bk('loomi');c=C(a,MM);c.z[((xx<27)&(yy>=44))|((xx>37)&(yy>=44))|(yy>=55)]=0;reline(c,(26,44,39,57));c.z[:25]=0;reline(c,(20,24,44,27))
cres(c,16,53,165,9,4,62);cres(c,48,53,15,9,4,62);cres(c,33,62,90,7,3.4,58);round_(c,32,33,12,9,(yy>=25)&(yy<43))
c.shard((32,23),(32,12),6);c.shard((24,24),(21,17),4);c.shard((40,24),(43,17),4);c.px(7,(27,30),(37,28),(30,36),(39,35),(33,49));c.crack([(32,28),(34,31),(32,34),(33,38)],9,[(34,31)]);B['loomi']=c.z
a=bk('synarel');c=C(a,MM);w_=(yy>=27)&(yy<=38)&((xx<23)|(xx>41));c.z[w_]=0;c.z[(yy>=41)&((xx<25)|(xx>39))]=0;c.z[(yy>=51)|((yy>=39)&(abs(xx-31)>5))]=0;c.z[:22][:,26:38]=0;reline(c,(24,38,40,53));reline(c,(20,20,44,24))
for sg in(-1,1):
    galaxy(c,sg)
    o=np.zeros((64,64),int);X,Y=32+sg*14,48;u=(xx-X)*.9*sg+(yy-Y)*-.35;v=(xx-X)*.35*sg+(yy-Y)*.9;r=np.hypot(u/4,v/5.6);o[r<1]=12;o[(r<1)&((xx-X)+(yy-Y)<-2)]=13;o[(r<1)&((xx-X)+(yy-Y)>4)]=11;o[r<.45]=9;c.lay(o,1)
cres(c,33,62,75,11,4.4,62);round_(c,32,30,10,8,(yy>=21)&(yy<38)&(xx>21)&(xx<43));c.shard((32,20),(32,6),7);c.shard((26,20),(23,12),4);c.shard((38,20),(41,12),4)
c.px(7,(28,27),(36,25),(31,45));c.crack([(32,24),(30,27),(33,30),(31,34)],9,[(30,27)]);B['synarel']=c.z
c=C(ld('fizli')[0]*0,{});P0=lambda a,cx,cy,r,ry=1:(round(cx+r*math.cos(math.radians(a))),round(cy+r*ry*math.sin(math.radians(a))))
for ang,x,y in((-90,32,25),(180,13,46),(0,50,46),(90,32,63)):arc(c,P0(ang,32,46,8),P0(ang+180,x,y,4),ang)
for ang,x,y in((-90,32,25),(180,13,46),(0,51,46),(90,32,62)):cres(c,x,y,ang,11,5,56,hot=7)
body(c,32,46,7);c.crack([(29,42),(32,45),(30,48),(33,51)],9,[(32,45)]);c.crack([(32,45),(36,44),(38,46)],9);c.crack([(36,50),(35,52)],8);B['fizli']=c.z
c=C(ld('fizli')[0]*0,{});A6=(-90,-30,30,90,150,210)
for t in A6:arc(c,P0(t,32,37,10,.93),P0(t,32,37,19,.93),t)
for t in A6:x,y=P0(t,32,37,25.5,.93);cres(c,x,y,t,17,6.4,42,twist=-4,hot=7)
body(c,32,37,10);c.crack([(28,30),(31,34),(28,38),(32,42),(31,45)],9,[(31,34),(32,42)]);c.crack([(31,34),(36,33),(39,36)],9,[(36,33)]);c.crack([(37,41),(35,44)],8);B['arcore']=c.z
# ================= on the map: frames down, down, up, up, side, side
def fr(n,k):q=np.zeros((64,64),int);q[16:48,16:48]=owf(n)[:,k*32:k*32+32];return q
def out(L):return np.hstack([q[16:48,16:48] for q in L])
D=16
L=[]
for k in range(6):
    a=fr('kindrake',k);s=k%2;h=a.copy();red=np.isin(a,(3,4,9,10,11,13));c=C(a,{1:1,2:3,3:0,4:0,5:9,6:7,7:4,8:2,9:0,10:0,11:0,13:0,14:5})
    y0=np.nonzero(a.any(1))[0][0]
    if k<4:
        c.z[(yy<y0+9)&red&(abs(xx-31.5)<4)]=3 ;c.z[(yy<y0+3)&red]=0
        if k<2:
            c.z[(yy>=y0+4)&(yy<y0+10)&(a==3)&(abs(xx-31.5)>2.5)]=9;c.z[(yy>y0+13)&red&(xx<38)]=9;c.z[(yy>y0+13)&(xx<38)&(a==9)]=10
        else:c.z[(yy>y0+12)&red]=3;c.crack([(31,y0+13),(32,y0+15),(31,y0+18)],9)
        c.shard((29,y0+3),(26,y0-6),4,at=.35);c.shard((34,y0+3),(37,y0-6),4,at=.35)
        bk_=k<2
        for sg in(-1,1):
            c.shard((31.5+sg*6,y0+14),(31.5+sg*14,y0+2-s),5,(6,2,3),1,bk_,.4,9);c.shard((31.5+sg*6,y0+16),(31.5+sg*15,y0+11-s),4,(6,2,3),1,bk_,.4,9)
        if k>1:star(c,32,y0+15,2,1)
        else:star(c,43,y0+19,1.6,1)
    else:
        ey=(a==3)&(yy>y0+3)&(yy<y0+10)&(xx<27);c.z[red&(yy<y0+5)]=0;c.z[red&(xx>36)]=0;c.z[red&(yy>y0+8)&(xx<37)]=9
        c.z[(yy>=y0+6)&(yy<=y0+8)&(xx<27)&(a==3)]=9
        c.shard((23,y0+6),(20,y0-3),4,at=.35);c.shard((27,y0+4),(26,y0-4),4,at=.35)
        c.shard((30,y0+12),(34,y0-3-s),5,(6,2,3),1,True,.4,9);c.shard((32,y0+13),(42,y0+1-s),5,(6,2,3),1,True,.4,9);star(c,39,y0+12,2,1)
    L.append(c.z)
O['kindrake']=out(L)
L=[]
for k in range(6):
    a=fr('murklume',k);s=k%2;c=C(a,{1:6,2:1,3:3,4:12,5:11,6:10,7:9,13:2,14:4});y0=np.nonzero(a.any(1))[0][0];hand=(a==6)&(yy>y0+11)&(yy<y0+18);c.z[hand]=3
    if k<4:
        f=1 if k<2 else -1;moon(c,31.5-f*1,y0+9,10.6,f*2.2,2.2,9.9);stamp(c,20,y0+13-s,SF);stamp(c,41,y0+13-s,SF)
        if k<2:c.z[(a==6)&(yy<y0+12)]=10
    else:moon(c,33,y0+8,10.6,-2.4,2.2,10);stamp(c,22,y0+15-s,SF);stamp(c,35,y0+15-s,SF);c.z[(a==6)&(yy<y0+11)]=10
    L.append(c.z)
O['murklume']=out(L)
MO={1:1,2:1,3:4,4:3,5:9,6:10,7:2,8:10,9:9,12:10,13:3,14:1}
def doll(c,k,y0,big):                                # the pair's little body, drawn for this size
    cx=31.5 if k<4 else 30;hy=y0+9;ell=lambda x,y,rx,ry:((xx-x)/rx)**2+((yy-y)/ry)**2<=1
    o=np.zeros((64,64),int);m=ell(cx,y0+18,3.6,4.6);o[m]=4;o[m&(xx-cx+(yy-y0-18)*.6>2)]=3;c.lay(o)
    if k<4 or big:
        c.crack([(32 if k<4 else 29,y0+16),(31 if k<4 else 30,y0+19)],9)
    o=np.zeros((64,64),int)
    for sg in((-1,1) if k<4 else (1,)):
        e=c.mask([(cx+sg*4,hy-1),(cx+sg*10,hy-4),(cx+sg*8,hy+2),(cx+sg*4,hy+3)]);o[e]=3 if sg>0 else 4
    h=ell(cx,hy,6.6,5);o[h]=4;d=(xx-cx)*.45+(yy-hy)*.8;o[h&(d<-2.6)]=5;o[h&(d>2.9)]=3;c.lay(o)
    if k<2:
        c.z[y0+5:y0+8,30:34]=[[0+8,9,9,8],[9,7,10,9],[8,9,9,8]]
        c.z[hy:hy+3,26:29]=[[6,6,6],[6,9,7],[6,9,10]];c.z[hy:hy+3,35:38]=[[6,6,6],[7,9,6],[10,9,6]]
    elif k<4:c.crack([(32,y0+5),(31,y0+7),(33,y0+9),(32,y0+12)],9,[(31,y0+7)])
    else:c.z[hy:hy+3,25:28]=[[6,6,6],[9,7,6],[9,10,6]];c.z[y0+5:y0+8,25:28]=[[8,9,8],[9,7,9],[8,9,8]]
    c.px(7,(int(cx)-3,hy-3)) if k<4 else None
    g=y0-1
    for x,h in((26,4),(32,6),(38,4)) if k<4 else((25,4),(31,6),(36,4)):c.shard((x,g+3+(h<5)),(x,g+3-h+(h<5)),3)
L=[]
for k in range(6):
    s=k%2;y0=25-s;c=C(ld('fizli')[0]*0,{});doll(c,k,y0,0)
    if k<4:cres(c,22,y0+17,165,6,2.8,60);cres(c,41,y0+17,15,6,2.8,60)
    else:cres(c,38,y0+17,15,6,2.8,60);cres(c,23,y0+18,165,5,2.4,55)
    L.append(c.z)
O['loomi']=out(L)
L=[]
for k in range(6):
    s=k%2;y0=23-s;c=C(ld('fizli')[0]*0,{});doll(c,k,y0,1)
    if k<4:
        for sg in(-1,1):galaxy(c,sg,.47,31.5+sg*1.6,y0-5-s*.6);c.shard((31.5+sg*7.5,y0+15),(31.5+sg*9,y0+21),4,(9,12,13))
    else:galaxy(c,1,.5,31,y0-6-s*.6);c.shard((36,y0+15),(38,y0+21),4,(9,12,13))
    cres(c,32,min(47,y0+25),80,6,2.4,62);L.append(c.z)
O['synarel']=out(L)
def small(r,R0,n,th,Rc,span,k,tw=0,ry=1):
    s=k%2;cx,cy=32,32-s;c=C(ld('fizli')[0]*0,{});A=[-90+i*360/n for i in range(n)]
    if k>=4:A=[t for t in A if abs(math.cos(math.radians(t)))<.95]
    e=.72 if k>=4 else 1
    for t in A:
        o=np.zeros((64,64),int)
        for q in range(r-1,int(R0)-1):
            x,y=round(cx+q*e*math.cos(math.radians(t))),round(cy+q*ry*math.sin(math.radians(t)));o[y,x]=9 if q%2 else 10
        c.lay(o,0)
    for t in A:cres(c,cx+R0*e*math.cos(math.radians(t)),cy+R0*ry*math.sin(math.radians(t)),t,Rc,th,span,twist=tw)
    body(c,cx,cy,r)
    if k<2:
        for x in(-3,2) if r<6 else(-4,2):c.z[cy-1:cy+2,cx+x:cx+x+(2 if r<6 else 3)]=np.array([[6,6,6],[9,7,6],[9,10,6]])[:,:2 if r<6 else 3]
    elif k<4:c.crack([(cx-1,cy-r+1),(cx+1,cy),(cx-1,cy+r-2)],9,[(cx+1,cy)]);c.crack([(cx+1,cy),(cx+3,cy-1)],9)
    else:c.z[cy-1:cy+2,cx-r+1:cx-r+3]=[[6,6],[9,7],[9,10]];c.crack([(cx,cy-r+2),(cx+2,cy),(cx+1,cy+2)],9)
    return c.z
O['fizli']=out([small(4,12,4,3.4,7,55,k) for k in range(6)])
O['arcore']=out([small(5,13.6,6,3.6,9,40,k,2 if k<2 or k>3 else -2,.95) for k in range(6)])
for n in N2:
    for z in(B[n],O[n]):
        assert z.max()<16
if __name__=='__main__':
    pickle.dump((R,B,O),open('/home/claude/w/cform2/fb.pkl','wb'));show([(B[n],R[n][1]) for n in N2],'/tmp/fr/bk.png',9);Z=5;W=Image.new('RGB',(192*Z,6*33*Z),(160,203,140))
    for k,n in enumerate(N2):q=np.full(O[n].shape+(3,),(160,203,140),np.uint8);q[O[n]>0]=R[n][1][O[n][O[n]>0]-1];W.paste(Image.fromarray(q).resize((192*Z,32*Z),0),(0,k*33*Z))
    W.save('/tmp/fr/owb.png')
