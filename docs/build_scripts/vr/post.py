# marks the sky cells of the space maps for the game and lists the trees that carry lights
import sys,json,re,io,contextlib,numpy as np
R='/home/claude/repo/'
EN=re.findall(r'^\s+(MB_\w+)',open(R+'include/constants/metatile_behaviors.h').read(),re.M);SKY=EN.index('MB_SPACE_SKY');NRM=EN.index('MB_NORMAL')
L={l['id']:l for l in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if 'id' in l}
from PIL import Image
def mark(lid,dirs,sky):
    l=L[lid];blk=np.fromfile(R+l['blockdata_filepath'],'<u2');use={}
    for v in blk:use.setdefault(int(v&1023),set()).add(int(v>>10&3))
    T=[np.array(Image.open(R+f'data/tilesets/{d}/tiles.png')) for d in dirs];P=[[ [int(x) for x in s.split()] for s in open(R+f'data/tilesets/{dirs[0]}/palettes/{k:02d}.pal').read().split('\n')[3:19]] for k in range(16)]
    M=[np.fromfile(R+f'data/tilesets/{d}/metatiles.bin','<u2').reshape(-1,12) for d in dirs];A=[np.fromfile(R+f'data/tilesets/{d}/metatile_attributes.bin','<u2') for d in dirs]
    def tile(i):s,i=divmod(i,512);return T[s][i//16*8:i//16*8+8,i%16*8:i%16*8+8]
    n=0
    for m,c in use.items():
        s,k=divmod(m,512);w=M[s][k];ok=True;opq=0
        for q in range(4):
            v=int(w[q]);t=tile(v&1023)
            if not t.any():opq+=1;continue
            cols={tuple(P[v>>12][x]) for x in np.unique(t) if x};ok&=all(min(sum(abs(a-b) for a,b in zip(x,y)) for y in sky)<=20 for x in cols)
        b=A[s][k]&0xff
        if ok and opq<4 and 0 not in c and b in(NRM,SKY):A[s][k]=(A[s][k]&0xff00)|SKY;n+=1
        elif b==SKY:A[s][k]=(A[s][k]&0xff00)|NRM
    for d,a in zip(dirs,A):a.tofile(R+f'data/tilesets/{d}/metatile_attributes.bin')
    print(lid,'sky metatiles',n)
which=sys.argv[1:]
if 'mark' in which:
    mark('LAYOUT_CORRUPTED_WORLD',('primary/corrupted_world','secondary/corrupted_world_sky'),[(8,0,24),(24,0,48),(40,8,72),(64,16,96),(104,24,120)])
    for i,d in(('LAYOUT_GALAXY_ROUTE',('primary/galaxy_route','secondary/galaxy_route_sky')),('LAYOUT_NEBULANE_BASE',('primary/nebulane_base','secondary/nebulane_base_town'))):mark(i,d,[(0,0,32),(0,0,72),(8,24,72),(8,48,104),(8,72,144)])
def bulbs(trees,own,walk,ox,oy,mod):
    B=[(8,10),(15,6),(22,11),(11,17),(19,18),(25,20),(6,21),(15,24)];o=[]
    for i,x,y in trees:
        if not all(0<=y+b<own.shape[0] and 0<=x+a<own.shape[1] and own[y+b,x+a]==i for a,b in B):continue
        cx,cy=(x+16)/16,(y+22)/16
        if min((abs(a+.5-cx)+abs(b+.5-cy) for a,b in walk),default=99)>4.2 or any(abs(x-p)+abs(y-q)<44 for p,q in o):continue
        o.append((x,y))
    return [(x+ox*16,y+oy*16) for x,y in o]
if 'lights' in which:
    out='// Trees that carry little lights: pixel position of the 32x32 light sprite on the map. Made by build_scripts/corrupted_world/post.py\n'
    m=which[which.index('lights')+1]
    with contextlib.redirect_stdout(io.StringIO()):
        if m=='corrupted':
            sys.path[:0]=['/home/claude/w/vr'];import route as r;t,own,wk=r.TREEL,r.own,r.walk
        elif m=='galaxy':
            sys.path[:0]=['/home/claude/w/gx','/home/claude/w/rd','/home/claude/w'];import gal as r;own=np.zeros((r.H*16,r.W*16),int);t=[];wk=r.walk
            for i,(_,a,px,py,so,ca) in enumerate(sorted(r.props,key=lambda p:p[0]),1):
                y0,x0=max(0,-py),max(0,-px);d=own[py+y0:py+a.shape[0],px+x0:px+a.shape[1]];d[a[y0:y0+d.shape[0],x0:x0+d.shape[1],3]>0]=i
                if a is r.TREE:t.append((i,px,py))
        else:
            sys.path[:0]=['/home/claude/w/nb','/home/claude/w/gx','/home/claude/w/rd','/home/claude/w'];import coll as r;own=np.zeros((r.HH,r.WW),int);t=[];wk=r.walk
            for i,(x,y) in enumerate(sorted(r.trees,key=lambda p:p[1]),1):own[y:y+r.th,x:x+r.tw][r.op]=i;t.append((i,x,y))
    b=bulbs(t,own,wk,6,5,0);json.dump([(int(x),int(y)) for x,y in b],open(f'/home/claude/w/amb/{m}.json','w'));print(m,'trees',len(t),'lit',len(b))
