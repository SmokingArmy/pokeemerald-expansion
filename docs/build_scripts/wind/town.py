# ---- a town on four pillars of chalk; between them only air and, far below, the valley
DX=8
_b1,_w1,_s1,_r1,_p1,_h1,_o1=blob,way,steps,bridge,put,heath,boulder
blob=lambda x,*a:_b1(x+DX,*a)
way=lambda L,w:_w1([(x+DX,y) for x,y in L],w)
steps=lambda x,*a:_s1(x+DX,*a)
bridge=lambda x0,y0,x1,y1:_r1(x0+DX,y0,x1+DX,y1)
put=lambda k,x,*a,**o:_p1(k,x+DX*16,*a,**o)
A=blob(9.5,25,9,6.4,31,.04);Bm=blob(37.5,19.5,15.2,10.4,32,.05);Cc=blob(67,19,9.4,8.4,33,.06);D=blob(48,51.4,12.4,7,34,.06)
for m in(Bm,Cc,A):ground(m,fall=200)
top=blob(67,14.4,6.4,3.6,35,.05);raised(top,24)
road(way([(2,25.4),(6,25),(13,26),(18.6,26)],1.2)|way([(22,26),(26,24.6),(31,22.6),(38,22.4),(45,22),(52.6,20)],1.4)|way([(37.6,22.4),(37.6,17)],1.1)|way([(43,22),(44,26),(44,29.8)],1.2)|way([(57,20),(62,22),(67,22.4),(73,21)],1.2)|way([(67,22.4),(67,14.6)],1.1)|way([(29,20.6),(29,23)],1)|way([(46.4,18.6),(46.4,22)],1)|way([(9,21.6),(9,25)],1)|way([(28,12.4),(26.2,15),(26.2,19),(28,22.4),(31,22.6)],1.05))
steps(66,17.6,2,3)
bridge(-8,24,2,26);bridge(17,25,24,27);bridge(51,19,60,21);bridge(43,29,45,48);bridge(27,1,29,13);P.g[:16,35*16-2:37*16+2]=P.g[32:48,35*16-2:37*16+2];P.g[16:32,35*16-2:37*16+2]=P.g[32:48,35*16-2:37*16+2];P.ga[:32,35*16:37*16]=1;P.ga[:32,35*16-6:35*16]=0;P.ga[:32,37*16:37*16+6]=0;BR[0,35:37]=1
X=2240/1500
def hue(k,w):                                             # the summer Center and Mart in Aerie's own paint (the white ones are snow versions)
    import colorsys
    a,m=k;a=a.copy();h,wd=m.shape
    for y in range(h):
        for x in range(wd):
            if not m[y,x]:continue
            H_,L,S_c=colorsys.rgb_to_hls(*(a[y,x]/255.))
            if w=='r' and S_c>.3 and (H_<.06 or H_>.9):c=colorsys.hls_to_rgb(.035,min(1,L*1.06),min(1,S_c*1.3))
            elif w=='b' and S_c>.18 and .5<H_<.62 and y<h*.62:c=colorsys.hls_to_rgb(.45,L*.98,S_c*.95)
            else:continue
            a[y,x]=np.array(c)*255//8*8
    return a,m
def bld(x0,y0,x1,y1,k):return sh(x0,y0,x1,y1,k)
CEN=hue(bld(376,193,429,255,1),'r');MRT=hue(bld(441,200,487,255,1),'b');H1=bld(775,384,815,447,1);H2=bld(933,390,975,447,1);H3=bld(597,496,646,560,1);H4=bld(824,384,869,447,1);GYM=even(bld(634,293,727,395,2));CEN=even(CEN);harp0=None
def blue(k,c0,c1):                                          # green roofs become slate
    a,m=k[0].copy(),k[1];q=a.astype(int);g=(q[...,1]>q[...,0]+24)&(q[...,1]>q[...,2]+10)&m;L=q.sum(2)
    P_=[C(h) for h in(c0+c1)];
    if g.any():
        r=(L-L[g].min())/max(1,L[g].max()-L[g].min());a[g]=np.array(P_)[np.clip((r*len(P_)).astype(int),0,len(P_)-1)][g]
    return a,m
