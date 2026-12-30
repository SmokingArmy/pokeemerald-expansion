from src import *
k,l,c=classes(con);bg=np.isin(l,[1,13,16])
# drop floating noise: body bounding boxes
BX={0:(48,405,362,825),1:(395,198,862,836),2:(884,32,1755,836)}
names=list(CAN[0])
def show(L,p,z=8,pal=None):
    P=np.array([(150,190,140)]+[CAN[0][n] for n in names],np.uint8);H=max(o.shape[0] for o in L);I=Image.new('RGB',(sum(o.shape[1]+4 for o in L)*z,H*z),(150,190,140));x=0
    for o in L:q=Image.fromarray(P[o]);I.paste(q.resize((q.width*z,q.height*z),0),(x,(H-o.shape[0])*z));x+=(o.shape[1]+4)*z
    I.save(p)
if __name__=='__main__':
    L=[]
    for s,(w,h) in enumerate(((30,40),(47,60*0+58),(64,60))):
        x0,y0,x1,y1=BX[s]
        o,F=cells(k,bg,BX[s],w,h,.36 if s==2 else .34);L.append(o)
    show(L,'/tmp/fr/t1.png')
