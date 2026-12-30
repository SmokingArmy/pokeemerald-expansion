from PIL import Image
import numpy as np
D='/home/claude/w/new/prof/'
im=Image.open(D+'Multiverse_Professor_Overworld_32x32.png');a=np.array(im)
r8=lambda c:tuple(min(248,int(round(v/8))*8) for v in c)
PAL=[r8(tuple(map(int,l.split()))) for l in open(D+'Multiverse_Professor.pal').read().replace('\r','').split('\n')[3:19]];PAL[0]=(112,160,136)
c=lambda r,k:a[32*r:32*r+32,32*k:32*k+32].astype(int)
F=[c(1,0),c(0,0),c(2,0),c(1,1),c(1,2),c(0,1),c(0,2),c(2,1),c(2,2)]
S=np.concatenate(F,1)
if __name__=='__main__':
    G='/home/claude/repo/graphics/object_events/'
    o=Image.fromarray(S.astype(np.uint8),'P');o.putpalette([v for q in PAL for v in q]);o.save(G+'pics/people/multiverse_test/professor.png',bits=4)
    open(G+'palettes/multiverse_professor.pal','w',newline='').write('JASC-PAL\r\n0100\r\n16\r\n'+''.join('%d %d %d\r\n'%q for q in PAL));print(PAL)
