# the prospector's camp: tent, work table, a dig, firewood
k.draw(1,56*16,39*16-8,ART['ctent'],P_CAMP,over=30,solid=40,name='tent');k.draw(1,60*16+8,41*16-2,ART['bench'],P_CAMP,over=6,solid=60,name='bench');k.draw(1,53*16-8,42*16-4,ART['pit'],P_CAMP,solid=60,name='pit')
k.draw(1,58*16+0,44*16-2,ART['cfire'],P_CAMP,solid=60,name='fire');k.draw(1,61*16+4,43*16+4,ART['cwood'],P_CAMP,solid=60,name='wood');put('log',55,45,P_WOOD,dy=-2);put('crate',60,39,P_WOOD,dx=2);put('barrel',61,38,P_WOOD,dx=6,dy=2);tk(52,38,64,46)
# a cold pond
pd_=lambda x,y:np.abs((x-43.2)/3.8)**2.6+np.abs((y-46.0)/1.9)**2.4+.12*np.sin(x*1.3+1)+.05*np.sin(y*2.3)<1
k.wt=[];k.tol=9;PM_=pd_(xx_,yy_);PD_=nd.distance_transform_edt(PM_)
for y in range(H):
    for x in range(W):
        c=(slice(y*16,y*16+16),slice(x*16,x*16+16));m=PM_[c]
        if not m.any():continue
        d_=PD_[c];a=np.zeros((16,16,3),np.uint8);a[:]=C('2f8f98')
        for yy,xx in((3,2),(3,3),(3,4),(10,9),(10,10),(10,11),(11,12)):a[yy,xx]=C('48b0b0')
        a[d_<=3.2]=C('48b0b0');a[d_<=1.8]=C('306878');k.draw(0 if m.all() else 1,x*16,y*16,(a,m),P_WAT,name='pond');k.busy[y,x]=1;k.col[y,x]=1 if m.sum()>50 else 0
tk(39,43,47,48);k.tol=0
for x,y in((40,44),(46,44),(47,46)):put('r1',x,y,P_ROCK,dx=1,solid=60)
