import sys,os;os.chdir('/home/claude/emu');sys.path[:0]=['/home/claude/emu','/home/claude/w']
import world,mapr,numpy as np,collections,json,subprocess,hashlib,pickle
from world import load,MB,WAT,ID,DV,JMP
R='/home/claude/repo/'
import plan
new=subprocess.run("git log --since=2026-11-01 --diff-filter=AM --name-only --format= -- data/maps | grep map.json | cut -d/ -f3 | sort -u",shell=True,cwd=R,capture_output=True,text=True).stdout.split()
mm=subprocess.run("git log --since=2026-11-01 --diff-filter=AM --name-only --format= -- data/layouts | grep map.bin | cut -d/ -f3 | sort -u",shell=True,cwd=R,capture_output=True,text=True).stdout.split()
names=sorted(set(plan.maps)|set(new))
names=[m for m in names if os.path.exists(R+f'data/maps/{m}/map.json') and not m.endswith('_Frlg')]
print(len(plan.maps),len(new),len(mm),len(names))
inv={v:k for k,v in MB.items()}
def reach(m):
    M=load(m);w,h=M['w'],M['h'];S=set();st=[]
    def add(x,y,e=None):
        if 0<=x<w and 0<=y<h and not M['d'][y*w+x]>>10&3:
            n=(x,y,M['d'][y*w+x]>>12 if e is None else e)
            if n not in S:S.add(n);st.append(n)
    for W in M['j']['warp_events']:
        add(W['x'],W['y']);add(W['x'],W['y']+1)
    for c in M['con']:
        for i in range(w if c['direction'] in('up','down') else h):
            add(*{'up':(i,0),'down':(i,h-1),'left':(0,i),'right':(w-1,i)}.get(c['direction'],(0,0)))
    for o in (M['j'].get('coord_events') or []):add(o['x'],o['y'])
    while st:
        x,y,e=st.pop()
        for dx,dy in DV.values():
            nx,ny=x+dx,y+dy
            if not(0<=nx<w and 0<=ny<h):continue
            v=M['d'][ny*w+nx];b=M['b'][ny*w+nx]
            if b in JMP:
                if JMP[b]==(dx,dy):add(nx+dx,ny+dy)
                continue
            if v>>10&3:continue
            el=v>>12
            if b in WAT or M['b'][y*w+x] in WAT:add(nx,ny,el);continue
            if el not in(0,15) and e not in(0,15) and el!=e:continue
            add(nx,ny,el if el!=15 else e)
    return {(a,b) for a,b,_ in S}
LY={}
def pic(m,x,y):
    j=load(m)['j']['layout']
    if j not in LY:LY[j]=mapr.Map(j)
    return LY[j].metat(LY[j].d[y,x]&1023)
