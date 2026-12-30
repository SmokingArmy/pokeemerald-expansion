"""Front pictures: Brendan's clean standing body in our hoodie, new heads"""
from girl import *
import girl as girl_
from scipy import ndimage as nd
BR=ld('brendan_rs.png')[:64];WF=ld('wally.png')[:64];LA=ld('lass_frlg.png')[:64]
def fbody():
    a=BR.copy();a[:25]=0;x=np.arange(64)[None]-14;y=np.arange(64)[:,None]
    o=mp(a,{1:14,2:13,3:13,4:12,5:8,6:7,7:7,8:6,9:15,10:8,11:7,12:11,13:10,14:15,15:1})
    r=lambda x0,x1,y0,y1:(x>=x0)&(x<=x1)&(y>=y0)&(y<=y1)
    # chest: one plain hoodie, stripes only on the sleeves
    chest=r(11,18,26,38)|r(9,10,31,38)
    m=chest&np.isin(o,(10,11,8));o[m]=7
    m=r(12,16,27,33)&(o==7);o[m]=7;o[r(13,14,28,33)&(o==7)]=8
    # kangaroo pocket and white hem like the design
    for yy,x0,x1 in((37,12,18),):o[yy,14+x0:14+x1+1]=15
    # white cords
    for X in(13,17):o[27:31,14+X]=15
    # collar of the hood
    for yy,xs in((25,range(12,20)),(26,range(11,21))):
        for X in xs:o[yy,14+X]=8 if yy==25 else 6
    # the lower hand has no glove
    g=r(0,5,38,44);o[g&np.isin(a,(10,))]=14;o[g&np.isin(a,(11,9))]=13;o[r(0,2,39,39)&(o==15)]=14
    # ankles in accent colour, white soles
    an=r(6,12,53,55)|r(18,23,54,55);o[an&np.isin(a,(10,11,4))]=11;o[an&(a==4)]=10
    sh=r(4,28,56,61);o[sh&np.isin(a,(12,))]=15;o[sh&np.isin(a,(13,))]=11
    # pocket flashes on the legs
    for (X,Y) in((10,43),(10,44),(9,45),(21,42),(22,43),(22,44)):o[Y,14+X]=15
    b=r(26,33,29,33);o[b&(a==12)]=5;o[b&(a==13)]=5;o[b&(a==14)]=15
    jk=(y>=25)&(y<56)&(x<26)&~r(0,5,38,45);o[jk&(a==4)]=6;o[r(6,30,51,61)&(a==4)]=1
    o[r(4,28,59,61)&(o==11)]=15;o[60,14+8:14+11]=15
    q=r(23,35,27,33)&np.isin(o,(5,10,11));o[q]=6
    # the ball, round and readable, on an open hand
    o[26:34,14+25:]=0;cx,cy=45,28.5
    for X,Y,c in[(X,33,14) for X in range(42,48)]+[(X,34,13) for X in range(42,48)]+[(X,35,1) for X in range(42,48)]+[(41,32,13),(41,33,13),(48,32,14),(49,31,14),(49,32,13),(48,33,13),(40,33,1),(41,34,1),(48,34,1),(50,31,1),(50,32,1),(49,33,1),(49,30,1),(40,32,1),(41,31,1)]:o[Y,X]=c
    for X in range(42,49):
        if o[32,X]==0:o[32,X]=14
    for X in range(41,50):
        for Y in range(25,34):
            d=((X-45)**2+(Y-29)**2)**.5
            if d<3.4:o[Y,X]=1 if d>2.5 or Y==29 else 5 if Y<29 else 15
    o[29,45]=15;o[27,44]=15
    for X in(41,49):o[31,X]=13 if o[31,X]==0 else o[31,X]
    for X,Y in((38,31),(39,31),(39,32),(38,32),(38,33),(39,33)):o[Y,X]=7
    o[30,37:40]=np.where(o[30,37:40]==0,1,o[30,37:40]);o[34,38:41]=np.where(o[34,38:41]==0,1,o[34,38:41])
    for X,Y in((33,54),(34,54),(35,54),(36,54),(33,55),(34,55),(35,55),(36,55)):o[Y,X]=10 if X>33 else 9
    f_=o[57:62];f_[f_==12]=1
    return o
def rim(o,m):
    """black silhouette for the new head"""
    e=m&((np.roll(o,1,0)==0)|(np.roll(o,-1,0)==0)|(np.roll(o,1,1)==0)|(np.roll(o,-1,1)==0));return e
def spike(o,p,c,t,w,col=(4,3)):
    girl_.TP=1.25;g,lit,u=lockshape(p,c,t,w,o.shape,lambda q:q);girl_.TP=2.6;n=o.copy()
    for d_,e_ in((1,0),(-1,0),(0,1),(0,-1)):
        k=np.roll(np.roll(g,d_,0),e_,1)&~g;n[k&(o==0)]=1;n[k&np.isin(o,(3,4))]=2
    n[g]=np.where(lit,col[0],col[1])[g];return n
