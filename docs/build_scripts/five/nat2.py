from nat import *
import sys,pickle
def quant(q,pal):return ((q[:,:,None]-pal[None,None])**2*np.array([2,4,2])).sum(-1).argmin(-1)
def fit(d,n,p,tol=.05,cons=None):                      # pitch and phase, each axis alone: lines between cells should sit on colour edges
    d=np.where(n,d+1,0);res=[]
    for ax in(1,0):
        e=(np.diff(d,axis=ax)!=0).sum(1-ax).astype(float);N=len(e);best=None
        for q in np.arange(p[1-ax]*(1-tol),p[1-ax]*(1+tol),.02):
            for ph in np.arange(0,q,.5):
                g=np.arange(ph,N,q);i=np.clip(np.round(g).astype(int)-1,0,N-1);s=e[i].copy()
                s=np.maximum(s,np.maximum(e[np.clip(i-1,0,N-1)],e[np.clip(i+1,0,N-1)])*.9);v=s.sum()/np.sqrt(len(g))
                if best is None or v>best[0]:best=(v,q,ph)
        res.append(best[1:])
    return res
def samp(d,n,gx,gy,k,keep=()):                         # keep: colours that win a cell at 30 percent (eyes, gems)
    h,w=n.shape;px,ox=gx;py,oy=gy;X=np.arange(ox-px,w+px,px);Y=np.arange(oy-py,h+py,py);o=np.zeros((len(Y)-1,len(X)-1),np.uint8)
    for y in range(len(Y)-1):
        for x in range(len(X)-1):
            y0,y1,x0,x1=Y[y],Y[y+1],X[x],X[x+1];my,mx=(y1-y0)*.15,(x1-x0)*.15;a,b=max(0,int(round(y0+my))),int(round(y1-my));c,e=max(0,int(round(x0+mx))),int(round(x1-mx))
            if a>=h or c>=w or b<=0 or e<=0:continue
            z=n[a:b,c:e]
            if z.size==0 or z.sum()<.5*(b-a)*(e-c):continue
            cn=np.bincount(d[a:b,c:e][z],minlength=k).astype(float);t=cn.sum()
            for q in keep:
                if cn[q]>=.33*t:cn[q]+=t
            o[y,x]=cn.argmax()+1
    ys,xs=np.where(o);return o[ys.min():ys.max()+1,xs.min():xs.max()+1]
PT=[[(8,8)]*3,[(8.2,7.6),(8.2,7.6),(8.65,7.6)],[(7.4,7.4)]*3,[(6.2,6.2)]*3,[(6,6),(7,7),(8,8)]]
if __name__=='__main__':
    R={}
    for i in range(5):
        o=cells(i);ims=[]
        for c in range(3):
            px=np.concatenate([o[k,c][0][o[k,c][1]] for k in(0,1)]);pal=palette(px)
            for r in(0,1):
                q,n=o[r,c];d=quant(q,pal);p=PT[i][c]
                if i in(3,) or (i==4 and c<2):gx,gy=(p[0],0.),(p[1],0.)
                else:gx,gy=fit(d,n,p)
                s=samp(d,n,gx,gy,len(pal));R[i,r,c]=(s,pal);ims.append((s,pal));print(F[i],r,c,s.shape,np.round(gx,2),np.round(gy,2))
        show([ims[k] for k in(0,2,4,1,3,5)],f'/tmp/fr/n{i}.png',z=5,cols=3)
    pickle.dump(R,open('r.pkl','wb'))
