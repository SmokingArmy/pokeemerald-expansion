from side2 import *
from see import rp
from side2 import side as s0
TOP=["...................111","............11...1751","...........161..17651","..........1761.176651","..........1651176651..2222",".........16651766511..1aaa2",".......11665516655111119aaa2","......12bb2276651166661199a92",".....11b33b26577766651dd999922",".....1b3333b6677666551dddd9999a2",".....1b3333b6776555511ddddd9999a2",".....1b333b26661151dddee7fee999a2","....121b33b21612151ddefeedddfe992","....1221bb22112255111deddd999999a2","....12222222221661111dd9922299a2.","....1222a77222166652dd9922.222","....11222bb22116611dd9992",".....11112222126613d8922",".......11111122612112211111"]
def side(ph,alt=0):
    b=1 if ph else 0;F=s0(ph,0)
    F[24-b:43-b,8:40]=0
    T=[r.ljust(40,'.') for r in TOP]
    paste(F,T,24-b,8)
    for y,x0,x1 in((44,28,34),(45,33,38)):F[y-b,x0:x1]=3
    if alt:
        G=F.copy();m=np.zeros_like(F,bool);m[20:42,42:60]=1;m[42:46,44:60]=1;p=np.where(m,F,0);G[m]=0
        up=np.roll(p,-1,0);G[up>0]=up[up>0]
        if G[45,8+38]==0:G[45,46:49]=F[45,46:49]
        G[45,42:60]=np.where(G[45,42:60]==0,F[45,42:60],G[45,42:60]);glow(G);return G
    return F
def glow(G):
    r=G==11;G[r]=12
def alt(F,k):
    G=F.copy()
    if k==0:m=np.zeros_like(F,bool);m[20:49,42:60]=1
    else:m=np.zeros_like(F,bool);m[46:62,38:60]=1
    p=np.where(m,F,0);G[m]=0;up=np.roll(p,-1,0);G[up>0]=up[up>0]
    if k==0:G[48,42:60]=F[48,42:60]
    if k:  # keep the hind foot still
        s=np.isin(F,(2,3,4,5,6,1))&m&(np.arange(64)[None]<45);G[s]=F[s]
    glow(G);return G
def frames():
    mi=lambda a:a[:,::-1]
    D=[front(p) for p in(0,1,2)];U=[front(p,1,BK,BL,3,20) for p in(0,1,2)];S=[side(p) for p in(0,1,2)];A=side(0,1)
    L=D+U+S+[mi(s) for s in S]+[alt(D[0],0),alt(U[0],1),A,mi(A)]
    out=[]
    for a in L:
        a=a.copy()
        for y in range(1,63):
            for x in range(1,63):
                if a[y,x] and (a[y-1:y+2,x-1:x+2]>0).sum()<=2:a[y,x]=0
        out.append(a)
    return out
if __name__=='__main__':
    f=frames();np.save('final.npy',np.array(f));W=Image.new('RGB',(1536,1100),(120,176,120));q=(120,176,120)
    def im(a,z,P=OP):
        r=P.astype(np.uint8)[a];r[a==0]=q;return Image.fromarray(r).resize((a.shape[1]*z,a.shape[0]*z),0)
    W.paste(im(f[6][20:63],10),(0,0));W.paste(im(f[14][20:63],10),(600,0))
    for i in range(16):W.paste(im(f[i][20:63],3),((i%8)*190,440+(i//8)*135))
    g='/home/claude/repo/graphics/pokemon/';x=0
    for a,P in((f[6],OP),(o[:,384:448],OP))+tuple((np.array(Image.open(g+n+'/overworld.png'))[:,256:320]&15,np.array(rp(g+n+'/overworld_normal.pal'),float)) for n in('dialga','rayquaza','lugia','giratina')):
        W.paste(im(a[-46:] if a.shape[0]==64 else a,4,P),(x*255,730));x+=1
        ys,xs=np.where(a>0);print(np.ptp(xs)+1,np.ptp(ys)+1)
    W.crop((0,0,1536,930)).save('/tmp/fr/omf.png')
