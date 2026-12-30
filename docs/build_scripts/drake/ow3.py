from polish import *
def full(L):return [r+r[::-1] for r in L]
def arr(L,w=32):
    for r in L:assert len(r)<=w,(r,len(r))
    z=np.zeros((32,32),np.uint8);o=32-len(L)
    for y,r in enumerate(L):
        for x,c in enumerate(r):z[o+y,x]=INV[c]
    return z
def over(z,x,y,L,under=False):
    for j,r in enumerate(L):
        for i,c in enumerate(r):
            if c!='.' and 0<=y+j<32 and 0<=x+i<32 and (not under or z[y+j,x+i]==0):z[y+j,x+i]=INV[c]
FA=['...l.','..rl.','.rrrl','rrorl','roOor','lOOol'];FB=['.l...','.rl..','lrrr.','lrorr','roOor','loOOl']
FL=['...l..','..rl..','..rrl.','.rrorl','rroorr','roOOor','loOOol'];FM=['..l...','..lr..','.lrr..','lrorr.','rroorr','roOOor','loOOol']
# ---------- Kindrake
K_F=full(['..............xl', '.............xrR', '.............lrR', '...........##lrR', '.........##BBlrr', '........#BBbbblr', '.......##bbbbbbl', '........#bb##bbb', '.......##bWr#bbb', '........#bWr#bbb', '........#bbbbbbb', '.........#dbbbtt', '..........#ddbbt', '..........lr####', '.........#Blbbrr', '........#Bb#blrR', '........#CC#bblr', '.........##bbbbb', '..........#bbddd', '.........#bbd##.', '.........#CCd#..', '.........####...'])
K_U=full(['..............xl', '.............xrR', '.............lrR', '...........##lrR', '.........##BBlrR', '........#BBbbblr', '.......##bbbbblr', '........#bbbbbbl', '.......##bbbbbbb', '........#bbbbbbb', '........#bbbbbbb', '.........#dbbbbb', '..........#ddddd', '..........lr####', '.........#Blrbbb', '........#Bb#bbbb', '........#bb#bbbb', '.........##bbbbb', '..........#bbbbb', '.........#bbb##.', '.........#bbd#..', '.........####...'])
K_L=['.............xll................','............xRrl................','...........xRrl.................','..........xRrl###..##...........','..........lrl#BBB##b#...........','.........#lr#Bbbbbbb#...........','........#Bblbb##bbb#............','.......#Bbbbb#rWbbbb#...........','.......#bbbbb#rWbbd#............','.......#bbbbbbbbbbd#............','........##ttbbbbdd#.............','..........##ddddd#..............','...........#rrbblr#.............','..........#B#bbbrr#...#d#.......','..........#C#bBb#b#..#bd#.......','...........##b##bbb##bd#........','............#bbbbbbbdd#.........','............#bbd#ddd##..........','............#CbC#####...........']
K_L2=K_L[:16]+['...........#bbbbbbbbdd#.........','..........#bbd#.#bdd##..........','..........#CC#..#CbC#...........']
def slim(L):
    o=[]
    for y,r in enumerate(L):
        h=r[:16]
        if 4<=y<=12:q=12 if y in(4,5,11) else 13;h='.'+h[:q]+h[q+1:]
        o.append(h+h[::-1])
    return o
