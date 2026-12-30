"""Glimmer Cave behind the falls: own tileset from the sheet's blue cave, with pools and glowing crystals."""
from mapkit import *
import art2
from scipy import ndimage as nd
g=lambda x,y,w=16,h=16:art2.cut(x,y,x+w,y+h)
BLK={(r,c):g(321+c*16,545+r*16) for r in range(3) for c in range(3)}
HOL={(r,c):g(369+c*16,545+r*16) for r in range(3) for c in range(3)}
MOS={(r,c):g(417+c*16,545+r*16) for r in range(3) for c in range(3)}
MOH={(r,c):g(465+c*16,545+r*16) for r in range(3) for c in range(3)}
WAT={(r,c):g(513+c*16,545+r*16) for r in range(3) for c in range(3)}
WAC={(r,c):g(561+c*16,545+r*16) for r in range(2) for c in range(2)}
SHA=np.array(Image.open('/mnt/user-data/uploads/b4c0dd78-image.png').convert('RGB'))
def big(x,y):                                          # from the large sheet: the piece at this point, true size
    q=SHA[y-60:y+60,x-60:x+60];m=(q<250).any(2);l,n=nd.label(m,np.ones((3,3)));k=l[60,60] or np.bincount(l[50:70,50:70].ravel()[l[50:70,50:70].ravel()>0]).argmax();yy,xx=np.nonzero(l==k);s=(slice(yy.min(),yy.max()+1),slice(xx.min(),xx.max()+1));return q[s].copy(),(l==k)[s]
sc=1160/640;P_=lambda X,Y:(int(2060+X/sc),int(600+(Y-255)/sc))
CR={'a':big(*P_(359,386)),'b':big(*P_(390,386)),'c':big(*P_(345,440)),'d':big(*P_(377,535))}
ROCK={'r':art2.pick(655,562)[:2],'s':art2.cut(593,577,640,593),'k':big(*P_(284,460))}
print({k:v[1].shape for k,v in {**CR,**ROCK}.items()})
W,H=26,24
R_=np.zeros((H,W),bool)
for y in range(H):
    for x in range(W):
        R_[y,x]=((x-12.5)/9.6)**2+((y-9.2)/6.0)**2+.10*np.sin(x*1.3)+.08*np.sin(y*1.7+x*.4)<1 or (11<=x<=13 and 14<=y<=21) or (18<=x<=22 and 13<=y<=16) or (16<=x<=19 and 12<=y<=14)
R_[:3]=0;R_[H-2:]=0;R_[:,:2]=0;R_[:,W-2:]=0
for _ in range(3):                                     # rock at least two thick, no single notches
    for y in range(1,H-1):
        for x in range(1,W-1):
            if not R_[y,x] and (R_[y-1,x] and R_[y+1,x] or R_[y,x-1] and R_[y,x+1]):R_[y,x]=1
            n=sum(R_[y+b,x+a] for a,b in((1,0),(-1,0),(0,1),(0,-1)))
            if R_[y,x] and n<=1:R_[y,x]=0
D_=nd.binary_erosion(R_,np.ones((3,3)))&np.array([[((x-9.0)/5.4)**2+((y-9)/4)**2<1 or ((x-17)/3.1)**2+((y-8.5)/2.6)**2<1 for x in range(W)] for y in range(H)])
A_=nd.binary_erosion(D_,np.ones((3,3)))&np.array([[((x-8.2)/3.4)**2+((y-8.8)/2.4)**2<1 for x in range(W)] for y in range(H)])
def tidy(M):
    for _ in range(4):
        for y in range(1,H-1):
            for x in range(1,W-1):
                if M[y,x] and (not M[y-1,x] and not M[y+1,x] or not M[y,x-1] and not M[y,x+1]):M[y,x]=0
    return M
D_,A_=tidy(D_),tidy(A_)
def rc(M,y,x):
    n,e,s,w=(bool(M[y+b,x+a]) for a,b in((0,-1),(1,0),(0,1),(-1,0)));return n,e,s,w
def edge(M,y,x,full,corner):                           # 3x3 set for a filled area; corner(ne..) for the inner bends
    n,e,s,w=rc(M,y,x);r=0 if not n else 2 if not s else 1;c=0 if not w else 2 if not e else 1
    if (r,c)!=(1,1):return full[r,c]
    for a,b,k in((-1,-1,(1,1)),(1,-1,(1,0)),(-1,1,(0,1)),(1,1,(0,0))):
        if not M[y+b,x+a]:return corner(k)
    return full[1,1]
