import sys;sys.path.insert(0,'/tmp');sys.path.insert(0,'/home/claude/w')
exec(open('/tmp/cand.py').read().split("if __name__")[0])
HX='0123456789abcdef'
def half(t):
    R=[l for l in t.split()];a=np.array([[0 if c=='.' else HX.index(c) for c in l+l[::-1]] for l in R]);return a
def flame(o,P,R,under=True,spark=(),wisp=()):
    # smooth S-shaped plume: outline, then light from the upper left
    P=np.array(P,float);R=np.array(R,float);S=[]
    q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]])
    for k in range(len(P)-1):
        for t in np.linspace(0,1,40):
            a,b,c,d=q[k:k+4];S.append((*(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)),R[k]*(1-t)+R[k+1]*t))
    S=np.array(S);o2=o.copy()
    for y in range(64):
        for x in range(64):
            if under and o[y,x]:continue
            d=np.hypot(S[:,0]-x,S[:,1]-y);k=(d-S[:,2]).argmin()
            if d[k]>S[k,2]:continue
            r=S[k,2];e=r-d[k]
            if e<.95:o2[y,x]=4 if r>1.3 else 9;continue
            v=((S[k,0]-x)*.55+(S[k,1]-y)*.6)/r
            c=abs(d[k]/r+(-.18 if v>0 else .18)) # bright core, a little towards the light
            o2[y,x]=(6 if r>3.4 and c<.1 else 12) if c<.24 and r>1.9 else 11 if v>.1 else 10 if v>-.45 else 9
    
    if spark:
        for x,y in spark:
            for dx,dy,c in((0,0,7),(1,0,7),(-1,0,7),(0,1,7),(0,-1,7)):
                if o2[y+dy,x+dx] in(6,9,10,11,12):o2[y+dy,x+dx]=c
    for (x0,y0),(x1,y1) in wisp: # small licks at the outer edge
        n=max(abs(x1-x0),abs(y1-y0))
        for k in range(n+1):
            x,y=round(x0+(x1-x0)*k/n),round(y0+(y1-y0)*k/n)
            if not o2[y,x]:o2[y,x]=9 if k<n else 4
            if k<n and not o2[y+1,x]:o2[y+1,x]=4
    return o2

PU=[4,6,7,9,10,11,12]
def tail(src,box,flip=False):
    # the original flame, its edge evened out and closed with one dark line
    x0,y0,x1,y1=box;q=src[y0:y1,x0:x1].copy();q[~np.isin(q,PU)]=0;q=np.pad(q,2);m=q>0
    def nb(m):
        p=np.pad(m.astype(int),1);return sum(p[1+dy:p.shape[0]-1+dy,1+dx:p.shape[1]-1+dx] for dy in(-1,0,1) for dx in(-1,0,1) if dx or dy)
    for _ in range(3):
        n=nb(m);m=(m&(n>=3))|(~m&(n>=5))
    p=np.pad(m,1);inn=p[:-2,1:-1]&p[2:,1:-1]&p[1:-1,:-2]&p[1:-1,2:]&m
    o=np.where(m,np.where(q>0,q,9),0)
    for y,x in np.argwhere(m):
        if not inn[y,x]:o[y,x]=4
        elif o[y,x]==4:o[y,x]=9
    # single odd pixels take the tone of their neighbours; the sparkle stays
    r=o.copy()
    for y,x in np.argwhere(inn):
        w=o[y-1:y+2,x-1:x+2].ravel();v=w[(w>0)&(w!=4)]
        if o[y,x]!=7 and (v==o[y,x]).sum()==1:r[y,x]=np.bincount(v[v!=7]).argmax() if (v!=7).any() else 11
        if o[y,x]==7 and (v==7).sum()==1 and not (w==6).any():r[y,x]=6
    return r[:,::-1] if flip else r
def behind(o,t,x,y):
    h,w=t.shape;s=o[y:y+h,x:x+w];k=(s==0)&(t>0);s[k]=t[k];return o
def put(o,a,x,y):
    h,w=a.shape;s=o[y:y+h,x:x+w];s[a>0]=a[a>0]
