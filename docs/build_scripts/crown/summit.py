# ---- the thousand steps: three long flights of stairs, and the GOLEMs like to roll down them
DOORS={}
land=blob(24,82,19,8,101,.05)|blob(24,66,17,14,102,.05)|blob(24,46,19,15,103,.05)|blob(24,26,17,14,104,.05)|blob(24,9,18,9.4,105,.05);ground(land,fall=96);g0,ga0,c0=P.g.copy(),P.ga.copy(),CLIFF.copy();out=~LAND
for i,y in enumerate((73.4,68.8,64,49.4,44,38.4,25.4,20,14.6)):
    q=np.random.RandomState(300+i);ph=q.rand(3)*6.28;f=y*16+10*np.sin(xx/70.+ph[0])+7*np.sin(xx/31.+ph[1])-np.abs(xx-24*16)*.05
    raised(land&(yy<f),22)
P.g[out]=g0[out];P.ga[out]=ga0[out];CLIFF[out]=c0[out]
FL=((62,76),(36,52),(12,28))                               # the flights: first row, row after the last
X0,X1=21,27
road(way([(24,88),(24,75)],1.3)|way([(24,62),(24,51)],1.3)|way([(24,36),(24,27)],1.3)|way([(24,12),(24,2)],1.3)|blob(24,57,6,2.6,111,.05)|blob(24,31.8,6,2.4,112,.05)|blob(24,80,6,2.4,113,.05)|blob(24,8.4,5,2,114,.05))
SW=[C(c) for c in('f0f0e8','d8d8d0','b8b8b0','888880','585850')]
ALC=[]
for a,b in FL:
    r=(slice(a*16,b*16),slice(X0*16,X1*16));t=(yy[r]-a*16)%8;P.g[r]=np.array(SW)[np.where(t<2,0,np.where(t<5,1,np.where(t<7,2,3)))];P.ga[r]=1
    for x in(X0*16,X1*16-1):P.g[a*16:b*16,x]=SW[4]
    CLIFF[a*16:b*16,(X0-1)*16:(X1+1)*16]=0;EDGE[a*16-20:b*16+20,(X0-1)*16:(X1+1)*16]=0;STAIR.append((X0,a,X1-X0,b-a))
    for x in(X0-1,X1):                                     # the wall beside the steps, with niches to stand in
        for y in range(a,b):
            r=(slice(y*16,y*16+16),slice(x*16,x*16+16));P.ga[r]=1
            if (y-a)%5==3:
                P.g[r]=C('c8c8b8');P.g[r][0]=SW[4];P.g[r][1:3]=SW[3];P.g[r][15]=SW[4];P.g[r][14]=C('a0a090');s_=0 if x<X0 else 15;P.g[r][:,s_]=SW[4];ALC.append((x,y));STAIR.append((x,y,1,1))
            else:
                P.g[r]=SW[0];P.g[r][:,0]=SW[4];P.g[r][:,15]=SW[4];P.g[r][:,1:3]='f' and C('f8f8f8');P.g[r][:,12:15]=SW[2];P.g[r][7]=SW[2];P.col[y,x]=1
STAT=trim2(raw(152,1982,184,2032));COL=trim2(raw(864,894,896,960));COLB=trim2(raw(911,960,942,1010));LAMP=trim2(raw(1008,1006,1024,1036))
def thing(k,x,by,w=1,over=None):
    put(k,x*16,by*16,over=(over if over is not None else max(0,(k[1].shape[0]-18)//8*8)),solid=0)
    for a in range(w):P.col[by-1,int(x-w/2)+a]=1
for a,b in FL:
    for x in(19.5,28.5):thing(STAT,x,b+1);
heath(blob(12,81,4,1.8,41),1);heath(blob(36,80,4,1.8,42),2);heath(blob(12,56,3.6,2,43),3);heath(blob(36,56,3.4,2,44),4);heath(blob(12,32,3.4,1.8,45),5);heath(blob(37,32,3,1.8,46),6);heath(blob(12,7,3,1.8,49),9)
for x,y in((14,58),(34,58),(15,33),(33,34),(17,9),(31,9)):thing(COL,x+.5,y)
def solid(x,y):P.col[y,x]=1
def rock_(x,y,i=0):put(S_[i],x*16+8,y*16+16,solid=0);solid(x,y)
q=np.random.RandomState(12);RC=ROAD.reshape(H,16,W,16).any((1,3));CC=CLIFF.reshape(H,16,W,16).any((1,3))|EDGE.reshape(H,16,W,16).any((1,3));GA=P.ga.reshape(H,16,W,16).all((1,3));QA=(P.qa|P.oa).reshape(H,16,W,16).any((1,3));done=[]
cand=[(x,y) for y in range(3,88) for x in range(2,46)];q.shuffle(cand)
for x,y in cand:
    if not(GA[y,x] and GA[y,x+1]) or CC[max(0,y-1):y+2,x-1:x+3].any() or RC[y-3:y+2,x-1:x+3].any() or HEATH[y-1:y+1,x:x+2].any() or QA[y-3:y+1,x-1:x+2].any() or P.col[y,x] or P.col[y,x+1] or 18<x<29:continue
    if any(abs(x-a)<3 and abs(y-b)<5 for a,b in done) or any(abs(x-a)<4 and abs(y-b)<2 for a,b in done):continue
    done.append((x,y))
for x,y in sorted(done,key=lambda v:v[1]):
    if (x*7+y*3)%7==0:rock_(x,y,0)
    else:k=(PINE,PINW)[(x*3+y*5)%2];put(k,x*16+8,y*16+16,over=(k[1].shape[0]-20)//8*8,solid=0);solid(x,y)
for a,b in FL:                                             # the terraces beside the steps are only to look at
    P.col[a+3:b-2,:X0-1]=1;P.col[a+3:b-2,X1+1:]=1
