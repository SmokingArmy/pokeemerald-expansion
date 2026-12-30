exec(open('/home/claude/w/hut.py').read().split("    big=np")[0].replace("if __name__=='__main__':","if 1:"))
W2=np.array([2,4,1.5])
big=np.zeros((96,64,4),np.uint8);big[9:9+H.shape[0],1:1+H.shape[1]]=H
cells=[(x,y) for y in range(12) for x in range(8) if (big[y*8:y*8+8,x*8:x*8+8,3]>0).any()];print('tiles',len(cells))
T=[big[y*8:y*8+8,x*8:x*8+8] for x,y in cells]
def err(t,p):
    o=t[...,3]>0;return (((t[o][:,None,:3].astype(float)-p[None])**2)*W2).sum(2).min(1).sum()
fr=list(range(1,16))
base=[pal[k][1:].astype(float) for k in range(13)]
fix=[];old12=pal[12].copy()
new=[];C=np.unique((np.concatenate([t[t[...,3]>0][:,:3] for t in T])>>3)<<3,axis=0).astype(float)
def best(p12):return sum(min(err(t,p) for p in base[:12]+[p12]) for t in T)
b0=[min(err(t,p) for p in base[:12]) for t in T]
for _ in fr:
    c=min(((sum(min(b,err(t,np.array(fix+new+[c]))) for b,t in zip(b0,T)),tuple(c)) for c in C));new.append(np.array(c[1]));print(int(c[0]),end=' ')
for _ in range(2):
    for n_ in range(15):
        c=min(((sum(min(b,err(t,np.array(new[:n_]+new[n_+1:]+[c]))) for b,t in zip(b0,T)),tuple(c)) for c in C));new[n_]=np.array(c[1])
    print(int(c[0]),end=' ')
for i,c in zip(fr,new):pal[12][i]=c.astype(int)
base[12]=pal[12][1:].astype(float)
im=np.zeros((96,64,3),np.uint8);im[:]=(150,214,136);out=[]
for (x,y),t in zip(cells,T):
    k=min(range(13),key=lambda k:err(t,base[k]));o=t[...,3]>0;ix=np.where(o,(((t[...,None,:3].astype(float)-base[k])**2)*W2).sum(3).argmin(2)+1,0).astype(np.uint8);out.append((x,y,k,ix));d=im[y*8:y*8+8,x*8:x*8+8];d[o]=pal[k][ix][o]
rr=np.sqrt(np.mean((im[big[...,3]>0].astype(float)-big[big[...,3]>0][:,:3])**2));print('\nrms',rr,{k:sum(q[2]==k for q in out) for k in range(13)})
if __name__=='__main__':
    s=Image.new('RGB',(1000,768));g=big[...,:3].copy();g[big[...,3]==0]=(150,214,136);s.paste(Image.fromarray(g).resize((480,720),0),(0,0));s.paste(Image.fromarray(im).resize((480,720),0),(500,0));s.save('/tmp/s.png')