HF=half('''..11...... ..1f1....1 .1ff1...17 .1dff1.17c .1eddff1c8 .13eddff68 135eeddff8 1333eeddfd 13333eeddd 133233eedd
1327723333 132c772333 .12c776233 ..12c66233 ..12333333 ...1223333 ....112222 ......1111''')
HB=half('''..11...... ..1f1..... .1fd1..... .1dfd1.111 .1eddf1333 .13eddff33 135eeddfff 13333eeddd 1335533eee 1335555333
1333555333 1333333333 .133333333 .123333333 ..12233333 ...1222222 ....112222 ......1111''')
def blank():return np.zeros((64,64),int)
def nex():
    A=np.array(Image.open('/tmp/nex_old.png'));F=[]
    for j in(0,1):
        t=tail(A[:,j*64:],(26,26,47,42));o=blank();put(o,HF,22,41-j);o=behind(o,t,24,26);k=o[40-j:45-j,25:39];k[k==0]=9;F.append(o)
    for j in(0,1):
        t=tail(A[:,(2+j)*64:],(22,25,42,43));o=blank();put(o,HB,22,41-j);
        # close the notch the old crown left at the root
        for y in range(t.shape[0]//2,t.shape[0]):
            k=np.nonzero(t[y])[0]
            if len(k):
                for x in range(k[0],k[-1]+1):
                    if t[y,x]==0:t[y,x]=10
        for y,x in np.argwhere(t==4):
            if y>t.shape[0]//2 and all(t[y+a,x+b] for a,b in((0,1),(0,-1),(-1,0)) if 0<=x+b<t.shape[1]) and (t[y,max(0,x-3):x]>0).all() and (t[y,x+1:x+4]>0).all() and y+1<t.shape[0] and t[y+1,x]:t[y,x]=10
        put(o,t,20,27);F.append(o)
    for j in(0,1):
        b=A[:,4*64:5*64].copy();s=b.copy()
        s[np.isin(b,[4,9,10,11,12])&(np.indices(b.shape)[1]>=30)]=0
        s[:44][np.isin(b[:44],[6,7])&(np.indices((44,64))[1]>=33)]=0
        s[53:]=0
        for y,x,l in((53,22,'1223333322222211'),(54,23,'11222222222111'),(55,26,'1111111111')):
            for k,c in enumerate(l):s[y,x+k]=HX.index(c)
        s[39,36]=0
        t=tail(A[:,(4+j)*64:],(32,28,47,50));o=blank();o[2-j:]=s[:62+j];F.append(behind(o,t,30,28))
    return F
def lum():
    A=np.array(Image.open('/tmp/lum_old.png'));F=[]
    X,Y=18,31
    T=[tail(A[:,k*64:],(36,33,49,52)) for k in(4,5)]
    a=sn('gdgnvo','luminex');b=sn('ocokiq','luminex')
    t=np.isin(a,[4,9,10,11,12,6])&(np.indices(a.shape)[1]>=22)&(np.indices(a.shape)[0]<21);a[t]=0
    a[6,23]=a[7,23]=0
    # one body, two steps: only the legs differ
    b2=a.copy();b2[25:]=0;b2[25:32]=b[24:31,:32]
    a[12,14]=b2[12,14]=a[13,13]=b2[13,13]=15;b2[25,8]=0;b2[24,21]=1;b2[24,22]=b2[23,22]=0
    for j,q in enumerate((a,b2)):
        q=q.copy();q[21,9:20]=[HX.index(c) for c in '1edd3337dde1'[:11]] if 0 else q[21,9:20]
        o=blank();put(o,q,X,Y)
        o[:52,38:][np.isin(o[:52,38:],[4,9,10,11,12])]=0;F.append(behind(o,T[j],36,33))
    a=sn('whxyoo','luminex');b=sn('cc6yix','luminex')
    t=np.isin(a,[4,9,10,11,12])|((np.indices(a.shape)[1]>=20)&(np.indices(a.shape)[0]<21)&(a==3)&(np.indices(a.shape)[1]>21));a[t]=0
    a[18,15]=a[19,15]=2;a[17,15:19]=[3,2,1,0];a[18,16:19]=[2,1,0];a[19,16:19]=[2,2,1];a[20,16:19]=[2,2,1]
    b2=a.copy();b2[22:]=0;b2[22:31]=b[22:31]
    for j,q in enumerate((a,b2)):
        o=blank();put(o,q,X+1,Y)
        F.append(behind(o,T[j],34,34) if 0 else (put(o,T[j],32,36),o)[1])
    for j,k in enumerate((4,5)):
        s=A[:,k*64:k*64+64].copy();yy,xx=np.indices(s.shape)
        s[(xx>=37)&(yy<51)&np.isin(s,[4,6,7,9,10,11,12])]=0;s[(xx>=41)&np.isin(s,[4,6,7,9,10,11,12])&(yy<54)]=0
        s[46,37:41]=1
        F.append(behind(s,T[j],34,31))
    return F
if __name__=='__main__':
    import subprocess
    open('/tmp/nex_old.png','wb').write(subprocess.run(['git','-C','/home/claude/repo','show','2127a3fa6:graphics/pokemon/nexspark/overworld.png'],capture_output=True).stdout)
    open('/tmp/lum_old.png','wb').write(subprocess.run(['git','-C','/home/claude/repo','show','2127a3fa6:graphics/pokemon/luminex/overworld.png'],capture_output=True).stdout)
    def fill(F):
        for f in F:
            for y,x in np.argwhere(f==0):
                if 0<y<63 and 0<x<63:
                    v=[f[y-1,x],f[y+1,x],f[y,x-1],f[y,x+1]]
                    if min(v)>0:f[y,x]=max(set(v),key=v.count) if max(v.count(c) for c in v)>1 else 2
        return F
    N=fill(nex());show([(str(k),f[24:62,16:50]) for k,f in enumerate(N)],'/tmp/nx.png','nexspark')
    M=fill(lum());show([(str(k),f[24:64,14:52]) for k,f in enumerate(N+M)],'/tmp/nx.png','nexspark',s=6,cols=6)
    np.save('/home/claude/w/star_ow2.npy',np.array([N,M]))