pic=np.zeros((H*16,W*16,3),np.uint8);COL=np.ones((H,W),int);BEH=np.zeros((H,W),int);ov=[]
def over(x,y,q,dx=0,dy=0):a,m=q;h,w=m.shape;s=pic[y*16+dy:y*16+dy+h,x*16+dx:x*16+dx+w];s[m]=a[m]
for y in range(H):
    for x in range(W):
        in_=lambda a,b:0<=x+a<W and 0<=y+b<H and bool(R_[y+b,x+a])
        base=HOL[1,1];over(x,y,(base[0],np.ones((16,16),bool)))
        if R_[y,x]:
            COL[y,x]=0
            if D_[y,x]:over(x,y,edge(D_,y,x,MOS,lambda k:MOH[{(1,1):(2,2),(1,0):(2,0),(0,1):(0,2),(0,0):(0,0)}[k]]))
            if A_[y,x]:
                over(x,y,edge(A_,y,x,WAT,lambda k:WAC[{(1,1):(0,0),(1,0):(0,1),(0,1):(1,0),(0,0):(1,1)}[k]]));COL[y,x]=1
            continue
        n,e,s,w=in_(0,-1),in_(1,0),in_(0,1),in_(-1,0)
        q=BLK[1,1]
        if s and e:q=BLK[2,2]
        elif s and w:q=BLK[2,0]
        elif n and e:q=BLK[0,2]
        elif n and w:q=BLK[0,0]
        elif s:q=HOL[0,1]
        elif n:q=HOL[2,1]
        elif e:q=HOL[1,0]
        elif w:q=HOL[1,2]
        elif in_(1,1):q=HOL[0,0]
        elif in_(-1,1):q=HOL[0,2]
        elif in_(1,-1):q=HOL[2,0]
        elif in_(-1,-1):q=HOL[2,2]
        else:over(x,y,(np.full((16,16,3),CL('181828'),np.uint8),np.ones((16,16),bool)));continue
        over(x,y,q)
JR=[]
def thing(k,x,y,dx=0,dy=0,src=CR):                     # foot stands in cell x,y
    a,m=src[k];h,w=m.shape;over(x,y,(a,m),dx+(16-w)//2,dy+16-h);COL[y,x]=1;JR.append((k,x,y))
CRY=[('a',12,5),('c',15,5),('b',4,8),('d',20,9),('a',19,12),('c',5,12),('b',21,15),('d',18,15),('d',12,12),('a',7,13),('c',17,5),('b',9,5),('b',11,16),('a',13,18)]
CRY=[q for q in CRY if R_[q[2],q[1]] and not A_[q[2],q[1]]]
# light on the ground around the crystals, in two steps
yy,xx=np.mgrid[:H*16,:W*16];lum=np.zeros((H*16,W*16))
for k,x,y in CRY:lum=np.maximum(lum,1-np.hypot((xx-(x*16+8))/30,(yy-(y*16+10))/22))
step=np.where(lum>.45,2,np.where(lum>.08,1,0));dit=(xx+yy)%2==0;step=np.where((lum>.02)&(lum<=.08)&dit,1,step);step=np.where((lum>.38)&(lum<=.45)&dit,2,step)
dk0=(pic==np.array(CL('181828'))).all(2);wa=np.repeat(np.repeat(A_,16,0),16,1)&(pic[...,2].astype(int)>pic[...,0].astype(int)+60);mul=np.where(wa[...,None],[.95,1.0,1.0],[.62,.66,.82]);pic[:]=np.where(dk0[...,None],pic,(pic*mul).clip(0,255)).astype(np.uint8)
dark=(pic==np.array(CL('181828'))).all(2);step[dark]=0;f=np.where(step==2,.36,np.where(step==1,.18,0))[...,None];pic[:]=(pic*(1-f)+np.array([72,216,248])*f).astype(np.uint8)
for x in range(11,14):                                 # daylight at the way out
    for r,g_ in((0,.22),(1,.4),(2,.58),(3,.76)):
        q=pic[21*16+r*4:21*16+r*4+4,x*16:x*16+16];q[:]=(q*(1-g_)+np.array([248,248,216])*g_).astype(np.uint8)
BASE=pic.copy();pic[:]=0;OM=np.zeros(pic.shape[:2],bool)
def over(x,y,q,dx=0,dy=0):
    a,m=q;h,w=m.shape;pic[y*16+dy:y*16+dy+h,x*16+dx:x*16+dx+w][m]=a[m];OM[y*16+dy:y*16+dy+h,x*16+dx:x*16+dx+w]|=m
for k,x,y in sorted(CRY,key=lambda q:q[2]):thing(k,x,y)
for x,y in((10,4),(15,12)):
    if R_[y,x]:a,m=ROCK['r'];over(x,y,(a,m),1,-13);COL[y,x:x+2]=1
OBJ=pic.copy()
exit_=(12,21)
if __name__=='__main__':
    Image.fromarray(np.where(OM[...,None],OBJ,BASE)).resize((W*48,H*48),0).save('/tmp/fr/cave.png')
