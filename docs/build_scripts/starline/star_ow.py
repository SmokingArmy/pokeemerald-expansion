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
        o=blank();put(o,HF,22,41-j)
        F.append(flame(o,[(34,42),(41,38-j),(41,33-j),(37,29.5-j),(33,31.5-j+.5*j)],[4,4.6,3.7,2.5,1.1],spark=[(42,37-j)]))
    for j in(0,1):
        o=blank();put(o,HB,22,41-j)
        F.append(flame(o,[(31.5,48-j),(29.5,41-j),(34,36-j),(33.5+j,31-j),(29.5+j,29.5-j)],[3.4,4.8,4.4,3,1.1],under=False,spark=[(31,41-j)]))
    for j in(0,1):
        b=A[:,4*64:5*64].copy();s=b.copy()
        s[np.isin(b,[4,9,10,11,12])&(np.indices(b.shape)[1]>=30)]=0
        s[:44][np.isin(b[:44],[6,7])&(np.indices((44,64))[1]>=33)]=0
        s[53:]=0
        for y,x,l in((53,22,'1223333322222211'),(54,23,'11222222222111'),(55,26,'1111111111')):
            for k,c in enumerate(l):s[y,x+k]=HX.index(c)
        s[39,36]=0
        o=blank();o[2-j:]=s[:62+j]
        F.append(flame(o,[(38,48-j),(43,43-j),(41,37.5-j),(38.5,33-j),(34.5,34-j)],[3.6,4.4,3.8,2.7,1.1],spark=[(43,42-j)]))
    return F
def lum():
    A=np.array(Image.open('/tmp/lum_old.png'));F=[]
    X,Y=18,31
    a=sn('gdgnvo','luminex');b=sn('ocokiq','luminex')
    t=np.isin(a,[4,9,10,11,12,6])&(np.indices(a.shape)[1]>=22)&(np.indices(a.shape)[0]<21);a[t]=0
    a[6,23]=a[7,23]=0
    # one body, two steps: only the legs differ
    b2=a.copy();b2[25:]=0;b2[25:32]=b[24:31,:32]
    a[12,14]=b2[12,14]=a[13,13]=b2[13,13]=15;b2[25,8]=0;b2[24,21]=1;b2[24,22]=b2[23,22]=0
    for j,q in enumerate((a,b2)):
        q=q.copy();q[21,9:20]=[HX.index(c) for c in '1edd3337dde1'[:11]] if 0 else q[21,9:20]
        o=blank();put(o,q,X,Y)
        F.append(flame(o,[(37,49),(43,47),(43,41.5-.5*j),(41.5,36.5-j),(45,34.5-j)],[3.2,4.4,4,3,1.2],spark=[(44,42)]))
    a=sn('whxyoo','luminex');b=sn('cc6yix','luminex')
    t=np.isin(a,[4,9,10,11,12])|((np.indices(a.shape)[1]>=20)&(np.indices(a.shape)[0]<21)&(a==3)&(np.indices(a.shape)[1]>21));a[t]=0
    a[18,15]=a[19,15]=2;a[17,15:19]=[3,2,1,0];a[18,16:19]=[2,1,0];a[19,16:19]=[2,2,1];a[20,16:19]=[2,2,1]
    b2=a.copy();b2[22:]=0;b2[22:31]=b[22:31]
    for j,q in enumerate((a,b2)):
        o=blank();put(o,q,X+1,Y)
        F.append(flame(o,[(34,51),(39.5,50.5),(44,46.5),(43.5-.5*j,41-j),(47-.5*j,36.5-j)],[2.4,3.6,4,3,1.1],under=False,spark=[(43,48)]))
    for j,k in enumerate((4,5)):
        s=A[:,k*64:k*64+64].copy();yy,xx=np.indices(s.shape)
        s[(xx>=37)&(yy<51)&np.isin(s,[4,6,7,9,10,11,12])]=0;s[(xx>=41)&np.isin(s,[4,6,7,9,10,11,12])&(yy<54)]=0
        s[46,37]=1;s[46,37:41]=0
        F.append(flame(s,[(41,48),(45.5,44.5-.3*j),(43,39.5-j),(41.5,36-j),(45.5,33.5-j)],[3,4.4,3.8,2.8,1.1],spark=[(45,43-j)]))
    return F
if __name__=='__main__':
    import subprocess
    open('/tmp/nex_old.png','wb').write(subprocess.run(['git','-C','/home/claude/repo','show','HEAD:graphics/pokemon/nexspark/overworld.png'],capture_output=True).stdout)
    open('/tmp/lum_old.png','wb').write(subprocess.run(['git','-C','/home/claude/repo','show','HEAD:graphics/pokemon/luminex/overworld.png'],capture_output=True).stdout)
    N=nex();show([(str(k),f[24:62,16:50]) for k,f in enumerate(N)],'/tmp/nx.png','nexspark')
    M=lum();show([(str(k),f[24:64,14:52]) for k,f in enumerate(N+M)],'/tmp/nx.png','nexspark',s=6,cols=6)
    np.save('/home/claude/w/star_ow.npy',np.array([N,M]))
