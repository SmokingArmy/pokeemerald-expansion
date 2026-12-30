"""Thalassa from above: the landing deck on the endless sea, 34 x 28"""
from art import *
import pickle,os
from mapr import Map
W,H=34,28;PX,PY=W*16,H*16
full_=np.array(Map('LAYOUT_VERDANT_EXPANSE').render().convert('RGB'));empt=np.array(Map('LAYOUT_VERDANT_EXPANSE_EMPTY').render().convert('RGB'))
R_=(224,128,432,336)                                      # the deck in that picture: cells 14..26, 8..20
f_=full_[R_[1]:R_[3],R_[0]:R_[2]].astype(int);e_=empt[R_[1]:R_[3],R_[0]:R_[2]].astype(int)
def solid(a):
    r,g,b=a[...,0],a[...,1],a[...,2];gr=(g>r+18)&(g>b+18);sand=(r>g)&(g>b+20)&(r>190)&(b<170)
    m=~(gr|sand);yy,xx=np.mgrid[:208,:208];m&=(np.abs(xx-103.5)<97);l,n=nd.label(m);s=np.bincount(l.ravel());s[0]=0;m=l==s.argmax();return nd.binary_fill_holes(nd.binary_closing(m,iterations=2)|m)
me=solid(e_);ship=(np.abs(f_-e_).sum(-1)>0);l,n=nd.label(ship,np.ones((3,3)));s=np.bincount(l.ravel());s[0]=0;ship=s[l]>12;ship=nd.binary_fill_holes(ship)
def water(f):
    y,x=np.mgrid[:32,:32]*2*np.pi/32;p=f/8*2*np.pi;v=np.sin(x+1.1*np.sin(y+p))+np.sin(y*2+1.1*np.sin(x-p)+.7)+.7*np.sin(x*2-y+1.3*np.sin(y+p)+2);k=np.digitize(np.abs(v),[.06,.2,1.6]);return np.array([C(c) for c in('b0e8f8','60b0e0','3080c8','2870b8')])[k].astype(np.uint8)
