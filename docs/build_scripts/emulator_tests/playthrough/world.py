"""Whole world as tiles: walls, water, heights, map borders and doors. BFS from any tile to any goal."""
import json,struct,re,collections
from collections import deque
R='/home/claude/repo/'
LAY={l['id']:l for l in json.load(open(R+'data/layouts/layouts.json'))['layouts'] if l.get('id')}
MB={}
k=0
for l in open(R+'include/constants/metatile_behaviors.h'):
    m=re.match(r'\s*(MB_\w+)(?:\s*=\s*(\w+))?,',l)
    if m:
        if m[2]:k=int(m[2],0)
        MB[m[1]]=k;k+=1
WAT={MB[n] for n in MB if n in('MB_POND_WATER','MB_INTERIOR_DEEP_WATER','MB_DEEP_WATER','MB_WATERFALL','MB_SOOTOPOLIS_DEEP_WATER','MB_OCEAN_WATER','MB_SEAWEED','MB_SEAWEED_NO_SURFACING','MB_FAST_WATER','MB_CYCLING_ROAD_WATER','MB_NO_SURFACING')}
JMP={MB['MB_JUMP_EAST']:(1,0),MB['MB_JUMP_WEST']:(-1,0),MB['MB_JUMP_NORTH']:(0,-1),MB['MB_JUMP_SOUTH']:(0,1)}
import glob
hdr=open(R+'src/data/tilesets/headers.h').read()+open(R+'src/data/tilesets/metatiles.h').read()
ATT={}
def attr(ts):
    if ts in ATT:return ATT[ts]
    m=re.search(r'struct Tileset '+ts+r'\b.*?metatileAttributes = (\w+)',hdr,re.S);p=re.search(r'\b'+m[1]+r'\[\].*?"(.*?)"',hdr)
    d=open(R+p[1],'rb').read();ATT[ts]=struct.unpack('<%dH'%(len(d)//2),d);return ATT[ts]
FR={}
for l in open(R+'include/constants/metatile_behaviors_frlg.h'):
    m=re.match(r'#define MB_FRLG_(\w+) (0x\w+)',l)
    if m:FR[int(m[2],16)]=MB.get('MB_'+m[1],{'WARP_DOOR':MB['MB_ANIMATED_DOOR'],'CAVE_DOOR':MB['MB_NON_ANIMATED_DOOR'],'REGULAR_WARP':MB['MB_AQUA_HIDEOUT_WARP']}.get(m[1],0))
def attrF(ts,n):
    k=('F',ts)
    if k in ATT:return ATT[k]
    m=re.search(r'struct Tileset '+ts+r'\b.*?metatileAttributes = (\w+)',hdr,re.S);p=re.search(r'\b'+m[1]+r'\[\].*?"(.*?)"',hdr)
    d=open(R+p[1],'rb').read();ATT[k]=tuple(v&0x1ff for v in struct.unpack('<%dI'%(len(d)//4),d));return ATT[k]
def behav(l,d):
    if l.get('layout_version')=='frlg':
        a,b=attrF(l['primary_tileset'],0),attrF(l['secondary_tileset'],0);n=640
    else:a,b=attr(l['primary_tileset']),attr(l['secondary_tileset']);n=512
    return [((a[v&1023] if (v&1023)<len(a) else 0) if (v&1023)<n else b[(v&1023)-n] if (v&1023)-n<len(b) else 0)&0xff for v in d]
MP={}
def load(m):
    if m in MP:return MP[m]
    j=json.load(open(R+f'data/maps/{m}/map.json'));l=LAY[j['layout']];w,h=l['width'],l['height']
    d=struct.unpack('<%dH'%(w*h),open(R+l['blockdata_filepath'],'rb').read()[:w*h*2])
    be=behav(l,d)
    MP[m]=dict(w=w,h=h,d=d,b=be,j=j,warp={(q['x'],q['y']):q for q in j['warp_events']},con=j.get('connections') or []);return MP[m]
ID={}
for f in glob.glob(R+'data/maps/*/map.json'):
    try:q=json.load(open(f));ID[q['id']]=q['name']
    except Exception:pass
FD={}
for n_ in MB:
    for a_,d_ in(('EAST',(1,0)),('WEST',(-1,0)),('NORTH',(0,-1)),('SOUTH',(0,1))):
        if n_ in('MB_SLIDE_'+a_,'MB_WALK_'+a_,'MB_'+a_+'WARD_CURRENT'):FD[MB[n_]]=d_
SHIP={};SWS={};SWA={}   # scripted doors: tiles that fire a warp, things to press A at
PADS=set(range(0x60,0x70))|{MB[n] for n in MB if 'WARP' in n or 'DOOR' in n or 'HOLE' in n}
PADS-={MB[n] for n in MB if 'ARROW' in n or 'STAIR_WARP' in n}
ARR={MB[n]:next(d for a,d in(('NORTH','UP'),('SOUTH','DOWN'),('EAST','RIGHT'),('WEST','LEFT')) if a in n) for n in MB if 'ARROW_WARP' in n}
ARR.update({MB[n]:('RIGHT' if 'RIGHT' in n else 'LEFT') for n in MB if n.endswith('STAIR_WARP')})
DV=dict(UP=(0,-1),DOWN=(0,1),LEFT=(-1,0),RIGHT=(1,0))
def arr(dm,w):
    D=load(dm);x,y=w['x'],w['y']
    if 0<=y<D['h']-1 and (D['d'][y*D['w']+x]>>10&3 or D['b'][y*D['w']+x] in(MB['MB_ANIMATED_DOOR'],MB['MB_NON_ANIMATED_DOOR'],MB['MB_WATER_DOOR'])) and not D['d'][(y+1)*D['w']+x]>>10&3:y+=1
    return (dm,x,y,0)
def search(start,goal,blocked=frozenset(),surf=False,bad=frozenset(),maxn=900000):
    """start=(map,x,y,elev); goal(map,x,y)->bool; returns [(map,x,y,key)...]"""
    q=deque([start]);P={start:None}
    while q and len(P)<maxn:
        c=q.popleft();m,x,y,e=c
        if goal(m,x,y) and c!=start or (P[c] is None and goal(m,x,y)):
            r=[]
            while P[c]:o=P[c][0];r.append((o[0],o[1],o[2],P[c][1],c[0]));c=o
            return r[::-1]
        M=load(m)
        for k,(dx,dy) in DV.items():
            for t,r in ((SWA.get((m,x+dx,y+dy)),1),(SWA.get((m,x+2*dx,y+2*dy)),2)):
                for (dm,a,b_) in t or ():
                    n2=(dm,a,b_,0)
                    if n2 not in P and (m,x,y,'A'+k+'>'+dm) not in bad:P[n2]=(c,'A'+k+'>'+dm);q.append(n2)
            nx,ny=x+dx,y+dy;tm=m
            W=M['warp'].get((x,y));bh=M['b'][y*M['w']+x] if 0<=x<M['w'] and 0<=y<M['h'] else 0
            if W and ARR.get(bh)==k and W['dest_map'] in ID and (m,x,y,k) not in bad:
                dm=ID[W['dest_map']];q2=load(dm)['j']['warp_events'];i=int(W['dest_warp_id'])if str(W['dest_warp_id']).isdigit() else 0
                if i<len(q2):
                    n2=arr(dm,q2[i])
                    if n2 not in P:P[n2]=(c,k);q.append(n2)
                    continue
            if not(0<=nx<M['w'] and 0<=ny<M['h']):
                t=None
                for n in M['con']:
                    o=n['offset'];nm=ID.get(n['map'])
                    if not nm:continue
                    N=load(nm)
                    if n['direction']=='up' and ny<0 and 0<=nx-o<N['w']:t=(nm,nx-o,N['h']-1)
                    if n['direction']=='down' and ny>=M['h'] and 0<=nx-o<N['w']:t=(nm,nx-o,0)
                    if n['direction']=='left' and nx<0 and 0<=ny-o<N['h']:t=(nm,N['w']-1,ny-o)
                    if n['direction']=='right' and nx>=M['w'] and 0<=ny-o<N['h']:t=(nm,0,ny-o)
                if not t:
                    # an exit mat on the edge: pressing outward uses it
                    W=M['warp'].get((x,y))
                    if W and W['dest_map'] in ID:
                        dm=ID[W['dest_map']];q2=load(dm)['j']['warp_events'];i=int(W['dest_warp_id'])if str(W['dest_warp_id']).isdigit() else 0
                        if i<len(q2) and (m,x,y,k) not in bad:
                            n2=arr(dm,q2[i]);
                            if n2 not in P:P[n2]=(c,k);q.append(n2)
                    continue
                tm,nx,ny=t
            T=load(tm);v=T['d'][ny*T['w']+nx];be=T['b'][ny*T['w']+nx];wp=T['warp'].get((nx,ny))
            if (tm,nx,ny) in blocked or (m,x,y,k) in bad:continue
            col=v>>10&3;el=v>>12
            if be in JMP and JMP[be]==(dx,dy) and tm==m:
                lx,ly=nx+dx,ny+dy
                if 0<=lx<T['w'] and 0<=ly<T['h'] and not T['d'][ly*T['w']+lx]>>10&3:
                    n2=(tm,lx,ly,T['d'][ly*T['w']+lx]>>12)
                    if n2 not in P:P[n2]=(c,k);q.append(n2)
                continue
            if wp and wp['dest_map'] in ID and (col or be in PADS):
                dm=ID[wp['dest_map']];q2=load(dm)['j']['warp_events'];i=int(wp['dest_warp_id']) if str(wp['dest_warp_id']).isdigit() else 0
                if i<len(q2):
                    n2=arr(dm,q2[i])
                    if n2 not in P:P[n2]=(c,k);q.append(n2)
                if col:continue
            if col or (be in WAT and not surf):continue
            if be in WAT and not(M['b'][y*M['w']+x] in WAT):
                n2=(tm,nx,ny,1)
                if n2 not in P and (m,x,y,'S'+k) not in bad:P[n2]=(c,'S'+k);q.append(n2)
                continue
            if be not in WAT and M['b'][y*M['w']+x] in WAT:e_=0
            else:e_=e
            if el not in(0,15) and e_ not in(0,15) and el!=e_:continue
            for (dm,a,b_) in SWS.get((tm,nx,ny),()):
                n2=(dm,a,b_,0)
                if n2 not in P and (m,x,y,'W'+k+'>'+dm) not in bad:P[n2]=(c,'W'+k+'>'+dm);q.append(n2)
            for (dm,a,b_) in SHIP.get((tm,nx,ny),()):
                n2=(dm,a,b_,0)
                if n2 not in P and (m,x,y,'F'+k+'>'+dm) not in bad:P[n2]=(c,'F'+k+'>'+dm);q.append(n2)
            if (tm,nx,ny) in SHIP:continue
            if be in FD and tm==m:
                sx,sy,z=nx,ny,0
                while z<80:
                    fd=FD.get(T['b'][sy*T['w']+sx])
                    if not fd:break
                    tx,ty=sx+fd[0],sy+fd[1]
                    if not(0<=tx<T['w'] and 0<=ty<T['h']) or T['d'][ty*T['w']+tx]>>10&3:break
                    sx,sy=tx,ty;z+=1
                if (sx,sy)==(x,y):continue
                n2=(tm,sx,sy,T['d'][sy*T['w']+sx]>>12)
                if n2 not in P:P[n2]=(c,k);q.append(n2)
                continue
            if be==MB['MB_ICE'] and tm==m:
                sx,sy=nx,ny
                while T['b'][sy*T['w']+sx]==MB['MB_ICE']:
                    ax,ay=sx+dx,sy+dy
                    if not(0<=ax<T['w'] and 0<=ay<T['h']) or T['d'][ay*T['w']+ax]>>10&3 or (tm,ax,ay) in blocked:break
                    sx,sy=ax,ay
                n2=(tm,sx,sy,T['d'][sy*T['w']+sx]>>12)
                if n2 not in P:P[n2]=(c,k);q.append(n2)
                continue
            n2=(tm,nx,ny,e_ if el in(0,15) else el)
            if n2 not in P:P[n2]=(c,k);q.append(n2)
    return None
def reach(start,**k):
    seen=collections.Counter()
    def g(m,x,y):seen[m]+=1;return False
    search(start,g,**k);return seen
if __name__=='__main__':
    import time;t=time.time();s=reach(('DrescoCity',51,59,0));print(len(s),sum(s.values()),round(time.time()-t,1));print(sorted(s)[:200])
