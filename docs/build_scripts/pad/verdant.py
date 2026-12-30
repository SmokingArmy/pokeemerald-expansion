from vcut import *
VW,VH=640,736;DX,DY=128,48                          # where the launch pad's own drawing lands
rn=np.random.default_rng(12)
def pn(n,s,seed):                                    # noise that repeats every n pixels
    g=np.random.default_rng(seed).random((n//s,n//s));z=np.kron(g,np.ones((s,s)));return nd.gaussian_filter(z,s*.55,mode='wrap')
def norm(a):return (a-a.min())/(a.max()-a.min())
# lawn, 32x32, from the storyboard's own greens
G5=[C(v) for v in('46a45e','55b562','62be64','78ca65','94da66')]
gz=norm(pn(32,8,3)*1.0+pn(32,4,5)*.6);gl_=np.zeros((32,32),int)+1;gl_[gz>.36]=2;sp=np.random.default_rng(8).random((32,32));gl_[(gz>.55)&(sp>.72)]=3;gl_[(gz>.7)&(sp>.93)]=4;gl_[(gz<.3)&(sp>.8)]=0
LAWN=np.array(G5)[gl_]
S5=[C(v) for v in('b08868','c49c74','d4b08a','dcbc98','e6caa8')];dz=norm(pn(32,4,13)+pn(32,2,15)*.5);DIRT=np.array(S5)[np.where(dz>.72,3,np.where(dz<.2,1,2))];DIRT[(dz>.88)]=S5[4];DIRT[dz<.06]=S5[0]
til=lambda t:np.tile(t,(VH//32,VW//32,1))
TREEV=cutp((180,20,225,86),[(720+x,80+y) for x,y in[(180,4),(85,6),(70,30),(45,50),(16,88),(16,128),(35,150),(45,163),(95,163),(130,170),(138,180),(134,212),(114,226),(116,238),(160,238),(170,250),(180,252)]],mirror='R')
def key(box,cutf=None):
    a,m=green_key(box)
    if cutf is not None:
        yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];m&=cutf(xx,yy);l,n=nd.label(m,np.ones((3,3)));k=np.bincount(l.ravel());k[0]=0;m=np.isin(l,np.nonzero(k>10)[0])
    return Image.fromarray(rgba(*trim(a,m)),'RGBA')
PLANT=key((0,66,40,118),lambda x,y:(y>1)&(y<43)&~((x<12)&(y>31))&~((x<8)&(y<18)));CYAN=key((50,195,96,235));ROCK2=key((105,26,128,44),lambda x,y:(x>4)|(y>4));ROCK=key((12,118,34,139));STONES=key((202,82,223,98));ROSE=key((218,94,240,116),lambda x,y:~((x>14)&(y>16)));ROSE2=key((2,202,20,218));WHITEF=key((40,195,54,212))
FL1=key((130,0,174,42),lambda x,y:(x>10)&(x<28)&(y<22)&((y<15)|((x>15)&(x<24))));FL2=key((130,0,174,42),lambda x,y:(x>24)&(y>21)&((y<34)|((x>30)&(x<38))))
def flower(o):                                       # petals, their outline and a stem, nothing of the shade behind
    a=np.array(o);r,g,b=[a[...,k].astype(int) for k in range(3)];p=(a[...,3]>0)&(((b>150)&(g>150))|((r>150)&(b>90)));l,n=nd.label(p,np.ones((3,3)));k=np.bincount(l.ravel());k[0]=0;p=l==k.argmax();y,x=np.nonzero(p);cx=int(round(x.mean()));bot=y.max()
    h=a.shape[0];z=np.zeros((max(h,bot+8),a.shape[1]+4,4),np.uint8);z[:h,2:-2]=a*p[...,None];cx+=2
    for yy in range(bot+1,min(bot+7,z.shape[0])):
        z[yy,cx-1:cx+1]=[(*C('208868'),255),(*C('145858'),255)]
    for dx,dy,c in((-2,3,'40b070'),(-3,2,'40b070'),(-2,4,'208868'),(-3,3,'208868'),(1,3,'40b070'),(2,2,'40b070'),(1,4,'208868'),(2,3,'208868')):
        if bot+dy+1<z.shape[0]:z[bot+dy+1,cx+dx]=(*C(c),255)
    return obj(z[...,:3].astype(float),z[...,3]>0)
FL1,FL2=flower(FL1),flower(FL2)
def stone():                                         # the old marker stone, 32x46
    I=Image.new('RGBA',(34,48),(0,0,0,0));d=ImageDraw.Draw(I);k=[(*C(v),255) for v in('282848','484c78','6c74a0','98a0c4','c8d0e4')];cy=(*C('48e8e8'),255);cd=(*C('1888a0'),255)
    d.polygon([(3,46),(1,40),(6,35),(27,35),(32,40),(30,46)],fill=k[1],outline=k[0]);d.line((5,37,28,37),fill=k[3]);d.line((3,41,30,41),fill=k[2])
    d.polygon([(8,37),(9,10),(14,2),(20,1),(25,9),(26,37)],fill=k[2],outline=k[0]);d.polygon([(9,36),(10,11),(14,4),(15,36)],fill=k[3]);d.polygon([(22,6),(24,10),(25,36),(22,36)],fill=k[1]);d.line((14,3,19,2),fill=k[4]);d.line((10,11,10,30),fill=k[4])
    d.ellipse((13,10,21,18),outline=cy);d.point((17,14),fill=(240,252,252,255));d.line((17,20,17,31),fill=cy);d.line((14,23,17,26),fill=cy);d.line((20,23,17,26),fill=cy);d.line((14,31,20,31),fill=cd);d.point((12,33),fill=cd);d.point((22,33),fill=cd)
    for x,y in((9,37),(11,36),(23,37),(25,36),(24,35),(10,35)):d.point((x,y),fill=(*C('40b070'),255))
    return I
STONE=stone()
FLAG_=poly_obj(P6,(205,108,238,172),[(24,5),(40,5),(46,18),(46,38),(122,38),(122,54),(114,54),(114,166),(80,152),(48,166),(46,190),(56,198),(56,250),(12,250),(12,198),(22,190),(22,46),(16,40),(16,14)],peel=1)
BOXV=poly_obj(P6,(0,142,36,197),[(0,4),(76,4),(84,12),(112,16),(136,42),(136,212),(126,207),(0,207)],mirror='L')
cl=res(P6,10,38,60,66);CLIFF=cl[6:28,6:38]            # 32x22 of rock with moss on top
def rock():                                          # the same bark-like stone, moss picked out of it
    c=CLIFF.copy();g=(c[...,1]>c[...,0]*1.02)&(c[...,1]>c[...,2]);g[:0]=0
    for y in range(c.shape[0]):
        for x in range(32):
            if g[y,x]:
                for d in range(1,16):
                    q=[(y,(x+k)%32) for k in(d,-d) if not g[y,(x+k)%32]]
                    if q:c[y,x]=c[q[0]];break
    return c
def cliffstrip(h):                                   # 64 wide: pillars run the whole height, each with its own shade
    c=rock();r=np.random.default_rng(3);col=np.concatenate([c[8:19].mean(0),c[8:19].mean(0)[::-1]]);o=np.zeros((h,64,3))
    grain=norm(np.dstack([pn(64,4,51)]))[...,0]
    for y in range(h):
        for x in range(64):
            v=col[(x+int(1.5*math.sin(y/9+x//16)))%64]*(1.06-.30*y/h);k=grain[y%64,x];o[y,x]=v*(1.14 if k>.70 else .82 if k<.24 else 1)
    q=[C(v) for v in('2c2038','403048','5c4654','78605c','96786a','b09078')];qa=np.array(q,float);o=qa[((o[:,:,None]-qa)**2).sum(3).argmin(2)]
    for x in range(64):                               # moss hangs over the edge in uneven tongues
        t=5+int(3*math.sin(x*2*math.pi/16)+2.2*math.sin(x*2*math.pi/64*3+1)+r.integers(0,2));o[:t,x]=G5[3] if x%5 else G5[4];o[max(0,t-2):t,x]=G5[1];o[t,x]=C('24303c')
    o[-1]=INK;o[-2]=q[0];return o
LEAF=[C(v) for v in('28805c','1c7464','289070','40b070','80d878')]
TUFT=["................","..3.....3....4..",".43..4.33...43..",".33.43.32..433.4","3323332321.3323.","2332332232332233","1232223122322321","0121121011211210","4....3....4.....","34..433..433..4.","33.43332.332.433","2332332233223323","2232223222322232","1221222112211221","1121112111121112","0110101001101010"]
def tallgrass():                                     # two clumps a tile, staggered, so a field never shows rows
    a=np.zeros((16,16,4),np.uint8);a[:]=(*LEAF[0],255)
    def clump(cx,base):
        for l,h,c0 in((-4.6,6,1),(4.6,6,1),(-2.8,8,2),(2.8,8,2),(0,10,3)):
            for i in range(h):
                y=(base-i)%16;xx=cx+l*(i/(h-1))**1.4;c=c0 if i<h-3 else c0+1;c=min(c,4);c=max(0,c-1) if i<2 else c
                for k in((0,) if i>h-3 else (0,1)):a[y,int(round(xx+k))%16,:3]=LEAF[c]
        a[(base+1)%16,[(cx+k)%16 for k in range(-3,5)],:3]=C('1c6858')
    clump(3,6);clump(11,14);a[(6-9)%16,3,:3]=(120,232,232);return a
TG=tallgrass()
WAT=[C(v) for v in('104878','1868a0','2090c0','48c0dc','98ecf0','f0fcfc')]
pondz=norm(pn(32,8,41)+.4*pn(32,4,42))
# ---- layout, in tiles
GRASS=[(4,28,10,28),(3,29,11,30),(3,31,12,33),(5,34,13,34),(6,35,13,36),(7,37,9,37),(28,26,32,26),(27,27,33,29),(31,30,36,30),(30,31,36,33),(31,34,37,35),(25,38,28,38),(24,39,29,40),(25,41,28,41)]
PATHS=[(19,20,21,45),(8,25,20,26),(20,31,30,32),(8,15,9,26),(12,38,20,39)]
POND=[(2,6,11,12),(4,5,9,13),(3,12,8,14)]
def blobmask(rects,amp,seed,s=8):
    z=(norm(pn(32,s,seed))-.5)*2*amp;z=np.tile(z,(VH//32+1,VW//32))[:VH];m=np.zeros((VH,VW),bool);yy,xx=np.mgrid[0:VH,0:VW]
    for x0,y0,x1,y1 in rects:
        d=np.minimum(np.minimum(xx-x0*16,(x1+1)*16-1-xx),np.minimum(yy-y0*16,(y1+1)*16-1-yy));m|=d>=3+z
    return m
def build(FR=0):
    b=til(LAWN).astype(float);O=np.zeros((VH,VW,4),np.uint8);T=O.copy()
    pm_=blobmask(PATHS,3,21);D_=til(DIRT);b[pm_]=D_[pm_];e=nd.binary_dilation(pm_)&~pm_;b[e]=C('3c9858')
    e=pm_&~nd.binary_erosion(pm_);b[e]=S5[0]
    # pond
    po=blobmask(POND,4,31);po&=np.mgrid[0:VH,0:VW][0]>=78;edge=nd.binary_dilation(po,iterations=3)&~po;b[edge]=S5[1];b[nd.binary_dilation(po)&~po]=C('6c5868');dist=nd.distance_transform_edt(po);wz=til(np.dstack([pondz]*3))[...,0]
    jd=dist+(wz-.5)*5;lv=np.where(dist<2.5,3,np.where(jd<9,2,1));b[po]=np.array(WAT)[lv][po]
    _y,_x=np.mgrid[0:VH,0:VW];ripple=po&(dist>6)&((((_y%64)==12)&((_x%64)>8)&((_x%64)<17))|(((_y%64)==44)&((_x%64)>40)&((_x%64)<51))|(((_y%64)==30)&((_x%64)>26)&((_x%64)<31))|(((_y%64)==58)&((_x%64)>4)&((_x%64)<9)));b[ripple]=WAT[3]
    # cliff along the north, forest floor above it
    dk=np.array([C('20704c'),C('2c8854'),C('38985c')]);b[:32]=dk[np.clip((til(np.dstack([gz]*3))[...,0]*3).astype(int),0,2)][:32]
    st=cliffstrip(50);full=np.tile(st,(1,VW//64,1));b[28:78]=full
    b[78:82]=b[78:82]*.72
    # waterfall, 8 frames
    x0,x1=6*16-8,8*16+8;ys=np.arange(26,86);r=np.random.default_rng(77);ph=r.integers(0,16,x1-x0);kind=r.random(x1-x0)
    for i,x in enumerate(range(x0,x1)):
        for y in ys:
            q=(y-FR*2-ph[i]+int(kind[i]*3)*5)%16;c=WAT[3] if kind[i]<.42 else WAT[2] if kind[i]<.72 else WAT[4]
            if q<5:c=WAT[4] if kind[i]<.72 else WAT[5]
            elif q>12:c=WAT[2] if kind[i]<.72 else WAT[3]
            if i<2 or i>=x1-x0-2:c=WAT[1] if i in(0,x1-x0-1) else WAT[2]
            b[y,x]=c
    for i in range(x0-6,x1+6):                        # foam where it lands
        for y in range(80,94):
            d=((i-(x0+x1)/2)/((x1-x0)/2+6))**2+((y-86)/7)**2
            if d<1 and ((i*7+y*5+FR*3)%8<5 if d<.6 else (i*3+y*7+FR*5)%8<3):b[y,i]=WAT[5] if (i+y+FR)%3 else WAT[4]
    # the landing pad is the launch pad's own drawing
    bi,ii,ti=compose();yy,xx=np.mgrid[0:H_,0:W];pad=nd.binary_dilation(symm(pm(octa(CX,108,262,95,40))),iterations=1)|nd.binary_dilation(symm(pm([(CX-24,246),(CX+23,246),(CX+34,261),(CX+23,276),(CX-24,276),(CX-35,261)])))
    return b,O,T,pad,(bi,ii,ti)
def scene(FR=0,ship=True):
    b,O,T,pad,(bi,ii,ti)=build(FR);src=np.array(ii if ship else bi)
    if not ship:pass
    sub=b[DY:DY+H_,DX:DX+W];sub[pad]=src[...,:3][pad];e=nd.binary_dilation(pad,iterations=3)&~nd.binary_dilation(pad);sub[e]=sub[e]*.74
    Oi=Image.fromarray(O);Ti=Image.fromarray(T)
    if ship:                                           # the ship sticks out past the pad, so it goes on the upper layers
        k=96-(193-SHIP.height);x=CX-SHIP.width//2+DX;Ti.alpha_composite(SHIP.crop((0,0,SHIP.width,k)),(x,193-SHIP.height+DY))
        m=np.zeros((H_,W),bool);sm=np.array(SHIP)[...,3]>0;m[193-SHIP.height:193,CX-SHIP.width//2:CX-SHIP.width//2+SHIP.width]=sm;m[:96]=0;m&=~pad
        o=np.array(Oi);q=o[DY:DY+H_,DX:DX+W];q[m,:3]=src[...,:3][m];q[m,3]=255;Oi=Image.fromarray(o)
    solid=set()
    def put(o,cx,base,cols=None,rows=1,cut=None,sh=None):  # cx in pixels, base = bottom pixel row
        x,y=cx-o.width//2,base-o.height
        if sh:
            a=np.array(Oi);yy,xx=np.mgrid[0:VH,0:VW];m=(((xx-cx)/sh[0])**2+((yy-base+2)/sh[1])**2<1)&(a[...,3]==0);a[m]=(*C('3c9058'),255);Oi.paste(Image.fromarray(a))
        k=0 if cut is None else max(0,cut-y)
        if k:Ti.alpha_composite(o.crop((0,0,o.width,k)),(x,y))
        Oi.alpha_composite(o.crop((0,k,o.width,o.height)),(x,y+k))
        if cols is not None:
            for r in range(rows):
                for c in range(*cols):solid.add((c,(base-1)//16-r))
    def tree(tx,ty):                                   # trunk stands on tile (tx,ty)
        put(TREEV,tx*16+8,ty*16+14,(tx-1,tx+2),1,ty*16-16+8,(28,6))
    def small(o,tx,ty,s=True):put(o,tx*16+8,ty*16+15,(tx,tx+1) if s else None)
    for x0,y0,x1,y1 in GRASS:
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):Oi.paste(Image.fromarray(TG),(x*16,y*16))
    for tx,ty in TREES:tree(tx,ty)
    for o,l in DECO.items():
        for tx,ty in l:small(globals()[o],tx,ty,o in('PLANT','CYAN','ROCK','ROCK2','STONES'))
    put(FLAG_,29*16+14,17*16+15,(29,30),1,16*16);put(BOXV,33*16+8,17*16+15,(31,36),2,16*16-8)
    for x,y in((136,127),(265,127),(136,255),(265,255)):pass
    put(STONE,11*16,38*16+15,(10,12),1,38*16-8,(20,5))
    lamps=[(136,127),(265,127),(136,255),(265,255)]
    for x,y in lamps:put(LAMP,x+DX,y+DY,((x+DX)//16,(x+DX)//16+1),1,y+DY-15)
    return b,np.array(Oi),np.array(Ti),solid
TREES=[(1,y) for y in range(17,46,4)]+[(38,y) for y in range(9,46,4)]+[(x,45) for x in(5,9,13,25,29,33)]+[(x,43) for x in(3,7,31,35)]+[(14,8),(30,8),(34,8),(17,31),(5,22),(24,29),(26,38),(16,37),(33,23),(4,26),(14,22)];TREES.sort(key=lambda t:t[1])
DECO=dict(PLANT=[(11,20),(30,24),(3,14),(29,37)],CYAN=[(13,14),(10,16),(24,24),(33,37),(12,23)],ROCK=[(14,34),(36,29),(28,21)],ROCK2=[(15,23),(23,34)],STONES=[(10,20),(32,37),(17,41),(19,43),(21,43)],ROSE=[(11,17),(14,17),(25,30),(22,22),(6,24)],ROSE2=[(17,24),(29,34),(23,42),(13,27)],WHITEF=[(16,21),(26,23),(33,39),(9,40),(17,33)],FL1=[(6,17),(12,30),(28,24),(32,24),(22,37)],FL2=[(13,24),(23,31)])
if __name__=='__main__':
    b,o,t,s=scene();i=Image.fromarray(b.clip(0,255).astype(np.uint8)).convert('RGBA');i.alpha_composite(Image.fromarray(o));i.alpha_composite(Image.fromarray(t));i.convert('RGB').resize((1280,1472),0).save('/tmp/fr/vd.png')
