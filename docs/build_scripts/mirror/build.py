"""Pictures -> tiles. The lowest layer is the sky in the water; the code moves it with the camera, so it never seems to come nearer"""
import sys,os;sys.path[:0]=['/home/claude/w/mirror','/home/claude/w/tunnel','/home/claude/w/sky']
os.environ.setdefault('NP','6');os.environ.setdefault('CAP','15');os.environ.setdefault('SEEDS','6')
exec(open('/home/claude/w/mirror/pics.py').read().split("if __name__")[0])
import picmap
from picmap import EN,merge
SW,SH_=128,64;xx_=xx
def sky():
    """stars, thin clouds; colours 2 and 3 are painted over line by line while the game runs"""
    PS=[C(c) for c in('c8a8e8','a078c0','b890d0','f0d8f0','f8f8f8')];q=np.random.RandomState(9);Y,X=np.mgrid[0:SH_,0:SW];z=np.ones((SH_,SW),int);f=np.zeros((SH_,SW))
    for _ in range(9):
        cx,cy,rx,ry=q.randint(0,SW),q.randint(0,SH_),q.randint(16,34),q.randint(2,5);dx=(X-cx+SW/2)%SW-SW/2;dy=(Y-cy-2*np.sin((X-cx)*2*np.pi/SW*2)+SH_/2)%SH_-SH_/2;f=np.maximum(f,1-np.hypot(dx/rx,dy/ry))
    z[f>0]=2
    z[(f>.62)&(Y%2==0)]=3
    for i in range(34):
        x,y=q.randint(0,SW),q.randint(0,SH_)
        if f[y,x]>0:continue
        z[y,x]=4 if i%3==0 else 0
        if i%11==0:
            for a,b in((1,0),(-1,0),(0,1),(0,-1)):z[(y+b)%SH_,(x+a)%SW]=0
    return PS,z
t=open('/home/claude/w/sky/build.py').read()
LP=[(31,17.6)] if MODE=='station' else [];LAMPS={0:FIX} if MODE=='station' else {};FALL=np.zeros((H*16,W*16),bool);FX=0;PS,ZS=sky();ST=np.zeros((32,32,3),np.uint8);FR=[np.full((32,32,3),C('e0d8f0'),np.uint8)]*2
t=t.replace('int(ly*16)-56:int(ly*16)+8,int(lx*16)-16:int(lx*16)+16','int(ly*16)-66:int(ly*16)+8,int(lx*16)-36:int(lx*16)+36')
t=t.replace("elif ga[r].all():e[0]=('t',g[r],full)","elif ga[r].all():e[1]=('t',g[r],full)");assert "e[1]=('t',g[r],full)" in t
exec(t[t.index('def encode'):t.index('encode.tol=0')])
encode.tol=0;WHO=[];CUR=[0];CRUST=nd.binary_opening(CR,iterations=2)
def BEH(x,y,land,sky):
    k=CRUST[y*16:y*16+16,x*16:x*16+16].mean();return 'MB_NORMAL' if P.col[y,x] else 'MB_FOOTPRINTS' if k>.9 and MODE=='plain' else 'MB_NORMAL' if k>.35 else 'MB_PUDDLE'
if __name__=='__main__':
    encode.tol=float(os.environ.get('TOL','0'));z=encode(float(os.environ.get('LIM','4')));G=np.array([[z['out'][0,x,y] for x in range(W)] for y in range(H)])
    SK=[0]*32
    for y in range(H):
        for x in range(W):
            r=(slice(y*16,y*16+16),slice(x*16,x*16+16))
            if not P.ga[r].any() and not P.oa[r].any():SK[y%4*8+x%8]=int(G[y,x])&1023
    assert all(SK)
    import pickle;pickle.dump(dict(TS=z['TS'],PM=z['PM'],A=z['A'],PALS=z['PALS'],runs=[],W=W,H=H,g=G,BLACK=SK[0]|0x3000,SK=SK,fix={(x,y):v for (s,x,y),v in z['out'].items() if s=='l0'},SKYP=len(z['PALS'])-1),open(f'/home/claude/w/mirror/{MODE}.pkl','wb'))
    S=np.zeros((H*16,W*16,3),np.uint8)
    for y in range(H):
        for x in range(W):
            for q,v in enumerate(z['PM'][G[y,x]&1023]):
                if not v&1023:continue
                t=z['TS'][v&1023];t=t[:,::-1] if v&1024 else t;t=t[::-1] if v&2048 else t;pl=np.array([(0,0,0)]+list(z['PALS'][v>>12])+[(0,0,0)]*15,np.uint8);b=S[y*16+q%4//2*8:,x*16+q%2*8:][:8,:8];b[t>0]=pl[t[t>0]]
    Image.fromarray(S).save(f'/tmp/fr/mb_{MODE}.png')
    if MODE=='station':
        for y in range(H):print('%2d '%y+''.join('.' if not int(G[y,x])>>10&3 else '#' for x in range(W)))
