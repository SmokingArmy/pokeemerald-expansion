"""Land goes on past the edge of a map: writes the seven tile wide frame of the maps on the coast (used by fieldmap.c)"""
import sys;sys.path.insert(0,'/home/claude/w');sys.path.insert(0,'/home/claude/emu')
from seams import *
from world import load,ID
MAPS=['Route102','Route103Coast','RiverRoad','Tidehaven']
STONE={94,112,113,120,121}
def inside(m,G):
    A=mp(m);w,h=A.w,A.h
    for y in range(h):
        for x in range(w):G[x,y]=int(A.d[y,x]&1023)
def strips(m):
    A=mp(m);w,h=A.w,A.h;S={}
    for n in load(m)['con']:
        o=n['offset'];N=mp(ID[n['map']]);d=n['direction']
        for y in range(-7,h+7):
            for x in range(-7,w+8):
                c=None
                if d=='up' and y<0:c=(x-o,N.h+y)
                if d=='down' and y>=h:c=(x-o,y-h)
                if d=='left' and x<0:c=(N.w+x,y-o)
                if d=='right' and x>=w:c=(x-w,y-o)
                if c and 0<=c[0]<N.w and 0<=c[1]<N.h:S[x,y]=(int(N.d[c[1],c[0]]&1023),d)
    return S
def frame(m):
    A=mp(m);w,h=A.w,A.h;G={};inside(m,G);S=strips(m);F=dict(G)
    for c,(v,d) in S.items():F[c]=v
    for y in range(-7,h+7):
        if 0<=y<h:
            for x in range(-7,0):F.setdefault((x,y),G[x%2,y])
            for x in range(w,w+8):F.setdefault((x,y),G[w-2+(x-w)%2,y])
        else:
            xs=[x for x in range(0,w) if (x,y) in S and S[x,y][1] in('up','down')]
            if xs:
                a,b=min(xs),max(xs)
                e=lambda p:float(np.abs(A.metat(F[p,y]).mean((0,1))-A.metat(F[p+1,y]).mean((0,1))).sum())
                l=min((a,a+1),key=e);r=min((b-1,b-2),key=e) # both halves of one tree
                for x in range(-7,a):F.setdefault((x,y),F[l+(x-l)%2,y])
                if l==a+1 and F[a,y]!=F[a+2,y]:
                    for q in range(a+2,b):
                        if F[q,y]==F[a,y]:F[a-1,y]=F[q-1,y];break
                for x in range(b+1,w+8):F.setdefault((x,y),F[r+(x-r)%2,y])
                if r==b-2 and F[b,y]!=F[b-2,y]:
                    for q in range(b-1,a,-1):
                        if F[q,y]==F[b,y]:F[b+1,y]=F[q+1,y];break
    for x in range(-7,w+8):
        for y in range(-7,0):F.setdefault((x,y),F[x,y%4])
        for y in range(h,h+7):F.setdefault((x,y),F[x,h-4+(y-h)%4])
    for c in F: # no rows of the same little stone
        if c not in S and not(0<=c[0]<w and 0<=c[1]<h) and A.d[min(max(c[1],0),h-1),min(max(c[0],0),w-1)]>=0 and F[c] in STONE:F[c]=97
    if m=='Route102':
        wood(F,S,w,h)
        for y in range(-7,0):
            for x in range(-7,27):F[x,y]=97
    if m=='RiverRoad':
        for y in range(-7,0): # straight river banks
            for x,v in((42,97),(43,758),(44,(749,757,749,757)[y%4])):F[x,y]=v
        for x in range(55,62):
            for y in range(h,h+7):F[x,y]=F[x,43]
    return F
def wood(F,S,w,h):
    Z={(x,y) for x in range(-7,w+8) for y in range(-7,h+7) if (x,y) not in S and not(0<=x<w and 0<=y<h) and ((y<0 and x>=28) or (x>=w and y<=9) or (x<0 and 21<=y<=29))}
    for c in Z:F[c]=0
    T=set()
    for y in range(-7,30,2):
        for x in range(-8,w+8):
            if (x+y//2)%2:continue
            t=[(x+i,y+j) for i in(0,1) for j in range(3)]
            if all(c in Z or not(-7<=c[0]<w+8 and -7<=c[1]) for c in t):T.add((x,y))
    up={};lo={}
    for x,y in T:
        for k in(0,1):lo[x+k,y]=k;up[x+k,y+2]=k;F[x+k,y+1]=(562,563)[k]
    for q in set(up)|set(lo):
        l,u=lo.get(q),up.get(q);F[q]=(541,540)[u] if l is None else ((564,567)[l] if u is None else (566,565)[l])
    for y in range(34,37):
        for x in range(-7,0):F[x,y]=0
    for x,y in((-3,34),(-6,35)):F[x,y]=56;F[x,y+1]=57
def pic(m,F):
    A=mp(m);z=np.zeros((16,16,3),np.uint8)
    return Image.fromarray(np.vstack([np.hstack([A.metat(F[i,j]) if (i,j) in F else z for i in range(-7,A.w+8)]) for j in range(-7,A.h+7)]))
if __name__=='__main__':
    import struct
    out=[]
    for m in MAPS:
        F=frame(m);A=mp(m);v=pic(m,F)
        from PIL import ImageDraw
        ImageDraw.Draw(v).rectangle((112,112,112+A.w*16,112+A.h*16),outline=(255,0,0));v.save(f'/tmp/fr/ext_{m}.png')
        L=[F[x,y] for y in range(-7,A.h+7) for x in range(-7,A.w+8) if not(0<=x<A.w and 0<=y<A.h)]
        d=f'/home/claude/repo/data/layouts/{m}/frame.bin';open(d,'wb').write(struct.pack('<%dH'%len(L),*L));print(m,len(L))
