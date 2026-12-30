from core import *
def verts(w,h,f):return np.array([[bool(f(x,y)) for x in range(w+1)] for y in range(h+1)])
def smooth(v):
    for _ in range(8):
        ch=False
        for y in range(v.shape[0]-1):
            for x in range(v.shape[1]-1):
                a,b,c,d=v[y,x],v[y,x+1],v[y+1,x],v[y+1,x+1]
                if a==d and b==c and a!=b:v[y:y+2,x:x+2]=True;ch=True
        if not ch:break
    return v
def new(W,H):t=Town(W,H);t.special={};t.plank={};t.warn=[];return t
def blob(t,cx,cy,rx,ry,seed=0):                        # tall grass with a soft outline
    c=set()
    for y in range(int(cy-ry)-1,int(cy+ry)+2):
        for x in range(int(cx-rx)-1,int(cx+rx)+2):
            if ((x-cx)/rx)**2+((y-cy)/ry)**2+.16*np.sin(x*2.1+seed)+.14*np.sin(y*1.7+seed*2)<1:c.add((x,y))
    c={q for q in c if 0<=q[0]<t.w and 0<=q[1]<t.h and t.g[q[1],q[0]]==0 and q not in t.taken}
    for _ in range(3):c={q for q in c if sum((q[0]+a,q[1]+b) in c for a,b in((1,0),(-1,0),(0,1),(0,-1)))>=2}
    t.grass(c);t.taken|=c;return c
def room(t,x,y,tall=0):                                # the nearest whole piece of lawn: no green squares on the sand
    f=lambda a,b:0<=a<t.w and 0<=b<t.h and t.g[b,a]==0 and (a,b) not in t.taken and (b,a) not in t.special
    if not 0<=x<t.w:return x,y
    c=[(abs(a)+abs(b),a,b) for a in range(-3,4) for b in range(-2,3) if f(x+a,y+b) and (not tall or f(x+a,y+b+1))]
    if not c:return x,y
    _,a,b=min(c);return x+a,y+b
def slim(t,*l):                                        # conifer: tip and foot
    for x,y in l:
        x,y=room(t,x,y,1);t.put(x,y,56,0);t.put(x,y+1,57,1);t.taken|={(x,y),(x,y+1)}
def one(t,i,*l,col=1):
    for x,y in l:
        if i in(2,3,4,5,6):x,y=room(t,x,y)
        t.put(x,y,i,col);t.taken.add((x,y))
def plank(t,x0,y0,x1,y1,end=True,skip=()):
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if (x,y) in skip:continue
            t.plank[x,y]=('t' if y==y0 and y0!=y1 and 0 else 'b' if y==y1 and end else 'm')+('l' if x==x0 else 'r' if x==x1 else 'c')
def forest(t,cells,clear,phase=0):                             # fill with whole trees, staggered rows, wherever there is room
    busy=np.zeros((t.h+4,t.w+4),bool)
    for y in range(t.h):
        for x in range(t.w):
            if t.g[y,x]!=0 or (y,x) in t.special or (x,y) in t.taken or clear(x,y):busy[y+2,x+2]=1
    for x,y in t.tr:busy[y+1:y+4,x+2:x+4]=1
    for r,y in enumerate(range(0,t.h+2,2)):
        for x in range(-1+((r+phase)%2),t.w,2):
            if not cells(x,y) or not cells(x+1,y):continue
            yy,xx=y+2,x+2
            if busy[max(0,yy):yy+2,max(0,xx):xx+2].any():continue
            t.tree((x,y))
