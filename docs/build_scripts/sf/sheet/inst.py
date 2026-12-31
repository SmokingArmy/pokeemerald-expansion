# star line from the owner's own sheets: battle fronts and overworlds
from ref import *
import ow3
from ow3 import OD,OU,OS,LD,LU,LS,nx,sway,tight
SH=rp(R+'omnexion/shiny.pal')
PAW=(".111337111",".177137781","1777177781","1767176c1.","16cc16cc1.",".11111111.","..........")
def paw(a):
    a=a.copy()
    for j,r in enumerate(PAW):
        for i,ch in enumerate(r):a[55+j,18+i]=0 if ch=='.' else int(ch,16)
    return a
def png(p,ix):
    im=Image.fromarray(ix.astype(np.uint8),'P');im.putpalette([v for c in P for v in c]+[0]*720);im.save(p,bits=4)
def canvas(a,bottom=None,cx=None,n=64):
    o=np.zeros((n,n),int);h,w=a.shape;x=(n-w)//2 if cx is None else cx;y=n-h if bottom is None else bottom-h;o[y:y+h,x:x+w]=a;return o
def breathe(z,s):o=np.zeros_like(z);o[s:]=z[s:];o[1:s+1]=np.where(z[:s]>0,z[:s],o[1:s+1]);return o
F={'nexspark':(final('nxf'),54,None),'luminex':(final('lxf'),62,46),'omnexion':(paw(final('omf')),64,44)}
def trimfoot(a,b,cx):                    # overworld frame: feet on line b, cx = body centre column
    a=np.array(a);return tight(a)
def ow(a,b,ref):
    """ref: column inside the UNTRIMMED frame that stands on the tile centre"""
    o=np.zeros((64,64),int);h,w=a.shape
    for y in range(h):
        for x in range(w):
            if a[y,x]:o[b-h+y,32-ref+x]=a[y,x]
    return o
def base(a):                             # lowest used row -> frames of join() carry padding
    q=np.argwhere(a>0);return a[:q.max(0)[0]+1]
def fr(L,b,c):                           # c: centre column of the idle picture; joined frames have 4 columns of margin
    out=[]
    for i,a in enumerate(L):out.append(ow(base(a),b,c+(4 if i else 0)))
    return out
if __name__=='__main__':
    for n,(a,b,s) in F.items():
        z=canvas(a,b);g=np.roll(z,1,0) if s is None else breathe(z,s);png(R+n+'/anim_front.png',np.concatenate([z,g]))
    # overworlds
    B=62
    od,ou,os_=fr(OD,B,14),fr(OU,B,12),fr(OS,B,14)
    f=od+ou+os_+[q[:,::-1] for q in os_];f+=[breathe(f[i],B-14) for i in(0,3,6,9)]
    png(R+'omnexion/overworld.png',np.concatenate(f,1))
    l=fr(LD,B,10)+fr(LU,B,10)+fr(LS,B,14);png(R+'luminex/overworld.png',np.concatenate(l,1))
    n=[]
    for a,c in((nx[0],10),(nx[2],10),(nx[4],12)):n+=[ow(a,59,c),ow(sway(a,10),58,c+1)]
    png(R+'nexspark/overworld.png',np.concatenate(n,1))
    import cmp as C
    z=lambda t:C.col(t)
    C.rows([[z(f[i]) for i in(0,1,2,3,4,6,7,8,12)],[z(q) for q in l]+[z(q) for q in n[:3]]],3,'/tmp/c4.png')
