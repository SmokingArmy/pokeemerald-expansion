import subprocess,json,sys
from go import BOOT
J=json.load(open('/home/claude/w/nb/nb.json'));W_={tuple(c) for c in J['walk']};PS=set()
for k,v in J['P'].items():PS|={tuple(v),(v[0]+1,v[1])}
def r(l,sav='u.sav'):open('g.txt','w').write('\n'.join(l)+'\n');subprocess.run(['env','LD_PRELOAD=./ft.so','./fe','v.gba',sav,'g.txt'],stdout=subprocess.DEVNULL)
from collections import deque
def path(a,b):
    q=deque([a]);p={a:None}
    while q:
        c=q.popleft()
        if c==b:break
        for n,v in(('RIGHT',(1,0)),('LEFT',(-1,0)),('DOWN',(0,1)),('UP',(0,-1))):
            d=(c[0]+v[0],c[1]+v[1])
            if d in W_ and d not in p and (d not in PS or d==b) and d not in {(44,37),(18,45),(35,46)}:p[d]=(c,n);q.append(d)
    o=[]
    while p[b]:o.append(p[b][1]);b=p[b][0]
    return o[::-1]
def walk(a,b,first='DOWN'):
    r_=path(a,b);k=[];i=0;f=first
    while i<len(r_):
        j=i
        while j<len(r_) and r_[j]==r_[i]:j+=1
        if i==0 and r_[0]!=f:k.append("press %s 5 8"%r_[0])
        k.append("press %s %d 0"%(r_[i],16*(j-i)));i=j
    return k
GO=BOOT+["wait 200","press R+START 8 40"]+["press DOWN 4 12"]*5+["press A 6 40"]
def base(n):return GO+["press DOWN 4 12"]*n+["press A 6 40","wait 330"]
if __name__=='__main__':
    S=(10,56);D={k:tuple(v) for k,v in J['D'].items()};P={k:tuple(v) for k,v in J['P'].items()};print(S in W_)
    r(base(7)+["shot e0"]+walk(S,D['PC'])+["wait 20","shot e1","press UP 6 20","press A 6 120","shot e2","press A 6 400","press A 6 200","shot e3"])
    r(base(7)+walk(S,D['MART'])+["wait 20","press UP 6 20","press A 6 150","press A 6 150","shot e4"])
    r(base(7)+walk(S,P['a'])+["wait 300","shot e5"]);r(base(7)+walk(S,D['SE'])+["wait 20","shot e6"]);r(base(7)+walk(S,D['NW'])+["wait 20","shot e7"]);r(base(7)+walk(S,P['c'])+["wait 300","shot e8"]);r(base(7)+["press UP 60 0","wait 330","shot e9"])
    r(base(7)+walk(S,D['H1'])+["wait 20","shot e10"]);r(base(7)+walk(S,D['U1'])+["wait 20","shot e11"])
    subprocess.run(['python3','m.py','o.png']+['e%d'%i for i in range(12)])
