"""Turns a drawn scene into a map: tilesets, a second layout with the pad empty, and the take-off picture"""
import sys;sys.path[:0]=['/home/claude/w','/home/claude/w/rd','/home/claude/w/hq','/home/claude/w/pad','/home/claude/w/ship']
from totile import *
import totile as TT,json
import game_lib as gl
_s=open('/home/claude/w/gx/inst.py').read();exec(_s[_s.index('def convertL'):_s.index('for y in range(0,H*16,8):')])
def clean5(a):
    a=np.array(a);a=np.dstack([a,np.full(a.shape[:2],255)]) if a.shape[2]==3 else a;a=a.clip(0,255).astype(np.uint8)//8*8;a[...,3]=np.where(a[...,3]>127,248,0);a[a[...,3]==0]=0;return a
class M3(Meta):
    def add(s,w,b='MB_NORMAL'):
        k=(tuple(w),b)
        if k not in s.k:s.k[k]=len(s.m);s.m.append(list(w));s.b.append(EN.index(b))
        return s.k[k]
def make(full,empty,seeds,beh,frames=None):
    """full, empty: [below, middle, above]; frames: the below layer in 8 steps"""
    L={i:clean5(v) for i,v in enumerate(full)};L.update({i+3:clean5(v) for i,v in enumerate(empty)})
    for k in(0,3):                                     # ground hidden by a solid object needs no tile
        o=L[k+1];H,W=o.shape[:2]
        for y in range(0,H,8):
            for x in range(0,W,8):
                q=(slice(y,y+8),slice(x,x+8))
                if (o[q][...,3]>0).all():L[k][q]=0
    import collections
    if os.environ.get('COUNT'):
        for k,a in L.items():
            u={min(f(a[y:y+8,x:x+8]).tobytes() for f in F) for y in range(0,a.shape[0],8) for x in range(0,a.shape[1],8)};print('layer',k,len(u));AL=globals().setdefault('AL_',set());AL|=u;print('all',len(AL))
        sys.exit()
    T,pal,e,_,_=convertL(L,seeds=seeds);n=0;A=None
    if frames is not None:
        F_=np.stack([clean5(f) for f in frames]);H,W=F_.shape[1:3];cells=[(y,x) for y in range(0,H,8) for x in range(0,W,8) if (F_[:,y:y+8,x:x+8]!=F_[:1,y:y+8,x:x+8]).any() and e[0][y//8,x//8]];uniq={};A=[]
        for y,x in cells:
            f=F_[:,y:y+8,x:x+8,:3].astype(int)>>3;k=f.tobytes()
            if k not in uniq:
                best=min(((((f[...,None,:]-pal[p][None,None,None,1:])*TT.W2)**2).sum(-1).min(-1).sum(),p) for p in range(13))[1];uniq[k]=(len(A),best);A.append((((f[...,None,:]-pal[best][None,None,None,1:])*TT.W2)**2).sum(-1).argmin(-1)+1)
            i,p=uniq[k]
            for q in(0,3):e[q][y//8,x//8]=(5000+i)|(p<<20)
        A=np.array(A).swapaxes(0,1).astype(np.uint8);n=A.shape[1]
    use={};T2=[A[0,i] for i in range(n)]
    for l in e:
        for y in range(e[l].shape[0]):
            for x in range(e[l].shape[1]):
                v=int(e[l][y,x])
                if not v:continue
                if n and (v&0xfffff)>=5000 and l in(0,3) and (y*8,x*8) in set(cells):e[l][y,x]=((v&0xfffff)-5000+1)|((v>>20)<<12);continue
                t=v&1023
                if t not in use:use[t]=len(T2)+1;T2.append(T[t-1])
                e[l][y,x]=(v&~1023)|use[t]
    M=M3();h,w=e[0].shape[0]//2,e[0].shape[1]//2;g=[]
    for k in(0,3):g.append(np.array([[M.add([int(e[l+k][y*2+j,x*2+i]) for l in(0,1,2) for j in(0,1) for i in(0,1)],beh.get((x,y),'MB_NORMAL')) for x in range(w)] for y in range(h)]))
    M.m.append([0]*12);M.b.append(0);print('metatiles',len(M.m),'tiles',len(T2),'animated',n);assert len(T2)<1020 and len(M.m)<1024
    return T2,pal,M,g[0],g[1],len(M.m)-1,A
def layout2(name,lid,src,blk):                         # same map, pad empty
    os.makedirs(R+f'data/layouts/{name}',exist_ok=True);blk.astype('<u2').tofile(R+f'data/layouts/{name}/map.bin');p=R+'data/layouts/layouts.json';j=json.load(open(p));l=dict(next(x for x in j['layouts'] if x.get('id')==src))
    open(R+f'data/layouts/{name}/border.bin','wb').write(open(R+l['border_filepath'],'rb').read());l.update(id=lid,name=name+'_Layout',border_filepath=f'data/layouts/{name}/border.bin',blockdata_filepath=f'data/layouts/{name}/map.bin')
    j['layouts']=[x for x in j['layouts'] if x.get('id')!=lid]+[l];json.dump(j,open(p,'w'),indent=2)
W_=lambda x,y,d,i:dict(x=x,y=y,elevation=0,dest_map=d,dest_warp_id=str(i))
S=lambda x,y,s:dict(type='sign',x=x,y=y,elevation=0,player_facing_dir='BG_EVENT_PLAYER_FACING_ANY',script=s)
def O(g,x,y,s,mt='MOVEMENT_TYPE_FACE_UP',f='0',item='0'):return dict(graphics_id=g,x=x,y=y,elevation=3,movement_type=mt,movement_range_x=1,movement_range_y=1,trainer_type='TRAINER_TYPE_NONE',trainer_sight_or_berry_tree_id=item,script=s,flag=f)
def rects(b,g,l,dx=0,dy=0):
    for x0,y0,x1,y1 in l:q=(slice(y0+dy,y1+dy+1),slice(x0+dx,x1+dx+1));b[q]=g[q]|(1<<10)
SHIPBOX=[(10,6,14,6),(9,7,15,7),(8,8,16,8),(10,9,14,9),(10,10,11,10),(13,10,14,10)]
