from core import *
import core
src=open('../coast/route.py').read();exec(src[src.index('def verts'):src.index('def route()')])
WW,HH=72,46
flowers()
def fixdiag(sd,sea):                                    # no sand corners that touch only at a point
    for _ in range(6):
        ch=0;U=(sd|sea)&nd.binary_dilation(sd,np.ones((3,3)))
        for y in range(sd.shape[0]-1):
            for x in range(sd.shape[1]-1):
                q=[(y,x),(y,x+1),(y+1,x),(y+1,x+1)];u=[bool(U[c]) for c in q]
                if u in([True,False,False,True],[False,True,True,False]):
                    for c,k in zip(q,u):
                        if not k and not sea[c]:sd[c]=1;U[c]=1;ch=1;break
        if not ch:break
    return sd
def route():
    W,H=WW,HH;t=new(W,H);t.taken=set()
    S1=lambda x,a,b:1/(1+np.exp(-(x-a)/b))
    coast=lambda x:19.4+17.5*S1(x,16.5,2.0)*(x>9)+1.1*np.sin(x*.5)*(x>12)+1.5*S1(x,52,3)+np.minimum(4.2+0*x,14*S1(x,58.5,.8))+12*S1(x,60.2,.35)
    win=lambda y:1-np.exp(-((y-14)/4.2)**4)              # the river swings, but runs straight under the bridge
    cen=lambda y:37+win(y)*(2.6*np.sin(y*.27+.4))
    half=lambda y:4.3+.9*np.sin(y*.5)*win(y)+(1.1 if 8<y<20 else 0)+4.2*np.exp(-((y-27.5)/4.2)**2)+max(0,y-33)*.8
    isle=lambda x,y:((x-cen(27)-.4)/(4.4+.7*np.sin(y*1.9)))**2+((y-27.4)/(3.4+.8*np.sin(x*1.3)))**2<1
    riv=lambda x,y:abs(x-cen(y))<=half(y) and y<40 and not isle(x,y)
    a1=along([(0,15),(5,15),(9,14.2),(14,12.7),(19,13.6),(24,15.3),(30,15)],1.25);a2=along([(43,15),(48,15.2),(51.5,17.5),(53.5,21.3),(58,24.2),(64,24.6),(73,25)],1.45);a3=along([(50,15.4),(52,12.5),(54,11.2)],.9)
    road=lambda x,y:(y==15 if x<=8 else a1(x,y)) if x<=30 else (a2(x,y) or a3(x,y) or (14<=y<=16 and 43<=x<=46))
    sea=smooth(verts(W,H,lambda x,y:y>=coast(x) or riv(x,y)))
    beach=nd.binary_dilation(verts(W,H,lambda x,y:y>=coast(x)),np.ones((3,3)),iterations=1)|verts(W,H,lambda x,y:y>=coast(x)-1.8+.8*np.sin(x*.7) and x>9)
    br=verts(W,H,lambda x,y:14<=y<=16 and (x<=31 or x>=43))
    sd=smooth((beach&verts(W,H,lambda x,y:not (27<x<48 and y<33)))|(verts(W,H,road)&~nd.binary_dilation(sea,np.ones((3,3))))|(br&verts(W,H,road)))
    sea&=~(br&verts(W,H,road));t.skip={(x,y) for x in range(29,45) for y in range(10,18) if x in(29,30,31,42,43,44)} if 0 else set()
    sd=fixdiag(sd,sea);t.terrain(sd,sea);t.sea=sea
    tk=lambda a,b,c,d:t.taken.update((x,y) for x in range(a,c+1) for y in range(b,d+1))
    tk(28,9,46,18);t.beh.update({(x,y):'MB_NORMAL' for x in range(29,45) for y in range(10,18)});t.add('bridge',29,10,dx=0,dy=8,over=0,solid=True,open_=[(i,j) for i in range(16) for j in(3,4,5)])
    # a ridge comes out of the woods, and a bluff looks over the sea
    m=np.zeros((H,W),bool)
    for x,b in {**{x:7 for x in range(14,17)},**{x:9 for x in range(17,22)},**{x:10 for x in range(22,26)},**{x:8 for x in range(26,29)}}.items():m[:b+1,x]=1
    ridge(t,m,[(18,9)])
    m2=np.zeros((H,W),bool)
    for y,(a,b) in {21:(20,24),22:(18,26),23:(18,27),24:(17,27),25:(17,26),26:(19,26),27:(19,25)}.items():m2[y,a:b+1]=1
    m2=nd.binary_opening(m2,np.ones((2,2)));ridge(t,m2,[(21,27)])
    # the camp
    t.add('tent',48,4,dx=6,dy=4,over=2);tk(47,4,52,9);t.add('logs',52,6,dx=4,dy=8,over=0);tk(47,6,56,12);t.add('stump',55,7,dx=2,dy=0,over=0)
    t.taken|={(55,9),(55,10)}
    # willows
    for x,y in((int(cen(27))-2,20),(46,17),(47,28),(60,28),(9,4) if 0 else (27,18) if 0 else (62,9)):t.add('willow',x,y,over=6);tk(x-1,y,x+5,y+6)
    # farmland starts along the road
    t.add('wheatS',65,28,over=0);tk(64,27,71,33);t.add('sunS',57,19,dx=1,dy=0,over=1);tk(57,19,62,21);t.add('sunS',64,20,dx=1,dy=0,over=1);tk(64,20,69,22)
    t.add('fh3',65,27,dx=0,dy=2,over=0);t.add('fh3',68,27,dx=0,dy=2,over=0)
    blob(t,7.5,10.3,4.6,1.8,1);blob(t,24.5,19.0,2.6,.9,2);blob(t,12.5,20,3.2,2.2,5);blob(t,49.5,25,3.4,2.6,3);blob(t,55,33.5,4.6,2.3,4);blob(t,60,13.5,3.6,2.6,8);blob(t,22,25,2.4,1.1,9);blob(t,cen(27)+.2,28.2,2.6,1.1,7);blob(t,20.5,5.5,3,1.4,6);blob(t,66,15,2.8,1.6,10)
    slim(t,(2,11),(12,9),(27,11),(47,24),(57,27),(70,18),(22,31),(53,28),(10,17) if 0 else (26,29),(64,17),(3,17) if 0 else (17,17))
    for k,l in(('fl4',((51,20),(52,21),(60,17),(61,18),(49,30),(54,30),(68,24+12) if 0 else (66,18))),('fl5',((50,21),(63,17),(48,11),(58,31),(70,26) if 0 else (52,31))),('fl6',((47,21),(56,15),(57,16),(62,33),(51,36)))):
        for x,y in l:
            if t.g[y,x]==0 and (x,y) not in t.taken and (y,x) not in t.special:t.add(k,x,y,over=0,solid=False);t.taken.add((x,y))
    one(t,2,(11,16),(20,18),(28,20),(24,30),(16,28) if 0 else (18,29),(46,30),(59,34),(63,26) if 0 else (55,17),(70,23),(58,36),(4,17),(13,17));one(t,319,(10,11),(16,18),(46,32),(63,14));one(t,51,(46,13),(56,27) if 0 else (55,26))
    one(t,94,(20,40),(25,41),(47,41),(12,34),(6,27),(35,41),(30,37),(55,41),(49,40),(46,42),(52,43),(48,44))
    for x,y in((28,41),(8,36),(52,41),(4,31)):
        for k,i in enumerate((112,113,120,121)):t.put(x+k%2,y+k//2,i,1)
    c5=int(round(cen(5)))
    for x in range(c5-3,c5+3,2):
        for k,i in enumerate((112,113,120,121)):t.put(x+k%2,5+k//2,i,1)
    for q in((-1,0),(-1,4),(-1,8),(23,23),(66,11),(68,14),(53,33) if 0 else (62,35),(49,33)):t.tree(q)
    up=lambda x,y:y<=(3 if 14<=x<=28 else 8 if x<14 else 7)
    forest(t,lambda x,y:x<71 and (up(x,y) and not (45<=x<=57 and y>4) and not(29<=x<=32 and y>6) or (x>57 and y<9) or (x>66 and y<13) or (x>63 and y>35)),lambda x,y:(9<y<33 and x<60) or (y>=33 and x<64) or (x<14 and y>7))
    t.shut|={(x,y) for x in range(29,46) for y in(3,4,5,6)}|{(x,y) for x in range(46,55) for y in range(40,46)}|{(x,y) for x in range(55,72) for y in range(39,46)}|{(x,y) for x in range(69,72) for y in range(36,46)}|{(x,y) for x in range(72) for y in range(3)}
    t.cen=cen;t.fire=(55,9);return t,sd,sea
def valley(t):                                          # everything from the middle of the river on
    land=(np.asarray(t.d)&1023)!=97;land[9:18,30:44]=False;l,n=nd.label(land,np.ones((3,3)));golden(t,land&(l!=l[14,0]))
    m=np.zeros((HH,WW),bool);m[9:18,37:44]=1;golden(t,m)
