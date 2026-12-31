"""RIFT RUNNER: cap and jacket with a glowing rift through them, on our own two heroes. Every pose."""
import sys
src=open("/home/claude/repo/docs/build_scripts/nexus_cape.py").read();exec(src[:src.index("def paint(")])
R1,R2=(136,24,48),(216,48,64)
PAL={g:p[:14]+[R1,R2] for g,p in PAL.items()}
CO=dict(K=K,D=DK,S=ST,M=MID,H=HI,W=WH,A=A,B=B,G=10,T=ST)
def caps(base,shade,band,bs,core):
    r=lambda l:[x.translate(str.maketrans({'b':base,'s':shade,'w':band,'d':bs,'c':core})) for x in l]
    return {'F':r(["......KKKKKK......","....KKbbbbbbKK....","...KbbbbbbbHbbK...","..KbbbbbbHHMbbsK..","..KbbbbHHHMbbbsK..",".KbbbbHHHMbbbbssK.",".KbbbbHMbbbbbbssK.",".KwwwwwwwwwwwwwdK.",".KwwwwwwwwwwwwwwK.","..KKddddddddddKK..","....KKKKKKKKKK...."]),
    'B':r(["......KKKKKK......","....KKbbbbbbKK....","...KbbbbbbbbbbK...","..KbbbbbbbbbbbsK..","..KbbbbbbbbbbbsK..",".KbbbbbbbbbbbbssK.",".KbbbbbbbbbbbsssK.",".KsbbbKKKKKKbsssK.",".KdwwKMHHHHMKwwdK.",".KKddKKKKKKKKddKK.","...KK........KK..."]),
    'S':r([".......KKKKKKK....",".....KKbbbbbbbKK..","....KbbbbbbHbbbsK.","...KbbbbbHHMbbbssK","...KbbbHHHMbbbbssK","..KbbbHHHMbbbbbssK","..KbbbHMbbbbbbsssK","KKKwwwwwwwwwwwwdK.","KwwwwwwwddddddddK.","KKddddKKKKKKKKKK..","..KKKK............"])}
CAP={'male':caps('B','A','W','S','W'),'female':caps('W','G','B','A','D')}
for g in CAP:
    for v in CAP[g]:assert all(len(l)==18 for l in CAP[g][v]),(g,v,[len(l) for l in CAP[g][v]])
X=np.arange(32)[None];Y=np.arange(32)[:,None]
def frame(g,k,n,f,T):
    v=VIEW[k][n];dx,dy=headoff(T[v],f);cy=19+dy;o=f.copy();feet=np.nonzero(f.any(1))[0][-1];top=3+dy;act=k in('fishing','fieldmove')
    # jacket: what was teal is red now, with the rift down the middle
    c=15+dx;pods=((X<=8)|(X>=22))&(Y>=19) if k=='jet' and v!='S' else (X>=21)&(Y>=20) if k=='jet' else np.zeros((32,32),bool)
    low=min(feet-4,cy+(3 if k=='machbike' else 4 if k in('fishing','surfing','jet') else 5))
    hair=shift(T[v],dx,dy)>0
    # the hood; her glasses and the face stay as they are
    face=(X>=c-4)&(X<=c+5)&(Y<=cy+(1 if g=='female' else 0)) if v=='F' else (X<=c+1)&(Y<=cy+1) if v=='S' else np.zeros((32,32),bool)
    J=(Y>=cy-(v!='S'))&(Y<=low)&~pods&~hair&~face
    o[J&(f==MID)]=B;o[J&(f==LO)]=A;o[J&(f==HI)]=WH
    # vest over white sleeves
    V=J&(Y>=cy+1)&((X>=c-3)&(X<=c+4) if v!='S' else (X>=c-4)&(X<=c+5))
    o[V&(f==ST)]=B;o[V&(f==DK)]=A
    if v!='S':
        L=J&(Y>=cy+1)&~V&(X>=c-6)&(X<=c+7)&(k!='fishing')
        o[L&(f==ST)]=WH;o[L&(f==DK)]=10
        # the glowing rift down the front
        if v=='F' and k!='fishing':
            for y,x in((cy+3,0),(cy+4,1),(cy+5,0)):
                if y<=low and V[y,c+x]:o[y,c+x]=HI if y!=cy+4 else MID
    # cap
    keep=(X>=21+dx)&(v=='S') if g=='female' else np.zeros((32,32),bool)
    gone=(Y<=top+8)&~keep
    if act:o[gone&np.isin(f,(2,3,LO,MID,HI,10,DK))&(hair|(X>5+dx)&(X<26+dx)&(Y<top+9)&np.isin(f,(2,3,LO,MID,HI,10)))]=0
    else:o[gone&(Y<cy-3)]=0
    hand=np.zeros((32,32),bool)
    if act:
        s=shift(T[v],dx,dy);hand=np.isin(f,(8,9,WH,13))&(s==0)&((X>=20+dx)|(X<=9+dx))&(Y<cy);hand|=edge(hand)&(f==K)&(s==0)
        # stray outline of the hair that was there
        o[(Y<=top+7)&(f==K)&hair&~keep]=0
    x0=(5 if v=='S' else 7)
    for r,l in enumerate(CAP[g][v]):
        for c_,q in enumerate(l):
            y,x=top+r,x0+c_+dx
            if q!='.' and 0<=y<32 and 0<=x<32 and not hand[y,x]:o[y,x]=CO[q]
    if k=='fishing' and v=='S':
        # the rod went into the hair; join it to the cap
        for y in range(top,top+9):
            r=[x for x in range(20,32) if o[y,x] in(K,DK,ST)]
            e=[x for x in range(32) if o[y,x]==0 and 0<x<31]
            if r and f[y,r[-1]]>0 and o[y,r[-1]-1]>0:
                x=r[-1]
                while x>15 and o[y,x]>0:x-=1
                g0=x
                while x>15 and o[y,x]==0:x-=1
                if x>15 and g0-x<8:o[y,x+1:g0+1]=DK
    return o
out={}
for g in PAL:
    N=load(g,'normal');T={}
    for i,v in enumerate('FBS'):
        t=N[i].copy();t[19:]=0
        if v!='B':t[18][(t[18]!=8)&(t[18]!=9)&(t[18]!=10)]=0
        if g=='female' and v=='B':t[19]=np.where(np.isin(N[i][19],(2,3,5,6)),N[i][19],0)
        T[v]=t
    for k in VIEW:out[g,k]=[frame(g,k,n,f,T) for n,f in enumerate(load(g,k))]
def im(g,fs):
    i=Image.fromarray(np.concatenate(fs,1).astype(np.uint8));i.putpalette(sum(map(list,PAL[g]),[]));return i
if len(sys.argv)>1:
    for (g,k),fs in out.items():im(g,fs).save(P+f'costumes/rift_runner_{g}_{k}.png',bits=4)
    for g in PAL:open(f'/home/claude/repo/graphics/object_events/palettes/rift_runner_{g}.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%tuple(c) for c in PAL[g]))
i=src.index("S=[]\nfor g in PAL:");exec(src[i:])
