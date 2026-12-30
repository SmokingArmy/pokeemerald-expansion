from PIL import Image,ImageDraw
import os
G='/home/claude/repo/graphics/pokemon/'
def pal(p):
    L=open(p).read().split('\n')[3:19];return [tuple(int(v)>>3 for v in l.split()) for l in L]
lum=lambda c:(c[0]*77+c[1]*151+c[2]*28)//256
def hue(c):
    m,n=max(c),min(c);d=m-n
    if d==0:return 0
    r,g,b=c
    if m==r:h=32*(g-b)//d
    elif m==g:h=64+32*(b-r)//d
    else:h=128+32*(r-g)//d
    return h%192
def old(P):
    s=[[0]*4,[0]*4];M=[]
    for i,c in enumerate(P):
        if i and 5<=lum(c)<26:
            k=0 if lum(c)>=14 else 1
            for j in range(3):s[k][j]+=c[j]
            s[k][3]+=1
    M=[tuple(x//s[k][3] for x in s[k][:3]) if s[k][3] else ((20,)*3,(9,)*3)[k] for k in(0,1)]
    return apply(P,M)
def apply(P,M):
    o=[]
    for c in P:
        l=lum(c);o.append((31,31,31) if l>=26 else (2,2,2) if l<5 else M[0] if l>=14 else M[1])
    return o
def new(P,N=[1]*16):
    M=[]
    for k in(0,1):
        I=[i for i in range(1,16) if 5<=lum(P[i])<26 and (lum(P[i])<14)==k]
        w=lambda i:N[i]*(4+max(P[i])-min(P[i]))
        best=max(I,key=lambda i:sum(w(j) for j in I if min((hue(P[i])-hue(P[j]))%192,(hue(P[j])-hue(P[i]))%192)<=20),default=None)
        if best is None:M.append(((20,)*3,(9,)*3)[k]);continue
        J=[j for j in I if min((hue(P[best])-hue(P[j]))%192,(hue(P[j])-hue(P[best]))%192)<=20]
        W=max(1,sum(w(j) for j in J));c=[sum(P[j][q]*w(j) for j in J)//W for q in range(3)]
        g=lum(c);M.append(tuple(min(31,max(0,g+(x-g)*5//4)) for x in c))
    return apply(P,M)
S='hoothoot wooper sentret mareep poliwag hoppip ledyba flaaffy quagsire girafarig miltank dunsparce magikarp poliwhirl marill gyarados raticate cinderoid tidalune florastra pikachu venusaur'.split()
im=Image.new('RGB',(66*11,66*6+0),'white')
def cnt(s):
    p=G+s+'/anim_front.png'
    if not os.path.exists(p):p=G+s+'/front.png'
    h=Image.open(p).crop((0,0,64,64)).histogram();return h[:16]
def spr(s,P):
    p=G+s+'/anim_front.png'
    if not os.path.exists(p):p=G+s+'/front.png'
    if not os.path.exists(p):return None
    a=Image.open(p).crop((0,0,64,64));o=Image.new('RGB',(64,64),'white');A=a.load();O=o.load()
    for y in range(64):
        for x in range(64):
            v=A[x,y]
            if v:O[x,y]=tuple(q*255//31 for q in P[v])
    return o
if __name__=='__main__':
    for n,s in enumerate(S):
        f=G+s+('/shiny.pal' if s=='gyarados' else '/normal.pal')
        if not os.path.exists(f):print('no',s);continue
        P=pal(f)
        for r,q in enumerate((P,old(P),new(P,cnt(s)))):
            t=spr(s,q)
            if t:im.paste(t,(n%11*66,(n//11*3+r)*66))
    im.resize((im.width*2,im.height*2),0).save('/tmp/fr/four.png')
