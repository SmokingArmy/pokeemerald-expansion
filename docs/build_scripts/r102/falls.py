"""Route 102: a rock face with a waterfall, a pool with stepping stones, and the way in behind the water."""
from mapkit import *
import art2
K=Kit('LAYOUT_ROUTE102','/home/claude/w/r102/old.bin')
C=art2.cut;B=np.array(Image.open('/mnt/user-data/uploads/a034d183-image.png').convert('RGBA'))
def cutB(x0,y0,x1,y1):a=B[y0:y1,x0:x1];return a[...,:3].copy(),a[...,3]>200
def nograss(q):a,m=q;r=a.astype(int);return a,m&~((r[...,1]>r[...,0]+12)&(r[...,1]>110))
CLF=art2.cut(321,337,369,385);WALL=art2.cut(640,369,656,385);MID=art2.cut(609,353,641,369)
cell=lambda q,r,c:(q[0][r*16:r*16+16,c*16:c*16+16],q[1][r*16:r*16+16,c*16:c*16+16])
FB=cutB(877,400,915,464)
def fall(shift,w=48,h=80):                             # one frame of the water: bands that slide down, period 16
    a=np.zeros((h,w,3),np.uint8);C_=[CL(q) for q in('4890b8','58a8d0','78c0e0','a8e0f0','e8f8f8')]
    for y in range(h):
        for x in range(w):
            u=(y-shift+int(2.2*np.sin(x*.52)+1.3*np.sin(x*1.13+2)))%16;k=4 if u==0 else 3 if u in(1,2) else 2 if u in(3,4,5) else 1 if u<11 else 0
            if (x*7+y*3-shift*3)%23==0 and k in(0,1):k+=1
            if x in(0,w-1):k=max(0,k-1)
            a[y,x]=C_[k]
    return a
