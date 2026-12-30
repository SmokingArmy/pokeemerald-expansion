from seg import *
import sys,math
OF=dict(di=(0,0),ds=(474,0),ui=(948,0),us=(1432,0),li=(0,620),ls=(864,620),lt=(1728,620))
K=1.0482/5
def cv(n,P):ox,oy=OF[n];return [(x*K-ox/5,y*K-oy/5) for x,y in P]
sh=lambda P,dx,dy=0:[(x+dx,y+dy) for x,y in P]
box=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
S0=[(185,145),(250,145),(285,190),(285,240),(218,325),(155,250),(155,185)]
B0=[(1085,165),(1110,125),(1165,125),(1195,165),(1235,235),(1195,300),(1100,305),(1040,240)]
L0=[(200,725),(240,730),(262,770),(235,830),(175,885),(140,870),(145,790)]
L1=[(120,730),(165,712),(188,760),(155,830),(95,895),(45,870),(45,800)]
F2=[(885,912),(940,870),(990,830),(1050,815),(1072,850),(1085,925),(1000,950),(930,950)]
# frame: closes, fills by region number, fills by seed, polygons (material, points, only on), rings (x,y,rx,ry,rot)
SP={
'0di':dict(r='H1 D2 D3 D4 H5 H6',p=[('D',S0),('H',box(130,392,310,460),'D')],o=[(218,232,34,46,0)],e=[(160,292),(277,292)]),
'0ds':dict(c=[[(592,350),(606,318)],[(772,328),(752,308)],[(674,390),(702,390)]],r='H1 D2 D3',s=[('D',630,380),('D',745,380)],p=[('D',sh(S0,455,-3)),('H',box(585,405,684,470),'D'),('H',box(698,378,785,440),'D')],o=[(672,230,34,46,0)],e=[(612,290),(732,290)]),
'0ui':dict(r='H1 G2 D3 D4',p=[('D',B0,'H'),('H',box(1020,412,1240,480),'D')]),
'0us':dict(c=[[(1458,160),(1466,200)],[(1743,160),(1738,195)],[(1498,240),(1512,265)],[(1705,232),(1690,265)],[(1510,262),(1530,290)],[(1692,262),(1670,290)]],s=[('H',1600,190)],r='G1 D2 D3',p=[('D',sh(B0,465,-2),'H'),('H',box(1480,388,1560,480),'D'),('H',box(1650,388,1730,480),'D')]),
'0li':dict(r='H1 D2 G3 D4 D5 D6 D7 H8 w9 D10',p=[('D',L0,'H'),('H',box(265,1000,380,1060),'D'),('H',box(480,1000,570,1060),'D')],o=[(180,805,30,44,22),(350,955,24,32,0),(482,932,32,38,0)],e=[(236,868)]),
'0ls':dict(r='D1 H2 G3 D4 D5 w6 H7 D8',p=[('D',sh(L0,828,-15),'H'),('H',box(1125,980,1230,1040),'D'),('H',box(1335,955,1420,1010),'D')],o=[(1008,790,30,44,22),(1192,922,24,32,0),(1316,888,32,38,0)],e=[(1064,853)]),
'0lt':dict(r='D1 H2 G3 w4 H5 D6 D7',p=[('D',sh(L0,1660,-18),'H'),('H',box(1930,980,2045,1040),'D'),('H',box(2140,952,2230,1010),'D')],o=[(1840,787,30,44,22),(2005,925,24,32,0),(2128,888,32,38,0)],e=[(1893,850)]),
'1di':dict(r='D1 H2 H3 D4 D5 D6 D7 G8 G9 D10 D11 D12',p=[('H',box(105,405,330,480),'D')],o=[(212,223,40,54,0)],e=[(155,308),(262,308)]),
'1ds':dict(r='D1 H2 H3 D4 D5 D6 D7 D8 D9 D10',p=[('H',box(570,418,685,490),'D'),('H',box(700,392,790,450),'D')],o=[(671,240,40,54,0)],e=[(612,325),(728,325)]),
'1ui':dict(c=[[(1114,82),(1154,82)]],r='T1 D2 D3 H4 D5',s=[('G',1130,180),('H',1015,100),('H',1250,100)],p=[('H',[(1065,10),(1050,125),(1030,212),(935,205),(935,130),(980,50)],'G'),('H',[(1210,10),(1222,125),(1245,212),(1325,190),(1315,110),(1270,30)],'G'),('H',box(1000,425,1110,480),'D'),('H',box(1165,425,1265,480),'D')]),
'1us':dict(r='G1 H2 D3 D4',p=[('H',[(1510,15),(1498,125),(1475,195),(1400,215),(1395,120),(1440,40)],'G'),('T',[(1600,245),(1650,280),(1650,350),(1668,440),(1620,495),(1570,480),(1530,440),(1530,370),(1560,280)],'G'),('H',box(1460,405,1548,480),'D'),('H',box(1650,400,1725,460),'D')]),
'1li':dict(r='G1 H2 D3 D4 O5 C6 T7 D8 H9 D10 w11 D12 D13 H14 w15 H16 T17 D18',p=[('D',L1,'H'),('H',box(225,992,330,1070),'D'),('H',box(495,985,600,1070),'D')],o=[(95,800,32,44,22),(322,935,24,34,10),(488,940,34,40,0)],e=[(162,868)]),
'1ls':dict(r='G1 H2 D3 C4 O5 T6 D7 H8 w9 D10 w11 D12 H13 H14 T15 .16',p=[('D',sh(L1,832,2),'H'),('D',[(1185,902),(1240,897),(1330,872),(1385,905),(1400,960),(1445,980),(1430,1055),(1335,1055),(1335,985),(1195,985)],'G'),('H',box(1080,992,1195,1070),'D'),('H',box(1340,985,1440,1070),'D')],o=[(926,803,32,44,22),(1152,935,24,34,10),(1322,927,34,40,0)],e=[(994,868)]),
'1lt':dict(c=[[(1744,835),(1758,890)],[(1996,760),(2020,770)],[(1950,775),(1975,790)],[(1890,700),(1900,715)]],r='G1 D2 C3 O4 T5 D6 w7 D8 w9 H10 H11 T12 .13',s=[('H',1920,720),('H',1880,840),('H',1850,680)],p=[('D',sh(L1,1698,-3),'H'),('D',[(2035,892),(2120,858),(2185,880),(2235,950),(2275,1000),(2260,1040),(2205,1025),(2180,985),(2045,970)],'G'),('H',box(1905,992,2010,1070),'D'),('H',box(2195,970,2280,1040),'D')],o=[(1785,797,32,44,22),(2000,930,24,34,10),(2165,915,34,40,0)],e=[(1838,858)]),
'2di':dict(r='D1 H2 H3 D4 D5 D6 D7 H8 G9 G10 D11 G12 D13',p=[('H',box(60,452,195,540),'D'),('H',box(262,452,390,540),'D')],o=[(225,247,46,58,0)],e=[(158,335),(292,335)],g=(224,435)),
'2ds':dict(r='D1 H2 H3 D4 D5 D6 H7 D8 G9 G10 D11 D12 D13 G14',p=[('H',box(530,482,665,565),'D'),('H',box(705,452,825,540),'D')],o=[(680,215,46,58,0)],e=[(610,312),(748,312)],g=(682,425)),
'2ui':dict(r='G1 T2 D3 D4 H5 H6 .7 .8',p=[('H',box(980,472,1110,540),'D'),('H',box(1160,472,1285,540),'D')]),
'2us':dict(r='G1 D2 D3 H4 H5 .6 .7 D8',p=[('T',[(1530,310),(1555,265),(1625,262),(1668,310),(1668,360),(1645,400),(1600,455),(1545,370)],'G'),('H',box(1455,472,1580,540),'D'),('H',box(1605,502,1750,580),'D')]),
'2li':dict(c=[[(664,840),(688,812)]],r='H1 G2 D3 C4 D5 D6 D7 X8 H9 w10 D11 D12 H13 w14 D15 D16 H17 D18 H19 D20',s=[('T',740,900)],p=[('.','ell',(608,727,98,24),'C'),('H',box(255,1050,390,1130),'D'),('H',box(535,1045,640,1130),'D')],o=[(80,822,32,48,24),(340,998,28,42,0),(507,990,40,44,0)],e=[(158,890)]),
'2ls':dict(c=[[(1484,838),(1506,808)]],r='G1 H2 D3 D4 C5 D6 D7 X8 H9 w10 H11 D12 w13 D14 H15 D16 D17',s=[('T',1560,900)],p=[('D',F2,'G'),('.','ell',(1428,722,100,24),'C'),('H',box(1010,1075,1150,1170),'D'),('H',box(1320,1065,1440,1150),'D')],o=[(902,805,32,48,24),(1140,998,28,42,0),(1322,990,40,44,0)],e=[(970,875)]),
'2lt':dict(c=[[(2336,818),(2358,790)]],r='G1 H2 D3 D4 D5 C6 w7 .8 X9 H10 w11 H12 D13 D14 D15 D16 H17 D18 D19',s=[('T',2420,880)],p=[('D',sh(F2,828,-6),'G'),('H',box(1930,1065,2070,1150),'D'),('H',box(2225,1050,2340,1130),'D')],o=[(1724,806,32,48,24),(1998,980,28,42,0),(2190,975,40,44,0)],e=[(1800,868)]),
}
def rp(p):return [tuple(map(int,l.split())) for l in open(p).read().replace('\r','').split('\n')[3:19]]
PAL=np.array(rp('/tmp/oo/overworld_normal.pal'),np.uint8)
MI={c:i for i,c in enumerate(' HDGTOCXwR')};MI['.']=99
def poly(shape,P):
    im=Image.new('L',(shape[1],shape[0]));ImageDraw.Draw(im).polygon([tuple(p) for p in P],fill=1);return np.array(im)>0
