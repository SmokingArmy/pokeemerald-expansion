from bk12 import *
import p12,pickle,art
art.SH[0]['cl']=(88,64,128)
def flm(z,x1,y0,y1):
    yy,xx=np.indices(z.shape);return (xx<x1)&(yy>=y0)&(yy<y1)&np.isin(z,[I(k) for k in('r','rh','rl','o','oh','ol')])
def bfin():
    a=np.load('zb1.npy').copy();rim(a,[(9,30,0,60)]);flame(a,flm(a,16,18,38))
    for y,x,s in((41,40,'C'),(41,43,'C'),(40,43,'C'),(40,40,'C'),(42,40,'#'),(42,43,'#'),(41,18,'.#bbbbb#'),(42,18,'.#bbbbb#'),(43,17,'..#bbbb#'),(44,17,'..##bbb#'),(45,17,'##b####b')):st(a,y,x,s)
    b=np.load('zb2.npy').copy();rim(b,[(13,31,26,60)]);flame(b,flm(b,18,24,46))
    for y,x,s in((19,38,'b##b'),(20,37,'bBWW##b'),(21,38,'BWWr#b'),(22,38,'bbWWrxb'),(23,40,'bbbbb'),(24,42,'b'),(27,43,'Wt'),(48,53,'C'),(49,53,'C'),(47,48,'C'),(48,48,'C'),(33,20,'lrrrrrrrrr'),(34,20,'xrrrrrrrrr')):st(b,y,x,s)
    c=np.load('zb3.npy').copy();rim(c,[(11,21,24,60)]);flame(c,flm(c,17,33,51))
    for y,x,s in((13,41,'b##'),(14,41,'bbb##'),(15,42,'BWW##'),(16,43,'BWr#'),(17,44,'BB'),(12,26,'.'),(43,53,'C'),(43,56,'C'),(44,53,'C'),(44,56,'C'),(39,32,'#'),(40,32,'#')):st(c,y,x,s)
    for z in(a,b,c):solo(z)
    return a,b,c
def fit(o):
    z=np.zeros((64,64),np.uint8);h,w=o.shape;assert h<=64 and w<=64,(h,w);z[64-h:,(64-w)//2:(64-w)//2+w]=o;return z
if __name__=='__main__':
    B=bfin();Fz=(p12.p1(),p12.p2(),p3());A={}
    for s in range(3):f=fit(Fz[s]);A[s]=(f,art.second(f,0),fit(B[s]))
    pickle.dump(A,open('A.pkl','wb'))
    from art import pal16,shiny
    W=Image.new('RGB',(5*260,3*260),(150,190,140))
    def im(a,p,z):c=np.array([tuple(q)+(255,) for q in p],np.uint8);c[0]=0;x=Image.fromarray(c[a]);return x.resize((x.width*z,x.height*z),0)
    print(len(pal16(0)),pal16(0))
    for s in range(3):
        for k,(a,p) in enumerate(((A[s][0],pal16(0)),(A[s][1],pal16(0)),(A[s][2],pal16(0)),(A[s][0],shiny(0)),(A[s][2],shiny(0)))):q=im(a,p,4);W.paste(q,(k*260,s*260),q)
    W.save('/tmp/fr/t9.png')