RIM=[CL(q) for q in('f0f8f8','c0e8f8')]
def foam():
    i=Image.new('RGBA',(64,16),(0,0,0,0));D=ImageDraw.Draw(i);r=np.random.RandomState(2)
    for k in range(26):x=r.randint(2,58);y=r.randint(2,11);s=r.randint(3,7);D.ellipse((x-s//2,y-s//2,x+s//2,y+s//2-1),fill=RIM[1])
    for k in range(20):x=r.randint(5,56);y=r.randint(1,8);s=r.randint(2,5);D.ellipse((x-s//2,y-s//2,x+s//2,y+s//2),fill=RIM[0])
    a=np.array(i);return a[...,:3],a[...,3]>0
def stone():
    i=Image.new('RGBA',(16,16),(0,0,0,0));D=ImageDraw.Draw(i);D.ellipse((1,3,14,14),fill=CL('283848'));D.ellipse((2,3,13,12),fill=CL('788898'));D.ellipse((3,3,12,9),fill=CL('a8b8c0'));D.line((5,5,8,4),fill=CL('d8e0e8'));a=np.array(i);return a[...,:3],a[...,3]>0
F0=fall(0);cliff=nograss(CLF);wall=nograss(WALL);mid=nograss(MID)
full=lambda a:np.ones(a.shape[:2],bool)
K.pal[6]=fitpal([(*cliff,1),(*wall,1),(F0,full(F0),1),(*foam(),.5),(*stone(),.5)])
# ---- ground: clear the old hill, keep its trees at the back
SHIFT=0
for y in range(0,11):
    for x in range(31,42):
        if y<5 or K.d[y,x]>>10&3 and (int(K.d[y,x])&1023) not in(0,) and y<10:K.put(x,y,0)
for y in range(5,11):
    for x in range(31,42):
        if (int(K.d[y,x])&1023) in(3,4,5,6):K.put(x,y,0)
X0,X1=30,41                                            # the face spans the plateau
def face(x,y,q,over=False):K.add(q,x,y,6,solid=True)
tr=[(30,0),(32,0),(34,0),(36,0),(38,0),(40,0)]
CO={}
for x,y in tr:
    for k in(0,1):CO[x+k,y]=('m',k);CO[x+k,y+1]=('b',k)
for (x,y),(t,k) in CO.items():
    e=[int(v) for v in LAWN]+T_MID[k]+[0]*4 if t=='m' else list(T_BOT[k])+[0]*8
    if 31<=x<=41:K.d[y,x]=K.block(e,0)|1<<10|3<<12
for x in range(31,42):
    K.put(x,2,0,1);face(x,2,cell(cliff,0,1) if 0 else cell(cliff,2,1))
    for y in(3,4):K.put(x,y,0,1);face(x,y,cell(mid,0,x%2))
    K.put(x,5,0,1);face(x,5,cell(wall,0,0))
# water: tiles of its own, so they can move
FT=[]
def ftile(col,row,sh):a=fall(sh)[row*8:row*8+8,col*8:col*8+8];e=((a.astype(float)[:,:,None]-K.pal[6][None,None,1:])**2*W3).sum(3);return (e.argmin(2)+1).astype(np.uint8)
base=K.free[0];ids={}
for r in(0,1):
    for c in range(6):ids[r,c]=K.free.pop(0);K.T[ids[r,c]-512]=ftile(c,r,0)
assert [ids[r,c] for r in(0,1) for c in range(6)]==list(range(base,base+12)),'the moving tiles must sit side by side'
FR=np.stack([np.stack([ftile(c,r,s*2) for r in(0,1) for c in range(6)]) for s in range(8)]);np.save('frames.npy',FR);json.dump(base,open('base.json','w'))
for y in range(2,6):
    for k,x in enumerate((35,36,37)):
        w=[ids[0,k*2]|6<<12,ids[0,k*2+1]|6<<12,ids[1,k*2]|6<<12,ids[1,k*2+1]|6<<12]
        if (x,y)==(36,5):K.d[y,x]=K.block([0]*4+[0]*4+w,EN['MB_NON_ANIMATED_DOOR'])|0<<10|3<<12
        else:K.d[y,x]=K.block(w+[0]*8,0)|1<<10|3<<12
GR={15:1,0:7,1:11,2:14,3:15,4:19,5:22,6:23,7:27,8:28,9:29,10:30,11:31,12:32,13:35,14:36}
# the pool: same shore as the lakes
WT=dict(WWWW=97,gggW=88,ggWg=90,Wggg=106,gWgg=104,ggWW=89,WWgg=105,gWgW=96,WgWg=98,WgWW=93,gWWW=92,WWWg=101,WWgW=100)
V=np.zeros((46,78),bool)
for y in range(46):
    for x in range(78):V[y,x]=((x-36.5)/3.7)**2+((y-6.3)/2.15)**2<1 and y>=5
for y in range(6,10):
    for x in range(32,42):
        q=''.join('W' if V[a,b] or (a<=6 and 34<=b<=39) else 'g' for a,b in((y,x),(y,x+1),(y+1,x),(y+1,x+1)))
        if q!='gggg':K.put(x,y,WT.get(q,97),1,3 if q!='WWWW' else 3)
G={(x,y) for y in range(5,11) for x in range(29,43) if (int(K.d[y,x])&1023) in GR.values()}
G|={(31,6),(32,7),(31,7),(41,6),(41,7),(40,7)}
G={q for q in G if (int(K.d[q[1],q[0]])&1023) in list(GR.values())+[0] and not(q[0]==36)}
for _ in range(2):G={q for q in G if sum((q[0]+a,q[1]+b) in G for a,b in((1,0),(-1,0),(0,1),(0,-1)))>=1}
for x,y in[(x,y) for y in range(5,11) for x in range(29,43) if (int(K.d[y,x])&1023) in GR.values()]:K.put(x,y,0)
for x,y in G:K.put(x,y,GR[int((x,y-1) in G)|int((x+1,y) in G)<<1|int((x,y+1) in G)<<2|int((x-1,y) in G)<<3])
for y in(9,10):
    if (int(K.d[y,31])&1023)==57:K.put(31,y,0)
fa,fm=foam();sa,sm=stone();q=(slice(0,16),slice(24,40));fa,fm=fa.copy(),fm.copy();fa[q][sm]=sa[sm];fm[q]|=sm   # stone sits in the foam, below the player
K.add((fa,fm),34,6,6,dx=8,dy=0,over=0)
for y in(6,7,8):
    if y>6:K.add(stone(),36,y,6,solid=False,beh='MB_NORMAL')
    else:v=int(K.d[y,36]);K.d[y,36]=K.block(K.ent(v&1023),EN['MB_NORMAL'])|v&0xFC00
    K.d[y,36]=int(K.d[y,36])&~0xC00
if __name__=='__main__':
    i=K.render('/tmp/fr/r102.png');i.crop((416,0,736,224)).resize((1600,1120),0).save('/tmp/fr/cl.png');print('left',len(K.free),len(K.fb))
