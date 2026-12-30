"""Paints maps with the Evermere tiles: rounded paths and grass, closed plateaus, whole trees.
New blocks are only new stacks of tiles that already exist."""
import sys;sys.path.insert(0,'/home/claude/w')
from mapr import *
import mapr
P=TS('gTileset_EvermereOutdoors');S=TS('gTileset_EvermereCoast');PM=P.meta.reshape(-1,12).copy();SM=S.meta.reshape(-1,12).copy();PA=P.attr.copy();SA=S.attr.copy()
if len(SM)<512:SM=np.vstack([SM,np.zeros((512-len(SM),12),SM.dtype)]);SA=np.r_[SA,np.zeros(512-len(SA),SA.dtype)]
if len(PM)<512:PM=np.vstack([PM,np.zeros((512-len(PM),12),PM.dtype)]);PA=np.r_[PA,np.zeros(512-len(PA),PA.dtype)]
ENT=lambda i:[int(v) for v in (PM[i] if i<512 else SM[i-512])]
ATT=lambda i:int(PA[i] if i<512 else SA[i-512])
used=set()
for l in LAY.values():
    if l.get('primary_tileset')=='gTileset_EvermereOutdoors':
        for f in('blockdata_filepath','border_filepath'):used|={int(v)&1023 for v in np.fromfile(R+l[f],'<u2')}
import glob
for f in glob.glob(R+'data/maps/*/scripts.inc'):
    if re.search('Littleroot|Evermere|Route10[12]|Oldale',f):used|={int(m) for m in re.findall(r'setmetatile \d+, \d+, (\d+)',open(f).read())}
import os
_r3=np.fromfile(R+'data/layouts/Route103Coast/map.bin','<u2').reshape(62,60)&1023
SM_COAST=SM.copy();SA_COAST=SA.copy()
if os.environ.get('STEP')=='A':KS={i for i in range(512,1024) if SM[i-512].any()}
else:KS={int(v) for v in _r3[:,44:].ravel() if v>=512}|{int(v) for v in _r3.ravel() if v>=512 and set((SM[v-512][SM[v-512]>0]>>12).tolist())<={6}}|{607,615,623,885}
for i in range(512,1024):
    if i not in KS:SM[i-512]=0;SA[i-512]=0
FP=[];FS=[512+i for i in range(1,512) if 512+i not in KS and not SM_COAST[i].any()]+[512+i for i in range(1,512) if 512+i not in KS and SM_COAST[i].any()]
IDX={}
for i in list(range(512))+list(range(512,1024)):
    e=ENT(i)
    if any(e) or i==0:IDX.setdefault((tuple(e),ATT(i)),i)
newp=news=0
def block(e,a,prim=False):
    global newp,news
    k=(tuple(e),a);i=IDX.get(k)
    if i is not None and not(prim and i>=512):return i
    i=FP.pop(0) if prim else (FS.pop(0) if FS else FP.pop(0));IDX[k]=i
    if i<512:PM[i]=e;PA[i]=a;newp+=1
    else:SM[i-512]=e;SA[i-512]=a;news+=1
    return i
LAWN=[0x7001,0x7002,0x7003,0x7004]
lawnpx=np.array(TS_L:=None) if 0 else None
GR={15:1,0:7,1:11,2:14,3:15,4:19,5:22,6:23,7:27,8:28,9:29,10:30,11:31,12:32,13:35,14:36}
_m=Map('LAYOUT_ROUTE102');_m.P=P;_m.S=S
pic=lambda i:_m.metat(i)
def isl(i):p=pic(i).astype(int);return p[...,1]>p[...,0]+15
CORN={}
for i in(12,13,20,21):
    l=isl(i);q={'NW':l[:5,:5].mean(),'NE':l[:5,-5:].mean(),'SW':l[-5:,:5].mean(),'SE':l[-5:,-5:].mean()};CORN[max(q,key=q.get)]=i
