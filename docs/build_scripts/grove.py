import re,json
s=open('/home/claude/w/route2.py').read()
h=s[:s.index("# ---- land and water ----")].replace("W,H=70,40","W,H=36,35").replace("random.seed(5)","random.seed(12)")
m=s[s.index("# ---- sprites: composed"):s.index("NO=cells(")]
exec(h);exec(m)
import numpy as np
CX=17
opn=lambda x,y,g=0:((x-CX)/(8.3+g))**2+((y-12.6)/(5.7+g))**2<1+.10*math.sin(x*1.3+y*.8)
PR=[(CX,15,CX+1,24),(CX,23,CX+4,24),(CX+3,23,CX+4,35)]
pathd=lambda x,y:min(max(a-x-1,x-c,0)+max(b-y-1,y-d,0) for a,b,c,d in PR)
# pond on the left, tucked against the trees
pv=verts(lambda x,y:((x-10.6)/2.3)**2+((y-14.4)/1.6)**2<1);lay(pv,WT,'W')
lay(verts(rects(PR)),PT,'P')
NO={(x,y) for y in range(H) for x in range(W) if opn(x+.0,y+.0) or pathd(x,y)<=1}
for a in(0,1):
    for y in range(-2,H,1):
        for x in range(-1,W):
            if a==0 and (y%2 or (x+(y//2))%2):continue
            tryput(x,y,TREE,True)
for y in range(H-1):
    for x in range(W):
        if free(x,y):tryput(x,y,PINE,True)
taken={(sx+a,sy+c) for sx,sy,S in sprites for a,c,i in S}
F=lambda x,y,i:one(x,y,i) if 0<=x<W and 0<=y<H and base[y,x]==0 and (x,y) not in taken else None
PX,PY=CX,10      # portal foot
keepout={(x,y) for x in range(CX-4,CX+5) for y in range(8,15)}|{(CX,15),(CX,16)}
# flower ring around the portal, broken at the path
for k in range(40):
    a=k/40*2*math.pi;x=round(CX+5.2*math.cos(a));y=round(11+4.1*math.sin(a))
    if (x,y) in keepout and y>8 and abs(x-CX)<4:continue
    if abs(x-CX)<=1 and y>12:continue
    F(x,y,(4,6,5,3)[k//3%4])
for x,y,i in((CX-3,7,4),(CX-2,7,6),(CX-1,7,4),(CX+1,7,4),(CX+2,7,6),(CX+3,7,4),(CX,6,5),(CX-2,6,3),(CX+2,6,3)):F(x,y,i)
if (base[14,10]==97):one(10,14,94)
for y in range(H):
    for x in range(W):
        if base[y,x] or (x,y) in taken or (x,y) in keepout:continue
        nt=any((x+a,y+c) in taken for a in(-1,0,1) for c in(-1,0,1));r=random.random()
        if y>16 and pathd(x,y)>=1:
            if r<.42:F(x,y,(3,4,5,6)[(x+y//2)%4])
            elif r<.55:F(x,y,2)
        elif nt and y<=17:
            if r<.45:F(x,y,(5,3,4,6)[(x//2+y)%4])
            elif r<.62:F(x,y,2)
            elif r<.68:F(x,y,319)
out=base.copy();bake()
treecore={(sx+a,sy+b) for sx,sy,S in sprites for a,b,i in S if i not in(40,43)}
blk=np.zeros((H,W),np.uint16)
for y in range(H):
    for x in range(W):
        i=int(out[y,x]);v=best.get(i)
        f=(1<<10)|(3<<12) if (x,y) in treecore or i==319 else 3<<12 if base[y,x]==0 or i in(3,4,5,6) or i in PT.values() else (v&0xFC00) if v is not None else (1<<10)|(3<<12)
        blk[y,x]=i|f
WK={(x,y) for y in range(H) for x in range(W) if not blk[y,x]>>10&3 and blk[y,x]>>12!=1}
im=T.render(blk&1023).convert('RGB');im.save('/tmp/fr/g.png')
if __name__=='__main__':
    from PIL import ImageDraw
    o=im.resize((W*48,H*48),0);o.save('/tmp/fr/g2.png');print(W,H,'free cells',len(WK))
