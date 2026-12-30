import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean','/home/claude/w/bg']
import numpy as np,os
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from scipy.cluster.vq import kmeans2
G='/home/claude/repo/graphics/battle_environment/';W,H=512,112
C=lambda h:tuple(int(h[i:i+2],16) for i in(0,2,4));g5=lambda a:(np.asarray(a).astype(int)//8*8).astype(np.uint8)
def save(im,name,NP=3,extra={},seed=4):
    a=g5(im);T=a.reshape(H//8,8,W//8,8,3).swapaxes(1,2).reshape(-1,64,3).astype(float);n=len(T)
    f=np.concatenate([T.mean(1),T.std(1)],1);_,l=kmeans2(f,NP,minit='++',seed=seed,iter=40)
    for it in range(12):
        P=[]
        for k in range(NP):
            u,c=np.unique(T[l==k].reshape(-1,3),axis=0,return_counts=True) if (l==k).any() else (T[0],np.ones(64))
            if len(u)>15:
                q,m=kmeans2(np.repeat(u,np.minimum(c,40).astype(int),0),15,minit='++',seed=it,iter=25);u=q
            P.append(np.r_[g5(u.clip(0,255)),np.zeros((15-len(u),3),np.uint8)].astype(float))
        E=np.stack([((T[:,:,None]-P[k][None,None])**2).sum(-1).min(-1).sum(-1) for k in range(NP)],1);l=E.argmin(1)
    print(name,'mean err',np.sqrt(E.min(1).sum()/(n*64)).round(2))
    U={bytes(64):0};TT=[np.zeros((8,8),np.uint8)];M=np.zeros((2,32,32),np.uint16)
    M[:]=2<<12
    for i in range(n):
        q=(((T[i][:,None]-P[l[i]][None])**2).sum(-1).argmin(-1)+1).astype(np.uint8).reshape(8,8);y,x=divmod(i,W//8)
        for f_,v in((0,q),(1024,q[:,::-1]),(2048,q[::-1]),(3072,q[::-1,::-1])):
            if v.tobytes() in U:e=U[v.tobytes()]|f_;break
        else:e=len(TT);U[q.tobytes()]=e;TT.append(q)
        M[x//32,y,x%32]=e|((l[i]+2)<<12)
    print('tiles',len(TT));assert len(TT)<=512
    TT+=[np.zeros((8,8),np.uint8)]*(-len(TT)%16);d=G+name+'/';os.makedirs(d,exist_ok=True);Z=np.array(TT).reshape(len(TT)//16,16,8,8).swapaxes(1,2).reshape(-1,128);i=Image.fromarray(Z,'P');i.putpalette(sum([list(map(int,c)) for c in np.r_[np.zeros((1,3)),P[0]]],[]));i.save(d+'tiles.png',bits=4);M.tofile(d+'map.bin')
    def pal(fn,tr=lambda p:p):open(d+fn,'w',newline='').write('JASC-PAL\r\n0100\r\n48\r\n'+''.join('%d %d %d\r\n'%tuple(int(v) for v in c) for p in P for c in g5(np.clip(tr(np.r_[np.zeros((1,3)),p]),0,255))))
    pal('palette.pal')
    for k,t in extra.items():pal(k,t)
    for q in('anim_tiles.png','anim_map.bin'):open(d+q,'wb').write(open(G+'space_orbit/'+q,'rb').read())
def ell(d,cx,cy,rx,ry,f,o=None):d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=f,outline=o)
def meadow():
    import paint as pt
    r=np.random.default_rng(6);lawn=pt.pic(0);a=np.tile(lawn,(7,32,1)).astype(np.uint8)
    p=pt.Paint(8,8);p.tree((3,3));p.bake(np.ones((8,8),bool));im=np.array(pt.picture(p.d));bx=im[32:80,40:88];df=np.abs(bx.astype(int)-np.tile(lawn,(4,4,1))[:48,8:56]).sum(2)>24;lb,_=nd.label(nd.binary_closing(df,iterations=1));k=np.bincount(lb.ravel())[1:].argmax()+1;tm=nd.binary_fill_holes(lb==k)
    # sky with soft clouds, far hills
    sky=[C('78b8f0'),C('90c8f8'),C('a8d8f8'),C('c8e8f8')]
    for y in range(44):
        for x in range(W):a[y,x]=sky[min(3,int(y/11+((x+y)%2)*.35))]
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for cx,cy,s in((36,12,1.),(150,20,.7),(232,9,.9),(330,16,1.1),(420,8,.8),(488,22,.7)):
        for dx,dy,q in((-14,2,7),(-4,-2,9),(8,0,8),(17,3,5)):ell(d,cx+dx*s,cy+dy*s,q*s,q*s*.7,C('f0f8f8'))
        d.rectangle((cx-20*s,cy+4*s,cx+21*s,cy+7*s),fill=C('d8f0f8'))
    x=np.arange(W);h1=34+4*np.sin(x/W*2*np.pi*3)+3*np.sin(x/W*2*np.pi*7+1);b=np.array(I)
    for i in x:b[int(h1[i]):60,i]=C('70b890');b[int(h1[i]),i]=C('90d0a0')
    b[52:]=np.tile(lawn,(7,32,1))[52:]
    def tree(x,y):
        for X in(x,x-W,x+W):
            for yy,xx in np.argwhere(tm):
                Y_,X_=y+yy,X+xx
                if 0<=Y_<H and 0<=X_<W:b[Y_,X_]=bx[yy,xx]
    for x0,y in [(i*32-8+(j*16),4+j*11) for j in(0,1) for i in range(17)]:tree(x0%W,y-2+(((x0*7)%5)-2 if y>8 else ((x0*3)%4)-1))
    b[59:62]=(b[59:62]*.86).astype(np.uint8) if 0 else b[59:62]
    # tufts and flowers
    I=Image.fromarray(b);d=ImageDraw.Draw(I);dk=tuple(int(v) for v in np.array(lawn).reshape(-1,3).min(0));
    for _ in range(46):
        x,y=int(r.integers(W)),int(r.integers(68,108));c=[C('50a060'),C('60b068')][r.integers(2)];d.line((x,y,x,y-3),fill=c);d.line((x-2,y,x-3,y-2),fill=c);d.line((x+2,y,x+3,y-2),fill=c)
    for _ in range(18):
        x,y=int(r.integers(W)),int(r.integers(70,106));c=[C('f8f8f8'),C('f08898'),C('f8d868')][r.integers(3)];d.point([(x-1,y),(x+1,y),(x,y-1),(x,y+1)],fill=c);d.point((x,y),fill=C('f0b040'))
    for cx,cy,rx,ry in((176,67,62,14),(62,115,66,16)):
        for y in range(cy-ry-3,cy+ry+4):
            for x in range(cx-rx-4,cx+rx+5):
                if not(0<=y<H and 0<=x<W):continue
                q=np.hypot((x-cx)/rx,(y-cy)/ry)+.018*np.sin(x*1.3)+.014*np.sin(x*.47+y)
                if q<1:I.putpixel((x,y),C('e0c890') if q<.8 and (x*3+y*5)%19 else C('d0b478') if q<.93 else C('a88858') if y>cy else C('c0a068'))
                elif q<1.07 and y>=cy-2:I.putpixel((x,y),C('489058'))
    return np.array(I)
def verdant():                                          # Verdant Expanse: blue crowns between the green, glowing flowers, a ringed moon
    b=meadow().copy();V=np.array(Image.open('/home/claude/w/bg/ve_src.png'));lawn=V[384:400,336:352] if 0 else V[176:192,464:480]
    # sky: teal, with a moon and its ring
    I=Image.fromarray(b);far=(np.abs(b[:46].astype(int)-0)>=0);sk=np.zeros((112,W),bool)
    for c in('78b8f0','90c8f8','a8d8f8','c8e8f8','f0f8f8','d8f0f8'):sk|=(b==C(c)).all(2)
    t=np.array(b);
    for y in range(46):
        for x in range(W):
            if sk[y,x]:t[y,x]=[C('58b8c8'),C('78c8d0'),C('98d8d8'),C('c0e8e0')][min(3,int(y/9+((x+y)%2)*.35))]
    I=Image.fromarray(t);d=ImageDraw.Draw(I)
    for cx in(104,360):ell(d,cx,8,13,13,C('c0e8e0'));ell(d,cx-2,6,10,10,C('e8f8f0'));d.arc((cx-24,3,cx+24,15),10,170,fill=C('e8f8f0'));d.arc((cx-24,4,cx+24,16),15,165,fill=C('98d8d8'))
    u=np.array(I);t[sk]=u[sk];b=t
    def grab(x0,y0,x1,y1):
        q=V[y0:y1,x0:x1];g=np.stack([np.tile(V[ (y0//16)*0+176+(y%16),464:480],(8,1))[(x0%16):(x0%16)+x1-x0] for y in range(y0,y1)]);m=np.abs(q.astype(int)-g).sum(2)>30;m=nd.binary_fill_holes(nd.binary_closing(np.pad(m,2),iterations=1))[2:-2,2:-2];l,k=nd.label(m);z=np.bincount(l.ravel());z[0]=0;return q,l==z.argmax()
    def put(o,x,y):
        q,m=o
        for yy,xx in np.argwhere(m):
            if 0<=y+yy<H:b[y+yy,(x+xx)%W]=q[yy,xx]
    BT=grab(234,448,280,496);LY=grab(98,344,144,386);PK=grab(222,322,269,368)
    for x,y in((24,14),(92,15),(214,13),(282,15),(372,14),(466,15)):put(BT,x,y)
    for o,x,y in((LY,-6,30),(PK,238,28),(LY,250,64),(PK,330,34),(LY,420,34),(PK,470,60),(LY,130,72)):put(o,x,y)
    # fewer shades per plant, so the three palettes go further
    def few(o,n):
        q,m=o;k=Image.fromarray(q[m][None]).quantize(n);return k
    F=[];
    a=b.reshape(-1,3);u,inv,c=np.unique(a//12*12,axis=0,return_inverse=True,return_counts=True);cen,l=kmeans2(np.repeat(u.astype(float),np.minimum(c,250),0),30,minit='++',seed=2,iter=60)
    b=cen[((u[:,None].astype(float)-cen[None])**2).sum(2).argmin(1)][inv.ravel()].reshape(b.shape).clip(0,255).astype(np.uint8)
    return b
def lake():                                             # the same woods from out on the water
    r=np.random.default_rng(9);b=meadow()[:, :].copy();far=b[:58].copy();lawn=np.array(Image.fromarray(b[88:100,340:372].copy()).quantize(3).convert('RGB'))
    b[56:]=0;I=Image.fromarray(b);d=ImageDraw.Draw(I)
    x=np.arange(W);sh=56+np.round(1.4*np.sin(x/W*2*np.pi*9)+1.1*np.sin(x/W*2*np.pi*23+1)).astype(int)
    G1,G2,S1,S2=C('58a868'),C('387850'),C('d0b478'),C('a88858')
    for i in x:
        y=int(sh[i]);d.line((i,53 if 100<i<250 else 54,i,y),fill=G1);d.point((i,y+1),fill=G2);d.line((i,y+2,i,y+3),fill=S1);d.point((i,y+4),fill=S2)
        # water: pale at the shore, deeper towards us, with the wood's reflection under the bank
        for Y in range(y+5,H):
            t=(Y-60)/52;k=t*3.2+((i+Y)%2)*.45;c=[C('3878a8'),C('4890c8'),C('58a0d8'),C('68b0e8')][int(np.clip(k,0,3))]
            I.putpixel((i,Y),c)
    a=np.array(I)
    for i in x:                                          # broken reflection of the treetops
        h=9+int(3*np.sin(i/32*2*np.pi)+2*np.sin(i*.9))
        for Y in range(int(sh[i])+5,int(sh[i])+5+max(2,h)):
            if (Y%3!=2) or (i//5+Y)%4:a[Y,i]=C('306888') if Y<int(sh[i])+8 else C('3878a0')
    I=Image.fromarray(a);d=ImageDraw.Draw(I)
    for _ in range(95):
        y=int(66+44*r.random()**.8);w=int(3+(y-60)/6*r.uniform(.6,1.3));x0=int(r.integers(W));c=[C('a8e0f8'),C('88d0f8')][r.integers(2)]
        d.line((x0,y,x0+w,y),fill=c);d.line((x0+w//3,y-1,x0+2*w//3,y-1),fill=c) if w>7 else None;d.line((x0+2,y+1,x0+w-1,y+1),fill=C('3878a8')) if y>76 else None
    def isle(cx,cy,rx,ry):
        for y in range(cy-ry-6,min(H,cy+ry+9)):
            for x_ in range(cx-rx-8,cx+rx+9):
                X=x_%W;q=np.hypot((x_-cx)/rx,(y-cy)/ry)+.02*np.sin(x_*1.1)+.016*np.sin(x_*.41+y);q2=np.hypot((x_-cx)/rx,(y-cy-3)/ry)+.02*np.sin(x_*1.1)
                if q<.86:I.putpixel((X,y),tuple(int(v) for v in lawn[y%12,x_%32]) if q<.8 else C('58a868') if y<cy else C('387850'))
                elif q<1:I.putpixel((X,y),C('e0c890') if q<.94 else C('d0b478'))
                elif q2<1.0 and y>cy:I.putpixel((X,y),C('a88858'))
                elif q2<1.07 and y>cy-3:I.putpixel((X,y),C('d8f4fc') if (x_//3+y)%5 else C('88d0f8'))
                elif q2<1.14 and y>cy and (x_+y)%2:I.putpixel((X,y),C('3878a8'))
    isle(176,68,62,12);isle(62,113,66,15)
    for cx,cy,f in((20,76,1),(108,84,0),(268,70,1),(300,96,0),(392,80,1),(470,100,1),(236,104,0)):       # lily pads
        ell(d,cx,cy+1,6,2,C('306888'));ell(d,cx,cy,6,2,C('58a868'));d.line((cx-3,cy-1,cx+2,cy-1),fill=C('90d0a0'));d.line((cx,cy,cx+5,cy-1),fill=C('4890c8'))
        if f:d.point([(cx-2,cy-2),(cx,cy-2)],fill=C('f8b8d0'));d.point((cx-1,cy-3),fill=C('f8f8f8'));d.point((cx-1,cy-2),fill=C('f8d868'))
    return np.array(I)
def gym():
    I=Image.new('RGB',(W,H),C('485070'));d=ImageDraw.Draw(I);O=C('181830')
    # wall: steel panels, light strips, vents
    d.rectangle((0,0,W,50),fill=C('404868'))
    for x in range(0,W,32):
        d.rectangle((x+1,4,x+30,34),fill=C('505a80'));d.line((x+1,4,x+30,4),fill=C('7880a8'));d.line((x+1,4,x+1,34),fill=C('6870a0'));d.line((x+30,5,x+30,34),fill=C('303858'));d.line((x+2,34,x+30,34),fill=C('303858'))
        for a_,b_ in((4,7),(26,7),(4,31),(26,31)):d.point((x+a_,b_),fill=C('a8b0d0'))
    d.rectangle((0,0,W,3),fill=O)
    d.rectangle((0,36,W,43),fill=O);d.rectangle((0,38,W,41),fill=C('20a8d8'));d.rectangle((0,39,W,40),fill=C('78e8f8'))
    d.rectangle((0,44,W,49),fill=C('303858'))
    for x in range(0,W,16):d.polygon([(x,49),(x+6,49),(x+10,45),(x+4,45)],fill=C('e0b040'))
    d.rectangle((0,50,W,51),fill=O)
    for bx in(0,256):                                              # the big gear behind the leader and two screens
        cx,cy=bx+176,18
        for k in range(12):
            t=k*np.pi/6;x,y=cx+17*np.cos(t),cy+17*np.sin(t);d.ellipse((x-4,y-4,x+4,y+4),fill=O)
        d.ellipse((cx-17,cy-17,cx+17,cy+17),fill=O)
        for k in range(12):
            t=k*np.pi/6;x,y=cx+16*np.cos(t),cy+16*np.sin(t);d.ellipse((x-3,y-3,x+3,y+3),fill=C('8890b8'))
        d.ellipse((cx-15,cy-15,cx+15,cy+15),fill=C('8890b8'));d.arc((cx-15,cy-15,cx+15,cy+15),170,290,fill=C('d0d8f0'));d.ellipse((cx-9,cy-9,cx+9,cy+9),fill=O);d.ellipse((cx-7,cy-7,cx+7,cy+7),fill=C('e0b040'));d.arc((cx-7,cy-7,cx+7,cy+7),170,290,fill=C('f8e8a0'));d.ellipse((cx-2,cy-2,cx+2,cy+2),fill=O)
        for sx,col in((36,'f04878'),(100,'40e0a0'),(232,'38c8f0')):
            d.rectangle((bx+sx-15,7,bx+sx+15,29),fill=O);d.rectangle((bx+sx-13,9,bx+sx+13,27),fill=C('102848'))
            pts=[(bx+sx-12+i*3,18+int(6*np.sin(i*1.4+sx))) for i in range(9)];d.line(pts,fill=C(col));d.line((bx+sx-12,25,bx+sx+4,25),fill=C('78e8f8'))
    # floor in perspective
    for y in range(52,H):
        t=(y-52)/60;c=np.array(C('687098'))*(1-t)+np.array(C('8890b8'))*t;d.line((0,y,W,y),fill=tuple(int(v)//8*8 for v in c))
    y=52.;s=3.
    while y<H:d.line((0,int(y),W,int(y)),fill=C('505a80'));y+=s;s*=1.45
    for bx in(0,256):
        for k in range(-9,10):d.line((bx+128+k*15,52,bx+128+k*34,H),fill=C('505a80')) if 0<=bx+128+k*15<=W and abs(k*34)<=128 else None
    d.line((0,54,W,54),fill=C('38d8f8'))
    for cx,cy,rx,ry in((176,67,62,13),(62,114,68,16)):
        ell(d,cx,cy+5,rx,ry,O);ell(d,cx,cy+3,rx-1,ry-1,C('404868'));ell(d,cx,cy,rx,ry,O);ell(d,cx,cy,rx-1,ry-1,C('38d8f8'));ell(d,cx,cy,rx-3,ry-2,C('b0b8d8'));ell(d,cx,cy,rx-8,ry-3,C('98a0c8'));ell(d,cx,cy,rx-26,ry-6,O);ell(d,cx,cy,rx-28,ry-7,C('b0b8d8'));d.line((cx-rx+8,cy,cx-rx+27,cy),fill=O);d.line((cx+rx-27,cy,cx+rx-8,cy),fill=O)
    return np.array(I)
def neon():                                             # Neon City gym: a stage floating over the stars
    I=Image.new('RGB',(W,H),C('08081c'));d=ImageDraw.Draw(I);O=C('10101a');PK,CY,YE=C('f048a8'),C('48d8f8'),C('f0c048')
    d.rectangle((0,0,W,43),fill=C('302848'));d.rectangle((0,0,W,3),fill=O)
    for x in range(0,W,16):d.line((x+7,4,x+7,36),fill=C('201838'));d.line((x+8,4,x+8,36),fill=C('403860'))
    for x in range(0,W,64):d.rectangle((x-3,0,x+3,40),fill=C('282834'));d.line((x-3,0,x-3,40),fill=C('7884a4'));d.line((x+4,0,x+4,40),fill=O)
    d.rectangle((0,37,W,39),fill=PK);d.line((0,38,W,38),fill=C('f8b0d8'));d.rectangle((0,40,W,43),fill=O)
    hs=(5,9,14,11,18,21,15,12,19,22,17,10,14,20,13,8,11,6)
    for bx in(0,256):
        d.rounded_rectangle((bx+121,3,bx+231,34),2,fill=O);d.rounded_rectangle((bx+122,4,bx+230,33),2,fill=C('585c7c'));d.rectangle((bx+125,6,bx+227,31),fill=C('100830'))
        for i,h in enumerate(hs+(9,)):
            for t in range(0,h,3):d.rectangle((bx+129+i*5,29-t,bx+132+i*5,30-t),fill=CY if t<9 else PK if t<18 else YE)
        for x in(bx+20,bx+44,bx+76,bx+100):                            # speakers
            d.rectangle((x-9,8,x+9,43),fill=O);d.rectangle((x-8,9,x+8,42),fill=C('40405a'));d.line((x-8,9,x-8,42),fill=C('7884a4'))
            for cy,r in((16,4),(31,7)):ell(d,x,cy,r,r,O);ell(d,x,cy,r-2,r-2,C('585c7c'));ell(d,x,cy,1,1,PK)
    r=np.random.default_rng(5)
    for _ in range(70):x,y=int(r.integers(W)),int(r.integers(44,52));d.point((x,y),fill=[C('585c7c'),C('a4b0cc'),C('5828a8')][r.integers(3)])
    d.line((0,52,W,52),fill=PK);d.line((0,53,W,53),fill=C('901860'))
    for y in range(54,H):
        t=(y-54)/58;c=np.array(C('303048'))*(1-t)+np.array(C('505470'))*t;d.line((0,y,W,y),fill=tuple(int(v)//8*8 for v in c))
    y=54.;s=3.
    while y<H:d.line((0,int(y),W,int(y)),fill=C('202038'));y+=s;s*=1.45
    for bx in(0,256):
        for k in range(-9,10):
            if abs(k*34)<=128:d.line((bx+128+k*15,54,bx+128+k*34,H),fill=C('202038'))
    for cx,cy,rx,ry,c,h in((176,67,62,13,CY,C('186888')),(62,114,68,16,PK,C('901860'))):
        ell(d,cx,cy+5,rx,ry,O);ell(d,cx,cy+4,rx-1,ry-1,h);ell(d,cx,cy+2,rx-1,ry-1,C('282834'));ell(d,cx,cy,rx,ry,O);ell(d,cx,cy,rx-1,ry-1,c);ell(d,cx,cy,rx-3,ry-2,C('585c7c'));ell(d,cx,cy,rx-6,ry-3,C('7884a4'));ell(d,cx,cy,rx-24,ry-6,c);ell(d,cx,cy,rx-26,ry-7,C('585c7c'))
        d.polygon([(cx+3,cy-5),(cx-9,cy+1),(cx-2,cy+1),(cx-5,cy+5),(cx+9,cy-1),(cx+1,cy-1)],fill=C('d4dcf0'))
    return np.array(I)
if __name__=='__main__' and 'neon' in sys.argv:
    save(neon(),'neon_gym',seed=int(sys.argv[2]) if len(sys.argv)>2 else 4)
    from env import rd
    Image.fromarray(rd('neon_gym')[:112]).resize((1536,336),0).save('/tmp/fr/env.png')
elif __name__=='__main__' and 'verdant' in sys.argv:
    save(verdant(),'verdant',seed=int(sys.argv[2]) if len(sys.argv)>2 else 4,extra={'night.pal':lambda p:p*np.array([.42,.47,.72]),'evening.pal':lambda p:p*np.array([1.0,.76,.64])+np.array([10,0,0])})
    from env import rd
    Image.fromarray(rd('verdant')[:112]).resize((1536,336),0).save('/tmp/fr/env.png');Image.fromarray(verdant()).resize((1536,336),0).save('/tmp/fr/env0.png')
elif __name__=='__main__' and 'lake' in sys.argv:
    night=lambda p:p*np.array([.42,.47,.72]);eve=lambda p:p*np.array([1.0,.76,.64])+np.array([10,0,0])
    save(lake(),'evermere_lake',seed=int(sys.argv[2]) if len(sys.argv)>2 else 4,extra={'night.pal':night,'evening.pal':eve})
    from env import rd
    Image.fromarray(rd('evermere_lake')[:112]).resize((1536,336),0).save('/tmp/fr/env.png')
elif __name__=='__main__':
    lum=lambda p:p@np.array([.3,.59,.11])
    night=lambda p:p*np.array([.42,.47,.72]);eve=lambda p:p*np.array([1.0,.76,.64])+np.array([10,0,0])
    save(meadow(),'evermere_meadow',extra={'night.pal':night,'evening.pal':eve});save(gym(),'dresco_gym')
    from env import rd
    X=Image.new('RGB',(1024*1,112*2*2+4))
    for k,n in enumerate(('evermere_meadow','dresco_gym')):X.paste(Image.fromarray(rd(n)[:112]).resize((1024,224),0),(0,k*228))
    X.save('/tmp/fr/env.png')