def path_id(m,x,y):
    H,W=m.shape;g=lambda a,b:bool(m[min(max(b,0),H-1),min(max(a,0),W-1)]);n,e,s,w=g(x,y-1),g(x+1,y),g(x,y+1),g(x-1,y)
    if n and e and s and w:
        for k,(a,b) in dict(NW=(-1,-1),NE=(1,-1),SW=(-1,1),SE=(1,1)).items():
            if not g(x+a,y+b):return CORN[k]
        return 17
    t={(0,1,1,0):8,(0,1,1,1):9,(0,0,1,1):10,(1,1,1,0):16,(1,0,1,1):18,(1,1,0,0):24,(1,1,0,1):25,(1,0,0,1):26}.get((int(n),int(e),int(s),int(w)))
    assert t is not None,('path too thin',x,y,(n,e,s,w));return t
# the big tree
T_TOP=([0x7005,0x7006,0x7007,0x7008],[0x7406,0x7405,0x7408,0x7407]);T_MID=([0x700d,0x700e,0x700f,0x7010],[0x740e,0x740d,0x7410,0x740f]);T_BOT=([0x7011,0x7012,0x7013,0x7014],[0x7412,0x7411,0x7414,0x7413]);OL=[0,0x7080,0,0x7081];OR=[0x7480,0,0x7481,0]
def trees_in(m):                                       # where whole trees stand: column of the left half, middle row
    o=[]
    for y in range(m.h):
        for x in range(m.w):
            e=[int(v) for v in (m.P if (int(m.d[y,x])&1023)<512 else m.S).meta[(int(m.d[y,x])&1023)%512*12:][:12]]
            if 0x700d in e or 0x700e in e or 0x7010 in e:o.append((x,y))
    return o
