from polish import *
def raw(s,w,h,ti):
    k,l,c=classes(con);b=np.isin(l,[1,13,16]);return cells(k,b,BX[s],w,h,ti)[0]
def auto(s):
    o=raw(s,*[(33,42,.40),(50,56,.40)][s]);fl=flood_flame(o,*[(20,34),(33,30)][s]);o=edge(o,fl);z=line(finish(o,fl),0,None);return z
if __name__=='__main__':
    L=[]
    for s in(0,1):
        z=auto(s);np.save(f'z{s+1}.npy',z);dump(z);L.append(z)
    show(L,'/tmp/fr/t5.png',12)
