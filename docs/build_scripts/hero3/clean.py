from heroes import *
import pickle
CH=".0123rabcxyzkhHW"
def dump(g,x0,x1,y0,y1):
    print('   '+''.join(str(x//10) for x in range(x0,x1)));print('   '+''.join(str(x%10) for x in range(x0,x1)))
    for y in range(y0,y1):print('%2d '%y+''.join(CH[v] for v in g[y,x0:x1]))
def crop(g,h=64,shift=0):
    a=np.argwhere(g>0);y0,x0=a.min(0);y1,x1=a.max(0)+1;g=g[y0:y1,x0:x1];o=np.zeros((64,64),int);x=(64-g.shape[1])//2
    k=min(g.shape[0],64-shift);o[shift:shift+k,x:x+g.shape[1]]=g[:k];return o
if __name__=='__main__':
    for BX,p,w in((B,BOY,'b'),(G,GIRL,'g')):
        L=[crop(g) for g,_,_ in backs(BX,p,w)];pickle.dump(L,open(w+'raw.pkl','wb'))
        continue
        dump(L[0],8,60,0,34)
        for i in range(1,4):
            A=L[0][2:26];m=A>0;best=max(((((A==np.roll(L[i],-dx,1)[2+dy:26+dy])&m).sum()),dx,dy) for dx in range(-30,31) for dy in range(-1,3));print(w,i,best,m.sum())
    for bx,p,w in((FB,BOY,'b'),(FG,GIRL,'g')):
        k=classify(bx,p);q=(bx[3]-bx[1])/63.6;z=best(k,[q]);g=crop(sample(k,*z[1:4],z[4],z[5])[0]);pickle.dump(g,open(w+'f.pkl','wb'));dump(g,14,52,0,40)
