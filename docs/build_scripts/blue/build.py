"""Pictures -> tiles, grey and in colour"""
import sys,os;sys.path[:0]=['/home/claude/w/blue','/home/claude/w/tunnel']
from maps import *
import picmap
from coast_helpers import *
def make(p,pats=(),dark=(8,24,32),**k):
    """pats: list of (cells -> (dx,dy) into the strip, grey frames, colour frames)"""
    H,W=p.H*16,p.W*16;q=lambda a:np.array(a).astype(np.uint8)
    ks0,ks1=np.zeros((H,W),int),np.zeros((H,W),int);P=[];OR=[]
    for n,(cells,g,c) in enumerate(pats):
        for st,fr,ks in((0,g,ks0),(1,c,ks1)):
            P.append([q(f) for f in fr]);OR.append(cells)
            for (x,y) in cells:ks[y*16:y*16+16,x*16:x*16+16]=len(P)
    z=picmap.make([(q(p.gray()),ks0),(q(p.color()),ks1)],P,lambda s,i,x,y:((x-OR[i].get((x,y),(0,0))[0])*16,(y-OR[i].get((x,y),(0,0))[1])*16),lambda s,x,y:(x,y) not in p.sol,lambda s,x,y:p.beh.get((x,y),'MB_NORMAL'),dark,limit=0)
    return z
def color_layout(z,name,lid):
    g=z['g'].copy()
    for (x,y),(v,w) in z['LOW'][1].items():g[y,x]=v|(0 if w else 1)<<10|3<<12
    n=name+'_Color';os.makedirs(R+f'data/layouts/{n}',exist_ok=True);g.astype('<u2').tofile(R+f'data/layouts/{n}/map.bin');(np.array([int(g[0,0])]*4).astype('<u2').tofile(R+f'data/layouts/{n}/border.bin') if name=='BlueTown' else open(R+f'data/layouts/{n}/border.bin','wb').write(open(R+f'data/layouts/{name}/border.bin','rb').read()))
    f=R+'data/layouts/layouts.json';j=json.load(open(f));l=dict(next(x for x in j['layouts'] if x.get('id')==lid));l.update(id=lid+'_COLOR',name=n+'_Layout',border_filepath=f'data/layouts/{n}/border.bin',blockdata_filepath=f'data/layouts/{n}/map.bin')
    k=[i for i,x in enumerate(j['layouts']) if x.get('id')==l['id']]
    if k:j['layouts'][k[0]]=l
    else:j['layouts'].append(l)
    json.dump(j,open(f,'w'),indent=2)
def bloom(z,cx,cy,r):
    return {k:v for k,v in z['LOW'][1].items() if np.hypot(k[0]-cx,k[1]-cy)<=r}
def waterframes(color):
    o=[]
    for f in range(8):p=Pic(3,3);water(p,{(i,j) for i in range(3) for j in range(3)},f);o.append((p.color() if color else p.gray())[16:32,16:32])
    return o
def glitchframes(color):
    o=[]
    for f in range(8):p=Pic(6,1);glitch(p,{(x,0) for x in range(6)},f);o.append(p.color() if color else p.gray())
    return o
def all():
    Z={};p,W=town();ins={(x,y):(0,0) for x,y in W if all_({(x-1,y),(x+1,y),(x,y-1),(x,y+1)},W,p)};
    p.solid(16,0,7);Z['town']=(p,make(p,[(ins,waterframes(0),waterframes(1))]))
    for n,f in(('center',center),('oldman',oldman),('rater',rater),('floor1',floor1),('floor2',floor2),('floor3',floor3)):p=f();Z[n]=(p,make(p))
    p,G=top();rn=np.random.RandomState(8);Z['top']=(p,make(p,[({c:(rn.randint(0,6),0) for c in sorted(G)},glitchframes(0),glitchframes(1))]))
    return Z
def all_(N,W,p):return builtins_all((n in W or not(0<=n[0]<p.W and 0<=n[1]<p.H)) for n in N)
import builtins;builtins_all=builtins.all
if __name__=='__main__':all()