H4=blue(H4,('303850','485878'),('6880a8','90a8c8','b8c8e0'))
DOORS={}
def house(n,k,x,by,dx,over=None):
    h,w=k[1].shape;put(k,x*16,by*16,over=over if over is not None else max(0,h-34)//8*8,foot=w-6,sw=w+6);DOORS[n]=(dx+DX,by-1)
house('CENTER',CEN,37.5+.1,16,37);house('MART',MRT,46.4,18,45);house('H1',H1,29,20,28);house('H3',H3,73,20,72)
# ---- the wind harp: an arch of white stone, twenty-one strings
def harp():
    h,w=104,120;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);Y,X_=np.mgrid[0:h,0:w];cx=59.5
    ro=np.hypot((X_-cx)/56,(Y-60)/58);ri=np.hypot((X_-cx)/43,(Y-62)/46);b=((ro<1)&(ri>1)&(Y<=62))|((Y>60)&(((np.abs(X_-cx)>43)&(np.abs(X_-cx)<56))));m|=b
    th=np.degrees(np.arctan2(60-Y,X_-cx));v=np.where(Y<=62,(th/9).astype(int),(Y//11));a[b]=LS[1];a[b&(X_<cx)&(ro>.9)]=LS[0];a[b&(X_>cx)&(ro>.9)]=LS[3];a[b&(ri<1.09)&(Y<62)]=LS[3]
    j=b&((v!=np.roll(v,1,1))|(v!=np.roll(v,1,0)));a[j]=LS[3];e=m&~nd.binary_erosion(m);a[e]=LS[5]
    for i in range(21):
        x=int(cx-40+i*4);t=62-46*np.sqrt(max(0,1-((x-cx)/43)**2));y0=int(t)+1
        for y in range(y0,97):
            if not b[y,x]:m[y,x]=1;a[y,x]=C('f8f8f8') if (y//4+i)%2 else C('b8d0e8')
    f=(Y>=94)&(np.abs(X_-cx)<59);m|=f;a[f]=LS[2];a[f&(Y<97)]=LS[0];a[f&(Y>=102)]=LS[5];a[f&((X_.astype(int))%15==0)&(Y>=97)]=LS[4]
    k=np.hypot(X_-cx,Y-5)<7;m|=k;a[k]=C('5890d8');a[np.hypot(X_-cx+2,Y-3)<2.5]=C('d0e8f8');a[k&(np.hypot(X_-cx,Y-5)>5.8)]=C('304878');return a,m
put(even(harp()),67*16,15*16,over=80,foot=112,sw=118)
# ---- lines of small flags from roof to roof
def flags(x0,y0,x1,y1,sag=14):
    x0,y0,x1,y1=[int(v*16) for v in(x0,y0,x1,y1)];L=abs(x1-x0)
    for i in range(L+1):
        t=i/L;x=int(x0+(x1-x0)*t);y=int(y0+(y1-y0)*t+sag*4*t*(1-t));x+=DX*16;P.o[y,x]=ROPE[2];P.oa[y,x]=1
        if i%9<6 and 3<i<L-4:
            k=i%9;c=C(('5890d8','f8f8f8','f0c850','e06050')[(i//9)%4]);n=max(1,6-abs(k-2)*2+1);P.o[y+1:y+1+n,x]=c;P.oa[y+1:y+1+n,x]=1

for x,y in((2.8,22.5),(14,23.6),(31,12),(43,12.6),(51.3,16),(30.4,27.3),(60,16),(74,24)):put(PINE,x*16,y*16,over=38,foot=14)
for i,x,y in((1,12.6,30),(1,5.4,21.4),(1,48,27),(1,62.6,25)):boulder(i,x,y)
heath(blob(8,28.6,4,1.5,41),1);heath(blob(36,26.6,4.4,1.4,42),2);heath(blob(69,25,3,1.2,43),3);heath(blob(36,11.4,4,1.1,45),5)
fence(31,24,9,gap=()) if 0 else None
