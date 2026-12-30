import sys;sys.path[:0]=['/home/claude/w/pad','/home/claude/w/ship']
from dcut import *
import game_lib as gl
S=gl.G
def rd(n):
    i=Image.open(S+n+'.png');a=np.array(i);p=np.array(i.getpalette()[:48]).reshape(16,3);return a,p
def near(p,c):return int(((p[1:]-np.array(c))**2*[2,4,3]).sum(1).argmin())+1
def pilot(z,p,cx,top,k,lean=0,lock=1):
    """dark head and shoulders with a light rim; k = head radius"""
    ink,rim,cy=near(p,(12,12,28)),near(p,(40,96,176)),near(p,(32,232,240));h,w=z.shape;Y,X=np.mgrid[0:h,0:w];hy=top+k
    hd=((X-cx)/(k+.2))**2+((Y-hy)/(k+.35))**2<=1;ny=top+2*k+.6;sh=(Y>=ny)&(Y<=ny+k*1.7)&(np.abs(X-cx-lean*(Y-ny))<=np.minimum(k*.8+(Y-ny+.6)*1.5,k*1.95))
    f=hd|sh;r=nd.binary_dilation(f,np.ones((3,3)))&~f&(z>0);r[int(ny+k*1.7)+1:]=0
    z=z.copy();z[r]=rim;z[f]=ink
    if lock:                                           # his cyan locks catch the light
        y,x=int(round(hy-k*.5)),int(round(cx-k*.45));z[y,x]=cy
        if k>=3:z[y-1,x]=cy;z[y+1,x-1 if k>3 else x]=cy;z[y,int(round(cx+k*.5))]=cy
    return z
a,p=rd('ship');a=a[:256]
P=[tuple(int(v) for v in c) for c in p];v=[a[k*64:k*64+64] for k in range(4)]
if len(sys.argv)>1 and sys.argv[1]=='fresh' or a.shape[0]==256:pass
def diag(n,w):
    b,m=OUT[n];q=D[b[1]:b[3],b[0]:b[2]];mm=m[b[1]:b[3],b[0]:b[2]];h=round(w*q.shape[0]/q.shape[1]);o=np.zeros((h,w),int)
    for j in range(h):
        for i in range(w):
            y0,y1,x0,x1=[int(t) for t in(j*q.shape[0]/h,(j+1)*q.shape[0]/h,i*q.shape[1]/w,(i+1)*q.shape[1]/w)];kk=mm[y0:y1,x0:x1]
            if kk.mean()<.5:continue
            c=np.median(q[y0+1:y1-1,x0+1:x1-1].reshape(-1,3),0);o[j,i]=near(p,c)
    z=np.zeros((64,64),int);y=(64-h)//2;x=(64-w)//2;z[y:y+h,x:x+w]=o;return z
UL,DL=diag('upleft',60),diag('downleft',62)
v[0]=pilot(v[0],p,31.5,17,2.2);v[1]=pilot(v[1],p,32.5,33,2.4);v[2]=pilot(v[2],p,21,22.4,2.2,-.2);v[3]=pilot(v[3],p,42,22.4,2.2,.2)
UL=pilot(UL,p,20.5,14.6,2.2);DL=pilot(DL,p,22.5,31.4,2.4)
sheet=np.concatenate(v+[UL,UL[:,::-1],DL,DL[:,::-1]]);
def both(n,layout,args):
    b,q=rd(n);r,c=layout;big=np.concatenate([np.concatenate([b[(i*c+j)*64:(i*c+j)*64+64] for j in range(c)],1) for i in range(r)]);big=pilot(big,q,*args);return big,q,np.concatenate([big[i*64:i*64+64,j*64:j*64+64] for i in range(r) for j in range(c)])
LV,ql,ls=both('leave_ship',(2,2),(97.5,10,3.4,-.1));EN_,qe,es=both('enter_ship',(1,2),(79.5,26.5,3.6,.15))
b,qh=rd('pad_ship');s2,_=rd('pad_ship_side');hv=np.concatenate([np.concatenate([b[256:320],b[320:384],np.pad(s2[128:192],((0,0),(0,0)))],1),np.concatenate([b[384:448],b[448:512],s2[192:256]],1)]);hv=pilot(hv,qh,71.5,55,4.4)
if __name__=='__main__':
    I=Image.new('RGB',(1536,1200),(60,40,110))
    def pst(z,p,x,y,k):q=Image.fromarray(np.dstack([p[z],(z>0)*255]).astype(np.uint8));q=q.resize((q.width*k,q.height*k),0);I.paste(q,(x,y),q)
    for k in range(8):pst(sheet[k*64:k*64+64],p,(k%4)*384,(k//4)*370,6)
    pst(LV,ql,0,760,4);pst(EN_,qe,520,760,4);pst(hv,qh,1000,760,3);I.save('/tmp/fr/pl.png')
    if 'save' in sys.argv:
        gl.png(sheet,P,'ship');gl.png(ls,[tuple(c) for c in ql],'leave_ship');gl.png(es,[tuple(c) for c in qe],'enter_ship');Q=[tuple(c) for c in qh]
        gl.png(np.concatenate([b[:256],hv[:64,:64],hv[:64,64:128],hv[64:,:64],hv[64:,64:128]]),Q,'pad_ship');gl.png(np.concatenate([s2[:128],hv[:64,128:],hv[64:,128:]]),Q,'pad_ship_side')
