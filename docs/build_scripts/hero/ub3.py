from ub2 import *
from fin import squash,fit
GB=np.load('gb0.npy');GF=np.load('gf.npy');BF=np.array(Image.open('wf.png'))
GP=list(GIRL);GP[5]=(124,88,108)     # girl: 4th hair shade instead of red
BP=list(BOY)
def girlhead():
    M={2:R,4:H3,5:H2,6:H1,8:OUT,15:OUT,3:S0,14:S1,1:S2,7:T2,13:T1,9:W,10:C3,11:W,12:C2}
    g=np.zeros((64,64),int)
    for y in range(3,37):
        for x in range(0,44):
            v=int(GB[y,x])
            if not v:continue
            if y>=33 and v in(7,9,10,11,12,13):continue
            if y>=34 and x>24 and v not in(1,3,14):continue
            if y>=36 and v==15:continue
            g[y,x]=M[v]
    # dyed ends of the ponytail
    for y in range(24,36):
        for x in range(0,24):
            if x+ (35-y)*.9<9.5+(3 if y>31 else 0):g[y,x]={R:T3,H3:T2,H2:T1}.get(g[y,x],g[y,x])
    for x,y in((35,12),(34,13),(33,14),(33,15),(32,16),(32,17),(31,18),(31,19)):
        if g[y,x] in(R,H3,H2):g[y,x]=T3
        if g[y,x+1] in(R,H3,H2):g[y,x+1]=T2
    return g
def fronthead(k):
    g=np.zeros((80,80),int)
    if k=='mf':
        M={1:S2,2:S1,3:S0,4:H3,5:H2,6:H1,15:OUT,11:W,12:W,13:C1,14:OUT,7:H2,8:H1,9:S1,10:S0};G=BF;dx,dy=11,6
        ok=lambda x,y,v:(y<=11) or (y<=13 and x<=34) or (y==14 and 22<x<34) or (y==15 and 23<x<32 and v in(1,2,3,6,11)) or (y==16 and v in(1,2,3) and 24<x<31)
        S=[((30,6),T2),((31,7),T3),((32,8),T3),((32,9),T3),((33,10),T2),((25,8),T2),((24,9),T3),((23,10),T3),((23,11),T2)]
    else:
        M={1:S2,2:S1,3:S0,4:H3,5:H2,6:H1,15:OUT,11:W,12:C3,13:C2,14:C1,7:T2,8:T1,9:T3,10:T2};G=GF;dx,dy=16,-1
        ok=lambda x,y,v:(y<=20 and x<=42) or (y in(21,22) and 22<x<32 and v in(1,2,3,11))
        S=[((26,10),T2),((25,11),T3),((24,12),T3),((23,13),T3),((23,14),T3),((22,15),T2),((37,18),T3),((38,18),T3),((37,19),T2),((38,19),T2),((39,18),T2),((36,18),T2)]
    for y in range(24):
        for x in range(G.shape[1]):
            v=int(G[y,x])
            if v and ok(x,y,v) and 0<=y+dy:g[y+dy,x+dx]=M[v]
    for (x,y),c in S:
        if g[y+dy,x+dx] in(H1,H2,H3):g[y+dy,x+dx]=c
    return g
def front(k):
    fn,ls=LAY[k];L=[fn(l) for l in ls[:3]];g=np.zeros((80,80),int)
    for kd,a in zip(('base','jean','hood'),L):
        for y,x in zip(*np.where(a[...,3]>0)):
            if kd=='base' and y<21 and 28<x<56:continue
            g[y,x]=cls(kd,tuple(a[y,x,:3].tolist()))
    if k=='ff':g[g==R]=T2
    h=fronthead(k);g[h>0]=h[h>0]
    for x in (range(37,46) if k=='mf' else range(41,47)):   # neck
        col=[y for y in range(17,28) if g[y,x]>0]
        for a,b in zip(col,col[1:]):
            if 1<b-a<6:g[a+1:b,x]=S0
    return fit(squash(g,64,48 if k=='mf' else 44,68))
def girlframes():
    h=girlhead();Bd,O=bodies('fb');o=[]
    for i in range(4):
        g=Bd[i].copy();g[g==R]=T2;dx,dy=O[i];B0=g.copy()
        for y,x in zip(*np.where(h>0)):
            X,Y=x+9+dx,y+23+dy
            if 0<=X<87 and not(y>=30 and x>14 and B0[Y,X] in(T1,T2,T3)):g[Y,X]=h[y,x]
        for x in range(29+dx,45+dx):
            col=[y for y in range(48+dy,64+dy) if g[y,x]>0]
            for a,b in zip(col,col[1:]):
                if 1<b-a<8:g[a+1:b,x]=S0 if x>33+dx else H1
        c=[7,0,5,13][i];c=max(0,min(c,87-64));o.append(g[28:92,c:c+64])
    return o
if __name__=='__main__':
    B={'mb':(frames(),BP),'fb':(girlframes(),GP)};F={'mf':(front('mf'),BP),'ff':(front('ff'),GP)}
    W_=Image.new('RGB',(1340,1060),(120,150,170))
    def put(g,x,y,z,p):
        q=np.array([(120,150,170)]+p[1:],np.uint8);W_.paste(Image.fromarray(q[g]).resize((g.shape[1]*z,g.shape[0]*z),0),(x,y))
    for r,k in enumerate(('mb','fb')):
        for i,g in enumerate(B[k][0]):put(g,i*200,r*200+10,3,B[k][1])
        put(B[k][0][0],820,r*330+0,5,B[k][1])
    put(F['mf'][0],0,420,6,BP);put(F['ff'][0],400,420,6,GP);put(F['mf'][0],880,700,3,BP);put(F['ff'][0],1080,700,3,GP)
    W_.save('/tmp/fr/ub3.png')
    import pickle;pickle.dump((B,F),open('fin.pkl','wb'))
    def save(g,pal,p):
        im=Image.fromarray(g.astype(np.uint8),'P');im.putpalette(sum(map(list,pal),[])+[0]*(768-48));im.save(p,bits=4)
    R_='/home/claude/repo/graphics/trainers/'
    for n,b,f,p in(('brendan','mb','mf',BP),('may','fb','ff',GP)):
        save(np.concatenate(B[b][0]),p,R_+'back_pics/%s.png'%n);save(F[f][0],p,R_+'front_pics/%s.png'%n)
        open(R_+'palettes/%s.pal'%n,'w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in p))
