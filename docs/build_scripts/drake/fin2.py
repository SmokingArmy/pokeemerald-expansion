from allb import *
import ow3,pickle,art
pal=[tuple(map(int,l.split('|')[1].split(','))) for l in open('/tmp/pk/Fire_Dragon_Polish_Pack/palette.txt').read().splitlines()[1:17]]
def rd(f):
    a=np.array(Image.open(f).convert('RGBA'));z=np.zeros(a.shape[:2],np.uint8)
    for y in range(a.shape[0]):
        for x in range(a.shape[1]):
            if a[y,x,3]:z[y,x]=pal.index(tuple(int(v) for v in a[y,x,:3]))
    return z
D='/tmp/pol/Fire_Dragon_Polish_Pack/'
b=rd(D+'3_Dracinder/game_size/dracinder_back.png');f=rd(D+'3_Dracinder/game_size/dracinder_front_frame1.png')
def S(z,oy,ox,L):
    for y,x,s in L:st(z,y+oy,x+ox,s)
S(b,8,0,[(13,35,'#Bbbbbddd##'),(14,34,'#Bbbbbbddd#'),(15,34,'#Bbbbbbbdd#'),(16,29,'..xx#Bbbbbbbddd#xx.'),(17,29,'.xRRl#bbbbbbddd#lRrx'),(18,29,'.xRrrl#bbbbddd#lrrrl'),(19,29,'..lRrrrl######lrrrrl'),
 (20,32,'lrRRrrllllrrrrrl'),(21,32,'rrxxxlllllxxxrrl'),(22,33,'lrrrrxxxxxrrrrl'),(23,34,'llRrrlrRrrrll'),(24,35,'llRrrlrRrrll'),
 (28,29,'##Bbbb#b'),(29,28,'##Bbbd#bbb'),(30,27,'x#Bbbbd#bbbb'),(31,27,'#Bbbbd#Bbbb'),(32,26,'#Bbbbbd#Bbb'),(33,26,'#Bbbbbd#Bb'),(34,26,'#bbbbbbd#Bb'),(35,27,'#dbbbbb#Bb'),(36,28,'##dddd#B'),(37,30,'#####')])
S(f,20,8,[(6,9,'ro'),(7,8,'roOobb'),(8,7,'roOOooR'),(9,7,'roOOooqr'),(10,7,'rroOooql'),(11,7,'rrrooqlr'),(12,8,'rrrqlrr'),(13,9,'rrlr')])
def flapf(z):
    o=z.copy()
    for x in range(32):
        q=min(x,31-x);s=3 if q<=2 else 2 if q<=5 else 1 if q<=8 else 0
        if not s:continue
        lim=22 if q<=6 else 19;c=z[:lim,x].copy();o[:lim,x]=0;o[:lim-s,x]=c[s:]
        if q>6:o[lim-s:lim,x]=z[lim-s:lim,x]
    return o
def flaps(z):
    o=z.copy()
    for x in range(20,31):
        s=1 if x<23 else 2 if x<26 else 3;lim=20;t=8;c=z[t:lim,x].copy();o[t:lim,x]=0;k=c>0;o[t-s:lim-s,x][k]=c[k]
    l,n=label(o>0,np.ones((3,3)))
    for j in range(1,n+1):
        if (l==j).sum()<=3:o[l==j]=0
    return o
_arr=ow3.arr;cnt={}
def arr2(L,w=32):
    z=_arr(L,w);return flaps(z) if L is ow3.D_L2 else z
ow3.arr=arr2;_w=ow3.walk
def walk2(z,n,left):
    o=_w(z,n,left);return flapf(o) if n==5 and not left else o
ow3.walk=walk2
O=ow3.build3();k=rd(D+'1_Kindrake/game_size/kindrake_overworld.png');O[0]=[k[:,i*32:i*32+32] for i in range(6)]
A=pickle.load(open('A.pkl','rb'));A[2]=(f,art.second(f,0),b)
pickle.dump(A,open('A2.pkl','wb'));pickle.dump(O,open('ow4.pkl','wb'))
P=np.array([(150,190,140)]+[CAN[0][n] for n in names],np.uint8)
W=Image.new('RGB',(1920,1300),(150,190,140))
for i,z in enumerate((f,A[2][1],b)):W.paste(Image.fromarray(P[z]).resize((640,640),0),(i*640,0))
for r,s in enumerate((0,2)):W.paste(Image.fromarray(P[np.concatenate(O[s],1)]).resize((1920,320),0),(0,650+r*325))
W.save('/tmp/fr/z4.png')
