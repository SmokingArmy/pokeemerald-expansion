exec(open('act2.py').read().split("S='Slate")[0])
import glob,os
for f in glob.glob('q*.ppm'):os.remove(f)
n=0
def w(k,fr):
    global n
    for _ in range(fr//4):k+=['wait 4','shot q%04d'%n];n+=1
def mv(k,key,c):
    global n
    for i in range(c*4):k+=['press %s 4 0'%key,'shot q%04d'%n];n+=1
def A(k,fr):
    global n
    k+=['press A 4 0'];w(k,fr)
M='GalaxyRoute'
def T(k,key):k+=['press %s 5 8'%key]
import heapq
J=json.load(open('gr.json'));W_={tuple(c) for c in J['walk']};GR={tuple(c) for c in J['grass']};NP={tuple(c) for c in J['npc']};PT={k:tuple(v) for k,v in J['P'].items()};PS=set(PT.values())
def route(a,b):
    q=[(0,a,None)];pr={};
    while q:
        c,p,d=heapq.heappop(q) if 0 else q.pop(q.index(min(q,key=lambda z:z[0])))
        if p==b:break
        for n_,v in(('RIGHT',(1,0)),('LEFT',(-1,0)),('DOWN',(0,1)),('UP',(0,-1))):
            t=(p[0]+v[0],p[1]+v[1])
            if t not in W_ or t in NP or (t in PS and t!=b):continue
            nc=c+1+(30 if t in GR else 0)+(.6 if n_!=d else 0)
            if t not in pr or nc<pr[t][0]:pr[t]=(nc,p,n_);q.append((nc,t,n_))
    o=[]
    while b!=a:o.append(pr[b][2]);b=pr[b][1]
    return o[::-1]
def walkto(k,a,b,limit=99):
    r=route(a,b)[:limit];i=0
    while i<len(r):
        j=i
        while j<len(r) and r[j]==r[i]:j+=1
        T(k,r[i]) if i==0 else None;mv(k,r[i],j-i);i=j
    return r
if __name__=='__main__':
    k=[];w(k,16);T(k,'UP');mv(k,'UP',4);w(k,190);A(k,300);print(walkto(k,PT['A0'],(32,59),24));w(k,20);go('DrescoCity_RedDoor_Lab',7,6,0,997,k,out=0)
    k=[];w(k,12);print(walkto(k,(14,37),PT['B1']));w(k,200);print(walkto(k,PT['L0'],(34,43),8));w(k,20);go(M,14,37,0,0,k,out=1)
    k=[];w(k,12);T(k,'UP');mv(k,'UP',3);w(k,560);A(k,700);go(M,62,42,0,0,k,out=1)
    k=[];w(k,12);print(walkto(k,(51,15),tuple(J['G'])));w(k,170);go(M,51,15,0,0,k,out=1);print(n)
