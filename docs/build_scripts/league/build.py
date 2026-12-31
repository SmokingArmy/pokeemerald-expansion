"""Pictures -> tiles. The lowest layer is the sky in the water; the code moves it with the camera, so it never seems to come nearer"""
import sys,os;sys.path[:0]=['/home/claude/w/league','/home/claude/w/wind','/home/claude/w/tunnel','/home/claude/w/sky']
os.environ.setdefault('NP','6');os.environ.setdefault('CAP','15');os.environ.setdefault('SEEDS','6')
exec(open('/home/claude/w/league/pics.py').read().split("if __name__")[0])
import picmap
from picmap import EN,merge
SW,SH_=128,64;xx_=xx
def sky():
    """the valley: a quilt of fields and woods under a blue haze; 128x64 that fits itself"""
    PS=[C(c) for c in('88b0a0','90b8a0','98c0a0','a8c0a0','b0c8a8','80a898','7098a0','98b8b0','c0c8a8','b09890')];q=np.random.RandomState(33);Y,X=np.mgrid[0:SH_,0:SW];pts=[]
    wr=lambda a,n:(a+n/2)%n-n/2
    for r in range(3):
        for c in range(6):pts.append((c*21.33+(r%2)*10+q.randint(-6,7),r*21.33+q.randint(-6,7)))
    D=np.array([np.maximum(abs(wr(X-x,128))+.3*wr(Y-y,64),1.3*abs(wr(Y-y,64))+.15*wr(X-x,128)) for x,y in pts]);f=D.argmin(0);col=q.choice([0,1,2,3,4,1,2,7],len(pts));z=col[f]
    dr=q.randint(0,4,len(pts))[f];z=np.where((dr==1)&(Y%4==0)&(z>0)&(z<5),z-1,z)
    h=(f!=np.roll(f,1,1))|(f!=np.roll(f,1,0));z=np.where(h,5,z)
    for cx,cy,r in((18,12,9),(28,17,7),(10,18,6),(92,50,9),(82,55,6),(62,30,5)):
        e=np.hypot(wr(X-cx,128),wr(Y-cy,64)*1.4)+.9*np.sin(X*1.3)*np.cos(Y*1.1);z[e<r]=6;z[(e<r-2)&((X*3+Y*5)%7==0)]=5
    for x,y in((50,14),(54,16),(110,24),(114,22)):z[y,x:x+2]=9;z[y+1,x:x+2]=8
    return PS,z
def clouds():
    """a sea of clouds; 128x64 that fits itself"""
    PS=[C(c) for c in('b8a0d8','c8b0e0','d8bce0','ecc8d8','f8d8d0','f8e8d8','f8f8f0')];Y,X=np.mgrid[0:SH_,0:SW];z=np.zeros((SH_,SW),int);z[(Y%32<2)&((X+Y*9)%64<22)]=1
    wr=lambda a,n:(a+n/2)%n-n/2
    for cx,cy,s in((22,20,1.0),(88,12,.8),(60,42,1.15),(118,48,.85),(4,54,.6)):
        h=np.zeros_like(z,float)-99
        for dx,dy,r in((-17,4,6),(-8,-1,9),(3,-4,11),(14,1,8),(21,5,5)):
            q=r*s-np.hypot(wr(X-cx-dx*s,128),wr(Y-cy-dy*s,64)*1.25);h=np.maximum(h,q)
        m=(h>0)&(wr(Y-cy,64)<9*s);u=wr(Y-cy,64)
        z[m]=np.where(u[m]>5*s,3,np.where(u[m]>1*s,4,5));z[m&(h>3.4*s)&(u<-1*s)]=6;e=m&~(np.roll(m,1,0)&np.roll(m,-1,0)&np.roll(m,1,1)&np.roll(m,-1,1));z[e&(u>0)]=2;z[e&(u<=0)]=4
    return PS,z
def void():
    return [C('080810'),C('0c0c18')],np.zeros((SH_,SW),int)
def gold():                                                # a sea of clouds in the evening sun
    _,z=clouds();return [C(c) for c in('d88868','e8a078','f0b488','f8c898','f8dcb0','f8ecd0','fff8e8')],z
