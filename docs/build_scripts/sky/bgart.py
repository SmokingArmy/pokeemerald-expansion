"""battle background: two floating islands over a sea of clouds"""
import os,sys;os.environ['MODE']='edge';sys.path[:0]=['/home/claude/w/sky','/home/claude/w/bg']
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):exec(open('/home/claude/w/sky/isl.py').read())
isl_island=island;isl_P=Pic
import arenas,env
C_=lambda h:np.array([int(h[i:i+2],16)//8*8 for i in(0,2,4)],np.uint8)
def scene():
    global P
    WW,HH=512,112;a=np.zeros((HH,WW,3),np.uint8);sky=[C_(c) for c in('4888d0','5898d8','70a8e0','88c0f0','a0d0f8','b8e0f8')]
    for y in range(HH):
        for x in range(WW):v=y/12+((x+y)%2)*.4;a[y,x]=sky[min(5,int(v))]
    q=np.random.RandomState(8)
    def far(cx,cy,rx,ry,dp,sd):                       # small islands a long way off, paler
        global P
        P=isl_P();yy_,xx_=np.mgrid[0:H*16,0:W*16];m=np.hypot((xx_-400)/rx,(yy_-200)/ry)<1;isl_island(m,dp,sd)
        y,x=np.nonzero(P.ga)
        for j,i in zip(y,x):
            Y,X=j-200+cy,(i-400+cx)%WW
            if 0<=Y<HH:a[Y,X]=((P.g[j,i]*.62+C_('90c8f0')*.38)//8*8)
    def bank(y0,amp,cols,sd,rr):                       # a row of cloud tops
        q=np.random.RandomState(sd);t=np.zeros((HH,WW),int)
        for k in range(int(256/rr*1.6)):
            cx=q.randint(0,256);cy=y0+q.randint(-amp,amp+1);r=rr*(.6+.6*q.rand())
            for lv,(dr,dy) in enumerate(((0,0),(-r*.22,-r*.12),(-r*.5,-r*.28))):
                yy_,xx_=np.mgrid[0:HH,0:WW];dx=(xx_-cx+128)%256-128;d=np.hypot(dx,(yy_-cy-dy)*1.15)<r+dr;t[d]=np.maximum(t[d],lv+1)
        t[y0+amp:][t[y0+amp:]==0]=1
        for lv in(1,2,3):a[t==lv]=C_(cols[lv-1])
    bank(16,3,('70a8e0','88c0f0','a0d0f8'),3,9) if 0 else None
    for cx,cy,s in((30,14,1.),(205,10,.7),(286,14,1.),(461,10,.7)):
        for dx,dy,r in((-14,2,6),(-4,-2,8),(8,0,7),(17,3,5)):
            yy_,xx_=np.mgrid[0:HH,0:WW];d=np.hypot((xx_-cx-dx*s),(yy_-cy-dy*s)*1.4);a[d<r*s]=C_('d8f0f8');a[d<(r-3)*s]=C_('f8f8f8')
    far(112,26,22,5,14,4);far(232,34,13,3,9,5);far(368,26,22,5,14,4);far(488,34,13,3,9,5)
    bank(50,3,('88c0f0','a0d0f8','b8e0f8'),4,10);bank(66,4,('a0d0f8','b8e0f8','d8f0f8'),5,13);bank(88,4,('b8e0f8','d8f0f8','f8f8f8'),6,17)
    for cx,cy,rx,ry,dp,sd in((176,67,64,13,24,3),(60,106,72,15,20,9)):
        P=isl_P();yy_,xx_=np.mgrid[0:H*16,0:W*16];ox,oy=400-cx,200-cy;m=np.hypot((xx_-400)/rx,(yy_-200)/ry)+.02*np.sin(xx_*.31)<1;isl_island(m,dp,sd)
        y,x=np.nonzero(P.ga)
        for j,i in zip(y,x):
            Y,X=j-oy,(i-ox)%WW
            if 0<=Y<HH:a[Y,X]=P.g[j,i]
    return a
im=scene();arenas.save(im,'sky_isles',extra={})
Image.fromarray(env.rd('sky_isles')[:112,:240]).resize((960,448),0).save('/tmp/fr/c.png')
