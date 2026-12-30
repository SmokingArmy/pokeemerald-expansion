from front3 import *
BF=np.array(Image.open('/home/claude/w/hero/wf.png'));GF=np.load('/home/claude/w/hero/gf.npy')
def head(w):
    """the original Unbound front head: every pixel kept, only recoloured"""
    G=BF if w=='b' else GF;g=np.zeros((24,40),int)
    M={1:S2,2:S1,3:S0,4:H3,5:H2,6:H1,7:H3,8:H2,9:H3,10:H2,11:W,12:W,13:C2,14:C1,15:OUT}
    if w=='b':ok=lambda x,y,v:y<=11 or (y<=13 and x<=34) or (y==14 and 22<x<34) or (y==15 and 23<x<32 and v in(1,2,3,6,11)) or (y==16 and v in(1,2,3) and 24<x<31);ox,oy=14,0
    else:ok=lambda x,y,v:(y<=20 and x<=42) or (y in(21,22) and 22<x<32 and v in(1,2,3,11));ox,oy=10,4
    for y in range(24):
        for x in range(G.shape[1]):
            v=int(G[y,x])
            if v and ok(x,y,v) and 0<=y-oy<24 and 0<=x-ox<40:
                c=M[v]
                if w=='g' and y<16 and c in(W,C1,C2,OUT) and 22<=x<=39:      # headset -> plain hair and a hair tie
                    inside=all(0<=y+j<72 and G[y+j,x+i] for i,j in((1,0),(-1,0),(0,1),(0,-1)))
                    if inside:c=H3 if x<33 else H2
                if w=='g' and 10<=y<=13 and 34<=x<=36:c=T3 if y<12 else T2
                g[y-oy,x-ox]=c
    A=lambda L,c:[g.__setitem__((y-oy,x-ox),c) for x,y in L if g[y-oy,x-ox] in(H1,H2,H3)]
    if w=='b':
        A([(22,9),(21,10),(22,10),(23,8),(24,10),(24,11),(33,9),(33,10),(34,10),(35,8)],T3);A([(23,9),(23,10),(23,11),(24,9),(32,9),(34,9),(32,8),(36,9),(34,8)],T2)
    else:
        A([(20,14),(20,15),(21,15),(21,16),(25,10),(24,11),(24,12),(23,13),(39,17),(40,17),(39,18),(38,19)],T3);A([(21,14),(20,16),(21,17),(25,11),(24,13),(23,14),(38,17),(38,18),(37,18),(40,18),(37,19),(39,19),(41,17)],T2)
    ys=np.where((g>0).any(1))[0];return g[:ys[-1]+1]
def body(w,rows):
    f=np.load(w+'full.npy');n=21 if w=='b' else 25;b=f[n:].copy();lo,hi=((12,24),(31,51)) if w=='b' else ((12,24),(31,52))
    k=b.shape[0]-rows;nt=k//3
    def cut(b,a,z,k):
        for _ in range(k):
            c=[((b[y]!=b[y+1]).sum()+.6*abs(y-(a+z)/2)/(z-a),y) for y in range(a,z)];b=np.delete(b,min(c)[1],0);z-=1
        return b
    b=cut(b,hi[0],hi[1],k-nt);return cut(b,lo[0],lo[1],nt)
def make(w,total):
    h=head(w);hh=h.shape[0];b=body(w,total-hh+1);g=np.zeros((total,64),int);x0=(64-b.shape[1])//2;g[hh-1:hh-1+len(b),x0:x0+b.shape[1]]=b
    hood=np.where(np.isin(b[1:4],(T1,T2,T3)).any(0))[0];cx=x0+(hood.min()+hood.max())//2
    sk=np.argwhere(np.isin(h[-3:],(S0,S1,S2)));fx=(sk[:,1].min()+sk[:,1].max())//2;dx=cx-fx
    for y,x in zip(*np.where(h>0)):
        if 0<=x+dx<64:g[y,x+dx]=h[y,x]
    return g
if __name__=='__main__':
    PL={'b':BOY,'g':GIRL};W_=Image.new('RGB',(1700,1010),(120,168,200))
    for i,w in enumerate('bg'):
        g=make(w,64);np.save(w+'van.npy',g);t=make(w,74);np.save(w+'van74.npy',t);c=lambda a:Image.fromarray(np.array(PL[w],np.uint8)[a])
        W_.paste(c(t).resize((64*10,740),0).crop((60,0,580,740)),(i*850,0));W_.paste(c(g).resize((320,320),0),(i*850+490,20))
        W_.paste(c(g[:28]).resize((512,224),0),(i*850+60,760))
    W_.save('/tmp/fr/vn.png')