sky=gold if MODE=='plaza' else void
t=open('/home/claude/w/sky/build.py').read()
LP=[];LAMPS={};FALL=np.zeros((H*16,W*16),bool);FX=0;PS,ZS=sky();ST=np.zeros((32,32,3),np.uint8);FR=[np.full((32,32,3),C('e0d8f0'),np.uint8)]*2
t=t.replace('int(ly*16)-56:int(ly*16)+8,int(lx*16)-16:int(lx*16)+16','int(ly*16)-66:int(ly*16)+8,int(lx*16)-36:int(lx*16)+36')
t=t.replace("elif ga[r].all():e[0]=('t',g[r],full)","elif ga[r].all():e[1]=('t',g[r],full)");assert "e[1]=('t',g[r],full)" in t
t=t.replace("            elif ga[r].all():e[1]=('t',g[r],full)\n","            elif ga[r].all():\n                e[0]=('t',g[r],full)\n                if P.qa[r].any():e[1]=('t',P.q[r],P.qa[r])\n").replace("if ga[r].any():e[1]=('t',g[r],ga[r])","if (ga[r]|P.qa[r]).any():e[1]=('t',np.where(P.qa[r][...,None],P.q[r],g[r]),ga[r]|P.qa[r])");assert 'P.q[r],P.qa[r]' in t and 'np.where(P.qa' in t
exec(t[t.index('def encode'):t.index('encode.tol=0')])
encode.tol=0;WHO=[];CUR=[0];TALL=globals().get('TALL',np.zeros((H,W),bool))
P.land=P.ga.copy()
_l=LAND|(np.kron(BR,np.ones((16,16),bool)));P.land=_l&~CLIFF;_c=P.col.copy()
CL=CLIFF.reshape(H,16,W,16).mean((1,3))>.12;ED=EDGE.reshape(H,16,W,16).any((1,3))
for y in range(H):
    for x in range(W):
        k=P.land[y*16+4:y*16+12,x*16+4:x*16+12].mean()
        if BR[y,x]:P.land[y*16:y*16+16,x*16:x*16+16]=1;_c[y,x]=0;continue
        if CL[y,x] or ED[y,x] or k<.9:
            if any(a<=x+.5<a+w and b<=y+.5<b+h for a,b,w,h in STAIR):_c[y,x]=0;P.land[y*16:y*16+16,x*16:x*16+16]=1
            else:_c[y,x]=1;P.land[y*16:y*16+16,x*16:x*16+16]=k>.5 or CL[y,x]
P.col=_c
MAT=globals().get('MAT') or []
DOORCELL=set((globals().get('DOORS') or {}).values())
for x,y in DOORCELL:P.col[y,x]=0;P.land[y*16:y*16+16,x*16:x*16+16]=1
def BEH(x,y,land,sky):return 'MB_NON_ANIMATED_DOOR' if (x,y) in DOORCELL else 'MB_SOUTH_ARROW_WARP' if (x,y) in MAT else ('MB_CAVE' if MODE=='cave' else 'MB_TALL_GRASS') if HEATH[y,x] and land else 'MB_NORMAL' if 1 else 'MB_NON_ANIMATED_DOOR' if (x,y) in DOORCELL else 'MB_FOOTPRINTS' if HEATH[y,x] and MODE=='route' and land else 'MB_NORMAL'
if __name__=='__main__':
    encode.tol=float(os.environ.get('TOL','0'));z=encode(float(os.environ.get('LIM','4')));G=np.array([[z['out'][0,x,y] for x in range(W)] for y in range(H)])
    SK=[0]*32
    for y in range(H):
        for x in range(W):
            r=(slice(y*16,y*16+16),slice(x*16,x*16+16))
            if not P.ga[r].any() and not P.oa[r].any() and not P.qa[r].any():G[y,x]|=0x400 if MODE=='cave' else 0
    for y in range(H):
        for x in range(W):
            r=(slice(y*16,y*16+16),slice(x*16,x*16+16))
            if not P.ga[r].any() and not P.oa[r].any() and not P.qa[r].any():SK[y%4*8+x%8]=int(G[y,x])&1023
    SK=[v or next(a for a in SK if a) for v in SK] if any(SK) else [0]*32
    import pickle;pickle.dump(dict(TS=z['TS'],PM=z['PM'],A=z['A'],PALS=z['PALS'],runs=[],W=W,H=H,g=G,BLACK=SK[0]|0x3000,SK=SK,HUB=HUB,DOORS=DOORS,CRY=CRY,SKYP=len(z['PALS'])-1),open(f'/home/claude/w/league/{MODE}.pkl','wb'))
    S=np.zeros((H*16,W*16,3),np.uint8)
    for y in range(H):
        for x in range(W):
            for q,v in enumerate(z['PM'][G[y,x]&1023]):
                if not v&1023:continue
                t=z['TS'][v&1023];t=t[:,::-1] if v&1024 else t;t=t[::-1] if v&2048 else t;pl=np.array([(0,0,0)]+list(z['PALS'][v>>12])+[(0,0,0)]*15,np.uint8);b=S[y*16+q%4//2*8:,x*16+q%2*8:][:8,:8];b[t>0]=pl[t[t>0]]
    Image.fromarray(S).save(f'/tmp/fr/mb_{MODE}.png')
    if 1:
        for y in range(H):print('%2d '%y+''.join('.' if not int(G[y,x])>>10&3 else '#' for x in range(W)))