def ell(shape,x,y,rx,ry,rot=0):
    yy,xx=np.mgrid[0:shape[0],0:shape[1]];a=math.radians(rot);u=(xx-x)*math.cos(a)+(yy-y)*math.sin(a);v=-(xx-x)*math.sin(a)+(yy-y)*math.cos(a);return np.hypot(u/rx,v/ry)
def paint(k):
    s,n=k[0],k[1:];sp=SP[k];g,ln,o,bg=seg(k);shp=g.shape;M=np.zeros(shp,int);L2=ln.copy()
    for a in sp['r'].split():M[o==int(a[1:])]=MI[a[0]]
    if 'c' in sp:
        im=Image.fromarray(ln.astype(np.uint8)*255);d=ImageDraw.Draw(im)
        for q in sp['c']:d.line(cv(n,q),fill=255,width=2)
        L2=np.array(im)>0;l,_=label(~L2);ed=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1])
        for m,x,y in sp.get('s',[]):
            (x,y),=cv(n,[(x,y)]);v=l[int(y),int(x)]
            if v==0 or v in ed:print(k,'seed leaks',m,x,y,v);continue
            M[(l==v)&(M==0)]=MI[m]
    ins=np.zeros(shp,bool)
    for q in sp.get('p',[]):
        if q[1]=='ell':(x,y),=cv(n,[q[2][:2]]);r=ell(shp,x,y,q[2][2]*K,q[2][3]*K)<1;only=q[3]
        else:r=poly(shp,cv(n,q[1]));only=q[2] if len(q)>2 else None
        r&=~L2
        if only:r&=M==MI[only]
        else:r&=(M>0)
        M[r]=MI[q[0]]
    # leftovers: tiny gaps between lines take the material next to them
    M[(M==0)&L2&~ln]=0
    from scipy.ndimage import distance_transform_edt as dt
    sil=~bg if 'c' not in sp else ((M>0)|ln)
    miss=(M==0)&~ln&sil
    if miss.any():i=dt(M==0,return_indices=True)[1];M[miss]=M[i[0][miss],i[1][miss]]
    miss=(M==0)&L2&~ln
    if miss.any():i=dt(M==0,return_indices=True)[1];M[miss]=M[i[0][miss],i[1][miss]]
    M[M==99]=0
    # shade
    out=np.zeros(shp,np.uint8);d=7 if s!='0' else 6
    def off(m,dx,dy):
        r=np.zeros_like(m);H,W=m.shape;r[max(dy,0):H+min(dy,0),max(dx,0):W+min(dx,0)]=m[max(-dy,0):H-max(dy,0),max(-dx,0):W-max(dx,0)];return r
    yy,xx=np.mgrid[0:shp[0],0:shp[1]]
    for c,(lo,mi,hi) in dict(H=(5,6,7),D=(2,3,4),T=(8,9,10),O=(8,9,10),C=(15,15,7),X=(8,9,10),w=(4,5,5),G=(13,9,10)).items():
        m=M==MI[c]
        if not m.any():continue
        lit=m&~off(m,d//2+1,d//2+1);sha=m&~off(m,-d//2,-d)
        if c=='D':lit=m&~off(m,3,3);sha=m&~off(m,-2,-4)
        out[m]=mi
        if c=='G':
            w=np.sin((xx*.55+yy*1.0)*.21+1.2*np.sin(xx*.12+yy*.05));out[m]=np.where(w>.72,10,np.where(w>.05,9,np.where(w>-.55,8,13)))[m];st=np.abs(w+.62)<.16;out[m&st]=14;out[m&(np.abs(w+.62)<.07)]=15
            out[m&~off(m,3,3)]=10;continue
        if c in 'CX' :
            if c=='X':x0=xx[m].mean();out[m&(xx>x0)]=8;out[m&(xx<=x0)]=9;out[m&(xx<=x0)&(yy<yy[m].mean())]=10;out[m&(np.abs(xx-x0)<1.6)&(yy<yy[m].mean()+4)]=7
            continue
        out[sha]=lo;out[lit]=hi
    out[ln]=1
    for x,y,rx,ry,rot in sp.get('o',[]):
        (x,y),=cv(n,[(x,y)]);e=ell(shp,x,y,rx*K,ry*K,rot);u=e<=1;out[u]=11;out[u&(xx+yy<x+y-rx*K*.5)]=12;out[e<(.5 if rx<30 else .56)]=3
    if 'g' in sp:
        (x,y),=cv(n,[sp['g']]);q=np.hypot(xx-x,yy-y);out[q<6.5]=9;out[q<4.6]=10;out[q<2.6]=7
    out[(M==0)&~ln]=0
    return out,[cv(n,[e])[0] for e in sp.get('e',[])]
def show(A,Z=3):
    W=Image.new('RGB',(2700*Z//5,1240*Z//5*3),(120,176,120))
    for k,(a,e) in A.items():
        ox,oy=OF[k[1:]];P=PAL.copy();P[0]=(120,176,120);W.paste(Image.fromarray(P[a]).resize((a.shape[1]*Z,a.shape[0]*Z),0),(ox*Z//5,(oy+1240*int(k[0]))*Z//5))
    return W
if __name__=='__main__':
    A={k:paint(k) for k in SP};import pickle;pickle.dump(A,open('a.pkl','wb'));show(A).save('/tmp/fr/pt.png')
