"""Battlegrounds for the rift fights (src/live_arena.c): 240x160 scenes put together from the blocks of the map they happen on."""
import sys;sys.path.insert(0,'/tmp');sys.path.insert(0,'/home/claude/repo/docs/build_scripts')
from rm import *
FC={}
def src(m):
    if m not in FC:FC[m]=full(m)[0]
    return FC[m]
def scene(m,floor,ops):
    """floor: list of plain blocks (x,y); ops: (sx,sy,w,h,dx,dy) in blocks, later ones on top"""
    I=src(m);O=np.zeros((160,240,3),np.uint8);B=lambda x,y:I[y*16:y*16+16,x*16:x*16+16]
    for y in range(10):
        for x in range(15):O[y*16:y*16+16,x*16:x*16+16]=B(*floor[(x*7+y*5+x*y)%len(floor)])
    for sx,sy,w,h,dx,dy in ops:
        for y in range(h):
            for x in range(w):
                if 0<=dx+x<15 and 0<=dy+y<10:O[(dy+y)*16:(dy+y)*16+16,(dx+x)*16:(dx+x)*16+16]=B(sx+x,sy+y)
    return O
SC={
'verdant':('VerdantExpanse',[(16,4),(17,4),(18,5),(20,5),(24,5),(25,4),(22,4)],[(13,0,15,3,0,0),(24,47,15,2,0,8),(16,33,1,1,0,4),(14,23,1,1,1,3),(27,22,1,1,13,3),(34,35,1,1,14,6),(27,9,1,1,14,4),(25,33,1,1,0,7),(14,39,1,1,1,7)]),
'river':('RiverRoad',[(18,4),(20,4),(22,4),(17,5),(25,5),(16,4),(24,4)],[(2,5,12,3,0,0),(4,5,3,3,12,0),(0,18,9,3,0,7),(1,18,6,3,9,7),(4,17,1,1,0,4),(11,16,1,1,14,3),(20,18,1,1,14,6)]),
'crystal':('CrystalCavern',[(25,24),(26,24),(24,25),(26,25),(25,26),(27,26),(24,26)],[(20,7,15,2,0,1),(4,2,15,1,0,0),(12,13,5,3,-2,3),(42,13,4,4,11,4),(15,9,3,1,5,3),*[(26+i%3,33,1,1,i,8) for i in range(15)],*[(26+i%3,33,1,1,i,9) for i in range(15)],(35,28,3,2,0,6)]),
'thalassa':('Thalassa',[(4,32),(5,32),(8,32),(6,32)],[(3,28,15,4,0,0),(4,28,3,4,13,0),(16,29,2,5,0,-1),(24,29,2,5,13,-1),(3,56,13,2,0,8),(4,56,3,2,12,8),(33,31,1,1,9,3),(18,24,1,1,0,5),(14,42,1,1,14,5),(37,48,1,1,14,7)]),
'sky':('SkybreakIsles',[(10,39),(9,39),(13,39),(8,39),(12,38)],[(25,33,15,4,0,-1),(8,39,2,1,0,2),(9,39,2,1,13,2),*[(16,28+j,1,1,i,7+j) for i in range(15) for j in range(3)]]),
'frost':('FrostlinePass',[(24,32),(26,32),(24,41),(26,41),(12,41),(14,34),(28,32)],[(17,25,15,3,0,0),(8,42,15,2,0,8),(20,29,9,2,4,4)]),
}
def write():
    D=R+'graphics/live_arena/'
    for n,v in SC.items():
        o=scene(*v);o[:16]=o[:16]*0;o[136:]=0;q=(o>>3).astype(int);cs=sorted({tuple(c) for c in q.reshape(-1,3)});ix={c:i+16 for i,c in enumerate(cs)};assert len(cs)<200
        t={bytes(64):0};m=np.zeros(1024,'<u2')
        for y in range(20):
            for x in range(30):
                b=np.array([[ix[tuple(c)] for c in r] for r in q[y*8:y*8+8,x*8:x*8+8]],np.uint8);f=0
                for f_,z in ((0,b),(1024,b[:,::-1]),(2048,b[::-1]),(3072,b[::-1,::-1])):
                    if z.tobytes() in t:k=t[z.tobytes()];f=f_;break
                else:k=t[b.tobytes()]=len(t)
                m[y*32+x]=k|f
        open(D+f'rift_{n}_tiles.bin','wb').write(b''.join(t));m[:640].tofile(D+f'rift_{n}_map.bin')
        np.array([r|g<<5|b<<10 for r,g,b in cs],'<u2').tofile(D+f'rift_{n}_pal.bin');print(n,len(t),len(cs))
if __name__=='__main__':
    S=Image.new('RGB',(3*490,2*330))
    for k,(n,v) in enumerate(SC.items()):
        o=scene(*v);u=len({o[y:y+8,x:x+8].tobytes() for y in range(0,160,8) for x in range(0,240,8)});c=len(np.unique(o.reshape(-1,3),axis=0));print(n,'tiles',u,'colours',c)
        S.paste(Image.fromarray(o).resize((480,320),0),(k%3*490,k//3*330))
    S.save('/tmp/sc.png')
    if sys.argv[1:]==['w']:write()