K_F,K_U=slim(K_F),slim(K_U)
# ---------- Pyremane
P_F=full(['..............xl', '.............xrR', '..........xx.lrR', '..........lrxlrR', '..........xRrlrr', '...........xRrrr', '.......###.#xrrr', '.......#bB##Blrr', '........##bbbblr', '..........#b##bl', '..........#bW#bb', '...........#Wrbb', '...........#bbbt', '............#dbt', '..........xll#dd', '..........lRrl#d', '.........#BlRrld', '........#Bb#lRrr', '........#bb#blrr', '........#Cb#bblr', '.........##oobbb', '..........#oobbd', '..........#oob##', '..........#bbd#.', '.........#CbCb#.', '..........####..'])
P_U=full(['..............xl', '.............xrR', '..........xx.lrR', '..........lrxlrR', '..........xRrlrR', '...........xRrrR', '.......###.#xrrR', '.......#bB##Blrr', '........##bbbxrr', '..........#bbbxr', '..........#bbbbl', '...........#bbbb', '...........#dbbb', '............#ddd', '..........xll#dd', '..........lRrl##', '.........#BlRRrr', '........#Bb#lrrr', '........#bb#bbll', '........#bb#bbbb', '.........##obbbb', '..........#obbbb', '..........#obb##', '..........#bbd#.', '.........#bbbb#.', '..........####..'])
P_L=['..........xll...................','........xlRrl...................','.......xRRrl..xxlll.............','......xRrrlxllRRrrx.............','.....x.lrrrrRrrrlx..............','....xrx#lrr####lx...............','....lr#BBbbBBbb#lllx............','....lrBb##bbb#RRrrx.............','...#lbb#rW#bblrrlx..............','..#bbbbbbWbbb#xx................','..#bbbbbbbbbb#..................','...###ttdbbb#...................','.....#W#ddbb#...................','......##xdbbllllx...............','........lRRrrrrx................','.......#lrrrlbb#................','......#B#rl#Bbb#................','.....#Bb#bb#bbb#................','.....#C#bbbb##bb#......#d#......','......##bbbooobb##....#bd#......','.......#bbboobbbbb####bd#.......','........#dbbobbbbbbbbbd#........','........#bbddd#ddddddd#.........','.......#bbbd#..#######..........','.......#CbCb#...................','........####....................']
P_L2=P_L[:21]+['.......#bbbbbbbbbbbbbbd#........','......#bbbd##bbdddddd#..........','.....#bbd#..#bbbd###............','.....#CC#...#CbCb#..............','......##.....####...............']
# ---------- Dracinder
D_F=full(['............xl..', '...........xrl..', '...........xRr..', '...........lRrx.', '..........x.lRrx', '..........lx#lrl', '...........l#Blr', '........##.#BbbB', '......###b##b##b', '....##BBb#.#bW#b', '...#BRRb#..#bWrb', '..#BRrrb#...#bbb', '.#bRrrrbb#..#dbb', '.#RrrrrrbB#x#ddd', '#RrrrroorbxRl#dd', '#rroooOoobBlRrld', 'lrxoxxoo#Bb#lRro', 'x..x..x#Bbb#blro', '.......#bb##bblr', '.......#Cb#bbbbl', '........##obbbbb', '.........#oobbbd', '.........#oob#dd', '.........#obb##.', '.........#bbd#..', '.........#bbd#..', '........#CbCb#..', '.........####...'])
D_U=full(['............xl..', '...........xrl..', '...........xRr..', '...........lRrx.', '..........x.lRrx', '..........lx#lRl', '...........l#Blr', '........##.#Bbbl', '......###b##bbbb', '....##BBb#.#bbbb', '...#BRRb#..#bbbb', '..#BRrrb#...#bbb', '.#bRrrrbb#..#dbb', '.#RrrrrrbB#x#ddd', '#RrrrroorbxRl#dd', '#rroooOoobBlRrll', 'lrxoxxoo#Bb#lRRr', 'x..x..x#Bbb#blrr', '.......#bb##bbbl', '.......#bb#bbbbb', '........##obbbbb', '.........#obbbbb', '.........#obbbbb', '.........#obb##.', '.........#bbd#..', '.........#bbd#..', '........#bbbb#..', '.........####...'])
D_L=['...........xll..................','.........xlRrl....xxl...........','........xRRrl..xllRrl...........','.......xRrrlxlRRrrlx............','.......lrrrlRrrrlx..............','......#lrrl####.................','.....#BblbbBBbb##...............','....#Bbb##bb#lrrrx..............','...#bbb#rW##lrrrx...###.........','..#bbbbbbbbb#rrx...#BB##........','..#bbbbbbbbbb#x...#Bb#bb##......','...####ddbbbb#...#Bb#RRrbb#.....','.......##dbbb#..#Bb#RRrrrrb#....','.........#dbb#.#Bb#RRrrrrrrb#...','.........#dbbll#b#oOOoorrrrrx...','........xlRRrrrlboOoooooxxlrx...','........lRorrrlbbqooxxoox..xx...','.......##rorllBbb#xx..xqx.......','......#BB#lbbBbbb#.....x........','.....#Bb#bbbb#bbb#..............','.....#C#bbbbb#bb#...............','......##bbbbdb#bb#..............','.......#bbbooobbbb#.......#d#...','.......#bbbboobbbbb##....#bd#...','........#dbboobbbbbbb####bd#....','.........#bbbbddddbbbbbbdd#.....','.........#bbd##..##dddddd#......','........#bbbd#.....######.......','........#CbCb#..................','.........####...................']
D_L2=D_L[:25]+['........#bbbbbbddbbbbbbdd#......','.......#bbbd##bbdddddddd#.......','......#bbd#..#bbbd######........','......#CC#...#CbCb#.............','.......##.....####..............']
def walk(z,n,left):                                          # one foot off the ground, everything above it untouched
    z=z.copy();s=np.s_[32-n:32,0:16] if left else np.s_[32-n:32,16:32];p=z[s].copy();q=np.zeros_like(p);q[:-1]=p[1:];q[0]=p[0];z[s]=q;return z
