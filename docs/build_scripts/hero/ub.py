from pal import *
from fin import CX
from PIL import Image
WB=np.array(Image.open('wb.png'));U=WB[:,:64]
MAPH={1:S2,2:S1,3:S0,4:H3,5:H2,6:H2,13:C1,14:OUT,15:OUT,11:W,12:W}
def uhead():
    m=np.zeros((64,64),bool)
    for y in range(0,34):
        for x in range(64):
            v=U[y,x]
            if v==0:continue
            if y<=25 and x<52:m[y,x]=1
            elif y<=26 and v in(4,5,6,1,2,3):m[y,x]=1
            elif y<=33 and v in(1,2,3,6) and x>22:m[y,x]=1
    for y in range(26,34):               # outline of jaw
        for x in range(40,52):
            if U[y,x]==15 and (m[y,x-1] or m[y-1,x]):m[y,x]=1
    g=np.zeros((64,64),int)
    for y,x in zip(*np.where(m)):g[y,x]=MAPH.get(int(U[y,x]),OUT)
    return g
def headoffs(k='mb'):
    G,HH=build(k);o=[]
    for i in range(5):
        A=HH[0][36:50,30:52];best=None
        for dy in range(-4,10):
            for dx in range(-20,26):
                x0=30+dx
                if x0<0 or x0+22>87:continue
                n=((G[0][36:50,30:52]==G[i][36+dy:50+dy,x0:x0+22])&A).sum()
                if best is None or n>best[0]:best=(n,dx,dy)
        o.append(best[1:])
    return o
def bodies(k='mb'):
    """hoodie bodies without their own head"""
    fn,ls=LAY[k];B=fn(ls[0]);Hd=fn(ls[1]);O=headoffs(k);out=[]
    for i in range(5):
        dx,dy=O[i];g=np.zeros(B[i].shape[:2],int)
        for y,x in zip(*np.where(B[i][...,3]>0)):
            if y<57+dy and 20+dx<x<53+dx and y<(54+dy if x>46+dx else 57+dy):continue
            g[y,x]=cls('base',tuple(B[i][y,x,:3].tolist()))
        for y,x in zip(*np.where(Hd[i][...,3]>0)):g[y,x]=cls('hood',tuple(Hd[i][y,x,:3].tolist()))
        out.append(g)
    return out,O
if __name__=='__main__':
    h=uhead();Bd,O=bodies();print(O);W_=Image.new('RGB',(1700,760),(120,150,170));q=np.array([(120,150,170)]+BOY[1:],np.uint8)
    def put(g,x,y,z):W_.paste(Image.fromarray(q[g]).resize((g.shape[1]*z,g.shape[0]*z),0),(x,y))
    put(h,0,0,8)
    for i in range(4):
        g=Bd[i].copy();dx,dy=O[i]
        for y,x in zip(*np.where(h>0)):
            X,Y=x+dx,y+25+dy
            if 0<=X<87:g[Y,X]=h[y,x]
        c=CX['mb'][i];put(g[25:89,c:c+64],i*330,400 if 0 else 420,5)
    W_.save('/tmp/fr/ub.png')
