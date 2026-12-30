exec(open('tour.py').read().split("if __name__")[0])
import os
PRS=[('A1','B0'),('B1','L0'),('U1','C0'),('C1','D0'),('Cx','H0'),('D1','E0')];sh_=[]
for i,(a,b) in enumerate(PRS+[(b,a) for a,b in PRS]):
    p=PT[a];nb=next((n,(p[0]-v[0],p[1]-v[1])) for n,v in(('RIGHT',(1,0)),('LEFT',(-1,0)),('DOWN',(0,1)),('UP',(0,-1))) if (p[0]-v[0],p[1]-v[1]) in W_ and (p[0]-v[0],p[1]-v[1]) not in GR and (p[0]-v[0],p[1]-v[1]) not in NP)
    go(M,*nb[1],0,0,["wait 20","press %s 26 0"%nb[0],"wait 260","shot e%d"%i],out=0);sh_.append('e%d'%i);print(i,a,'->',b)
go(M,PT['A0'][0]+1,PT['A0'][1],0,0,["press LEFT 24 0","wait 300","shot e12"],out=0)
subprocess.run(['python3','m.py','o2.png']+sh_+['e12'])
