from back import *
a,pal=load('Cubilume',True);v,vp=load('Cubivault');s,k=comps(a>0);big=np.bincount(s.ravel())[1:].argmax()+1
b=np.where(s==big,a,0)
def cut(b,rows,cols):
    b=np.delete(np.delete(b,rows,0),cols,1);o=np.zeros((64,64),np.uint8);o[64-b.shape[0]:,32-b.shape[1]//2:32-b.shape[1]//2+b.shape[1]]=b;return o
b=cut(b,[14,16,29,41,46,49],[17,26,34,44,47,49])
# its cubes: the same cube at the size Cubivault carries, in Cubilume's colour slots
m={i:int(((pal[1:]-vp[i])**2).sum(1).argmin())+1 for i in range(1,16)};m[0]=0
sv,kv=comps(v>0);c=[i for i in range(1,kv+1) if i!=np.bincount(sv.ravel())[1:].argmax()+1]
y,x=np.where(sv==c[-1]);cu=np.where(sv==c[-1],v,0)[y.min():y.max()+1,x.min():x.max()+1];cu=np.vectorize(m.get)(cu).astype(np.uint8)
o=np.zeros((64,64),np.uint8);o[:-6]=b[6:]
for cx,cy in((5,45),(49,46)):
    h,w=cu.shape;r=o[cy:cy+h,cx:cx+w];r[cu>0]=cu[cu>0]
Z=[(a,pal),(o,pal),(v,vp)];W=Image.new('RGB',(1950,650),(150,190,140))
for k,(q,p) in enumerate(Z):
    r=np.zeros((64,64,4),np.uint8);r[...,:3]=p[q];r[...,3]=(q>0)*255;i=Image.fromarray(r).resize((640,640),0);W.paste(i,(k*650,0),i)
W.save('/tmp/fr/small.png');np.save('small.npy',o)
