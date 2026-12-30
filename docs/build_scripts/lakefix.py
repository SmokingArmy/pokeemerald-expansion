# Lakeside: open the forest to the north, clear the painted rift (it opens in the story now); town: open the south bridge.
import numpy as np
r='/home/claude/repo/data/layouts/'
f=r+'EvermereLakeside/map.bin';L=np.fromfile(f,'<u2').reshape(38,42).astype(int)
def s(x,y,t,c):L[y,x]=t|(c<<10)|(3<<12)
# tree tops of the first row: nothing stands behind them any more
for x in range(0,42):
    if x in(21,22,23,24):continue
    L[0,x]=(L[0,x]&~1023)|(33 if x%2 else 34)
P={}
for y in range(0,15):
    for x,t in((21,16),(22,17),(23,18)):P[x,y]=(t,0)
    if y not in range(5,10):P[24,y]=(0,0)   # cliff and tree edge stay
P[21,1]=(885,0);P[24,1]=(40,0)
P[24,0]=(0,0);P[24,2]=(49,1) if 0 else (0,0)
# trees that stood in the way
P[20,2]=(50,1);P[19,3]=(0,0);P[20,3]=(0,0);P[20,4]=(34,1);P[21,5]=(885,0)
P[20,1]=(42,1)
for x,y in((22,12),(23,12),(22,13),(23,13),(24,13),(21,13)):P.setdefault((x,y),(0,0))
P[21,15]=(12,0);P[22,15]=(17,0);P[23,15]=(18,0);P[21,16]=(17,0);P[22,16]=(17,0);P[23,16]=(18,0);P[22,17]=(17,0);P[23,17]=(13,0);P[21,17]=(17,0)
P[25,12]=(4,0);P[25,13]=(3,0);P[24,14]=(5,0)
for (x,y),(t,c) in P.items():s(x,y,t,c)
for x,y in((30,5),(31,5),(30,6),(31,6)):s(x,y,0,0)
L[7,24]|=1<<10;L.astype('<u2').tofile(f)
f=r+'LittlerootTown/map.bin';T=np.fromfile(f,'<u2').reshape(55,59).astype(int)
e=T[39,29]>>12
for x in(28,29,30):
    T[40,x]=(T[40,x]&1023)|(int(T[45,x])&0xF000)
    T[54,x]=(T[53,x])
T.astype('<u2').tofile(f)
print(T[38:47,28:31]>>12,(T[38:47,28:31]>>10)&3)