def route():
    W,H=52,62;t=new(W,H);t.taken=set()
    def path(x,y):
        c=18.5+(-5*min(1,max(0,(y-4)/6.)) if y<15 else -5+10*min(1,(y-15)/6.));return y<=27 and ((18<=x<=19) if y<=1 else c-1.5<=x<=c+1.5)
    coast=lambda y:38.5-14.5/(1+np.exp(-(y-34)/3.6))+1.2*np.sin(y*.55)+(0 if y<47.5 else (y-47.5)*2.6)
    inland=lambda y:21-9.5/(1+np.exp(-(y-35)/4.))+1.0*np.sin(y*.62+1)
    seaf=lambda x,y:y>=20 and x>=coast(y)+(0 if y>24 else (24-y)*1.5)
    def sandf(x,y):
        if path(x,y):return True
        if y>49:return 12<=x<=15 or (x>=coast(y)-3.2) or (y<54 and 12<=x<=12+(54-y)*3.2 and x<=coast(y))
        if y>=24 and inland(y)+max(0,(27-y))*1.2<=x<=coast(y)+3 and x>=coast(y)-(3+max(0,y-23)*1.9):return True
        return False
    # a creek runs in from the west and meets the sea under a footbridge
    creek=lambda x,y:(5<=x<=30 and abs(y-(44.5+.9*np.sin(x*.5)))<=1.6) or ((x-6.5)/3.6)**2+((y-44.8)/2.7)**2<1
    sea=smooth(verts(W,H,lambda x,y:seaf(x,y) or creek(x,y)));sd=smooth(verts(W,H,sandf)|(nd.binary_dilation(sea,np.ones((3,3)))&verts(W,H,lambda x,y:x>=inland(y)-1 or y<42)));sd=sd&verts(W,H,lambda x,y:x>=11 or y<40 or y>50)
    t.terrain(sd,sea);t.sea=sea
    plank(t,15,42,17,47,end=False)
    # the overlook: a hill west of the road with a view over the water
    t.hill2(3,17,12,25,6,('a','b','c','d'))
    for y in range(17,26):
        for x in range(3,13):t.taken.add((x,y))
    t.hill2(27,5,38,13,31,('a','b','c','d'))
    for y in range(5,14):
        for x in range(27,39):t.taken.add((x,y))
    # plants
    blob(t,24.5,6.5,3.2,2.8,1);blob(t,7,11,3.6,2.4,2);blob(t,23.5,17.5,3.4,2.2,3);blob(t,33,17.2,3.2,1.6,5);blob(t,7,31.5,3.8,3.2,4);blob(t,5.5,51.5,3.4,3.,6)
    slim(t,(15,19),(19,22),(14,24),(22,1),(22,12),(12,12),(28,2),(13,28),(4,28),(10,36),(5,38),(11,51),(3,49),(10,57),(26,20),(37,16))
    one(t,3,(16,22),(17,22),(15,2),(24,13),(9,28),(8,37));one(t,4,(16,23),(15,22),(15,3),(25,13),(10,29),(33,7));one(t,5,(11,8),(26,14),(8,36),(30,8),(9,52));one(t,6,(17,23),(15,27),(23,11),(12,30),(4,37),(36,11),(10,53))
    one(t,2,(14,20),(18,25),(14,1),(11,27),(12,34),(2,36),(11,54),(29,16));one(t,319,(28,3),(9,34),(2,52));one(t,51,(21,3),(18,28))
    one(t,94,(36,33),(31,38),(39,28),(33,46),(40,41),(42,51))
    for x,y in((38,36),(37,43),(41,47)):
        for k,i in enumerate((112,113,120,121)):t.put(x+k%2,y+k//2,i,1)
    for q in((4,20),(9,19),(34,9)):t.tree(q)
    lake=mapr.Map('LAYOUT_EVERMERE_LAKESIDE');tr=[]                 # trees that start on the lakeside end here
    for x in range(lake.w):
        k=int(lake.d[-1,x])&1023;e=[int(v) for v in (lake.P if k<512 else lake.S).meta[k%512*12:][:12]]
        if 0x7005 in e or 0x7006 in e:tr.append((x,0))
        elif 0x700d in e or 0x700e in e:tr.append((x,-1))
    print('lake trees',tr)
    for q in tr:t.tree(q)
    forest(t,lambda x,y:(y>0 or x>=42) and (x<3 or (x>40 and y<20) or y<1 or (y>54 and x<8) or (y>=60 and x<11) or (x<9 and y<8) or (20<x and y<4) or (x>38 and y<19) or (x>17 and y>55) or (x>38 and y>53)),lambda x,y:(16<=x<=21 and y<3) or (10<=x<=16 and y>52))
    # beach
    t.shut|={(x,y) for x in range(30,52) for y in(0,1)}|{(x,y) for x in range(44,52) for y in range(14,21)}|{(x,y) for x in range(44,52) for y in range(56,62)}
    for x,y in((16,44),):pass
    t.add('crates',35,24,dx=0,dy=0,over=1) if 0 else None
    t.add('boatB',34,40,dx=0,dy=0,over=1);one(t,319,(19,43)) if 0 else None
    for x,y in((24,26),(33,24),(21,33),(20,38),(19,48),(18,50) if 0 else (24,51),(43,15),(40,52)):t.add('palm',x,y,dx=6,dy=9,over=3)
    t.add('umbR',29,28,over=1);t.add('umbB',17,36,over=1);t.add('umbR',16,50,over=1)
    return t,sd,sea
