import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/clean']
import mapr,json,numpy as np
from collections import Counter,defaultdict
R='/home/claude/repo/'
WIN={'LAYOUT_LITTLEROOT_TOWN':[(280,470,365,520),(360,355,450,385),(500,545,600,580),(600,405,680,430)],'LAYOUT_OLDALE_TOWN':[(150,238,230,260),(490,225,580,300),(570,405,640,430),(150,555,235,580),(150,417,230,450),(460,430,550,470)]}
def tr(m,X,Y):
    """topmost opaque entry at a map pixel"""
    k=int(m.d[Y//16,X//16])&1023;S=m.P if k<512 else m.S;q=np.asarray(S.meta).reshape(-1,12)[k%512].astype(int);c=(Y%16//8)*2+X%16//8
    for l in(2,1,0):
        t=q[l*4+c];i=t&1023;T=(m.P.tiles[i] if i<512 else m.S.tiles[i-512]);y,x=Y%8,X%8
        if t&1024:x=7-x
        if t&2048:y=7-y
        v=int(T[y,x])
        if v:return k,l*4+c,i,t>>12,v
if __name__=='__main__':
    for n,L in WIN.items():
        m=mapr.Map(n);im=np.array(m.render().convert('RGB')).astype(int);U=Counter();W=set()
        for x0,y0,x1,y1 in L:
            for y in range(y0,y1):
                for x in range(x0,x1):
                    r,g,b=im[y,x]
                    if b>r+40 and b>=g:
                        e=tr(m,x,y);U[e[3],e[4],e[2]>=512]+=1;W.add((e[2],e[3]))
        print(n,m.P.dir.split('/')[-1],m.S.dir.split('/')[-1])
        for (p,v,s),c in sorted(U.items()):
            pal=(m.P if p<7 else m.S).pals[p];ot=Counter()
            for A in(m.P,m.S):
                for k,q in enumerate(np.asarray(A.meta).reshape(-1,12)):
                    for t in np.ravel(q):
                        t=int(t);i=t&1023
                        if t>>12==p and (i,p) not in W:
                            T=m.P.tiles[i] if i<512 else m.S.tiles[i-512];z=int((T==v).sum())
                            if z:ot[i]+=z
            print('  pal',p,'col',v,tuple(map(int,pal[v])),'window px',c,'tile in sec' if s else 'tile in prim','other tiles using it',dict(list(ot.items())[:10]))
