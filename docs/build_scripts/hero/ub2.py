from ub import *
F4=WB[:,256:320]
def head2(streak=True):
    g=np.zeros((64,64),int)
    for y in range(0,26):
        for x in range(0,52):
            if U[y,x]:g[y,x]=MAPH[int(U[y,x])]
    for y in range(26,34):
        for x in range(20,48):
            v=int(F4[y+7,x-3]) if 0<=x-3 else 0
            if v in(1,2,3,6):g[y,x]=MAPH[v]
    for y,x in((26,49),(27,48),(28,47),(29,45),(30,44),(31,43),(32,42)):   # jaw line
        pass
    H=np.isin(g,(H2,H3))
    # jaw outline: darker skin along the lower right edge of the chin
    for y in range(27,34):
        xs=[x for x in range(36,50) if g[y,x] in(S0,S1,S2)]
        if xs and y>=29 and g[y,xs[-1]]!=S0:g[y,xs[-1]]=S0
    for x,y in((41,33),(42,33),(43,33),(40,33)):
        if g[y,x]==S0:g[y,x]=0
    # soft outline for the hair where it only had brown
    solid=np.pad(g>0,1);inn=solid[:-2,1:-1]&solid[2:,1:-1]&solid[1:-1,:-2]&solid[1:-1,2:]
    g[H&~inn&(np.arange(64)[:,None]<27)]=H1
    if streak:
        A=[(43,10),(44,11),(45,12),(46,13),(46,14),(47,15),(47,16),(48,17),(48,18)]
        B=[(40,13),(39,14),(38,15),(38,16),(37,17),(37,18),(37,19),(37,20),(38,21),(38,22)]
        for P in(A,B):
            for i,(x,y) in enumerate(P):
                if g[y,x] in(H1,H2,H3):g[y,x]=T2 if i in(0,len(P)-1) else T3
                if 0<i<len(P)-1 and g[y,x-1] in(H1,H2,H3):g[y,x-1]=T2
    return g
def frames(streak=True):
    h=head2(streak);Bd,O=bodies();o=[]
    for i in range(4):
        g=Bd[i].copy();dx,dy=O[i];B0=g.copy()
        for y,x in zip(*np.where(h>0)):
            X,Y=x+dx,y+25+dy
            if 0<=X<87 and not(y>=27 and B0[Y,X] in(T1,T2,T3)):g[Y,X]=h[y,x]
        # neck: close any gap between head and hood
        for x in range(25+dx,44+dx):
            col=[y for y in range(48+dy,62+dy) if g[y,x]>0]
            for a,b in zip(col,col[1:]):
                if b-a>1 and b-a<7:
                    for y in range(a+1,b):g[y,x]=S0 if x>31+dx else (H1 if x<=26+dx else H2)
        c=CX['mb'][i];o.append(g[25:89,c:c+64])
    return o
if __name__=='__main__':
    L=frames();W_=Image.new('RGB',(1340,1000),(120,150,170));q=np.array([(120,150,170)]+BOY[1:],np.uint8)
    for i,g in enumerate(L):W_.paste(Image.fromarray(q[g]).resize((320,320),0),(i*335,0))
    W_.paste(Image.fromarray(q[L[0]]).resize((640,640),0),(0,340));W_.paste(Image.fromarray(q[L[3]]).resize((640,640),0),(660,340))
    W_.save('/tmp/fr/ub.png')
