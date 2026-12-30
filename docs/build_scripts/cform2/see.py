from lib2 import *
it=[]
for n in N2:
    a=np.array(Image.open(G+n+'/back.png')).astype(int);_,p=ld(n);it.append((a,p))
show(it,'/tmp/fr/bk.png',9)
Z=5;W=Image.new('RGB',(192*Z,6*33*Z),(160,203,140))
for k,n in enumerate(N2):
    a=np.array(Image.open(G+n+'/overworld.png')).astype(int);_,p=ld(n);q=np.full(a.shape+(3,),(160,203,140),np.uint8);q[a>0]=p[a[a>0]-1];W.paste(Image.fromarray(q).resize((a.shape[1]*Z,32*Z),0),(0,k*33*Z));print(n,a.shape,set(np.unique(a)),set(np.unique(it[k][0])))
W.save('/tmp/fr/owb.png')