def boyf():
    o=fbody();z=WF.copy();z[26:]=0;z[22:,:19+8]=0;z[25:,:19+12]=0;h=mp(z,WAL);h[z==14]=15;h[z==5]=0;h[z==6]=0;h[z==9]=0
    H=np.zeros_like(h);H[:,:-3]=h[:,3:];hd=np.zeros_like(o)
    hr=np.isin(H,(2,3,4))
    for a_ in(((38,15),((43,12),(45,8)),(44,5),8),((38,18),((44,17),(47,15)),(50,11),7),((27,19),((21,19),(17,17)),(13,17),7),((27,17),((21,15),(17,12)),(13,11),8),((28,14),((23,10),(20,7)),(17,4),9),((35,13),((37,8),(36,4)),(34,1),9),((30,13),((29,7),(27,4)),(24,0),9)):
        f=lambda q:(30.5+(q[0]-30.5)*.8,15+(q[1]-15)*(.84 if q[1]<15 else 1));hd=spike(hd,f(a_[0]),tuple(f(q) for q in a_[1]),f(a_[2]),a_[3]-.6)
    m=H>0;hd[m]=H[m]
    for X,Y in((24,14),(25,13),(26,13),(25,14),(24,15),(23,15),(23,16),(27,12),(26,12),(31,14),(32,13),(33,12),(32,12),(31,13),(30,14),(30,15),(16,17),(17,17),(18,17),(18,18),(19,18),(17,18),(16,12),(17,12),(18,12),(17,13),(18,13),(17,11)):
        if hd[Y,X] in(2,3,4):hd[Y,X]=11
    hd[rim(hd,np.isin(hd,(2,3)))]=1
    m=hd>0;o[m]=hd[m]
    o[20,24+7:35]=np.where(np.isin(o[20,31:35],(1,15,10,2,12)),14,o[20,31:35]);o[19,31:35]=np.where(np.isin(o[19,31:35],(1,15)),14,o[19,31:35])
    for X in(25,26,27,28,31,32,33,34):o[20,X]=2
    for Y in(21,22,23):
        for X in(26,27,32,33):o[Y,X]=14
    for Y,ir in((21,1),(22,10)):o[Y,26]=15;o[Y,27]=ir;o[Y,32]=ir;o[Y,33]=15
    for Y in(24,25,26):
        for X in range(27,33):
            if o[Y,X] in(0,8,6):o[Y,X]=13 if Y<26 else 12
    for X,Y,c in((25,25,8),(26,25,8),(33,25,8),(34,25,8),(24,26,8),(25,26,7),(26,26,7),(33,26,7),(34,26,7),(35,26,8),(27,27,6),(32,27,6),(28,27,12),(31,27,12)):
        o[Y,X]=c
    return o
def girlf():
    o=fbody()[:,::-1].copy();z=LA.copy();z[25:]=0;z[21:,18+20:]=np.where(np.isin(z[21:,18+20:],(9,10,11,15)),0,z[21:,18+20:]);z[22:,18+23:]=0;q_=z[:17,:18+15];q_[np.isin(q_,(1,2,3))]=11;z[17:,:18+9]=0
    h=mp(z,{1:14,2:13,3:13,4:12,5:12,6:9,7:10,8:11,9:2,10:3,11:4,14:15,15:1})
    H=np.zeros_like(h);H[1:,:-3]=h[:-1,3:];hd=np.zeros_like(o)
    for *a_,pk in(((26,12),((18,0),(9,5)),(8,12),8,2),((25,13),((13,5),(9,15)),(6,22),8,2),((25,14),((17,14),(17,25)),(7,25),8,.6),((25,15),((21,17),(23,25)),(14,28),7,.55)):
        g,lit,u=lockshape(*a_,o.shape,lambda q:q);n=hd.copy()
        for d_,e_ in((1,0),(-1,0),(0,1),(0,-1)):
            k=np.roll(np.roll(g,d_,0),e_,1)&~g;n[k&(hd==0)]=1;n[k&np.isin(hd,(3,4))]=2;n[k&np.isin(hd,(10,11))]=9
        n[g]=np.where(u>pk,np.where(lit,11,10),np.where(lit,4,3))[g];hd=n
    m=H>0;hd[m]=H[m]
    top=hd[:17];top[np.isin(top,(12,13,14))]=3
    girl_.TP=1.5
    fl=nd.binary_fill_holes(hd>0)&(hd==0);fl[:,:27]=0;hd[fl]=13;hd=spike(hd,(35,14),((39,16),(39,21)),(37,26),4)
    q=lambda x:18-3+x
    for X in(15,16,17,18,19,20,21,22,23):hd[18,q(X)]=10
    for Y in(19,20):
        for X,c in((15,10),(16,1),(17,15),(18,10),(20,10),(21,1),(22,15),(23,10)):hd[Y,q(X)]=c
    for X in(15,16,17,18,20,21,22,23):hd[21,q(X)]=9
    for X,Y in((17,11),(16,12),(15,13),(15,14),(14,15),(14,16),(16,11),(15,12),(14,14)):hd[Y+1,q(X)]=11
    hd[rim(hd,np.isin(hd,(2,3)))]=1
    for Y in(24,25,26):
        for X in range(32,37):
            if hd[Y,X] in(0,2,9):hd[Y,X]=13 if Y<25 else 12
    for Y,x0,row in((22,29,(13,14,14,14,14,14,14,13,1)),(23,29,(1,13,14,14,12,12,14,13,1)),(24,30,(1,13,14,14,14,13,1))):
        for i,c in enumerate(row):hd[Y,x0+i]=c
    # hair behind the hand and the shoulder, face in front
    face=(np.arange(64)[None]>=24)&(np.arange(64)[:,None]<27);m=(hd>0)&((o==0)|face);o[m]=hd[m]
    return o
