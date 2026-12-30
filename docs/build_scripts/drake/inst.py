import pickle,sys
from allb import *
import install5 as I5
import art
from art import pal16,shiny
G='/home/claude/repo/graphics/pokemon/'
A=pickle.load(open('A2.pkl','rb'));O=pickle.load(open('ow4.pkl','rb'));N=['kindrake','pyremane','dracinder']
k,m=I5.IC[0];nm=list(CAN[0]);t=np.zeros(32,int);print(k,m)
m=dict(m,t=1)
for a,v in m.items():t[nm.index(a)+1]=v
if 'cl' not in m:
    c=np.array(I5.IP[k]);t[nm.index('cl')+1]=1+int(((c[1:]-np.array(CAN[0]['cl']))**2).sum(1).argmin())
for s,n in enumerate(N):
    f,g,b=A[s];d=G+n;I5.save(np.concatenate([f,g]),pal16(0),d+'/anim_front.png');I5.save(b,pal16(0),d+'/back.png')
    w=np.concatenate(O[s],1);I5.save(w,pal16(0),d+'/overworld.png')
    for a in('normal','overworld_normal'):I5.wpal(pal16(0),f'{d}/{a}.pal')
    for a in('shiny','overworld_shiny'):I5.wpal(shiny(0),f'{d}/{a}.pal')
    ic=np.zeros((64,32),int)
    for j in(0,1):
        o=O[s][j];ys=np.where(o.any(1))[0];o=o[ys.min():ys.max()+1];o=np.delete(o,[[],[1,17],[1,24]][s],0).astype(int);ic[j*32+30-len(o):j*32+30]=o
    I5.save(t[ic],I5.IP[k],d+'/icon.png')
