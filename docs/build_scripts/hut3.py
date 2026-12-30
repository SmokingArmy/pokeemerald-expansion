exec(open('/home/claude/w/hut.py').read().split("    big=np")[0].replace("if __name__=='__main__':","if 1:"))
W2=np.array([2,4,1.5]);old12=pal[12].copy()
big=np.zeros((96,64,4),np.uint8);big[9:9+H.shape[0],1:1+H.shape[1]]=H
v=np.array(Image.open('/home/claude/w/assets/b4c0dd78-image.png').convert('RGB').crop((1170,3334,1238,3418)));vb=v.min(2)>=250
import collections
f_=np.zeros(vb.shape,bool);q_=collections.deque([(0,0),(0,67),(83,0),(83,67)])
while q_:
    y,x=q_.popleft()
    if 0<=y<84 and 0<=x<68 and not f_[y,x] and vb[y,x]:f_[y,x]=True;q_+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
ys,xs=np.where(~f_);V=np.dstack([v,np.where(f_,0,255).astype(np.uint8)])[ys.min():ys.max()+1,xs.min():xs.max()+1];print('plain',V.shape)
big[60:]=0;big[60:9+V.shape[0],1:1+V.shape[1]]=V[51:]
Y,X=np.mgrid[0:96,0:64]
dark=lambda a:a[...,:3].astype(int).sum(2)
sat=big[...,:3].astype(int).max(2)-big[...,:3].astype(int).min(2)
ch=(X>=46)&(X<=57)&(Y>=10)&(Y<=30)&(sat<45)&(big[...,3]>0)
bx=0*((X>=34)&(X<=52)&(Y>=74)|((X>=36)&(X<=50)&(Y>=72)&(Y<74)&(big[...,0]>150)&(big[...,2]<140)))&(big[...,3]>0)
bx=bx.astype(bool)
ov=ch|bx;body=big.copy();body[ch,:3]=(188,146,58);body[bx&(Y<80),:3]=(56,44,40);
# body: one palette of 15
bo=body[...,3]>0;C,n=np.unique(body[bo][:,:3],axis=0,return_counts=True);C=C.astype(float);D=(((C[:,None]-C[None])**2)*W2).sum(2);wt=np.sqrt(n)*3+n*.25
P=[];cur=np.full(len(C),1e9)
for _ in range(15):b=min(range(len(C)),key=lambda j:(np.minimum(cur,D[:,j])*wt).sum());P.append(b);cur=np.minimum(cur,D[:,b])
for _ in range(6):
    for i in range(15):
        r=np.min([D[:,p] for k,p in enumerate(P) if k!=i],0);P[i]=min(range(len(C)),key=lambda j:(np.minimum(r,D[:,j])*wt).sum())
pal[12][1:]=C[P].astype(int)
def q(img,m,k):
    ix=np.zeros((96,64),np.uint8);d=(((img[...,None,:3].astype(float)-pal[k][None,None,1:])**2)*W2).sum(3);ix[m]=d.argmin(2)[m]+1;return ix,d.min(2)[m].mean()
A,ea=q(body,bo,12);kc=min(range(12),key=lambda k:q(big,ch,k)[1]);
def qg(k):      # chimney: greys only
    g=pal[k][1:].astype(int);ok=g.max(1)-g.min(1)<34;d=(((big[...,None,:3].astype(float)-g[None,None])**2)*W2).sum(3);d[...,~ok]=1e12;ix=np.zeros((96,64),np.uint8);ix[ch]=d.argmin(2)[ch]+1;return ix,d.min(2)[ch].mean()
kc=min(range(12),key=lambda k:qg(k)[1]);Bc,ec=qg(kc);print('errs',ea,kc,ec)
im=np.zeros((96,64,3),np.uint8);im[:]=(150,214,136)
for ix,k in((A,12),(Bc,kc)):im[ix>0]=pal[k][ix[ix>0]]
if __name__=='__main__':
    s=Image.new('RGB',(1000,768));g=big[...,:3].copy();g[big[...,3]==0]=(150,214,136);s.paste(Image.fromarray(g).resize((480,720),0),(0,0));s.paste(Image.fromarray(im).resize((480,720),0),(500,0));s.save('/tmp/s.png')
