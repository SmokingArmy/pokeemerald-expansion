# Battle menu: the frame's inner edge and corners stay visible behind the arrow and behind the text windows.
from PIL import Image
import numpy as np
D='graphics/battle_interface/';I=Image.open(D+'textbox.png');t=np.array(I);m=np.fromfile(D+'textbox_map.bin','<u2').reshape(-1,32)
def g(k):return t[k//16*8:k//16*8+8,k%16*8:k%16*8+8].copy()
def p(k,a):t[k//16*8:k//16*8+8,k%16*8:k%16*8+8]=a
A=['cc...','cdc..','cddc.','cdddc','cddc.','cdc..','cc...'] # rows 4-7 of the upper tile, 0-2 of the lower one
def arrow(up,lo,x):
    up,lo=up.copy(),lo.copy()
    for r,l in enumerate(A):
        q,y=(up,r+4) if r<4 else (lo,r-4)
        for c,v in enumerate(l):
            if v!='.':q[y,x+c]=int(v,16)
    return up,lo
F=np.full((8,8),15)
a,b=arrow(F,F,2);p(1,a);p(2,b)
a,b=arrow(g(0x10),g(0x47),3);p(0x4b,a);p(0x4c,b)
a,b=arrow(g(0x48),g(0x2e),3);p(0x4d,a);p(0x4e,b)
for k,v in enumerate((0x410,0x447,0x448,0x42e)):m[35+k,28]=v
J=Image.fromarray(t);J.putpalette(I.getpalette());J.save(D+'textbox.png',bits=4);m.astype('<u2').tofile(D+'textbox_map.bin')
# the same edge for the windows that lie on it, in the colours of the menu palette
L=np.vstack([g(k) for k in(0x10,0x47,0x48,0x2e)]);R=L[:,::-1]
T=np.full(16,14);T[[8,9,11,12,13,14]]=[5,6,7,8,9,10]
def art(n,w,y,left,right):
    a=np.full((16,w*8),15)
    if left:a[:,:8]=L[y:y+16]
    if right:a[:,-8:]=R[y:y+16]
    j=Image.fromarray(T[a].astype(np.uint8));q=[0]*768
    for k in range(16):q[k*3:k*3+3]=[k*16]*3
    j.putpalette(q);j.save(D+f'nexus_menu_{n}.png',bits=4)
art('name_top',8,0,0,1);art('name_bottom',8,16,0,1);art('pp',4,0,1,0);art('pp_count',4,0,0,1);art('type',8,16,1,1)
c=np.fromfile(D+'textbox.gbapal','<u2');print([hex(c[k]) for k in(8,9,11,12,13,14)])
