# coloured light on the ground around the crystals: floor, violet, pink, amber, water green
P_G=5;u,n_=np.unique(FL.reshape(-1,3),axis=0,return_counts=True);cen=kmeans2(np.repeat(u.astype(float),n_,0),3,minit='++',seed=1)[0];cen=cen[np.argsort(cen.sum(1))];FI=((FL[:,:,None].astype(float)-cen[None,None])**2).sum(3).argmin(2)
TINTS=[(1,1,1,0,0,0),(1.0,.92,1.0,8,2,36),(1.05,.90,.96,27,0,18),(1.08,1.0,.80,24,14,0),(.86,1.05,1.05,-2,16,24)]
PG=np.array([[0,0,0]]+[[np.clip(cen[i][j]*T_[j]+T_[3+j],0,255)//8*8 for j in range(3)] for T_ in TINTS for i in range(3)]);k.pal[P_G]=PG;k.used[P_G]=15
yy_,xx_=np.mgrid[:H*16,:W*16];TM=np.zeros((H*16,W*16),int);bay=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16.;BY=np.tile(bay,(H*4,W*4));best=np.zeros_like(BY)
for x,y,r,t in GL:
    v=np.clip((1.25-np.sqrt((xx_-x)**2+((yy_-y)*1.35)**2)/r)*1.15,0,1);z=v>best;best[z]=v[z];TM[z&(v>BY)]=t;TM[z&(v<=BY)]=0
v=np.clip(1-nd.distance_transform_edt(~LM)/20.,0,1)*.95;z=v>best;TM[z&(v>BY)]=4;TM[z&(v<=BY)]=0
for y in range(H):
    for x in range(W):
        if not F[y,x] or k.att[y,x]:continue
        t=TM[y*16:y*16+16,x*16:x*16+16]
        if (x,y) in LKC and LM[y*16:y*16+16,x*16:x*16+16].all():continue
        q=1+t*3+FI
        for i in range(4):k.L[0,y*2+i//2,x*2+i%2]=k.tile(q[i//2*8:i//2*8+8,i%2*8:i%2*8+8],P_G)
