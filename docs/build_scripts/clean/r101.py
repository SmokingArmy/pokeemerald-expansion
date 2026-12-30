from paint import *
W,H=43,49
def make():
    p=Paint(W,H);m=np.zeros((H+2,W),bool)
    def lane(y0,y1,x,w=3):m[y0:y1+1,x:x+w]=1
    # the trail: from Evermere (bottom, columns 18-20) to the steps up to Bellin (top, columns 22-24)
    lane(45,50,18);lane(44,45,19);lane(41,44,20);m[39:43,20:29]=1;m[42,24:]=0;m[39,20:23]=0;m[39:42,26:30]=1;lane(35,40,27);lane(33,35,26);lane(29,33,25);lane(28,29,24)
    m[24:28,16:27]=1;m[27,16:20]=0;m[24,22:27]=0;lane(20,25,16);lane(18,20,17);m[15:19,17:26]=1;m[18,21:]=0;m[15,17:20]=0;lane(12,16,23);lane(9,12,22);lane(0,9,22)
    MM=m[:H]
    # high ground
    p.hill2(11,29,19,37,14,'abd');p.hill2(27,12,34,21,29,'acd');p.hill2(9,6,18,13,11,'abc')
    p.path(MM)
    # tall grass, loose shapes
    p.grass([(x,y) for y,a,b in((31,13,16),(32,13,17),(33,12,17),(34,13,15)) for x in range(a,b+1)])
    p.grass([(x,y) for y,a,b in((14,29,32),(15,28,33),(16,28,33),(17,29,31)) for x in range(a,b+1)])
    p.grass([(x,y) for y,a,b in((8,11,15),(9,10,16),(10,10,16),(11,13,15)) for x in range(a,b+1)])
    p.grass([(x,y) for y,a,b in((40,12,16),(41,11,17),(42,11,16),(43,13,15)) for x in range(a,b+1)])
    p.grass([(x,y) for y,a,b in((26,30,33),(27,29,34),(28,29,33),(29,31,32)) for x in range(a,b+1)])
    # pond
    p.stamp(Map('LAYOUT_EVERMERE_STARTER_GROVE'),8,12,12,15,19,20);p.put(19,20,0,0)
    # forest walls: rows of trees two apart, every other row shifted
    LW=[8,7,6,5,6,7,8,8,7,6,7,8,9,10,9,8,6,5,6,7,8,9,10,9,8,8,7];RW=[10,9,8,7,6,7,8,8,7,6,6,7,8,8,7,6,7,8,8,9,8,7,8,9,10,10,9]
    T=[]
    for r in range(-1,27):
        y=r*2+1;a=LW[max(0,min(26,r))];b=RW[max(0,min(26,r))]
        for x in range(-(r%2),a,2):T.append((x,y))
        for x in range(W-1+(r%2)-(W%2==0),W-b,-2):T.append((x,y))
    p.tree(*T);p.tree(*[(x-10,49) for x in list(range(10,25,2))+list(range(34,54,2))]);p.tree(*[(x,-1) for x in list(range(-1,18,2))+list(range(27,43,2))])
    # single trees near the trail
    p.tree((21,34) if 0 else (21,33),(14,17),(34,37),(31,33),(22,46),(30,45),(13,20),(19,5),(27,5),(27,2),(31,5),(17,3) if 0 else (12,3),(33,8),(12,25),(10,23) if 0 else (14,27),(28,31),(35,27) if 0 else (34,34),(24,48) if 0 else (26,44),(33,46),(12,46),(20,2) if 0 else (30,25) if 0 else (20,8),(18,10) if 0 else (30,8))
    occ=lambda x,y:p.g[y,x]!=0 or MM[y,x] or any(tx-1<=x<=tx+2 and ty-1<=y<=ty+1 for tx,ty in p.tr)
    def small(l,i):
        for x,y in l:
            if not occ(x,y):p.put(x,y,i,0 if i in(3,4,5,6) else 1)
            else:print('taken',i,x,y)
    small([(24,44),(16,47),(33,24),(12,16),(26,19) if 0 else (27,24),(20,11),(25,3),(26,22),(25,22),(33,23),(14,39),(16,39),(12,5),(20,36)],2)
    small([(23,37),(15,45),(35,30) if 0 else (30,31)],291 if 0 else 319)
    small([(22,36),(31,42),(15,35),(24,33) if 0 else (23,32),(19,13),(14,22)],3);small([(23,36),(32,41),(22,8) if 0 else (21,7),(11,18)],4);small([(24,37),(30,41),(20,31),(26,10),(12,23)],5);small([(17,46),(31,40),(21,37),(26,9),(18,24) if 0 else (14,24),(32,31)],6)
    for x,y in((17,39),(24,20),(28,24),(20,13),(10,16),(32,10),(26,6),(18,42) if 0 else (31,38)):   # saplings
        if not occ(x,y) and not occ(x,y+1):p.put(x,y,56,0);p.put(x,y+1,57,1)
        else:print('sapling',x,y)
    for x,y in((26,7) if 0 else (21,3),(17,44)):p.put(x,y,639,1)
    z=np.ones((H,W),bool);p.bake(z,primrows=range(0,9))
    # nothing behind the outer trees can be reached
    return p,MM
if __name__=='__main__':
    p,M=make();walkpic(p.d).save('/tmp/fr/r1n.png');print('new blocks',news,newp)
