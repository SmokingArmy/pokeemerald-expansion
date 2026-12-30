from kit import *
_f=lambda x,y:B(x,y,x+16,y+16,trim=0)
CL_={(i,j):_f(544+i*16,512+j*16) for i in range(3) for j in range(4)}   # cliff: 3 across, top/side/face/foot
MID=[]
for i_ in range(3):                                      # rock between rim and foot of a high wall: the foot without its shade
    a_,m_=CL_[i_,3];b_,n_=CL_[i_,2];a2=np.concatenate([b_[9:],a_[:9]]);m2=np.concatenate([n_[9:],m_[:9]]);MID.append((a2,m2))
STEP=[_f(576,576),_f(576,592)]
TAN=CL_[1,1][0]
rs=np.random.RandomState(4);_n=nd.gaussian_filter(rs.rand(16,16),1.5,mode='wrap');NOI=(_n-_n.min())/(_n.max()-_n.min())-.5
def corner(k,n=.42):                                   # which pixels of a cell belong to the ground marked 1 at its four corners
    a,b,c,d=[float(v) for v in k];y,x=(np.mgrid[:16,:16]+.5)/16;v=(a*(1-x)+b*x)*(1-y)+(c*(1-x)+d*x)*y;return v+NOI*n*1.0>.5
def rim(m,w=1):                                        # pixels of m that touch the outside inside this cell
    g=np.pad(m,1,mode='edge');return m&~(g[:-2,1:-1]&g[2:,1:-1]&g[1:-1,:-2]&g[1:-1,2:])
def verts(w,h,f):return np.array([[bool(f(x,y)) for x in range(w+1)] for y in range(h+1)])
def smooth(v):
    for _ in range(8):
        ch=False
        for y in range(v.shape[0]-1):
            for x in range(v.shape[1]-1):
                a,b,c,d=v[y,x],v[y,x+1],v[y+1,x],v[y+1,x+1]
                if a==d and b==c and a!=b:v[y:y+2,x:x+2]=True;ch=True
        if not ch:break
    return v
def along(pts,w):
    from scipy.interpolate import splprep,splev
    p=np.array(pts,float);tck,_=splprep(p.T,s=0,k=min(3,len(p)-1));q=np.array(splev(np.linspace(0,1,400),tck)).T
    return lambda x,y:((q[:,0]-x)**2+(q[:,1]-y)**2).min()<=w*w
def ground(k,v,tex,p,dark,under,name=''):              # ragged ground of one kind; the lawn at its edge is painted into the same tile
    out=set()
    for y in range(k.h):
        for x in range(k.w):
            q=(v[y,x],v[y,x+1],v[y+1,x],v[y+1,x+1])
            if not any(q):continue
            m=np.ones((16,16),bool) if all(q) else corner(q);a=tex.copy()
            if not all(q):a[rim(m)]=dark;a[~m]=under[~m]
            k.draw(0,x*16,y*16,(a,np.ones((16,16),bool)),p,name=name);k.busy[y,x]=0;out.add((x,y))
    return out
def level(k,T,p,stairs=(),solidtop=1,h=2):                 # a plateau: T marks the cells of its top; the rock face is two cells high
    H,W=T.shape;g=lambda x,y:bool(T[min(max(y,0),H-1),min(max(x,0),W-1)]);st={(x+i,y+1+j) for x,y,n in stairs for i in range(n) for j in(0,1)};face={}
    for y in range(H):
        for x in range(W):
            if T[y,x]:continue
            for r in range(1,h+1):
                if y-r>=0 and T[y-r,x] and all(not T[y-r+q,x] for q in range(1,r+1)):face[x,y]=r
    for (x,y),r in face.items():
        if (x,y) in st:
            k.draw(1,x*16,y*16,STEP[r-1],p);k.col[y,x]=0;k.busy[y,x]=1;continue
        l=(x-1,y) in face or g(x-1,y);R_=(x+1,y) in face or g(x+1,y);i=1 if l and R_ or (not l and not R_) else 0 if not l else 2
        k.draw(1,x*16,y*16,CL_[i,2 if r==1 else 3] if r==1 or r==h else MID[i],p);k.col[y,x]=1;k.busy[y,x]=1
    for y,x in np.argwhere(T):
        n,s_,w,e=g(x,y-1),g(x,y+1),g(x-1,y),g(x+1,y);c=None
        if not n and not w:c=0,0
        elif not n and not e:c=2,0
        elif not n:c=1,0
        elif not w:c=0,1
        elif not e:c=2,1
        if c:
            a,m=CL_[c]
            if c[1]==1 and face.get((x-1 if c[0]==0 else x+1,y))==1:   # the wall grows out of the rim, it does not start with a square stub
                a=a.copy();m=m.copy();dk=(np.abs(a.astype(int)-TAN.astype(int)).sum(2)>60)|~m;yy,xx=np.mgrid[:16,:16];q=xx if c[0]==0 else 15-xx;z=dk&(yy<11-q*.9);a[z]=TAN[z];m[z]=1
            k.draw(1,x*16,y*16,(a,m),p);k.col[y,x]=1 if c[1]==0 or c[0]!=1 else 0;k.busy[y,x]=1
        else:
            for dx,i in((-1,0),(1,2)):                 # the notch where two edges meet
                if not g(x+dx,y-1):
                    a,m=CL_[i,1];t,tm=CL_[1,0];m2=np.zeros((16,16),bool);dk=(np.abs(a.astype(int)-TAN.astype(int)).sum(2)>90)|~m
                    for yy in range(5):
                        for xx in range(16):
                            if dk[yy,xx] and (np.abs(t[yy,xx].astype(int)-TAN[yy,xx].astype(int)).sum()>60 or not tm[yy,xx]):m2[yy,xx]=1
                    if (m2&m).any():k.draw(1,x*16,y*16,(a,m2&m),p)
    return face
