from head import *
F=np.load('mb.npy')
lut=np.array([0,OUT,H1,C1,C2,C3,T1,T2,T3,T1,T2,T3,S0,S1,S2,S3])
def headpatch():
    """drawn 2px lower than the source frames so the taller hair fits"""
    f=np.zeros((64,64),int);f[2:]=F[0][:62];g=np.zeros((64,64),int);keep=np.zeros((64,64),bool)
    for y in range(18,32):
        for x in range(30,48):
            if f[y,x] in(12,13,14,15):keep[y,x]=1
    for y,x0,x1 in((18,36,44),(19,34,44),(20,35,44),(21,34,44),(22,38,44)):
        for x in range(x0,x1):
            if f[y,x]:keep[y,x]=1
    g[keep]=lut[f][keep]
    for v in(9,10,11):g[keep&(f==v)]=W
    for y,x1 in((14,43),(15,44),(16,44),(17,43)):
        for x in range(34,x1):
            if g[y,x]==0:g[y,x]=S2
    M=hair(g)
    def L(*a,**k):
        nonlocal M;M=M|lock(g,*a,**k)
    C=(T1,T2,T3)
    L((29,14),(36,17),(33,28),(28,23),(36,23))          # sideburn
    L((38,8),(41,11),(35,23),(33,14),(38,18),cols=C,hl=.5)  # cyan, side bang
    # front of the fringe, placed by hand: x 37..48
    A={ 9:'...22TC31o..',
       10:'...222CT21o.',
       11:'...322CTt2o.',
       12:'...3222CTto.',
       13:'...2322CTto.',
       14:'...2222.CTto',
       15:'...12122CTto',
       16:'..1.s1ssoCTo',
       17:'....sssooCTo',
       18:'........oCTo',
       19:'.........oto',
       20:'..........o.'}
    D={'o':OUT,'1':H1,'2':H2,'3':H3,'t':T1,'T':T2,'C':T3,'s':S2,'k':S0,'_':0}
    HAND=np.zeros((64,64),bool)
    for y,r in A.items():
        for i,c in enumerate(r):
            x=37+i
            if c!='.':g[y,x]=D[c];M[y,x]=False;HAND[y,x]=True
    solid=g>0
    e=M&~(sh(solid,1,0)&sh(solid,-1,0)&sh(solid,0,1)&sh(solid,0,-1))
    e[0]=False
    g[e]=OUT
    return g
def body(k):
    f=np.zeros((64,64),int);f[2:]=F[k][:62];return f,lut[f].copy()
OFF=[(0,0),(1,2),(10,0),(-8,1)]
HP=None
def frame(k):
    global HP
    if HP is None:HP=headpatch()
    f,g=body(k);dx,dy=OFF[k]
    # remove the old head (exact match of frame 0's head)
    f0=np.zeros((64,64),int);f0[2:]=F[0][:62]
    for y in range(0,29):
        for x in range(8,48):
            if f0[y,x]:
                Y,X=y+dy,x+dx
                if 0<=X<64 and f[Y,X]==f0[y,x]:g[Y,X]=0
    # no emblem on the back: refill with the jacket cloth
    EM=[(24,42,36,59),(25,46,40,63),(28,42,38,60),(0,0,-1,-1)][k]
    for y in range(EM[1],EM[3]+1):
        for x in range(EM[0],EM[2]+1):
            if f[y,x] in(6,7,8):
                r=[f[y,q] for q in range(x,EM[2]+4) if q<64 and f[y,q] in(3,4)]
                g[y,x]=C2 if y<EM[1]+4 or (r and r[0]==4) else C1
    if k==0:                                    # the ball between his hands is white
        for y in range(32,39):
            for x in range(47,53):
                if f[y,x] in(9,10,11):g[y,x]=W
    if k==3:                                    # dark tee under the open hoodie
        for y in range(38,64):
            for x in range(16,28):
                if f[y,x] in(6,7,8):g[y,x]={6:OUT,7:H1,8:C1}[f[y,x]]
    for y in range(64):
        for x in range(64):
            if HP[y,x] and 0<=x+dx<64 and 0<=y+dy<64:g[y+dy,x+dx]=HP[y,x]
    return g
def show(gs,p,z=9):
    n=len(gs);W_=Image.new('RGB',(64*z*n+10*(n-1),64*z),(255,255,255))
    pal=np.array([(150,160,170)]+PAL[1:],np.uint8)
    for i,g in enumerate(gs):W_.paste(Image.fromarray(pal[g]).resize((64*z,64*z),0),(i*(64*z+10),0))
    W_.save(p)
if __name__=='__main__':
    show([frame(0),frame(1)],'/tmp/fr/b1.png',13);show([frame(k) for k in range(4)],'/tmp/fr/b4.png',7)
    # comparison picture: before (what the game has now) / after, at game-like scale
    from PIL import ImageDraw as D_
    old=Image.open('/home/claude/repo/graphics/trainers/back_pics/brendan.png').convert('RGB');z=5
    W_=Image.new('RGB',(64*z*4+50,64*z*2+70),(24,28,40));d=D_.Draw(W_);pal=np.array([(120,150,170)]+PAL[1:],np.uint8)
    bg=np.array(old)[0,0]
    for k in range(4):
        o=np.array(old.crop((0,64*k,64,64*k+64)));o[(o==bg).all(2)]=pal[0]
        W_.paste(Image.fromarray(o).resize((320,320),0),(10+k*330-(k*0),30))
        W_.paste(Image.fromarray(pal[frame(k)]).resize((320,320),0),(10+k*330,380-0))
    W_.save('/tmp/fr/pil.png')
