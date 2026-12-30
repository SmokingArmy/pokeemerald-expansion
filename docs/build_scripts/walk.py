# Walk check: dims everything you can't reach, red = blocked edge, yellow tint = drawn over the player
import sys;sys.path.insert(0,'/tmp/hk/build_scripts');sys.path.insert(0,'/home/claude/w')
import importlib.util as U
s=U.spec_from_file_location('audit','/tmp/hk/build_scripts/audit.py');A=U.module_from_spec(s);_a=sys.argv;sys.argv=['audit','Route101'];s.loader.exec_module(A);sys.argv=_a
from audit import *
from PIL import ImageDraw
BL={'E':('EAST',),'W':('WEST',),'N':('NORTH',),'S':('SOUTH',)}
D={'E':(1,0),'W':(-1,0),'N':(0,-1),'S':(0,1)};OP={'E':'W','W':'E','N':'S','S':'N'}
def sides(b):
    if not b.startswith('MB_IMPASSABLE_'):return ''
    t=b[14:]
    return ''.join(k for k,v in(('N','NORTH'),('S','SOUTH'),('E','EAST'),('W','WEST')) if v in t)
def solve(n):
    d,b=load(n);h,w=d.shape;col=(d>>10)&3;el=d>>12;j=J[n]
    B=[[sides(b[y,x]) for x in range(w)] for y in range(h)]
    sd=[(q['x']+a,q['y']+c) for q in j['warp_events']+j['coord_events'] for a,c in((0,0),(0,1),(0,-1),(1,0),(-1,0))]
    for y in range(h):
        for x in(0,w-1):sd.append((x,y))
    for x in range(w):
        for y in(0,h-1):sd.append((x,y))
    if not j['warp_events'] or '-m' in sys.argv:pass
    else:sd=[(q['x']+a,q['y']+c) for q in j['warp_events'] for a,c in((0,0),(0,1),(0,-1),(1,0),(-1,0))]
    seen={}
    for x,y in sd:
        if 0<=x<w and 0<=y<h and not col[y,x]:seen[(x,y)]={int(el[y,x]) if el[y,x] not in(0,15) else 0}
    q=[(p,e) for p,v in seen.items() for e in v];ed=set()
    while q:
        (x,y),e=q.pop()
        for k,(a,c) in D.items():
            X,Y=x+a,y+c
            if not(0<=X<w and 0<=Y<h):continue
            t=int(el[Y,X])
            if col[Y,X] or k in B[y][x] or OP[k] in B[Y][X] or (e and t not in(0,15,e)):ed.add((x,y,k,e));continue
            ne=e if t==15 else t
            if ne not in seen.setdefault((X,Y),set()):seen[(X,Y)].add(ne);q.append(((X,Y),ne))
    blocked={(x,y,k) for x,y,k,e in ed if not any((x,y,k,f) not in ed for f in seen[(x,y)])}
    return d,b,el,seen,blocked
def pic(n,z=2):
    d,b,el,seen,bl=solve(n);m=Map(J[n]['layout']);im=np.array(m.render()).astype(float);h,w=d.shape
    lay=(m.P.attr,m.S.attr)
    for y in range(h):
        for x in range(w):
            c=im[y*16:y*16+16,x*16:x*16+16]
            if (x,y) not in seen:c*=.42
    out=Image.fromarray(im.astype(np.uint8)).resize((w*16*z,h*16*z),0);g=ImageDraw.Draw(out);t=16*z
    for x,y,k in bl:
        X,Y=x*t,y*t;r={'E':(X+t-2,Y,X+t-1,Y+t-1),'W':(X,Y,X+1,Y+t-1),'N':(X,Y,X+t-1,Y+1),'S':(X,Y+t-2,X+t-1,Y+t-1)}[k];g.rectangle(r,fill=(255,30,30))
    for x in range(0,w,5):g.text((x*t+2,1),str(x),fill=(255,255,0))
    for y in range(0,h,5):g.text((1,y*t+2),str(y),fill=(255,255,0))
    return out
if __name__=='__main__':
    n=sys.argv[1];o=pic(n);o.save(f'/tmp/fr/walk_{n}.png');print(o.size)