WA=[water(f) for f in range(8)]
def build(withship):
    k=Kit('WillowmereFields','WillowmereVillage',());k.map(W,H,[0,0,0,0]);P_P,P_S,P_W,P_L=0,1,2,3
    k.pal[P_W]=np.zeros((16,3));k.pal[P_W][1:5]=[C(c) for c in('2870b8','3080c8','48a0d8','b0e8f8')];k.pal[P_W][5:9]=[C(c) for c in('183870','d8f8f8','78c8e8','2058a0')];k.used={P_W:8}
    RU=k.reserve(16);FR=[[k.enc(q[r*8:r*8+8,c*8:c*8+8],np.ones((8,8),bool),P_W) for r in range(4) for c in range(4)] for q in WA]
    for n_ in range(16):k.T[RU+n_]=FR[0][n_]
    for y in range(H*2):
        for x in range(W*2):k.L[0,y,x]=(RU+y%4*4+x%4)|P_W<<12
    OX,OY=10,6
    # shade and foam under the deck
    M=np.zeros((PY,PX),bool);M[OY*16:OY*16+208,OX*16:OX*16+208]=me
    st=Image.new('L',(PX,PY));d=ImageDraw.Draw(st);d.rectangle((23*16,15*16+2,27*16,17*16+4),fill=1);br=np.array(st)>0
    lm=np.zeros((PY,PX),bool);
    G=np.zeros((PY,PX,3),np.uint8);A_=np.zeros((PY,PX),bool);G[OY*16:OY*16+208,OX*16:OX*16+208][me]=e_[me];A_|=M
    def pier(x0,y0,x1,y1):
        a=np.zeros((y1-y0,x1-x0,3),np.uint8);a[:]=C('5c5890');a[:2]=K;a[2:4]=C('9098d0');a[-3:]=K;a[-7:-3]=C('404070');a[4:6]=C('38c8e0')
        for x in range(0,x1-x0,16):a[6:-7,x]=C('484878');a[6:-7,x+1:x+2]=C('7070a8')
        A_[y0:y1,x0:x1]=1;G[y0:y1,x0:x1]=a
    pier(22*16,14*16,27*16,16*16+8)
    ii=Image.new('RGBA',(96,72),(0,0,0,0));d=ImageDraw.Draw(ii);d.ellipse((0,0,95,71),fill=K);d.ellipse((1,0,94,66),fill=C('404070'));d.ellipse((1,0,94,60),fill=C('5c5890'));d.ellipse((6,4,89,56),fill=C('6c68a0'));d.arc((6,4,89,56),0,360,fill=C('38c8e0'));d.arc((7,4,88,56),0,360,fill=C('38c8e0'));a,m=rgba(ii);x0,y0=26*16,13*16+4;G[y0:y0+72,x0:x0+96][m]=a[m];A_[y0:y0+72,x0:x0+96]|=m
    sh=(np.roll(A_,7,0)|np.roll(A_,4,0))&~A_;fo=nd.binary_dilation(A_|sh,iterations=2)&~A_&~sh;fo2=nd.binary_dilation(A_|sh,iterations=1)&~A_&~sh
    wv=np.zeros((PY,PX),np.uint8);wv[sh]=8;wv[fo]=7;wv[fo2]=6
    k.colors(P_P,[(G,A_)]);z=k.enc(G,A_,P_P)
    for y in range(H*2):
        for x in range(W*2):
            q=wv[y*8:y*8+8,x*8:x*8+8]
            if q.any():k.put(1,y,x,k.tile(q,P_W))
    k.tolc=10
    for y in range(H*2):
        for x in range(W*2):
            q=z[y*8:y*8+8,x*8:x*8+8]
            if q.any():
                e=k.tile(q,P_P);
                if q.all():k.L[0,y,x]=e;k.L[1,y,x]=0
                elif k.L[1,y,x]:k.L[2,y,x]=e;k.low=getattr(k,'low',set())|{(x//2,y//2)}
                else:k.L[1,y,x]=e
    k.tolc=0;k.col[:]=1
    fl=nd.binary_erosion(A_,iterations=5).reshape(H,16,W,16).mean((1,3))>.8;k.col[fl]=0
    vb=np.fromfile(R+'data/layouts/VerdantExpanse/map.bin','<u2').reshape(-1,42);ve=np.fromfile(R+'data/layouts/VerdantExpanse_Empty/map.bin','<u2').reshape(-1,42);C1,C0=[(q[8:21,14:27]>>10&3)>0 for q in(vb,ve)]
    dk_=me.reshape(13,16,13,16).mean((1,3))>.75;C1,C0=C1|~dk_,C0|~dk_
    k.col[OY:OY+13,OX:OX+13]=C0;k.col[14:16,21:28]=0
    L=mirr(rgba(lift().crop((20,0,60,69))));k.colors(P_L,[L]);X,Y=29*16-20,15*16-48;k.draw(1,X,Y,L,P_L,over=20,solid=30,name='lift')
    for y in range(12,16):
        for x in(27,28,29,30):k.col[y,x]=1
    for y,x in((15,28),(15,29),(15,26),(16,26),(16,27),(16,28),(16,29)):k.col[y,x]=0
    for x in(28,29):k.att[15,x]=EN['MB_NON_ANIMATED_DOOR']
    k.finish();d0=k.d.copy();a=f_.astype(np.uint8);k.colors(P_S,[(a,ship)]);k.draw(1,OX*16,OY*16,(a,ship),P_S,over=0,solid=None,name='ship');k.col[OY:OY+13,OX:OX+13]=C1;k.col[14:16,21:23]=0;k.finish();return k,d0,RU,FR
def mirr(v):
    a,m=v;w=m.shape[1];a=a.copy();m=m.copy();a[:,w//2:]=a[:,:w//2][:,::-1];m[:,w//2:]=m[:,:w//2][:,::-1];return a,m
if __name__=='__main__':
    print(full_.shape)
    k,d0,RU,FR=build(1);a=k.show('/tmp/fr/s1.png',walk=1);d1=k.d;k.d=d0;b=k.show('/tmp/fr/s2.png');k.d=d1
    for m in('enc','tile'):k.__dict__.pop(m,None)
    pickle.dump(dict(k=k,d0=d0,RU=RU,FR=FR,pad=np.array(b)),open('sea.pkl','wb'))
    W_=Image.new('RGB',(PX*2+8,PY));W_.paste(a,(0,0));W_.paste(b,(PX+8,0));W_.resize((W_.width*3//2,W_.height*3//2),0).save('/tmp/fr/z.png')
