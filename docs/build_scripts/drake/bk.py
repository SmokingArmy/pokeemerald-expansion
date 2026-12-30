from polish import *
INK,BC,BD,RC,RD=(30,14,24),(74,60,74),(56,42,54),(246,30,40),(200,24,40)
OUTSIDE=(255,0,255)
def base():
    k,l,c=classes(con);b=np.isin(l,[1,13,16]);a=con.copy();a[b]=OUTSIDE;return Image.fromarray(a.astype(np.uint8))
def cut(im,poly):
    m=Image.new('L',im.size);ImageDraw.Draw(m).polygon(poly,fill=255);m=np.array(m)>0;a=np.array(im);a[~m]=OUTSIDE;return Image.fromarray(a),m
def put(dst,src,dx=0,dy=0):
    a=np.array(src);m=(a!=np.array(OUTSIDE)).any(2);dst.paste(src,(dx,dy),Image.fromarray((m*255).astype(np.uint8)))
def poly(d,p,f,w=7,edges=None):
    d.polygon(p,fill=f)
    if edges is None:edges=[(i,(i+1)%len(p)) for i in range(len(p))]
    for a,b in edges:d.line([p[a],p[b]],fill=INK,width=w)
def spline(P,n=60):
    P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            o.append(.5*((2*Q[i])+(-Q[i-1]+Q[i+1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(-Q[i-1]+3*Q[i]-3*Q[i+1]+Q[i+2])*t**3))
    return np.array(o)
def tail(im,P,w0,w1):
    c=spline(P);n=len(c);r=w0+(w1-w0)*np.linspace(0,1,n)**.8;d=ImageDraw.Draw(im)
    for q,col in((7,INK),(0,BC)):
        for (x,y),v in zip(c,r):
            v+=q;d.ellipse((x-v,y-v,x+v,y+v),fill=col)
    for (x,y),v in list(zip(c,r))[:]:                       # under side in shade
        d.ellipse((x-v*.8,y+v*.25,x+v*.8,y+v*.95),fill=BD)
def blank(p=300):return Image.new('RGB',(1774,887+p),OUTSIDE)
def torast(im,box,w,h,ti=.42):
    im=im.transpose(Image.FLIP_LEFT_RIGHT);a=np.array(im).astype(int);b=(np.abs(a-np.array(OUTSIDE)).sum(2)<60);a[b]=255;k,_,_=classes(a)
    x0,y0,x1,y1=box;return cells(k,b,(1774-x1,y0,1774-x0,y1),w,h,ti)[0]
def b3():
    S=base();pad=200;C=Image.new('RGB',(1774,887+pad),OUTSIDE);C.paste(S,(0,pad));p=lambda L:[(x,y+pad) for x,y in L]
    wr,mr=cut(C,p([(1400,120),(1774,120),(1774,352),(1690,352),(1600,470),(1400,470),(1330,412),(1318,370),(1350,350),(1410,250)]))
    wl,ml=cut(C,p([(880,120),(1086,120),(1086,215),(1055,240),(1100,330),(1094,412),(960,500),(880,420)]))
    wa=np.array(wr);l,n=label((wa!=np.array(OUTSIDE)).any(2));q=np.bincount(l.ravel());q[0]=0;wa[l!=q.argmax()]=OUTSIDE;wr=Image.fromarray(wa)
    hd,mh=cut(C,p([(1095,30),(1500,30),(1500,100),(1400,128),(1407,194),(1335,285),(1262,275),(1250,262),(1180,262),(1110,275),(1072,252),(1072,212),(1095,190)]))
    fl,mf=cut(C,p([(1540,345),(1774,345),(1774,572),(1540,572)]))
    body=np.array(C);body[mr|ml|mh]=OUTSIDE;body[pad+350:,1480:]=OUTSIDE;body[pad+516:,1300:]=OUTSIDE;t=body[pad+480:pad+620,1300:1480];t[(t[...,0]>180)]=OUTSIDE;body[pad+700:]=OUTSIDE;body[pad+560:,1380:]=OUTSIDE;body=Image.fromarray(body)
    O=Image.new('RGB',C.size,OUTSIDE);put(O,wr,-50,46);put(O,wl,50,22);
    fa=np.array(fl);ink=(np.abs(fa.astype(int)-np.array(INK)).sum(2)<150)|(np.abs(fa.astype(int)-np.array(BC)).sum(2)<70);l,n=label((fa!=np.array(OUTSIDE)).any(2)&~ink);fa[l!=l[pad+520,1590]]=OUTSIDE
    f=Image.fromarray(fa).crop((1545,pad+350,1756,pad+572)).resize((196,206),Image.NEAREST)
    put(O,body);d=ImageDraw.Draw(O)
    d.polygon(p([(1112,310),(1140,300),(1335,300),(1330,350),(1160,470),(1135,440),(1108,380)]),fill=BC)
    # back of the torso, the near hand is hidden in front of him
    P=p([(1128,330),(1335,330),(1322,420),(1300,470),(1296,560),(1360,640),(1370,790),(1090,790),(1120,600),(1146,540),(1140,440)])
    d.polygon(P,fill=BC);d.line(p([(1140,430),(1146,540),(1112,600)]),fill=INK,width=7);d.line(p([(1318,425),(1300,475),(1296,560),(1310,590)]),fill=INK,width=7)
    d.polygon(p([(1146,440),(1172,470),(1180,560),(1150,640),(1120,600),(1148,540)]),fill=BD)
    put(O,f,1506,pad+410)
    tail(O,p([(1225,690),(1335,712),(1455,692),(1555,645),(1600,578)]),66,7);d.polygon(p([(1150,560),(1290,560),(1300,622),(1290,680),(1240,700),(1168,740),(1140,700)]),fill=BC)
    d.line(p([(1222,470),(1222,640)]),fill=BD,width=9)
    poly(d,p([(1262,640),(1300,560),(1400,585),(1500,618),(1350,652)]),RC)
    # neck runs down into the collar
    d.polygon(p([(1190,255),(1256,255),(1262,330),(1186,330)]),fill=BC);d.line(p([(1190,262),(1186,322)]),fill=INK,width=6);d.line(p([(1256,262),(1264,322)]),fill=INK,width=6)
    poly(d,p([(1106,304),(1135,304),(1180,322),(1262,322),(1345,296),(1326,352),(1222,478),(1138,392)]),RC)
    d.polygon(p([(1222,470),(1320,350),(1290,350),(1222,430)]),fill=RD)
    h=hd.crop((1070,pad+30,1500,pad+290));z=1.17;h=h.resize((int(430*z),int(260*z)),Image.NEAREST);put(O,h,int(1215-(1215-1070)*z),pad+int(262-(262-30)*z))
    O.save('/tmp/fr/bk3.png')
    ys=np.where((np.array(O)!=np.array(OUTSIDE)).any(2).any(1))[0].min()
    return O,(932,ys,932+782,ys+772)
def edgeb(o,fl):                                              # the cut at the bottom sits on the text box: no line there
    p=np.pad(o,((1,1),(1,1)));p[-1]=p[-2];out=(p[:-2,1:-1]==0)|(p[2:,1:-1]==0)|(p[1:-1,:-2]==0)|(p[1:-1,2:]==0);o=o.copy();o[(o>0)&out&~fl]=I('ink');return o
def lineb(o,fl):
    q=np.vstack([edgeb(o,fl),np.full((3,o.shape[1]),0)]);h=o.shape[0];last=edgeb(o,fl)[-1]
    for k in range(3):q[h+k]=last
    s=finish2(q,fl);z=line(s,0,None);return z[:-3]
def finish2(o,fl):
    o=shade(o,0,'b','bh','bl',th=.27);o=shade(o,0,'r','rh','rl',th=.3);return shade(o,0,'o','oh','ol',th=.36,area=8)
def back3():
    O,bx=b3();o=torast(O,bx,64,64);yy,xx=np.indices(o.shape);fl=(xx<17)&(yy>32)&np.isin(o,[I('r'),I('o'),I('rl')]);z=lineb(o,fl);return z
if __name__=='__main__':
    z=back3();np.save('zb3.npy',z);dump(z);show([z],'/tmp/fr/t7.png',12)
