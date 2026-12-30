exec(open('sig.py').read())
b.var(0x40FB,1);b.warp('Tidehaven_PokemonCenter',7,4,300)
A=SYM['gFonts'];f0=b.u32(A);print('gFonts',hex(A),hex(f0));n=0
b.tap('UP',6,20)
prev=b.rd(0x2000000,0x40000)
def nm(a):
    S=sorted((v,n_) for n_,v in SYM.items() if 0x2000000<=v<0x2040000);import bisect;i=bisect.bisect(S,(a,'~'))-1;return S[i][1]
for k in range(4000):
    keys=('A',) if (k//8)%5==0 else ()
    b.step(1,keys)
    cur=b.rd(0x2000000,0x40000)
    if b.u32(A)!=f0:
        o_=A-0x2000000;s=o_;e=o_
        while s>0 and cur[s-1]==0:s-=1
        while e<0x40000 and cur[e]==0:e+=1
        ch=[i for i in range(0x40000) if cur[i]!=prev[i]]
        near=[i for i in ch if abs(i-o_)<0x3000];print('frame',k,'zero run',hex(s+0x2000000),hex(e+0x2000000),nm(s+0x2000000),nm(e+0x2000000),'changed near',hex(min(near)+0x2000000),hex(max(near)+0x2000000),nm(min(near)+0x2000000),nm(max(near)+0x2000000),len(near));cap();Image.fromarray(o[-1]).save('/tmp/fr/font.png');break
    prev=cur