TLI=407;_t=pic(407)[:,::-1].astype(int);TRI=min((i for i in range(1024) if any(ENT(i))),key=lambda i:np.abs(pic(i).astype(int)-_t).sum())
def full(q):return all(v and np.asarray((P.tiles if (int(v)&1023)<512 else S.tiles)[(int(v)&1023)%512]).all() for v in q)
class Paint:
    def __init__(s,w,h,base=None):
        s.w,s.h=w,h;s.g=np.zeros((h,w),int);s.col=np.zeros((h,w),int);s.tr=[];s.keep=np.zeros((h,w),bool);s.d=np.zeros((h,w),int) if base is None else base.copy().astype(int);s.force={}
    def put(s,x,y,i,col=None,elev=3):
        s.g[y,x]=i;s.col[y,x]=(ATT(i)&0) if col is None else col
    def path(s,m):
        for y,x in np.argwhere(m):
            if 0<=x<s.w and 0<=y<s.h:s.put(x,y,path_id(m,x,y),0)
    def grass(s,cells):
        c=set(cells)
        for x,y in c:
            k=int((x,y-1) in c)|int((x+1,y) in c)<<1|int((x,y+1) in c)<<2|int((x-1,y) in c)<<3;s.put(x,y,GR[k],0)
    def hill(s,x0,y0,x1,y1,stairs=None):               # closed plateau; stairs: left cell of three in the front
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                i=64 if (x,y)==(x0,y0) else 66 if (x,y)==(x1,y0) else 80 if (x,y)==(x0,y1) else 82 if (x,y)==(x1,y1) else 65 if y==y0 else 81 if y==y1 else 72 if x==x0 else 74 if x==x1 else None
                if i is not None:s.put(x,y,i,1)
        if stairs is not None:
            for k,i in enumerate((116,117,118)):s.put(stairs+k,y1,i,0)
    def hill2(s,x0,y0,x1,y1,stairs,cut):               # plateau with stepped corners; cut: which corners step in by one
        s.hill(x0,y0,x1,y1);g=lambda x,y,i,c=1:s.put(x,y,i,c)
        if 'a' in cut:g(x0,y0,0,0);g(x0+1,y0,64);g(x0,y0+1,64);g(x0+1,y0+1,TLI)
        if 'b' in cut:g(x1,y0,0,0);g(x1-1,y0,66);g(x1,y0+1,66);g(x1-1,y0+1,TRI)
        if 'c' in cut:g(x0,y1,0,0);g(x0+1,y1,80);g(x0,y1-1,80);g(x0+1,y1-1,227)
        if 'd' in cut:g(x1,y1,0,0);g(x1-1,y1,82);g(x1,y1-1,82);g(x1-1,y1-1,327)
        for k,i in enumerate((116,117,118)):g(stairs+k,y1,i,0)
    def stamp(s,m,x0,y0,x1,y1,dx,dy):
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):v=int(m.d[y,x]);s.put(dx+x-x0,dy+y-y0,v&1023,v>>10&3);s.elev=getattr(s,'elev',{});s.elev[dx+x-x0,dy+y-y0]=v>>12
    def tree(s,*l):s.tr+=l
    def bake(s,zone,primrows=()):
        s.tr=sorted(set(s.tr),key=lambda t:(t[1],t[0]));C={}
        for x,y in s.tr:
            for k in(0,1):C.setdefault((x+k,y-1),{})['top']=T_TOP[k];C.setdefault((x+k,y),{})['mid']=T_MID[k];C.setdefault((x+k,y+1),{})['bot']=T_BOT[k]
            C.setdefault((x-1,y),{}).setdefault('ov',[]).append(OL);C.setdefault((x+2,y),{}).setdefault('ov',[]).append(OR)
        for y in range(s.h):
            for x in range(s.w):
                if not zone[y,x]:continue
                gi=int(s.g[y,x]);e=ENT(gi);a=ATT(gi);col=int(s.col[y,x]);c=C.get((x,y));el=getattr(s,'elev',{}).get((x,y),3);pr=y in primrows
                if c:
                    base,mid,top=e[:4],e[4:8],e[8:]
                    if not any(base) or full(mid):base,mid=(mid if full(mid) else base),[0]*4
                    if 'bot' in c:base,mid,top=list(c['bot']),[0]*4,[0]*4;col=1;a=0
                    if 'mid' in c:base,mid,top=LAWN,list(c['mid']),[0]*4;col=1;a=0
                    elif 'ov' in c and not (col==1 and gi!=0 and gi not in(2,56,57,319)):
                        o=[0]*4
                        for q in c['ov']:o=[p or r for p,r in zip(q,o)]
                        if not any(mid):mid=o
                        elif not any(top):top=o
                    if 'top' in c:top=list(c['top']);col=col or 0
                    if base==LAWN and not any(mid) and not any(top):e=ENT(0)
                    elif base==LAWN and not any(mid) and any(top):e=[0]*4+LAWN+top
                    elif not any(mid):e=[0]*4+list(base)+list(top)
                    else:e=list(base)+list(mid)+list(top)
                    gi=block(e,a,pr)
                    if 'top' in c and col==0 and s.solidtops:col=1
                elif pr and gi>=512:gi=block(e,a,True)
                s.d[y,x]=gi|col<<10|el<<12
    solidtops=False
def save_sets():
    PM.astype('<u2').tofile(R+P.paths[0]);PA.astype('<u2').tofile(R+P.paths[1]);SM.astype('<u2').tofile(R+S.paths[0]);SA.astype('<u2').tofile(R+S.paths[1])
def picture(d):
    P.meta=PM.ravel();S.meta=SM.ravel();m=Map('LAYOUT_ROUTE102');m.P=P;m.S=S;return m.render(np.asarray(d))
def walkpic(d,s=2):
    from PIL import ImageDraw
    i=picture(d);i=i.resize((i.width*s,i.height*s),0);D=ImageDraw.Draw(i,'RGBA');h,w=np.shape(d)
    for y in range(h):
        for x in range(w):
            if int(d[y,x])>>10&3:D.rectangle((x*16*s,y*16*s,x*16*s+16*s-1,y*16*s+16*s-1),fill=(255,0,0,60))
    for x in range(0,w,2):D.text((x*16*s+2,0),str(x),fill=(255,255,0))
    for y in range(0,h,2):D.text((0,y*16*s+2),str(y),fill=(255,255,0))
    return i
