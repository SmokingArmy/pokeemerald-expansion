from gpt import *
import pickle
M1,M2=mask(S1),mask(S2)
def grab(a,m,b,p,py=None,w=None,h=None):
    x0,y0,x1,y1=[int(v) for v in b];py=py or p;w=w or round((x1-x0)/p);h=h or round((y1-y0)/py);o=np.zeros((h,w,4))
    for j in range(h):
        for i in range(w):
            ya,yb=y0+j*(y1-y0)/h,y0+(j+1)*(y1-y0)/h;xa,xb=x0+i*(x1-x0)/w,x0+(i+1)*(x1-x0)/w;ky=(yb-ya)*.24;kx=(xb-xa)*.24
            s=np.s_[int(ya+ky):max(int(ya+ky)+1,int(yb-ky+.5)),int(xa+kx):max(int(xa+kx)+1,int(xb-kx+.5))];q=m[s]
            if q.mean()<.5:continue
            o[j,i,:3]=np.median(a[s][q],0);o[j,i,3]=255
    return o
D={}
bs=sorted(boxes(M1),key=lambda b:(b[1]>600,b[0]));
for n,b in zip(('down','up','left','right'),bs):D[n]=grab(S1,M1,b,5.53)
bt=sorted(boxes(M2),key=lambda b:b[0])
for n,b in zip(('park','hover'),bt[:2]):D[n]=grab(S2,M2,b,4.022)
b=list(bt[2]);D['thrust']=grab(S2,M2,b,4.022)
# one 15 colour palette for every pose
al=np.concatenate([v[v[...,3]>0][:,:3] for v in D.values()])
im=Image.fromarray(al[:len(al)//100*100].reshape(-1,100,3).astype(np.uint8));P=np.array(im.quantize(13,method=Image.Quantize.MEDIANCUT,kmeans=3).getpalette()[:39]).reshape(-1,3)
P=np.concatenate([P,[(236,52,156),(208,255,255)]]);P=np.clip((P+4)//8*8,0,248);print(P.tolist())
for n,v in D.items():
    d=((v[:,:,None,:3]-P)**2*np.array([2,4,3])).sum(3).argmin(2);v[...,:3]=P[d];v[v[...,3]==0]=0;D[n]=v.astype(np.uint8);print(n,D[n].shape)
sp=np.zeros((196,348,3))
H,W=S3.shape[:2]
for j in range(196):
    for i in range(348):
        s=np.s_[int((j+.28)*H/196):int((j+.72)*H/196)+1,int((i+.28)*W/348):int((i+.72)*W/348)+1];sp[j,i]=np.median(S3[s].reshape(-1,3),0)
D['splash']=np.array(Image.fromarray(sp.astype(np.uint8)).quantize(96,kmeans=2,dither=0).convert('RGB'))
pickle.dump(D,open('gpt.pkl','wb'))
I=Image.new('RGB',(1500,1500),(150,190,140));y=0
def pst(n,x,y,z):q=Image.fromarray(D[n]);q=q.resize((q.width*z,q.height*z),0);I.paste(q,(x,y),q if D[n].shape[2]==4 else None)
for k,n in enumerate(('down','up','left','right')):pst(n,k*370,0,4) if 0 else pst(n,k*305,10,3)
for k,n in enumerate(('park','hover')):pst(n,k*700+10,260,4)
pst('splash',10,720,4)
I.save('/tmp/fr/gpt.png')
