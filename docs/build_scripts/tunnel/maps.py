from art import *;import art,picmap
def tun(TL=14):
    st=[];KS=[]
    for l,d in(((),0),('R',0),('Y',0),('B',0),('RYB',0),('RYB',1)):art.ST.clear();a,K=tunnel(l,d);st.append((a,K))
    SF=[steam(f,art.ST[0]) for f in range(8)]
    ys,xs=np.nonzero(st[0][1]==1);T0=(xs.min(),ys.min())
    def origin(s,k,x,y):
        if k==0:return T0
        yy=y
        while st[0][1][(yy-1)*16,x*16]==2:yy-=1
        return x*16,yy*16
    door={(26,6),(27,6)}
    walk=lambda s,x,y:(x,y) in FLOOR-SOL or s==5 and (x,y) in{(26,5),(27,5)}
    beh=lambda s,x,y:'MB_NON_ANIMATED_DOOR' if s==5 and (x,y) in{(26,5),(27,5)} else 'MB_SOUTH_ARROW_WARP' if y==27 and 20<=x<=22 else 'MB_CAVE' if (x,y) in FLOOR-SOL and y<27 else 'MB_NORMAL'
    return picmap.make(st,[TURB,SF],origin,walk,beh,C('181a20'),limit=TL)
def old(LL=18):
    a,K=lab();a2,_=lab(True);o={k:(np.nonzero(K==k)[1].min(),np.nonzero(K==k)[0].min()) for k in(1,2,3)}
    def origin(s,k,x,y):return o[k+1] if k!=1 else (x*16,o[2][1])
    A_=[FIELD[f].copy() for f in range(4)];m=np.hypot((np.mgrid[:48,:32][1]-15.5)/15.6,(np.mgrid[:48,:32][0]-23.5)/23.6)<1
    for q in A_:q[~m]=art.UND[0][~m]
    beh=lambda s,x,y:'MB_SOUTH_ARROW_WARP' if y==14 and x in(9,10) else 'MB_NORMAL'
    return picmap.make([(a,K),(a2,K)],[REEL,CRT,A_],origin,lambda s,x,y:(x,y) in LFLOOR-LSOL,beh,C('181418'),limit=LL)