T1=['....#d#','....#d#','...#bd#','..#bb#.','##bb#..','dd##...']
def tailf(z,x,y,flip,F,T=T1):
    """tail and flame at one side, joined to the hip"""
    L=T;W=32
    t=np.zeros((32,32),np.uint8);over(t,x,y,L);over(t,x+3,y-len(F)+2,F)
    if flip:t=t[:,::-1]
    return t
def comb(z,t,front):return np.where(t>0,t,z) if front else np.where(z>0,z,t)
def build3():
    out={}
    sp=[(K_F,K_U,K_L,K_L2,3,FA,FB,(21,25)),(P_F,P_U,P_L,P_L2,4,FL,FM,(21,25)),(D_F,D_U,D_L,D_L2,5,FL,FM,(22,24))]
    FP=[(22,26),(22,25),(25,24)]
    for s,(f,u,l,l2,n,A,B,(tx,ty)) in enumerate(sp):
        F0=arr(f);U0=arr(u);fr=[]
        for k,Fm in((0,A),(1,B)):fr.append(comb(walk(F0,n,k==0),tailf(F0,tx,ty,0,Fm),False))
        UT=[]
        FB_=[['..ll..','.lrrl.','lrrorl','lrOorl','.loOl.','..##..'],['...l...','..lrl..','.lrrrl.','lrrorrl','lrooorl','lroOorl','.loOol.','..#b#..']][s>0]
        FC_=[['..l...','.lrll.','lrorrl','lroOrl','.lOol.','..##..'],['..l....','.lrl...','.lrrll.','lrrorrl','lrooorl','lroOorl','.loOol.','..#b#..']][s>0]
        for k,Fm in((0,FB_),(1,FC_)):                          # from behind the tail curls up and the flame sits on his back
            z=walk(U0,n,k==0);b0=[30,28,27][s];q=[r if len(r)==6 else r[:3]+r[3]+r[3:] for r in Fm];w=len(q[0]);over(z,16-w//2,b0-len(q),q);UT.append(z)
        L0=arr(l);L1=arr(l2);SD=[]
        for z,Fm in((L0,A),(L1,B)):
            z=z.copy();ys,xs=np.where(z==INV['d']);tip=[(y,x) for y,x in zip(ys,xs) if x>19];y=min(tip)[0];x=[b for a,b in tip if a==y][0];over(z,x-3+(len(Fm[0])==5),y-len(Fm)+1,Fm);z[y,x]=INV['d'];SD.append(z)
        out[s]=fr+UT+SD
    return out
if __name__=='__main__':
    O=build3();R=[np.concatenate(O[s],1) for s in range(3)];import pickle;pickle.dump(O,open('ow3.pkl','wb'))
    P=np.array([(150,190,140)]+[CAN[0][n] for n in names],np.uint8);I0=Image.fromarray(P[np.concatenate(R,0)]);I0.resize((I0.width*7,I0.height*7),0).save('/tmp/fr/o2.png')
